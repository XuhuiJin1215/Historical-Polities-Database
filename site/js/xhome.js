// Explore home (S547 prototype; S542 D6 d): a slim Discover strip (the polity of the day, events on and around this day)
// above three shelves — Connections, Land and peoples, States — each card with a small live picture drawn from home.json.
import { S, t, L, route, core, load, loadPolity, esc, fr, fy, term, timeScale, scoreColor, scoreBlock, avatar, nameHtml,
         contId, fmtNum, PRESENT, endOf } from './app.js';

const has = v => v !== null && v !== undefined;
const SHELVES = [
  ['conn', [['lineages', '#/lineages'], ['unions', '#/unions'], ['events', '#/events']]],
  ['land', [['countries', '#/countries'], ['languages', '#/languages'], ['religions', '#/religions'], ['peoples', '#/peoples']]],
  ['states', [['government', '#/government'], ['excluded', '#/excluded']]],
];
const VB = 'viewBox="0 0 320 88" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false"';
const VBW = 'viewBox="0 0 480 88" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false"';   // the wider cards of a two-card shelf
const txt = (x, y, s, cls = '', anchor = 'start') => `<text x="${x}" y="${y}" class="${cls}" text-anchor="${anchor}">${esc(s)}</text>`;

// ---------- the day: local date; the polity of the day from a fixed pool, stepping through it by a large prime ----------
const today = () => { const d = new Date(); return { y: d.getFullYear(), m: d.getMonth() + 1, d: d.getDate(), n: Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 864e5) }; };
const pool = index => index.filter(p => p.tier === 'A' && (p.duration ?? 0) >= 50).sort((a, b) => a.id < b.id ? -1 : 1);
const pick = (P, n) => P[((n * 7919) % P.length + P.length) % P.length];
const dateLab = (m, d, y) => S.lang === 'zh' ? `${has(y) ? fy(y) + '年' : ''}${m}月${d}日` : `${d} ${t('xh.month', m)}${has(y) ? ' ' + fy(y) : ''}`;
// the events of this month and day; when fewer than three, the nearest dated events by day of the year
function onThisDay(otd, m, d) {
  const doy = (mm, dd) => Math.floor((Date.UTC(2024, mm - 1, dd) - Date.UTC(2024, 0, 1)) / 864e5);
  const k = doy(m, d), dist = e => { const x = Math.abs(doy(e[0], e[1]) - k); return Math.min(x, 366 - x); };
  const exact = otd.filter(e => e[0] === m && e[1] === d);
  const pickN = es => { const out = [], used = new Set(); const sorted = [...es].sort((a, b) => b[2] - a[2]);   // spread over time: newest, oldest, middle
    if (sorted.length) { out.push(sorted[0]); used.add(sorted[0]); }
    if (sorted.length > 1) { out.push(sorted[sorted.length - 1]); used.add(sorted[sorted.length - 1]); }
    if (sorted.length > 2) out.push(sorted[Math.floor(sorted.length / 2)]);
    return out; };
  let out = pickN(exact);
  if (out.length < 3) out = out.concat(otd.filter(e => !exact.includes(e)).sort((a, b) => dist(a) - dist(b) || b[2] - a[2]).slice(0, 3 - out.length));
  return { list: out.sort((a, b) => a[2] - b[2]), exact: out.every(e => e[0] === m && e[1] === d) };
}

