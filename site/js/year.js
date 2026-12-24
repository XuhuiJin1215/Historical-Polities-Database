// Query by Year (S386; S387; redesign R3, S556 on direction B and the seven design rules of S554): the year in a bar that stays at
// the top, the Year map, and four views of the year — every polity alive (a table of rows that open: name of the year, ruler,
// phase, region, score, nine grades, area, population), the year's events, personal unions and territories under outside rule.
// The views are history entries; a step of the year keeps the entry (rule 6). Nothing on the page explains the page (rule 1).
import { S, t, DIMS, gchip, loadPolity, CONTINENTS, inRegions, regionPicker, wireRegionPicker, regionRank, contId, L, route, core, load, esc, fr, fy, term, en, timeScale,
         scoreBlock, svgEl, tip, avatar, nameHtml, PRESENT, endOf, replaceHash, pushHash, fmtArea, fmtPop, fmtNum, fitSel, capsAt, mainCaps } from './app.js';
import { evKind } from './polity.js';
import { yearMap } from './yearmap.js';
import { nameMatcher, otherNames, norm } from './search.js';

const Q = { k: 'score', dir: -1, regions: new Set(), q: '', open: new Set(), edge: false };      // one ranking by phase score is the default (S387)
const VIEWS = ['polities', 'events', 'unions', 'territories'];
let densCache = null;
const alive = (Y, y) => (Y.s || []).some(([a, b]) => a <= y && y <= (b ?? PRESENT()));
const at = (rows, y) => (rows || []).filter(r => (r[0] ?? -1e9) <= y && y <= (r[1] ?? PRESENT()));
const has = v => v !== null && v !== undefined;
const sepr = () => S.lang === 'zh' ? '、' : ', ';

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

