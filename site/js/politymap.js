// The Map tab on polity pages (Stage 5f, S528; plan S523 §4, D11, D13). One polity through its years: its territory in the
// chosen year (maps.json: f Cliopatria shape, n the shape of the nearest year within 50 years, c an equal-area circle of the
// recorded area at the capital, p the capital only), the other polities of that year in grey, its members and vassals
// hatched, the larger entities Cliopatria draws it in (outline rows) dashed, its largest extent dotted; a year slider, a
// strip of key years (first, peak, last, phase starts with a >= 10 % change; build.py → polity file `map.ky`) and the area
// over time (Cliopatria's own area of the drawn shapes, `map.ka`, against our recorded area per phase).
import { S, t, load, term, en, esc, fy, fr, L, endOf, tip, sheet, TOUCH, go, fmtArea, scoreBlock, gstrip, svgEl, linScale, replaceHash, closeOutside } from './app.js';
import { geoEqualEarth, geoPath, geoGraticule10 } from './vendor/geo-lib.js';
import { loadBase, shapes, circle, stateColour, rgb, css, usePieces, hatchedAt } from './yearmap.js';

const PM = { others: true, members: true, col: true, peak: true, names: true, caps: true };
try { const s = JSON.parse(localStorage.getItem('hp-pmap') || '{}'); for (const k in PM) if (k in s) PM[k] = !!s[k]; } catch (e) {}
const save = () => { try { localStorage.setItem('hp-pmap', JSON.stringify(PM)); } catch (e) {} };
const TOGGLES = [['others', 'pm.t.others'], ['members', 'pm.t.members'], ['col', 'pm.t.col'], ['peak', 'pm.t.peak'], ['names', 'm.names'], ['caps', 'm.caps']];

const segAt = (segs, y) => (segs || []).find(s => s[0] <= y && y <= s[1]);
const noZero = (y, dir) => y === 0 ? dir : y;                       // there is no year 0
const inRange = (r, y) => (r.start ?? -1e9) <= y && y <= endOf(r.end);
const sep = () => S.lang === 'zh' ? '、' : ', ';
const label = p => { if (!p) return ''; const q = S.lang === 'zh' ? p.qzh : p.qen, f = p[S.lang] || p.en || ''; return q ? f.replace(S.lang === 'zh' ? `（${q}）` : ` (${q})`, '') : f; };

// an item: one polity's mark in a year, from its maps.json run of years
function itemOf(MJ, pid, y, role) {
  const g = segAt(MJ.polities[pid]?.s, y);
  if (!g || g[2] === 'x') return null;
  const it = { pid, role, mode: g[2] };
  if (g[2] === 'f') it.ks = g[3];
  else if (g[2] === 'n') { it.ks = g[3]; it.near = g[4]; }
  else if (g[2] === 'c') { const [a, lon, lat, pl, o] = g[3]; Object.assign(it, { km2: a, lon, lat, place: pl, other: o === 'other' }); }
  else if (g[2] === 'p') { const [lon, lat, pl, o] = g[3]; Object.assign(it, { lon, lat, place: pl, other: o === 'other' }); }
  return it;
}