function discover(H, index, day, shift) {
  const P = pool(index), p = pick(P, day.n + shift);
  const { list, exact } = onThisDay(H.otd, day.m, day.d);
  const span = Math.max(1, endOf(p.end) - p.start);
  const strip = (p.phases?.length ? p.phases : [[p.start, p.end, p.overall]]).map(([s, e, sc]) =>
    `<rect x="${((s - p.start) / span * 100).toFixed(2)}%" y="0" width="${(Math.max(.6, (endOf(e) - s) / span * 100)).toFixed(2)}%" height="10" fill="${scoreColor(sc)}"></rect>`).join('');
  return `<section class="xdisc" aria-labelledby="xd-h"><h2 id="xd-h" class="xd-h">${t('xh.disc')}</h2>
    <div class="xd-pod" id="xd-pod"><div class="xd-k"><span>${t('xh.pod')}</span><button class="btn ghost xd-next" id="xd-next">${t('xh.another')} →</button></div>
      <div class="xd-id">${avatar(p, p.flag, 'md')}<div><a class="xd-nm" href="#/polity/${p.id}">${nameHtml(p)}</a>
        <div class="xd-meta"><span class="num">${fr(p.start, p.end)}</span> · <span class="rtag c-${contId(p.region)}">${esc(term('regions', p.region))}</span></div></div>
        <div class="xd-sc">${scoreBlock(p.overall)}</div></div>
      <svg class="xd-strip" width="100%" height="10" aria-hidden="true" focusable="false">${strip}</svg>
      <div class="xd-more small dim" id="xd-more">&nbsp;</div></div>
    <div class="xd-otd"><div class="xd-k"><span>${exact ? t('xh.otd') : t('xh.near')}</span><span class="faint">${esc(dateLab(day.m, day.d))}</span></div>
      <ul>${list.map(([m, d, y, , nen, nzh, k, pid]) => `<li><span class="mk ek-${k}" aria-hidden="true"></span><a class="num xd-y" href="#/year/${y}">${esc(m === day.m && d === day.d ? fy(y) : dateLab(m, d, y))}</a>
        <span class="xd-ev">${esc(S.lang === 'zh' && nzh ? nzh : nen)}${pid && S.byId[pid] ? ` <span class="faint">· <a href="#/polity/${pid}">${nameHtml(S.byId[pid])}</a></span>` : ''}</span></li>`).join('')}</ul></div></section>`;
}
// the polity file adds a line: founder, capital, phases, rulers
async function podMore(main, p, live) {
  const P = await loadPolity(p.id); if (!live() || !P) return;
  const el = main.querySelector('#xd-more'); if (!el || main.querySelector('.xd-nm')?.getAttribute('href') !== '#/polity/' + p.id) return;   // a later pick has replaced the strip
  const cap = P.primary?.capital ? term('places', P.primary.capital) : '';
  const bits = [L(P, 'founder') ? `${t('xh.founder')} ${esc(L(P, 'founder'))}` : '', cap ? `${t('xh.capital')} ${esc(cap)}` : '',
                t('xh.phases', (P.phases || []).length), t('xh.rulers', (P.rulers || []).length)].filter(Boolean);
  el.textContent = ''; el.innerHTML = bits.join(' · ');
}

// ---------- the shelf pictures (SVG, 320 x 88; decorative: each card's words carry the meaning) ----------
// the site's piecewise time scale, cut to start at `lo`
const X = (lo = -3500, w = 320) => { const B = [-3500, -1000, 0, 500, 1000, 1500, 1800, 1900, PRESENT()], Wt = [1.0, 1.15, 0.85, 0.95, 1.15, 1.15, 0.75, 0.85];
  let i = 0; while (i < B.length - 2 && B[i + 1] <= lo) i++; const b = B.slice(i), w2 = Wt.slice(i); b[0] = Math.max(b[0], lo); return timeScale(6, w - 6, b, w2); };
const axis = (x, y, ticks, w = 320) => ticks.map(v => { const xx = x(v), an = xx < 24 ? 'start' : xx > w - 24 ? 'end' : 'middle';
  return `<line x1="${xx.toFixed(1)}" x2="${xx.toFixed(1)}" y1="${y - 6}" y2="${y - 2}" class="tk"></line>${txt((an === 'start' ? xx - 2 : an === 'end' ? xx + 2 : xx).toFixed(1), y + 8, fy(v), 'ax', an)}`; }).join('');