// the time line under the bar: how many polities were alive (the grey profile), the year as a hairline with a knob
function slider(host, Ys, year, onPick) {
  const W = Math.max(300, host.clientWidth), H = 40, x = timeScale(6, W - 6);
  const d = density(Ys), max = Math.max(...d.c);
  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H + 20}`, height: H + 20, role: 'slider', tabindex: 0, 'aria-label': t('y.slider'),
    'aria-valuemin': -3500, 'aria-valuemax': PRESENT(), 'aria-valuenow': year, 'aria-valuetext': fy(year) });
  let path = `M ${x(d.lo)} ${H}`;
  for (let i = 0; i < d.c.length; i++) path += ` L ${x(d.lo + i * d.step).toFixed(1)} ${(H - 2 - (H - 6) * d.c[i] / max).toFixed(1)}`;
  path += ` L ${x(PRESENT())} ${H} Z`;
  svg.append(svgEl('path', { d: path, class: 'dens' }));
  const ax = svgEl('g', { class: 'axis' });
  let lastX = -1e9;
  for (const tk of x.ticks) { if (x(tk) - lastX < (W < 620 ? 56 : 48)) continue; lastX = x(tk); const tx = svgEl('text', { x: x(tk), y: H + 15, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx);
    ax.append(svgEl('line', { x1: x(tk), x2: x(tk), y1: H, y2: H + 3 })); }
  svg.append(ax, svgEl('line', { x1: 0, x2: W, y1: H, y2: H, class: 'base' }));
  const mk = svgEl('g', { class: 'mark' });
  mk.append(svgEl('line', { x1: 0, x2: 0, y1: 0, y2: H }), svgEl('circle', { cx: 0, cy: H, r: 4.5 }));
  mk.setAttribute('transform', `translate(${x(year)},0)`);
  svg.append(mk);
  host.replaceChildren(svg);
  const pick = ev => { const b = svg.getBoundingClientRect(); onPick(clampYear(x.invert((ev.clientX - b.left) * W / b.width))); };
  let drag = false;
  svg.addEventListener('pointerdown', ev => { drag = true; svg.setPointerCapture(ev.pointerId); pick(ev); });
  svg.addEventListener('pointermove', ev => { const b = svg.getBoundingClientRect(); const yy = x.invert((ev.clientX - b.left) * W / b.width);
    if (drag) pick(ev); else tip(`<span class="num">${fy(clampYear(yy))}</span>`, ev); });
  svg.addEventListener('pointerup', () => drag = false);
  svg.addEventListener('pointercancel', () => drag = false);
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
const edgeTags = r => r.edge.map(k => `<span class="ytag yt-${k}">${esc(t('y.t.' + k))}</span>`).join('');

// who held office that year: a ruler with no recorded start is never assumed to have been in office earlier (S387)
function rulersAt(Y, y) {
  const ongoing = Y.s.at(-1)[1] === null;
  return (Y.r || []).filter(r => r[0] !== null && r[0] <= y && y <= (r[1] ?? (ongoing && !Y.r.some(x => x[3] === r[3] && x[0] !== null && x[0] > r[0]) ? PRESENT() : r[0])));
}
function leaders(Y, year) {
  const rs = rulersAt(Y, year);
  for (const code of [0, 1, 2, 3, 4]) { const a = rs.filter(x => x[2] === code); if (a.length) return a; }
  return null;
}
// In a year when one phase ends and the next begins, a polity is shown in the phase that starts last: its state at the end of the year.
function rowsFor(year, YD, index) {
  const out = [];
  for (const p of index) {
    const Y = YD.polities[p.id]; if (!Y || !alive(Y, year)) continue;
    const ph = at(Y.p, year).at(-1);
    const nm = at(Y.n, year).at(-1);
    const fl = (p.flags || []).filter(f => f[0] <= year && year <= (f[1] ?? PRESENT())).at(-1);
    out.push({ p, Y, ph, nm, flag: fl ? fl[2] : null, score: ph ? ph[2] : p.overall, edge: edges(Y, year), lead: leaders(Y, year) });
  }
  out.sort((a, b) => (b.score ?? -1) - (a.score ?? -1) || a.p.start - b.p.start);
  let rank = 0, prev = null;
  out.forEach((r, i) => { if (r.score !== prev) { rank = i + 1; prev = r.score; } r.rank = rank; });      // world rank of the year; ties share a rank
  return out;
}

// ---------- the list of polities: a table whose rows open ----------
const GR = { S: 5, A: 4, B: 3, C: 2, D: 1 };
const KEYS = { score: r => r.score ?? -1, name: r => r.p[S.lang], region: r => regionRank(r.p.region), start: r => r.p.start, area: r => r.ph?.[6] ?? -1, pop: r => r.ph?.[7] ?? -1 };
DIMS.forEach((d, i) => { KEYS['g_' + d] = r => GR[r.ph?.[3]?.[i]] ?? 0; });
const DESC_FIRST = k => k === 'score' || k === 'area' || k === 'pop' || k.startsWith('g_');
const NCOL = 7 + DIMS.length;
const orderLabel = k => k.startsWith('g_') ? t('m.c.dim', t('dim.' + k.slice(2))) : t({ score: 'y.g.score', region: 'y.g.region', name: 'y.g.name', start: 'y.g.start', area: 'col.area1', pop: 'col.pop1' }[k]);
function sorted(rs) {
  const f = KEYS[Q.k] || KEYS.score, loc = S.lang === 'zh' ? 'zh-CN' : 'en-GB';
  const tie = (a, b) => (b.score ?? -1) - (a.score ?? -1) || a.p.start - b.p.start;
  return [...rs].sort(Q.k === 'name' ? (a, b) => Q.dir * f(a).localeCompare(f(b), loc) : (a, b) => { const x = f(a), y = f(b); return (x < y ? -1 : x > y ? 1 : 0) * Q.dir || tie(a, b); });
}
function head() {
  const th = (k, lab, cls = '', title = '') => `<th scope="col" class="${cls}"${k ? ` data-k="${k}"` : ''}>${k ? `<button type="button"${title ? ` title="${esc(title)}"` : ''}>${lab}</button>` : lab}</th>`;
  return `<tr>${th('', `<span title="${esc(t('y.rank'))}">#</span>`, 'rk')}${th('name', t('col.name'))}${th('region', t('col.region'))}
    ${th('start', t('y.g.start'), 'r si')}${th('score', t('p.score'), 'r')}${DIMS.map(d => th('g_' + d, t('dim2.' + d), 'gd', en('dimension', d))).join('')}${th('area', t('col.area1'), 'r ar')}${th('pop', t('col.pop1'), 'r po')}</tr>`;
}
function row(r, year, roles, YD_) {
  const { p, ph, nm } = r, zh = S.lang === 'zh';
  const yn = nm ? (zh ? nm[3] : nm[2]) : null;       // the name in use that year, when it differs from the label
  // S557 (Xuhui #4): the ruler and the phase are a quiet line under the name, not columns of the name's own size. One ruler is
  // named: the holder of the leading office at the end of the year, like the phase; "+2" counts the others (all in the open row)
  const ls = r.lead ? [...r.lead].sort((a, b) => (a[0] ?? -1e9) - (b[0] ?? -1e9)) : [], last = ls.at(-1), nmOf = x => zh ? x[5] : x[4];
  const phn = ph && (zh ? ph[5] : ph[4]) || '';
  const sub = last || phn ? `<span class="yl-s">${last ? `<span class="ru">${esc(nmOf(last))}${ls.length > 1 ? `<span class="more" title="${esc(ls.slice(0, -1).map(nmOf).join(sepr()))}">+${ls.length - 1}</span>` : ''}</span>` : ''}${last && phn ? '<i></i>' : ''}${phn ? `<span class="ph" title="${esc(phn)}">${esc(phn)}</span>` : ''}</span>` : '';
  const open = Q.open.has(p.id), g = ph && ph[3];
  return `<tr class="yl-r${open ? ' open' : ''}" data-id="${p.id}"><td class="rk num">${r.rank}</td>
    <td class="nm"><span>${avatar(p, r.flag, 'sm')}<span><button type="button" class="yl-t" aria-expanded="${open}">${yn && yn !== p[S.lang] ? `${esc(yn)}<span class="q">${esc(p[S.lang])}</span>` : nameHtml(p)}</button>${edgeTags(r)}${sub}</span></span></td>
    <td class="rg c-${contId(p.region)}"><i></i>${esc(term('regions', p.region))}</td><td class="r si num" data-k="${esc(t('y.g.start'))}">${fy(p.start)}</td>
    <td class="r sc">${scoreBlock(r.score)}</td>${DIMS.map((d, i) => `<td class="gd" style="--i:${i}">${gchip(g ? g[i] : null, en('dimension', d))}</td>`).join('')}
    <td class="r ar" data-k="${esc(t('col.area1'))}">${fmtArea(ph?.[6])}</td><td class="r po" data-k="${esc(t('col.pop1'))}">${fmtPop(ph?.[7])}</td></tr>${open ? box(r, year, roles, YD_) : ''}`;
}
// the open row: the facts of the year as labelled items, who held which office, the nine grades by name (a press gives the
// reason, from the polity's own file: S520 D9 a), and the way to the polity's page at this year
function box(r, year, roles, YD_) {
  const { p, Y, ph } = r, zh = S.lang === 'zh', sep = sepr();
  const byRole = {};
  for (const x of rulersAt(Y, year)) (byRole[x[2]] ??= []).push(x);
  const gov = at(Y.g, year).map(g => term('government_types', g[2])), cap = mainCaps(capsAt(Y.c, year)).map(c => term('places', c[2]));
  const over = at(Y.v, year), uni = at(Y.u, year);
  const fact = (k, v, cls = '') => v ? `<div${cls ? ` class="${cls}"` : ''}><dt>${k}</dt><dd>${v}</dd></div>` : '';
  const offices = Object.entries(byRole).sort((a, b) => a[0] - b[0]).map(([code, xs]) => xs.map((x, i) =>
    `<div><dt>${i ? '' : esc(en('ruler_role', roles[code]))}</dt><dd><b>${esc(zh ? x[5] : x[4])}</b>${x[6] ? `<span class="acting">${t('p.acting')}</span>` : ''}<span class="ti">${esc(term('titles', x[3]))}</span>${
      x[0] !== null ? `<span class="yy num">${x[1] === null ? t('y.since', fy(x[0])) : fr(x[0], x[1])}</span>` : ''}</dd></div>`).join('')).join('');
  return `<tr class="yl-b"><td colspan="${NCOL}"><div class="yb">
    <dl class="yb-f">${fact(t('col.years'), `<span class="num">${fr(p.start, p.end)}</span>`)}${fact(t('col.region'), `<span class="rg c-${contId(p.region)}"><i></i>${esc(term('regions', p.region))}</span>`, 'only-s')}
      ${ph ? fact(t('p.phase'), `${esc((zh ? ph[5] : ph[4]) || '')} <span class="num yy">${fr(ph[0], ph[1])}</span>`) : ''}${fact(t('col.area1'), ph && has(ph[6]) ? fmtArea(ph[6]) : '', 'only-s')}${fact(t('col.pop1'), ph && has(ph[7]) ? fmtPop(ph[7]) : '', 'only-s')}
      ${fact(t('p.gov'), esc(gov.join(sep)))}${fact(t('p.capital'), esc(cap.join(sep)))}${over.map(v => fact(esc(t('rel.out.' + v[2])), pl(v[3], year, YD_))).join('')}
      ${uni.length ? fact(t('sec.unions'), uni.map(u => `<a href="#/union/${u[2]}">${esc(L(S.data.unions?.[u[2]]) || u[2])}</a>`).join(sep)) : ''}</dl>
    ${offices ? `<dl class="yb-r">${offices}</dl>` : `<p class="yb-no">${t('y.norulers')}</p>`}
    ${ph && ph[3] ? `<div class="tiles">${DIMS.map((d, i) => `<button type="button" data-pid="${p.id}" data-ph="${ph[0]}" data-d="${d}" aria-pressed="false" title="${esc(en('dimension', d))}">${gchip(ph[3][i])}<span>${t('dim.' + d)}</span></button>`).join('')}</div>
      <div class="yb-why" aria-live="polite"></div>` : ''}
    <a class="yb-go" href="#/polity/${p.id}/${year}">${t('y.open', fy(year))}</a></div></td></tr>`;
}
async function showWhy(btn) {
  const host = btn.closest('.yb').querySelector('.yb-why'), d = btn.dataset.d, was = btn.getAttribute('aria-pressed') === 'true';
  btn.closest('.tiles').querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', String(b === btn && !was)));
  if (was) { host.innerHTML = ''; return; }           // a second press folds the reason again
  const P = await loadPolity(btn.dataset.pid), ph = P?.phases?.find(x => x.start === +btn.dataset.ph);
  if (btn.getAttribute('aria-pressed') !== 'true') return;
  const w = ph?.why?.[d];
  host.innerHTML = `<p><b>${esc(en('dimension', d))}</b>${esc(w ? (w[S.lang] || w.en) : t('r.nowhy'))}</p>`;
}

// ---------- the other views of the year ----------
// a polity named in a view of the year: by the name it used that year, and its page opens at the year
function pl(id, year, YD) {
  const p = S.byId?.[id], Y = YD.polities[id]; if (!p) return esc(id);
  const nm = Y && at(Y.n, year).at(-1), yn = nm ? (S.lang === 'zh' ? nm[3] : nm[2]) : null;
  return `<a href="#/polity/${id}${Y && alive(Y, year) ? '/' + year : ''}">${yn && yn !== p[S.lang] ? esc(yn) : nameHtml(p)}</a>`;
}
const day = e => { if (!e.month) return ''; return S.lang === 'zh' ? `${e.month}月${e.day ? e.day + '日' : ''}` : `${e.day ? e.day + ' ' : ''}${['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][e.month - 1]}`; };
const none = k => `<p class="qy-none">${t(k)}</p>`;
const tbl = (cls, heads, rows) => `<table class="all ${cls}"><thead><tr>${heads.map(h => `<th scope="col">${h}</th>`).join('')}</tr></thead><tbody>${rows.join('')}</tbody></table>`;
function eventsView(evs, year, YD) {
  if (!evs.length) return none('y.noev');
  return tbl('ye', [t('y.h.date'), t('y.h.event'), t('col.type'), t('col.years'), t('pal.polities')], evs.map(([, e]) =>
    `<tr><td class="num wh">${e.start === year ? day(e) : ''}</td><td class="nm">${esc(L(e))}</td><td class="ty"><span class="mk ek-${evKind(e.type)}"></span>${esc(term('event_types', e.type))}</td>
      <td class="num yy">${has(e.end) && e.end !== e.start ? fr(e.start, e.end) : ''}</td><td class="who">${(e.polities || []).map(x => pl(x.id, year, YD)).join(sepr())}</td></tr>`));
}
function unionsView(un, year, YD) {
  if (!un.length) return none('y.nothing');
  return tbl('yu', [t('col.name'), t('col.years'), t('y.h.members')], un.map(([id, u]) =>
    `<tr><td class="nm"><a href="#/union/${id}">${esc(L(u))}</a></td><td class="num yy">${fr(u.start, u.end)}</td>
      <td class="who">${(u.members || []).filter(m => m.start <= year && year <= endOf(m.end)).map(m => pl(m.id, year, YD)).join(sepr())}</td></tr>`));
}
function territoriesView(ad, year, YD) {
  if (!ad.length) return none('y.nothing');
  const loc = S.lang === 'zh' ? 'zh-CN' : 'en-GB';
  return tbl('yu', [t('col.name'), t('col.type'), t('col.years'), t('y.h.admin')], [...ad].sort((a, b) => L(a).localeCompare(L(b), loc)).map(a =>
    `<tr><td class="nm">${esc(L(a))}</td><td class="ty">${esc(en('admin_type', a.type))}</td><td class="num yy">${fr(a.start, a.end)}</td><td class="who">${(a.admin || []).map(x => pl(x, year, YD)).join(sepr())}</td></tr>`));
}

route(/^\/year(?:\/(-?\d+))?(?:\/(events|unions|territories))?$/, async (m, main, live) => {
  const { index } = await core();
  let year = m[1] !== undefined ? clampYear(+m[1]) : (+localStorage.getItem('hp-year') || 1500);
  let view = VIEWS.includes(m[2]) ? m[2] : 'polities';
  const addr = (v = view) => `#/year/${year}${v === 'polities' ? '' : '/' + v}`;
  if (m[1] === undefined) replaceHash(addr());
  main.innerHTML = `<div class="page"><p class="loading">${t('loading')}</p></div>`;
  const YD = await load('years');
  if (!live()) return;
  const step = d => `<button type="button" data-d="${d}">${d < 0 ? '−' + -d : '+' + d}</button>`;
  const opt = k => `<option value="${k}"${Q.k === k ? ' selected' : ''}>${esc(orderLabel(k))}</option>`;
  const tab = (v, lab, n) => `<a href="${addr(v)}" data-v="${v}">${lab}${n ? '<span class="n num"></span>' : ''}</a>`;
  main.innerHTML = `<div class="qy-read"><div class="qy-read-in">
      <span class="qy-yr"><input id="yr" class="num" inputmode="numeric" autocomplete="off" aria-label="${t('y.year')}" value="">${S.lang === 'zh' ? '<span class="era">年</span>' : ''}</span>
      <span class="tog" role="group" aria-label="${t('y.era')}"><button type="button" data-era="bce" aria-pressed="false">${t('y.bce')}</button><button type="button" data-era="ce" aria-pressed="false">${t('y.ce')}</button></span>
      <span class="n num" id="ycount"></span>
      <span class="tog qy-steps" role="group" aria-label="${t('y.step')}">${[-100, -10, -1, 1, 10, 100].map(step).join('')}</span></div></div>
    <div class="page qy">
    <div class="qy-slider" id="slider"></div>
    <section class="ym" id="ymap" aria-label="${t('m.map')}"></section>
    <div class="qy-bar"><nav class="vsw" id="qy-v" aria-label="${t('ov.view')}">${tab('polities', t('pal.polities'))}${tab('events', t('sec.events'), 1)}${tab('unions', t('nav.unions'), 1)}${tab('territories', t('y.admins'), 1)}</nav>
      <div class="qy-f" id="qy-f"><label class="sel qy-ord"><span class="k">${t('y.group')}</span><select id="grp">${['score', 'region', 'name', 'start', 'area', 'pop', ...DIMS.map(d => 'g_' + d)].map(opt).join('')}</select></label>
        ${regionPicker('y-reg', Q.regions)}
        <input class="uline" type="search" id="yq" value="${esc(Q.q)}" placeholder="${t('f.find.ph')}" aria-label="${t('f.find.ph')}">
        <span class="tog"><button type="button" id="edge" aria-pressed="${Q.edge}"></button></span>
        <span class="qy-oc"><button type="button" class="plain" id="xall">${t('y.expand')}</button><button type="button" class="plain" id="call">${t('y.collapse')}</button></span></div></div>
    <div id="qy-main"></div></div>`;
  const q = s => main.querySelector(s);
  const inp = q('#yr'), host = q('#qy-main'), grp = q('#grp'), bar = q('.qy-read'), tabs = [...main.querySelectorAll('#qy-v a')];
  let rows = [], shown = [], curVis = null, map = null, D = null, evs = [], un = [], ad = [];
  // the number is shown without its era; the switch beside it says BCE or CE (前/公元) and turns one into the other (S520 #13)
  const showYear = () => {
    inp.value = Math.abs(year);
    main.querySelectorAll('[data-era]').forEach(b => b.setAttribute('aria-pressed', (b.dataset.era === 'bce') === (year < 0)));
  };
  // the list's filters also dim the map: what they keep is worked out in every view
  const filter = () => {
    const byName = nameMatcher(index, Q.q), nq = norm(Q.q);
    shown = rows.filter(r => inRegions(Q.regions, r.p) && (!Q.edge || r.edge.length) && (byName(r.p) || (r.nm && (norm(r.nm[2]).includes(nq) || norm(r.nm[3]).includes(nq)))));
    q('#edge').textContent = t('y.edge', fy(year), rows.filter(r => r.edge.length).length);
    q('#ycount').textContent = shown.length === rows.length ? t('y.count', fmtNum(rows.length, 0)) : t('y.count2', fmtNum(shown.length, 0), fmtNum(rows.length, 0));
    curVis = shown.length === rows.length ? null : new Set(shown.map(r => r.p.id));
    map?.filter(curVis);
  };
  const draw = () => {
    tabs.forEach(a => { a.href = addr(a.dataset.v); a.dataset.v === view ? a.setAttribute('aria-current', 'page') : a.removeAttribute('aria-current'); });
    q('#qy-f').hidden = view !== 'polities';
    if (view === 'events') { host.innerHTML = D ? eventsView(evs, year, YD) : ''; return; }
    if (view === 'unions') { host.innerHTML = D ? unionsView(un, year, YD) : ''; return; }
    if (view === 'territories') { host.innerHTML = D ? territoriesView(ad, year, YD) : ''; return; }
    if (!shown.length) { host.innerHTML = none('y.none'); return; }
    const rs = sorted(shown);
    let body;
    if (Q.k === 'region') {            // by region: each region under its name, in the continents' order
      const regs = CONTINENTS.flatMap(c => c.regions.map(k => [c, k])); if (Q.dir < 0) regs.reverse();
      body = regs.map(([c, k]) => { const g = rs.filter(r => r.p.region === k);
        return g.length ? `<tr class="yl-g c-${c.id}"><th colspan="${NCOL}" scope="colgroup"><i></i>${esc(term('regions', k))}<span class="n num">${g.length}</span></th></tr>${g.map(r => row(r, year, YD.roles, YD)).join('')}` : ''; }).join('');
    } else body = rs.map(r => row(r, year, YD.roles, YD)).join('');
    host.innerHTML = `<table class="all yl k-${Q.k}"><thead>${head()}</thead><tbody>${body}</tbody></table>`;
    host.querySelectorAll('th[data-k]').forEach(th => { if (th.dataset.k === Q.k) th.setAttribute('aria-sort', Q.dir > 0 ? 'ascending' : 'descending'); });
  };
  host.addEventListener('click', ev => {
    const b = ev.target.closest('.tiles button'); if (b) return showWhy(b);
    const th = ev.target.closest('table.yl th[data-k]');
    if (th) { const k = th.dataset.k; if (Q.k === k) Q.dir = -Q.dir; else { Q.k = k; Q.dir = DESC_FIRST(k) ? -1 : 1; } grp.value = Q.k; fitSel(grp); return draw(); }
    const tr = ev.target.closest('tr.yl-r'); if (!tr || ev.target.closest('a')) return;
    const id = tr.dataset.id, open = !Q.open.has(id);
    if (open) { Q.open.add(id); tr.insertAdjacentHTML('afterend', box(rows.find(r => r.p.id === id), year, YD.roles, YD)); }
    else { Q.open.delete(id); if (tr.nextElementSibling?.classList.contains('yl-b')) tr.nextElementSibling.remove(); }
    tr.classList.toggle('open', open); tr.querySelector('.yl-t').setAttribute('aria-expanded', String(open));
  });
  const side = () => {                // the year's events, unions and territories: counted on the views' names; the events with a place go to the map
    if (!D) return;
    const [E, A, U] = D;
    evs = Object.entries(E).filter(([, e]) => e.start <= year && year <= (e.end ?? e.start)).sort((a, b) => (b[1].start - a[1].start) || ((a[1].month ?? 13) - (b[1].month ?? 13)) || ((a[1].day ?? 32) - (b[1].day ?? 32)));
    ad = Object.values(A).filter(a => a.start <= year && year <= endOf(a.end));
    un = Object.entries(U).filter(([, u]) => (u.members || []).some(m => m.start <= year && year <= endOf(m.end)));      // in the years between two spells of a union it is not listed
    const n = { events: evs.length, unions: un.length, territories: ad.length };
    tabs.forEach(a => { const s = a.querySelector('.n'); if (s) s.textContent = fmtNum(n[a.dataset.v], 0); });
    map?.events(evs, year);
  };
  let setMark;
  const setYear = y => {
    year = clampYear(y); try { localStorage.setItem('hp-year', year); } catch (e) {}
    replaceHash(addr());
    rows = rowsFor(year, YD, index);
    showYear(); filter(); side(); draw(); setMark?.(year);
    map.update(year, rows, curVis);
  };
  // the Year map (Stage 5e, S527): tapping a polity on a phone also opens its row in the list
  map = yearMap(q('#ymap'), { onTap: id => { Q.open.add(id); } });
  setMark = slider(q('#slider'), YD.polities, year, y => setYear(y));
  Promise.all([load('events'), load('administrations'), load('unions')]).then(d => { if (!live()) return; D = d; side(); if (view !== 'polities') draw(); }).catch(e => console.error(e));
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
  // a view is a step Back undoes: a new entry in the history, the page stays where it is
  q('#qy-v').addEventListener('click', ev => {
    const a = ev.target.closest('a[data-v]'); if (!a || ev.ctrlKey || ev.metaKey || ev.shiftKey) return;
    ev.preventDefault(); if (a.dataset.v === view) return;
    view = a.dataset.v; pushHash(addr()); draw();
  });
  grp.onchange = () => { Q.k = grp.value; Q.dir = DESC_FIRST(Q.k) ? -1 : 1; fitSel(grp); draw(); };
  fitSel(grp); document.fonts?.ready.then(() => { if (live()) fitSel(grp); });
  wireRegionPicker(main, 'y-reg', Q.regions, () => { filter(); draw(); });
  const find = q('#yq');
  find.oninput = () => { Q.q = find.value; filter(); draw(); };
  // the other names (alternative, native, historiographic) count once their file has arrived
  find.addEventListener('focus', () => otherNames().then(() => { if (live() && Q.q.trim()) { filter(); draw(); } }).catch(() => {}), { once: true });
  if (Q.q.trim()) otherNames().then(() => { if (live()) { filter(); draw(); } }).catch(() => {});
  q('#edge').onclick = () => { Q.edge = !Q.edge; q('#edge').setAttribute('aria-pressed', String(Q.edge)); filter(); draw(); };
  q('#xall').onclick = () => { for (const r of shown) Q.open.add(r.p.id); draw(); };
  q('#call').onclick = () => { Q.open.clear(); draw(); };
  // the table's head stays under the bar
  const top = () => main.style.setProperty('--qy-top', bar.offsetHeight + 'px');
  const sl = q('#slider'); let sw = sl.clientWidth;
  const ro = new ResizeObserver(() => {
    if (!live()) return ro.disconnect(); top();
    if (Math.abs(sl.clientWidth - sw) > 1) { sw = sl.clientWidth; setMark = slider(sl, YD.polities, year, y => setYear(y)); }      // the time line is redrawn for a new width
  });
  ro.observe(bar); ro.observe(sl); top();
  setYear(year);
}, 'year');