export function polityMap(host, P, { getYear, setYear }) {
  const lo = P.start, hi = endOf(P.end), me = S.byId?.[P.id] || { id: P.id, en: P.label_en, zh: P.label_zh };
  const KA = P.map?.ka || {}, KN = P.map?.kn || {}, KY = P.map?.ky || [];
  const colour = () => rgb(stateColour(P.lineage?.id || P.id));
  // S558 (S557 D8 b): the tab is laid out like the Timeline — the year read out at a fixed height (year, phase with its score and
  // grades, labelled lines), the slider with one Layers menu, the map across the page, then key years and the area chart
  host.innerHTML = `<div class="pm">
    <div class="at pm-at" aria-live="polite"><div class="yr num"><span class="pm-yv"></span><small class="pm-yn"></small></div><div class="lines pm-ro"></div></div>
    <div class="pm-ctl">
      <div class="pm-slide">
        <button type="button" class="pm-b" data-step="pc" aria-label="${t('pm.prevc')}" title="${t('pm.prevc')}">«</button>
        <button type="button" class="pm-b" data-step="-1" aria-label="${t('pm.prev1')}" title="${t('pm.prev1')}">‹</button>
        <span class="pm-rg"><input type="range" class="pm-range" min="${lo}" max="${hi}" step="1" aria-label="${t('pm.slider')}">
          <span class="pm-ends num"><span>${fy(lo)}</span><span>${P.end === null || P.end === undefined ? t('present') : fy(hi)}</span></span></span>
        <button type="button" class="pm-b" data-step="1" aria-label="${t('pm.next1')}" title="${t('pm.next1')}">›</button>
        <button type="button" class="pm-b" data-step="nc" aria-label="${t('pm.nextc')}" title="${t('pm.nextc')}">»</button>
      </div>
      <details class="rp pm-ly"><summary><span>${t('m.layers')}</span></summary><div class="rp-panel">${TOGGLES.map(([k, s]) => `<label><input type="checkbox" data-o="${k}"${PM[k] ? ' checked' : ''}><span>${t(s)}</span></label>`).join('')}</div></details>
    </div>
    <div class="ym-frame pm-frame"><canvas class="ym-cv" role="img"></canvas>
      <span class="ym-zoom"><button type="button" data-z="in" aria-label="${t('m.zin')}" title="${t('m.zin')}">+</button><button type="button" data-z="out" aria-label="${t('m.zout')}" title="${t('m.zout')}">−</button><button type="button" data-z="fit" aria-label="${t('pm.zfit')}" title="${t('pm.zfit')}">⟲</button></span>
      <div class="ym-hint" hidden></div><p class="ym-load faint small" hidden>${t('loading')}</p></div>
    <div class="ym-legend pm-legend"></div>
    ${KY.length ? `<h3 class="pm-h">${t('pm.strip')}</h3><div class="pm-strip">${KY.map(([y, c]) => `<button type="button" class="pm-key" data-y="${y}" aria-pressed="false"><canvas aria-hidden="true"></canvas><span class="pm-kc"><b class="num">${fy(y)}</b><span>${reasons(y, c)}</span><span class="pm-ka num">${ourArea(y) !== null ? fmtArea(ourArea(y)) : ''}</span></span></button>`).join('')}</div>` : ''}
    <h3 class="pm-h">${t('pm.chart')}</h3><div class="pm-chart" tabindex="0" role="group" aria-label="${t('pm.chart')}"></div>
    <details class="fold ym-how"><summary>${t('m.how')}</summary><div class="ym-how-b"></div></details>
  </div>`;
  closeOutside(host.querySelector('.pm-ly'));
  const $ = s => host.querySelector(s);
  const frame = $('.pm-frame'), cv = $('canvas.ym-cv'), ctx = cv.getContext('2d'), range = $('.pm-range');
  const pick = document.createElement('canvas'), pctx = pick.getContext('2d', { willReadFrequently: true });
  const proj = geoEqualEarth(), path = geoPath(proj, ctx), ppath = geoPath(proj, pctx), bpath = geoPath(proj), grat = geoGraticule10();
  let W = 0, H = 0, dpr = 1, k = 1, tx = 0, ty = 0, kmin = 1, box = [[0, 0], [1, 1]], ext = null, fitted = false;
  let MJ = null, B = null, year = null, items = [], own = null, hover = null, pickDirty = true, seq = 0;

  function reasons(y, c) {
    const out = [];
    if (c.includes('f')) out.push(t('pm.r.f'));
    if (c.includes('b')) { const ph = phaseAt(y); out.push(ph && L(ph) ? t('pm.r.b2', L(ph)) : t('pm.r.b')); }
    if (c.includes('p')) out.push(t('pm.r.p'));
    if (c.includes('l')) out.push(P.end === null || P.end === undefined ? t('pm.r.now') : t('pm.r.l'));
    return esc(out.join(' · '));
  }
  function phaseAt(y) { return [...(P.phases || [])].reverse().find(ph => ph.start <= y && y <= endOf(ph.end)); }
  function ourArea(y) { const ph = phaseAt(y); return ph?.measures?.area_kkm2 ?? null; }
  const inGap = y => !(P.spans || []).some(s => s.start <= y && y <= endOf(s.end));
  const drawnArea = it => it && it.ks ? it.ks.reduce((a, k) => a + (KA[k] || 0), 0) : null;      // thousand km², Cliopatria's own figure
  const changes = () => {                     // years where what is drawn for the polity changes
    const s = new Set((MJ?.polities[P.id]?.s || []).map(g => g[0]));
    for (const sp of P.spans || []) s.add(sp.start);
    return [...s].sort((a, b) => a - b);
  };

  // ---------- view ----------
  const size = () => {
    const w = Math.round(frame.clientWidth); if (!w) return false;
    const h = Math.round(w < 600 ? w * 0.82 : Math.min(w * 0.56, innerHeight * 0.66, 560));
    if (w === W && h === H) return false;
    W = w; H = h; dpr = Math.min(2, devicePixelRatio || 1);
    cv.width = W * dpr; cv.height = H * dpr; cv.style.height = H + 'px';
    pick.width = W; pick.height = H;
    proj.fitExtent([[4, 4], [W - 4, Math.min(H, W / 2.05) - 4]], { type: 'Sphere' });
    box = bpath.bounds({ type: 'Sphere' });
    kmin = Math.max(1, H / (box[1][1] - box[0][1] + 8)) * 0.999;
    for (const it of items) it.bb = null;
    ext = null; fitted = false; pickDirty = true;
    return true;
  };
  const clampT = () => {
    const ax = (v, a, b, span) => (b - a) * k <= span ? (span - (b - a) * k) / 2 - a * k : Math.min(-a * k, Math.max(span - b * k, v));
    tx = ax(tx, box[0][0], box[1][0], W); ty = ax(ty, box[0][1], box[1][1], H);
  };
  const setTouch = () => { cv.style.touchAction = k > kmin * 1.01 ? 'none' : 'pan-y'; };
  // fit the view to the polity's extent over its key years (and the year shown), with room for its neighbours
  function fit() {
    if (!ext) return;
    const ww = box[1][0] - box[0][0], minW = ww / 14, minH = minW * 0.62;
    let [[x0, y0], [x1, y1]] = ext;
    const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2, bw = Math.max(x1 - x0, minW), bh = Math.max(y1 - y0, minH);
    k = Math.max(kmin, Math.min(40 * kmin, Math.min(W / (bw * 1.35), H / (bh * 1.35))));
    tx = W / 2 - cx * k; ty = H / 2 - cy * k; clampT(); setTouch(); fitted = true;
  }
  const bbOf = f => bpath.bounds(f);
  function grow(bb) { if (!bb || !isFinite(bb[0][0])) return; ext = ext ? [[Math.min(ext[0][0], bb[0][0]), Math.min(ext[0][1], bb[0][1])], [Math.max(ext[1][0], bb[1][0]), Math.max(ext[1][1], bb[1][1])]] : bb; }
  const zoomAt = (f, mx, my) => { const k2 = Math.max(kmin, Math.min(60 * kmin, k * f)); tx = mx - (mx - tx) * k2 / k; ty = my - (my - ty) * k2 / k; k = k2; clampT(); setTouch(); pickDirty = true; frameDraw(); };

  // ---------- the year's items ----------
  // S533: as on the Year map, a failure shows a line instead of leaving 'Loading…'
  async function build() {
    const my = ++seq;
    try { await build1(my); }
    catch (e) {
      console.error('Polity map', P.id, year, e);
      if (my === seq) { const l = $('.ym-load'); l.textContent = t('m.err'); l.classList.add('ym-err'); l.hidden = false; }
    }
  }
  async function build1(my) {
    const y = year, l = $('.ym-load');
    l.textContent = t('loading'); l.classList.remove('ym-err');
    l.hidden = false;
    [MJ, B] = await Promise.all([MJ || load('maps'), B || loadBase()]);
    if (my !== seq) return;
    usePieces(MJ.pe);
    const its = [];
    // S529: the polity's colonies, dependencies and occupied land (maps.json `h`), hatched in its colour
    if (PM.col) for (const x of hatchedAt(MJ, y)) if (x[3].includes(P.id)) its.push({ pid: P.id, role: 'col', mode: 'f', ks: [x[0]], hk: x[4], shared: x[3].length > 1 });
    const o = itemOf(MJ, P.id, y, 'own');
    const memRel = new Map();
    for (const r of P.relations || []) if (r.from && (r.type === 'member_of' || r.type === 'vassal_of') && inRange(r, y)) memRel.set(r.from, r.type);
    if (PM.others) for (const pid in MJ.polities) if (pid !== P.id && !memRel.has(pid)) { const it = itemOf(MJ, pid, y, 'oth'); if (it && it.mode !== 'p') its.push(it); }
    if (PM.members) for (const [pid, type] of memRel) { const it = itemOf(MJ, pid, y, 'mem'); if (it) { it.rel = type; its.push(it); } }
    for (const [kk, a, b] of MJ.polities[P.id]?.o || []) if (a <= y && y <= b) its.push({ pid: P.id, role: 'ol', mode: 'f', ks: [kk] });
    const pk = KY.find(e => e[1].includes('p'));
    let peak = null;
    if (PM.peak && pk && pk[0] !== y) { peak = itemOf(MJ, P.id, pk[0], 'pk'); if (peak && (!peak.ks || (o?.ks && o.ks.join() === peak.ks.join()))) peak = null; if (peak) peak.y = pk[0]; }
    if (peak) its.push(peak);
    if (o) its.push(o);
    // the extent to fit: the polity in its key years and in this year
    const keyIts = ext ? [] : KY.map(([ky]) => Object.assign(itemOf(MJ, P.id, ky, 'key') || {}, { y: ky })).filter(it => it.mode);
    const need = [];
    for (const it of [...its, ...keyIts]) if (it.ks) need.push([it.mode === 'n' ? it.near : it.y ?? y, it.ks]);
    const shp = await shapes(MJ.eras, need);
    if (my !== seq) return;
    for (const it of [...its, ...keyIts]) {
      if (it.ks) { it.fs = it.ks.map(kk => shp.get(kk)).filter(Boolean); if (!it.fs.length) it.mode = 'x'; }
      else if (it.mode === 'c') it.circ = circle(it.km2, it.lon, it.lat);
    }
    for (const it of keyIts) thumbs.set(it.y, it);
    if (!ext) {
      for (const it of [...keyIts, o].filter(Boolean)) markBounds(it);
      fitted = false;
    }
    own = o && o.mode !== 'x' ? o : null;
    if (own && !own.circ && !own.fs && own.mode !== 'p') own = null;
    items = its.filter(it => it.mode !== 'x');
    items.forEach((it, i) => it.id = i + 1);
    if (!fitted) fit();
    $('.ym-load').hidden = true; pickDirty = true;
    draw(); legend(); readout(); drawThumbs();
  }
  function markBounds(it) {
    if (it.fs) for (const e of it.fs) grow(e.bb || (e.bb = bbOf(e.f)));
    else if (it.circ) grow(bbOf(it.circ.f));
    else if (it.lon !== undefined) { const p = proj([it.lon, it.lat]); if (p) grow([p, p]); }
  }

  // ---------- drawing ----------
  let raf = 0;
  const frameDraw = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; draw(); }); };
  const vis = (it) => { const b = it.bb || (it.bb = it.fs ? it.fs.map(e => e.bb || (e.bb = bbOf(e.f))).reduce((a, c) => [[Math.min(a[0][0], c[0][0]), Math.min(a[0][1], c[0][1])], [Math.max(a[1][0], c[1][0]), Math.max(a[1][1], c[1][1])]]) : it.circ ? bbOf(it.circ.f) : null); if (!b) return true; return b[1][0] * k + tx > 0 && b[0][0] * k + tx < W && b[1][1] * k + ty > 0 && b[0][1] * k + ty < H; };
  function hatch(col) {
    const c = document.createElement('canvas'); c.width = c.height = 9; const x = c.getContext('2d');
    x.strokeStyle = col; x.lineWidth = 1.5; x.beginPath(); for (const d of [-9, 0, 9]) { x.moveTo(d, 9); x.lineTo(d + 9, 0); } x.stroke();
    const p = ctx.createPattern(c, 'repeat'); p.setTransform(new DOMMatrix().scaleSelf(1 / k)); return p;
  }
  function trace(c, pth, it) { c.beginPath(); if (it.fs) for (const e of it.fs) pth(e.f); else if (it.circ) pth(it.circ.f); }
  function draw() {
    if (!B || !W) return;
    const C = { paper: css('--paper'), land: css('--map-land'), sea: css('--map-sea'), coast: css('--map-coast'), ink: css('--ink'), ink2: css('--ink-2'), ink3: css('--ink-3'), rule: css('--rule'), blue: css('--blue') };
    const mine = colour(), lw = px => px / k;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
    ctx.setTransform(dpr * k, 0, 0, dpr * k, dpr * tx, dpr * ty);
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.fillStyle = C.sea; ctx.fill();
    ctx.beginPath(); path(grat); ctx.strokeStyle = C.rule; ctx.globalAlpha = .55; ctx.lineWidth = lw(.5); ctx.stroke(); ctx.globalAlpha = 1;
    ctx.beginPath(); path(B.land); ctx.fillStyle = C.land; ctx.fill(); ctx.strokeStyle = C.coast; ctx.lineWidth = lw(.7); ctx.stroke();
    ctx.beginPath(); path(B.lakes); ctx.fillStyle = C.sea; ctx.fill();
    ctx.beginPath(); path(B.rivers); ctx.strokeStyle = C.blue; ctx.globalAlpha = .28; ctx.lineWidth = lw(.6); ctx.stroke(); ctx.globalAlpha = 1;
    for (const it of items) if (it.role === 'oth' && vis(it)) {             // the other polities of the year: grey
      trace(ctx, path, it); ctx.fillStyle = C.ink3; ctx.globalAlpha = it.mode === 'f' ? .16 : .08; ctx.fill('evenodd');
      ctx.globalAlpha = hover === it ? .9 : .4; ctx.strokeStyle = C.ink3; ctx.lineWidth = lw(hover === it ? 1.6 : .6); ctx.setLineDash(it.mode === 'f' ? [] : [lw(3), lw(2.5)]); ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    }
    const hp = hatch(mine);
    const hpc = items.some(it => it.role === 'col') ? hatch(rgb(`color-mix(in srgb, ${mine} 68%, ${C.ink})`)) : null;
    if (hpc) {                                                            // its colonies and dependencies: tint and hatching,
      ctx.save();                                                          // never under its own territory (a composite holds the home)
      if (own && own.fs && own.mode === 'f') { ctx.beginPath(); ctx.rect(-1e5, -1e5, 2e5, 2e5); for (const e of own.fs) path(e.f); ctx.clip('evenodd'); }
      for (const it of items) if (it.role === 'col' && it.fs) {
        trace(ctx, path, it); ctx.fillStyle = mine; ctx.globalAlpha = .3; ctx.fill('evenodd'); ctx.fillStyle = hpc; ctx.globalAlpha = .8; ctx.fill('evenodd'); ctx.globalAlpha = 1;
      }
      ctx.restore();
    }
    for (const it of items) if (it.role === 'mem' && it.mode !== 'p') {     // members and vassals: hatched in the polity's colour
      trace(ctx, path, it); ctx.fillStyle = hp; ctx.globalAlpha = .75; ctx.fill('evenodd');
      ctx.globalAlpha = 1; ctx.strokeStyle = C.ink2; ctx.lineWidth = lw(hover === it ? 1.8 : .8); ctx.setLineDash([lw(4), lw(2.5)]); ctx.stroke(); ctx.setLineDash([]);
    }
    if (own && own.mode !== 'p') {
      trace(ctx, path, own);
      const fa = own.mode === 'f' ? .88 : own.mode === 'n' ? .6 : .45;
      ctx.fillStyle = mine; ctx.globalAlpha = fa; ctx.fill('evenodd'); ctx.globalAlpha = 1;
      ctx.strokeStyle = C.ink; ctx.lineWidth = lw(hover === own ? 2 : 1.1); ctx.setLineDash(own.mode === 'f' ? [] : [lw(4), lw(3)]); ctx.stroke(); ctx.setLineDash([]);
    }
    for (const it of items) if (it.role === 'ol') {                         // a larger entity Cliopatria draws the polity in
      trace(ctx, path, it); ctx.strokeStyle = C.ink; ctx.lineWidth = lw(1.5); ctx.setLineDash([lw(7), lw(4)]); ctx.globalAlpha = .8; ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
    }
    for (const it of items) if (it.role === 'pk') {                         // the largest extent, for comparison
      trace(ctx, path, it); ctx.strokeStyle = C.ink2; ctx.lineWidth = lw(1.4); ctx.setLineDash([lw(1.2), lw(2.6)]); ctx.lineCap = 'round'; ctx.stroke(); ctx.setLineDash([]); ctx.lineCap = 'butt';
    }
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.strokeStyle = C.ink3; ctx.lineWidth = lw(.8); ctx.stroke();
    // screen space: capitals and names keep their size at every zoom
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const scr = (lon, lat) => { const p = proj([lon, lat]); return p ? [p[0] * k + tx, p[1] * k + ty] : null; };
    const placed = [];
    if (PM.names) ownName(scr, C, placed);
    if (PM.caps) capitals(scr, C, placed);
    if (PM.names) names(scr, C, placed);
  }
  function capMark(p, prec, C, big) {
    ctx.beginPath();
    if (prec === 'region') { ctx.arc(p[0], p[1], 4.5, 0, 2 * Math.PI); ctx.setLineDash([2, 2]); ctx.strokeStyle = C.ink; ctx.lineWidth = 1.1; ctx.fillStyle = C.paper; ctx.globalAlpha = .7; ctx.fill(); ctx.globalAlpha = 1; ctx.stroke(); ctx.setLineDash([]); }
    else if (prec === 'approx') { ctx.arc(p[0], p[1], 3.2, 0, 2 * Math.PI); ctx.fillStyle = C.paper; ctx.fill(); ctx.strokeStyle = C.ink; ctx.lineWidth = 1.3; ctx.stroke(); }
    else { ctx.arc(p[0], p[1], big ? 3.6 : 2.6, 0, 2 * Math.PI); ctx.fillStyle = C.ink; ctx.fill(); ctx.strokeStyle = C.paper; ctx.lineWidth = 1.2; ctx.stroke(); }
  }
  const fam = () => getComputedStyle(document.body).fontFamily;
  function text(txt, at, size, weight, col, C, placed, align = 'center') {
    ctx.font = `${weight} ${size}px ${fam()}`; ctx.textAlign = align; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    const tw = ctx.measureText(txt).width, x0 = align === 'left' ? at[0] : at[0] - tw / 2;
    const b = [x0 - 2, at[1] - size / 2 - 1, x0 + tw + 2, at[1] + size / 2 + 1];
    if (b[0] < 2 || b[2] > W - 2 || b[1] < 2 || b[3] > H - 2) return false;
    if (placed.some(q => q[0] < b[2] && b[0] < q[2] && q[1] < b[3] && b[1] < q[3])) return false;
    placed.push(b);
    ctx.strokeStyle = C.paper; ctx.lineWidth = 2.6; ctx.globalAlpha = .82; ctx.strokeText(txt, at[0], at[1]); ctx.globalAlpha = 1;
    ctx.fillStyle = col; ctx.fillText(txt, at[0], at[1]);
    return true;
  }
  // the polity's capitals in the year (named); the capitals of its other years as small grey rings
  function capitals(scr, C, placed) {
    const V = S.data.vocab.places, rows = P.attributes?.capital || [];
    const now = rows.filter(r => inRange(r, year)), seen = new Set(now.map(r => r.value));
    for (const r of rows) if (!seen.has(r.value)) {
      seen.add(r.value); const pl = V[r.value]; if (!pl || pl.lat === undefined) continue;
      const p = scr(pl.lon, pl.lat); if (!p) continue;
      ctx.beginPath(); ctx.arc(p[0], p[1], 2.2, 0, 2 * Math.PI); ctx.strokeStyle = C.ink3; ctx.lineWidth = 1; ctx.globalAlpha = .8; ctx.stroke(); ctx.globalAlpha = 1;
    }
    let list = now.map(r => ({ id: r.value, pl: V[r.value] })).filter(x => x.pl && x.pl.lat !== undefined);
    if (!list.length && own && own.place && V[own.place]) list = [{ id: own.place, pl: V[own.place], other: true }];
    for (const c of list) {
      const p = scr(c.pl.lon, c.pl.lat); if (!p) continue;
      capMark(p, c.pl.coord_precision || '', C, true);
      placed.push([p[0] - 5, p[1] - 5, p[0] + 5, p[1] + 5]);
      if (PM.names) text(term('places', c.id), [p[0] + 7, p[1]], 11.5, 500, C.ink, C, placed, 'left');
    }
  }
  function lpOf(it) {
    if (it.circ) return [it.lon, it.lat];
    if (!it.fs) return null;
    const big = it.fs.reduce((a, e) => !a || (e.area || 0) > (a.area || 0) ? e : a, null);
    return big && MJ.lp[big.g.id] ? MJ.lp[big.g.id] : null;
  }
  function ownName(scr, C, placed) {
    if (!own || own.mode === 'p') return;
    const lp = lpOf(own), at = lp && scr(lp[0], lp[1]);
    if (at) text(label(me), [at[0], at[1] + (own.circ ? -14 : 0)], 14, S.lang === 'zh' ? 500 : 600, C.ink, C, placed);
  }
  function names(scr, C, placed) {
    const rest = items.filter(it => (it.role === 'mem' || it.role === 'oth') && it.mode !== 'p' && vis(it))
      .map(it => { const b = it.bb; return [it, b ? (b[1][0] - b[0][0]) * k : 0, b ? (b[1][1] - b[0][1]) * k : 0]; })
      .sort((a, b) => (a[0].role === 'mem' ? 0 : 1) - (b[0].role === 'mem' ? 0 : 1) || b[1] * b[2] - a[1] * a[2]);
    for (const [it, w, h] of rest) {
      if (w < 26 || h < 10) continue;
      const lp = lpOf(it), at = lp && scr(lp[0], lp[1]); if (!at) continue;
      const txt = label(S.byId?.[it.pid]); if (!txt) continue;
      ctx.font = `500 11.5px ${fam()}`; if (ctx.measureText(txt).width > w * 1.4 + 20) continue;
      text(txt, at, it.role === 'mem' ? 11.5 : 11, 500, it.role === 'mem' ? C.ink2 : C.ink3, C, placed);
    }
  }

  // ---------- picking, hover card, click ----------
  function paintPick() {
    pctx.setTransform(1, 0, 0, 1, 0, 0); pctx.clearRect(0, 0, W, H); pctx.setTransform(k, 0, 0, k, tx, ty);
    const order = [...items.filter(it => it.role === 'oth'), ...items.filter(it => it.role === 'col'), ...items.filter(it => it.role === 'mem'), ...(own ? [own] : [])];
    for (const it of order) {
      if (it.mode === 'p' || !vis(it)) continue;
      trace(pctx, ppath, it); pctx.fillStyle = '#' + it.id.toString(16).padStart(6, '0'); pctx.fill('evenodd');
    }
    pickDirty = false;
  }
  function at(ev) {
    if (pickDirty) paintPick();
    const b = cv.getBoundingClientRect(), x = Math.round(ev.clientX - b.left), y = Math.round(ev.clientY - b.top);
    if (x < 0 || y < 0 || x >= W || y >= H) return null;
    const d = pctx.getImageData(x, y, 1, 1).data; if (d[3] < 255) return null;
    const id = (d[0] << 16) | (d[1] << 8) | d[2], it = items[id - 1];
    return it && it.id === id ? it : null;
  }
  function how(it) {
    if (it.mode === 'f') return t('m.k.f');
    if (it.mode === 'n') return t('m.k.n2', fy(it.near));
    if (it.mode === 'c') return t('m.k.c2', fmtArea(it.km2 / 1000));
    return t('m.k.p');
  }
  function card(it, link) {
    const p = S.byId?.[it.pid];
    if (it.role === 'col') return `<div class="pc ym-card"><b>${esc(t('m.h.of', label(me)))}</b><div class="pc-y">${fy(year)}${it.shared ? ' · ' + esc(t('m.k.hx')) : ''}</div><div class="ym-how-l faint small">${it.hk === 's' ? t('m.h.s0') : it.hk === 'c' ? t('m.h.c', MJ.hn?.[it.ks[0]] || '') : t('m.h.d')}</div></div>`;
    if (it.role === 'own') return `<div class="pc ym-card"><b>${esc(label(me))}</b><div class="pc-y">${fy(year)}</div><div class="ym-how-l faint small">${how(it)}</div></div>`;
    const kind = it.role === 'mem' ? `<div class="ym-l">${esc(en('relation_type', it.rel))} ${esc(label(me))}</div>` : '';
    return `<div class="pc ym-card"><b>${esc(p ? p[S.lang] : it.pid)}</b><div class="pc-y">${p ? fr(p.start, p.end) + ' · ' + esc(term('regions', p.region)) : ''}</div>${kind}
      <div class="ym-how-l faint small">${how(it)}</div>
      ${link ? `<a class="btn" href="#/polity/${it.pid}/${year}/map">${t('pm.open', fy(year))}</a>` : `<div class="faint small">${t('pm.click')}</div>`}</div>`;
  }
  const pts = new Map(); let drag = null, moved = false, pinch = null;
  cv.style.touchAction = 'pan-y';
  cv.addEventListener('pointerdown', ev => {
    pts.set(ev.pointerId, [ev.clientX, ev.clientY]); moved = false;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), k }; drag = null; return; }
    if (k > kmin * 1.01 || ev.pointerType === 'mouse') { drag = { x: ev.clientX, y: ev.clientY, tx, ty }; cv.setPointerCapture(ev.pointerId); }
  });
  cv.addEventListener('pointermove', ev => {
    if (pts.has(ev.pointerId)) pts.set(ev.pointerId, [ev.clientX, ev.clientY]);
    if (pinch && pts.size === 2) {
      const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), r = cv.getBoundingClientRect();
      zoomAt(pinch.k * d / pinch.d / k, (a[0] + b[0]) / 2 - r.left, (a[1] + b[1]) / 2 - r.top); moved = true; return;
    }
    if (drag && (Math.abs(ev.clientX - drag.x) + Math.abs(ev.clientY - drag.y) > 4 || moved)) {
      moved = true; tx = drag.tx + ev.clientX - drag.x; ty = drag.ty + ev.clientY - drag.y; clampT(); pickDirty = true; tip(null); frameDraw(); return;
    }
    if (TOUCH || ev.pointerType !== 'mouse') return;
    const it = at(ev);
    if (it !== hover) { hover = it; cv.style.cursor = it && it.role !== 'own' ? 'pointer' : k > kmin * 1.01 ? 'grab' : ''; frameDraw(); }
    tip(it ? card(it) : null, ev);
  });
  const up = ev => {
    pts.delete(ev.pointerId); if (pts.size < 2) pinch = null;
    const wasDrag = drag && moved; drag = null;
    if (ev.type !== 'pointerup' || wasDrag || moved) return;
    const it = at(ev);
    if (ev.pointerType === 'mouse' && !TOUCH) { if (it && it.role !== 'own') { tip(null); go(`#/polity/${it.pid}/${year}/map`); } }
    else if (it) { hover = it; frameDraw(); sheet(card(it, it.role !== 'own')); }
    else { hover = null; frameDraw(); sheet(null); }
  };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('pointerleave', () => { if (!drag) { tip(null); if (hover) { hover = null; frameDraw(); } } });
  let hintT = 0;
  cv.addEventListener('wheel', ev => {
    const hint = $('.ym-hint');
    if (!(ev.ctrlKey || ev.metaKey)) { hint.textContent = t('m.wheel'); hint.hidden = false; clearTimeout(hintT); hintT = setTimeout(() => hint.hidden = true, 1300); return; }
    ev.preventDefault(); const r = cv.getBoundingClientRect(); zoomAt(Math.exp(-ev.deltaY * 0.0022), ev.clientX - r.left, ev.clientY - r.top);
  }, { passive: false });
  host.querySelectorAll('[data-z]').forEach(b => b.onclick = () => { const z = b.dataset.z; if (z === 'fit') { fit(); pickDirty = true; frameDraw(); } else zoomAt(z === 'in' ? 1.6 : 1 / 1.6, W / 2, H / 2); });

  // ---------- legend, readout, notes ----------
  const sw = (col, cls = '') => `<i class="sw ${cls}" style="--sw:${col}"></i>`;
  function legend() {
    const mine = stateColour(P.lineage?.id || P.id), L_ = [];
    if (own) L_.push(`<span>${sw(mine, own.mode === 'f' ? '' : own.mode)}${esc(label(me))}${own.mode === 'n' ? ` <span class="faint">(${t('m.k.n2', fy(own.near))})</span>` : own.mode === 'c' ? ` <span class="faint">(${t('pm.circle')})</span>` : ''}</span>`);
    if (items.some(it => it.role === 'col')) L_.push(`<span>${sw(mine, 'h')}${t('pm.col')}</span>`);
    if (items.some(it => it.role === 'mem')) L_.push(`<span>${sw(mine, 'h')}${t('pm.t.members')}</span>`);
    if (items.some(it => it.role === 'oth')) L_.push(`<span>${sw('color-mix(in srgb, var(--ink-3) 22%, var(--card))', 'o')}${t('pm.t.others')}</span>`);
    const ols = [...new Set(items.filter(it => it.role === 'ol').map(it => KN[it.ks[0]]).filter(Boolean))];
    if (ols.length) L_.push(`<span><i class="ln ol"></i>${t('pm.ol')}: ${esc(ols.join(sep()))}</span>`);
    const pk = items.find(it => it.role === 'pk');
    if (pk) L_.push(`<span><i class="ln pk"></i>${t('pm.peak', fy(pk.y))}</span>`);
    $('.pm-legend').innerHTML = `<div class="ym-lg">${L_.join('')}</div>`;
    cv.setAttribute('aria-label', t('pm.aria', label(me), fy(year)));
  }
  function nameAt(y) { const n = (P.names || []).filter(n => (n.type === 'official' || n.type === 'conventional') && n.start !== undefined && n.start !== null && inRange(n, y)); return n.length ? n[n.length - 1] : null; }
  function readout() {
    const y = year, ph = phaseAt(y), nm = nameAt(y), gap = inGap(y);
    $('.pm-yv').textContent = Math.abs(y) + (y < 0 ? (S.lang === 'zh' ? ' 公元前' : ' BCE') : '');
    $('.pm-yn').textContent = nm && L(nm) !== (S.lang === 'zh' ? P.label_zh : P.label_en) ? L(nm) : '';
    const V = S.data.vocab.places;
    const caps = (P.attributes?.capital || []).filter(r => inRange(r, y)).map(r => `${esc(term('places', r.value))}${V[r.value]?.coord_precision ? ` <span class="faint">(${esc(en('coord_precision', V[r.value].coord_precision))})</span>` : ''}`);
    let terr;
    if (gap) terr = t('pm.gap');
    else if (!own) terr = t('pm.none');
    else if (own.mode === 'f') terr = t('pm.k.f', fmtArea(drawnArea(own)));
    else if (own.mode === 'n') terr = t('pm.k.n', fy(own.near), fmtArea(drawnArea(own)));
    else if (own.mode === 'c') terr = t('m.k.c2', fmtArea(own.km2 / 1000));
    else terr = t('pm.k.p');
    const mem = items.filter(it => it.role === 'mem').map(it => S.byId?.[it.pid]).filter(Boolean);
    const ols = [...new Set(items.filter(it => it.role === 'ol').map(it => KN[it.ks[0]]).filter(Boolean))];
    const rows = [];
    if (caps.length) rows.push([t('p.capital'), caps.join(sep())]);
    if (ph?.measures?.area_kkm2 !== undefined && ph?.measures?.area_kkm2 !== null) rows.push([t('pm.recd'), fmtArea(ph.measures.area_kkm2)]);
    rows.push([t('pm.terr'), terr]);
    if (ols.length) rows.push([t('pm.ol'), esc(ols.join(sep()))]);
    if (mem.length) rows.push([t('pm.t.members'), mem.map(p => `<a href="#/polity/${p.id}/${y}/map">${esc(p[S.lang])}</a>`).join(sep())]);
    $('.pm-ro').innerHTML = `${gap ? `<p class="ph"><b>${t('p.gap')}</b></p>` : ph ? `<p class="ph">${scoreBlock(ph.score)}<b>${esc(L(ph) || t('p.phase'))}</b>${gstrip(ph.grades)}<span class="num">${fr(ph.start, ph.end)}</span></p>` : ''}
      ${rows.slice(0, 4).map(([k, v]) => `<p class="l"><i>${k}</i><span>${v}</span></p>`).join('')}`;
    host.querySelectorAll('.pm-key').forEach(b => b.setAttribute('aria-pressed', +b.dataset.y === y));
    $('.ym-how-b').innerHTML = `<p>${t('pm.how1', MJ?.near_years ?? 50)}</p><p>${t('pm.how2')}</p><p>${t('pm.how3')}</p><p class="faint small">${esc(S.lang === 'zh' ? MJ?.credit_zh || '' : MJ?.credit_en || '')}</p>`;
    chartCursor();
  }

  // ---------- the key-year strip ----------
  const thumbs = new Map();
  function drawThumbs() {
    if (!B || !ext) return;
    const C = { land: css('--map-land'), sea: css('--map-sea'), coast: css('--map-coast'), ink: css('--ink'), ink3: css('--ink-3') }, mine = colour();
    host.querySelectorAll('.pm-key').forEach(b => {
      const it = thumbs.get(+b.dataset.y), c = b.querySelector('canvas'), w = c.clientWidth, h = c.clientHeight; if (!w || !h) return;
      c.width = w * dpr; c.height = h * dpr; const x = c.getContext('2d'), pth = geoPath(proj, x);
      const [[x0, y0], [x1, y1]] = ext, ww = box[1][0] - box[0][0], bw = Math.max(x1 - x0, ww / 14), bh = Math.max(y1 - y0, ww / 14 * .62);
      const kk = Math.min(w / (bw * 1.2), h / (bh * 1.2)), cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
      x.setTransform(dpr * kk, 0, 0, dpr * kk, dpr * (w / 2 - cx * kk), dpr * (h / 2 - cy * kk));
      x.fillStyle = C.sea; x.fillRect(-1e4, -1e4, 2e4, 2e4);
      x.beginPath(); pth(B.land); x.fillStyle = C.land; x.fill(); x.strokeStyle = C.coast; x.lineWidth = .6 / kk; x.stroke();
      if (it && (it.fs || it.circ)) { x.beginPath(); if (it.fs) for (const e of it.fs) pth(e.f); else pth(it.circ.f); x.fillStyle = mine; x.globalAlpha = it.mode === 'f' ? .9 : .55; x.fill('evenodd'); x.globalAlpha = 1; x.strokeStyle = C.ink; x.lineWidth = .8 / kk; if (it.mode !== 'f') x.setLineDash([3 / kk, 2 / kk]); x.stroke(); x.setLineDash([]); }
      if (it && it.mode === 'p') { const p = proj([it.lon, it.lat]); if (p) { x.beginPath(); x.arc(p[0], p[1], 3 / kk, 0, 2 * Math.PI); x.fillStyle = C.ink; x.fill(); } }
    });
  }
  host.querySelectorAll('.pm-key').forEach(b => b.onclick = () => setY(+b.dataset.y));

  // ---------- area over time ----------
  const chart = $('.pm-chart');
  let cx = null, cur = null, chartW = 0;
  function drawChart() {
    const segs = (MJ?.polities[P.id]?.s || []), w = Math.max(320, chart.clientWidth); if (!w || !MJ) return;
    chartW = w;
    const LAB = 78, R = 12, Ht = 120, top = 14, bot = Ht - 22;
    const x = linScale(lo, hi + 1, LAB, w - R);
    const clio = segs.filter(g => g[2] === 'f' || g[2] === 'n').map(g => [g[0], g[1] + 1, drawnArea({ ks: g[3] }), g[2]]);
    const ours = (P.phases || []).filter(ph => ph.measures?.area_kkm2).map(ph => [ph.start, endOf(ph.end) + 1, ph.measures.area_kkm2]);
    const top_ = Math.max(1, ...clio.map(c => c[2]), ...ours.map(c => c[2]));
    const mag = 10 ** Math.floor(Math.log10(top_)), nice = [1, 1.5, 2, 2.5, 3, 4, 5, 6, 8, 10].map(m => m * mag).find(m => m >= top_), mx = nice;
    const yv = v => bot - (bot - top) * v / mx;
    const svg = svgEl('svg', { viewBox: `0 0 ${w} ${Ht}`, width: w, height: Ht, role: 'img', 'aria-label': t('pm.chart.aria', label(me)) });
    const g = svgEl('g', { class: 'axis' }); svg.append(g);
    for (const v of [0, mx / 2, mx]) { const yy = yv(v); g.append(svgEl('line', { x1: LAB, x2: w - R, y1: yy, y2: yy })); const tt = svgEl('text', { x: LAB - 6, y: yy + 3.5, 'text-anchor': 'end' }); tt.textContent = v ? fmtArea(v) : '0'; g.append(tt); }
    for (const tk of x.ticks) { const xx = x(tk); const tt = svgEl('text', { x: xx, y: Ht - 6, 'text-anchor': 'middle' }); tt.textContent = fy(tk); g.append(tt); g.append(svgEl('line', { x1: xx, x2: xx, y1: bot, y2: bot + 4 })); }
    for (const sp of (P.spans || []).slice(1)) { const i = P.spans.indexOf(sp), a = x(P.spans[i - 1].end + 1), b = x(sp.start); svg.append(svgEl('rect', { x: a, y: top, width: Math.max(1, b - a), height: bot - top, class: 'pm-gap' })); }
    for (const [a, b, v, m] of clio) svg.append(svgEl('rect', { x: x(a), y: yv(v), width: Math.max(1, x(b) - x(a)), height: bot - yv(v), class: 'pm-clio' + (m === 'n' ? ' n' : ''), fill: colour() }));
    let d = ''; for (const [a, b, v] of ours) d += `M${x(a)},${yv(v)}H${x(b)}`;
    if (d) svg.append(svgEl('path', { d, class: 'pm-ours' }));
    for (const [y, c] of KY) { const xx = x(y + .5); svg.append(svgEl('path', { d: `M${xx - 4},${top - 10}L${xx + 4},${top - 10}L${xx},${top - 3}Z`, class: 'pm-kt' + (c.includes('p') ? ' p' : '') })); }
    cur = svgEl('line', { class: 'cursor', y1: top - 2, y2: bot, visibility: 'hidden' }); svg.append(cur);
    chart.replaceChildren(svg);
    const leg = document.createElement('div'); leg.className = 'ym-lg pm-cleg';
    leg.innerHTML = `${clio.length ? `<span>${sw(colour())}${t('pm.s.clio')}</span>` : ''}${ours.length ? `<span><i class="ln ours"></i>${t('pm.s.ours')}</span>` : ''}`;
    chart.append(leg);
    cx = x;
    const yearAt = ev => { const b = svg.getBoundingClientRect(), xx = (ev.clientX - b.left) * w / b.width; return xx < LAB ? null : Math.max(lo, Math.min(hi, Math.floor(x.invert(xx)))); };
    const val = y => { const g_ = clio.find(c => c[0] <= y && y < c[1]); const o = ours.find(c => c[0] <= y && y < c[1]); return `<b>${fy(y)}</b><br>${t('pm.s.clio')}: ${g_ ? fmtArea(g_[2]) : '–'}<br>${t('pm.s.ours')}: ${o ? fmtArea(o[2]) : '–'}`; };
    let down = false;
    svg.addEventListener('pointerdown', ev => { const y = yearAt(ev); if (y === null) return; down = true; svg.setPointerCapture(ev.pointerId); setY(noZero(y, 1)); });
    svg.addEventListener('pointermove', ev => { const y = yearAt(ev); if (y === null) { tip(null); return; } if (down) setY(noZero(y, 1)); if (ev.pointerType === 'mouse') tip(val(noZero(y, 1)), ev); });
    svg.addEventListener('pointerup', () => { down = false; }); svg.addEventListener('pointercancel', () => { down = false; });
    svg.addEventListener('pointerleave', () => tip(null));
    chartCursor();
  }
  function chartCursor() { if (!cx || !cur || year === null) return; const xx = cx(year + .5); cur.setAttribute('x1', xx); cur.setAttribute('x2', xx); cur.setAttribute('visibility', 'visible'); }
  chart.addEventListener('keydown', ev => { if (ev.key === 'ArrowLeft' || ev.key === 'ArrowRight') { ev.preventDefault(); stepBy(ev.key === 'ArrowLeft' ? -1 : 1); } });

  // ---------- year ----------
  let hashT = 0;
  function setY(y) {
    y = Math.max(lo, Math.min(hi, y)); if (y === 0) y = y < (year ?? 0) ? -1 : 1;
    if (y === year) return;
    year = y; setYear(y);
    range.value = y; range.setAttribute('aria-valuetext', fy(y));
    clearTimeout(hashT); hashT = setTimeout(() => replaceHash(`#/polity/${P.id}/${y}/map`), 250);
    $('.pm-yv').textContent = Math.abs(y) + (y < 0 ? (S.lang === 'zh' ? ' 公元前' : ' BCE') : '');
    if (W) build();
  }
  function stepBy(d) { let y = year + d; if (y === 0) y += d; setY(y); }
  range.addEventListener('input', () => { let y = +range.value; if (y === 0) y = year < 0 ? 1 : -1; setY(y); });
  host.querySelectorAll('[data-step]').forEach(b => b.onclick = () => {
    const s = b.dataset.step;
    if (s === '1' || s === '-1') return stepBy(+s);
    const ch = changes();
    const y = s === 'nc' ? ch.find(c => c > year) : [...ch].reverse().find(c => c < year);
    if (y !== undefined) setY(y);
  });
  host.querySelectorAll('[data-o]').forEach(i => i.onchange = () => { PM[i.dataset.o] = i.checked; save(); build(); });

  const ro = new ResizeObserver(() => { if (!host.isConnected) return ro.disconnect(); if (size()) { build(); } if (MJ && Math.abs(chart.clientWidth - chartW) > 20) drawChart(); });
  ro.observe(frame); ro.observe(chart);

  return {
    // called when the tab opens: the year shared with the chronicle
    async show() {
      const y0 = Math.max(lo, Math.min(hi, getYear())); year = null;
      setY(y0 === 0 ? 1 : y0);
      size(); await build(); drawChart();
    },
  };
}