function picLineage(Ls, H) {
  const l = Ls[H.lin]; if (!l) return '';
  const ms = l.members.map(id => S.byId[id]).filter(Boolean);
  const lo = ms[0].start, hi = PRESENT(), x = y => 6 + (y - lo) / (hi - lo) * 308, lanes = [], placed = [];
  for (const p of ms) { const a = x(p.start), b = Math.max(a + 2, x(endOf(p.end)));
    let r = lanes.findIndex(e => e + 1 < a); if (r < 0) { r = lanes.length; lanes.push(0); } lanes[r] = b; placed.push([p, r]); }
  const RH = Math.min(22, 60 / lanes.length), y0 = 8 + (62 - lanes.length * RH) / 2;
  const bars = placed.map(([p, r]) => (p.phases?.length ? p.phases : [[p.start, p.end, p.overall]]).map(([s, e, sc]) => {
      const a2 = x(s), b2 = Math.max(a2 + 1.2, x(endOf(e))); return `<rect x="${a2.toFixed(1)}" y="${(y0 + r * RH).toFixed(1)}" width="${(b2 - a2).toFixed(1)}" height="${(RH - 4).toFixed(1)}" fill="${scoreColor(sc)}"></rect>`; }).join('')
    + `<line x1="${x(p.start).toFixed(1)}" x2="${x(p.start).toFixed(1)}" y1="${(y0 + r * RH - 1).toFixed(1)}" y2="${(y0 + r * RH + RH - 3).toFixed(1)}" class="cut"></line>`).join('');
  const ticks = [Math.ceil(lo / 200) * 200, 1200, 1400, 1600, 1800, 2000].filter((v, i, a) => v > lo && a.indexOf(v) === i);
  return { svg: `<svg ${VB}>${bars}${axis(x, 80, ticks)}</svg>`, cap: t('xh.c.lin', L(l), ms.length) };
}
function picUnion(U, H) {
  const u = U[H.uni]; if (!u) return '';
  const ids = [...new Set(u.members.map(m => m.id))].slice(0, 2), ps = ids.map(id => S.byId[id]);
  const fl = p => p?.flag ? `<span class="xu-f">${avatar(p, p.flag, 'md')}</span>` : `<span class="xu-f">${avatar(p, null, 'md')}</span>`;
  return { html: `<div class="xu" aria-hidden="true">${fl(ps[0])}<span class="xu-j"></span>${fl(ps[1])}</div>`, cap: t('xh.c.uni', L(u), fr(u.start, u.end)) };
}
function picEvents(H) {
  const x = X(), mx = Math.max(...H.ev.map(([b, n]) => Math.sqrt(n / Math.max(1, x(b + 25) - x(b)))));
  const bars = H.ev.map(([b, n]) => { const a = x(b), w = Math.max(.8, x(b + 25) - a), h = Math.sqrt(n / Math.max(1, w)) / mx * 62;
    return `<rect x="${a.toFixed(1)}" y="${(70 - h).toFixed(1)}" width="${w.toFixed(1)}" height="${h.toFixed(1)}"></rect>`; }).join('');
  return { svg: `<svg ${VB} class="fillc">${bars}<line x1="6" x2="314" y1="70.5" y2="70.5" class="base"></line>${axis(x, 80, [-3000, 0, 1000, 1500, 1800, 2000])}</svg>`, cap: t('xh.c.ev') };
}
function picCountries(H) {
  const dots = [...H.ctry].sort((a, b) => b[3] - a[3]).map(([c, x, y, n, k]) => `<circle cx="${x}" cy="${y}" r="${(0.9 + Math.sqrt(n) * 0.42).toFixed(2)}" class="c-${k}"></circle>`).join('');
  return { svg: `<svg viewBox="0 6 320 140" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false" class="xmap"><path d="${H.land}" class="land"></path>${dots}</svg>`, cap: t('xh.c.ctry') };
}
// squarified treemap (Bruls, Huizing, van Wijk) of [id, value] into w x h
function squarify(items, w, h) {
  const tot = items.reduce((a, b) => a + b[1], 0), out = [];
  let rest = items.map(([id, v]) => [id, v * w * h / tot]), x = 0, y = 0, W = w, Hh = h;
  const worst = (row, s) => { const sum = row.reduce((a, b) => a + b[1], 0), mx = Math.max(...row.map(r => r[1])), mn = Math.min(...row.map(r => r[1]));
    return Math.max(s * s * mx / (sum * sum), sum * sum / (s * s * mn)); };
  while (rest.length) {
    const s = Math.min(W, Hh); let row = [rest[0]], i = 1;
    while (i < rest.length && worst([...row, rest[i]], s) <= worst(row, s)) row.push(rest[i++]);
    rest = rest.slice(i); const sum = row.reduce((a, b) => a + b[1], 0);
    if (W >= Hh) { const cw = sum / Hh; let yy = y; for (const [id, a] of row) { const ch = a / cw; out.push([id, x, yy, cw, ch]); yy += ch; } x += cw; W -= cw; }
    else { const ch = sum / W; let xx = x; for (const [id, a] of row) { const cw = a / ch; out.push([id, xx, y, cw, ch]); xx += cw; } y += ch; Hh -= ch; }
  }
  return out;
}
function picFamily(H, ax, voc) {
  const all = H.fam[ax] || [], top = all.slice(0, 7), rest = all.slice(7).reduce((a, b) => a + b[1], 0);
  const items = rest ? [...top, ['@other', rest]] : top;
  const cells = squarify(items, 308, 70).map(([id, x, y, w, h], i) => `<rect x="${(x + 6).toFixed(1)}" y="${(y + 9).toFixed(1)}" width="${Math.max(0, w - 1.5).toFixed(1)}" height="${Math.max(0, h - 1.5).toFixed(1)}" class="${id === '@other' ? 'tm o' : `tm s${Math.min(i, 5)}`}"></rect>`).join('');
  const leg = top.slice(0, 3).map(([id, v], i) => `<span><i class="tm s${i}"></i>${esc(term(voc, id))} <b class="num">${fmtNum(v, 0)}</b></span>`).join('');
  return { svg: `<svg ${VB}>${cells}</svg>`, leg, cap: t(ax === 'languages' ? 'xh.c.fam' : ax === 'religions' ? 'xh.c.fam.rel' : 'xh.c.fam.eth') };
}
const GOVC = { 'gov.mon': 'g-mon', 'gov.rep': 'g-rep', 'gov.auth': 'g-auth', 'gov.confed.tribal': 'g-trib', 'gov.theocracy': 'g-theo', 'gov.provisional': 'g-prov' };
function picGov(H) {
  const lo = -2000, G = H.gov, x = X(lo, 480);
  const pts = G.n.map((row, i) => [G.from + i * G.step, row]).filter(([y, row]) => y >= lo && row.reduce((a, b) => a + b, 0) >= 3);
  const paths = G.keys.map((k, j) => {
    const top = [], bot = [];
    for (const [y, row] of pts) { const tot = row.reduce((a, b) => a + b, 0), below = row.slice(0, j).reduce((a, b) => a + b, 0);
      top.push(`${x(y).toFixed(1)},${(6 + (below + row[j]) / tot * 62).toFixed(1)}`); bot.push(`${x(y).toFixed(1)},${(6 + below / tot * 62).toFixed(1)}`); }
    return `<path d="M${bot.join('L')}L${top.reverse().join('L')}Z" class="${GOVC[k]}"></path>`; }).join('');
  const leg = ['gov.mon', 'gov.rep', 'gov.auth', 'gov.confed.tribal'].map(k => `<span><i class="${GOVC[k]}"></i>${esc(term('government_types', k))}</span>`).join('');
  return { svg: `<svg ${VBW}>${paths}${axis(x, 80, [-2000, 0, 500, 1000, 1500, 1800, 2000], 480)}</svg>`, leg, cap: t('xh.c.gov') };
}
function picExcluded(H) {
  const tot = H.exc.reduce((a, b) => a + b[1], 0); let x = 6;
  const bars = H.exc.map(([g, n], i) => { const w = n / tot * 468, r = `<rect x="${x.toFixed(1)}" y="8" width="${Math.max(0, w - 1.5).toFixed(1)}" height="20" class="xr r${i}"></rect>`; x += w; return r; }).join('');
  const leg = H.exc.map(([g, n], i) => `<span><i class="xr r${i}"></i>${t('xc.' + g)} <b class="num">${fmtNum(n, 0)}</b></span>`).join('');
  return { svg: `<svg viewBox="0 0 480 34" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">${bars}</svg>`, leg };
}

route(/^\/explore$/, async (m, main, live) => {
  const { meta, index } = await core();
  main.innerHTML = `<div class="page"><h1 class="h1">${t('nav.explore')}</h1><p class="loading">${t('loading')}</p></div>`;
  const [Ls, U, H] = await Promise.all([load('lineages'), load('unions'), load('home')]); if (!live()) return;
  const c = meta.counts, V = S.data.vocab || {};
  const n = { lineages: Object.keys(Ls).length, unions: c.unions, events: c.events, countries: new Set(index.flatMap(p => p.countries || [])).size,
             excluded: c.exclusions, languages: Object.keys(V.languages || {}).length, religions: Object.keys(V.religions || {}).length,
             peoples: Object.keys(V.ethnic_groups || {}).length, government: Object.keys(V.government_types || {}).length };
  const pic = { lineages: picLineage(Ls, H), unions: picUnion(U, H), events: picEvents(H), countries: picCountries(H),
                languages: picFamily(H, 'languages', 'languages'), religions: picFamily(H, 'religions', 'religions'), peoples: picFamily(H, 'peoples', 'ethnic_groups'),
                government: picGov(H), excluded: picExcluded(H) };
  const card = ([k, h]) => { const P = pic[k] || {};
    return `<a class="xcard" href="${h}"><span class="xc-h"><b>${t('x.' + k)}</b><span class="num">${fmtNum(n[k], 0)}</span></span>
      <span class="xc-p">${t('x.' + k + '.p')}</span>
      <span class="xc-pic">${P.svg || P.html || ''}</span>${P.leg ? `<span class="xc-leg" aria-hidden="true">${P.leg}</span>` : ''}${P.cap ? `<span class="xc-cap">${esc(P.cap)}</span>` : ''}</a>`; };
  const day = today(); let shift = 0;
  main.innerHTML = `<div class="page xhome"><h1 class="h1">${t('nav.explore')}</h1><p class="lede">${t('xh.lede')}</p>
    ${discover(H, index, day, shift)}
    ${SHELVES.map(([s, cards]) => `<section class="shelf sh-${s}" aria-labelledby="sh-${s}"><div class="sh-h"><h2 id="sh-${s}">${t('xh.s.' + s)}</h2><p>${t('xh.s.' + s + '.p')}</p></div>
      <div class="sh-row n${cards.length}">${cards.map(card).join('')}</div></section>`).join('')}</div>`;
  // "Another": the next polity of the pool; only the strip is redrawn
  const wire = () => {
    main.querySelector('#xd-next').onclick = () => { shift++; main.querySelector('.xdisc').outerHTML = discover(H, index, day, shift); wire(); main.querySelector('#xd-next').focus(); };
    podMore(main, pick(pool(index), day.n + shift), live);
  };
  wire();
}, 'explore');
