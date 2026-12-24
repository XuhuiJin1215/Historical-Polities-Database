// The Year map on Query by Year (Stage 5e, S527; plan S523 §4, D3–D4, D7–D8; S526 D2).
// Canvas, Equal Earth (equal-area, so the circles are true to scale). What each polity shows in a year comes from
// maps.json (scripts/maps.py): f = its Cliopatria territory, n = the territory of the nearest year within 50 years (lighter,
// dashed), c = an equal-area circle at the capital sized from the phase's area figure ("approximate extent", not a border),
// p = a pin. Geometry: geo/eras/eNN.json (TopoJSON, one file per era) and geo/base.json (Natural Earth land, lakes, rivers).
// Stage 5g (S529): the hatched layer (maps.json `h`: colonies, dependencies and occupied land, in the ruling state's colour,
// pieces cut by present-day borders in geo/pieces/eNN.json), vassal links between capitals, event pins, and "Who ruled
// here?" (geo/here/X_Y.json: the shapes holding each half-degree cell, turned into polities and years with maps.json).
import { S, t, load, term, en, esc, fy, fr, scoreColor, PRESENT, contId, tip, sheet, TOUCH, go, nameHtml, gstrip, scoreBlock, CONTINENTS, fmtArea, pname, timeScale, linScale, endOf, fitSel, closeOutside, capsAt } from './app.js';
import { geoEqualEarth, geoPath, geoCircle, geoArea, geoCentroid, geoContains, geoDistance, geoGraticule10, feature } from './vendor/geo-lib.js';

const GEO = 'geo/';
const M = { colour: 'state', names: true, caps: true, show: true, hatch: true, vass: true, evs: true };
try {
  const s = JSON.parse(localStorage.getItem('hp-map') || '{}');
  for (const k of ['colour', 'names', 'caps', 'show', 'hatch', 'vass', 'evs']) if (k in s) M[k] = s[k];
} catch (e) {}
const save = () => { try { localStorage.setItem('hp-map', JSON.stringify(M)); } catch (e) {} };
// what Back returns to (design rule 6, S556): the map's zoom and centre, and the point asked about, kept while the site is open
const KEEP = { view: null, who: null };

// ---------- geometry ----------
const eraCache = {};
let base = null;
const fixWinding = f => {                       // d3 reads rings by spherical winding: a ring that would cover more than half the globe is turned round
  const g = f.geometry; if (!g) return f;
  const polys = g.type === 'Polygon' ? [g.coordinates] : g.type === 'MultiPolygon' ? g.coordinates : [];
  for (const P of polys) if (geoArea({ type: 'Polygon', coordinates: P }) > 2 * Math.PI) P.forEach(r => r.reverse());
  return f;
};
async function loadBase() {
  if (base) return base;
  const j = await getJ(GEO + 'base.json');
  const fc = o => { const x = feature(j, j.objects[o]); (x.features || [x]).forEach(fixWinding); return x; };
  return (base = { land: fc('land'), lakes: fc('lakes'), rivers: feature(j, j.objects.rivers) });
}
let PE = new Set();                              // eras with pieces (S529): set from maps.json `pe` before the first shapes()
const usePieces = pe => { PE = new Set(pe || []); };
const getJ = u => fetch(u).then(r => { if (!r.ok) throw new Error(`${u}: HTTP ${r.status}`); return r.json(); });
function loadEra(id) {
  if (!eraCache[id]) eraCache[id] = Promise.all([getJ(`${GEO}eras/${id}.json`), PE.has(id) ? getJ(`${GEO}pieces/${id}.json`) : null]).then(([j, pj]) => {
    const byK = new Map();
    for (const g of j.objects.shapes.geometries) byK.set(g.id, { j, g, f: null });
    if (pj) for (const g of pj.objects.shapes.geometries) byK.set(g.id, { j: pj, g, f: null });
    return byK;
  }).catch(e => { delete eraCache[id]; throw e; });   // S533: a failed fetch is tried again next time, not kept
  return eraCache[id];
}
const eraOf = (eras, y) => (eras.find(e => e[1] <= y && y <= e[2]) || eras.at(-1))[0];
async function shapes(eras, keysByYear) {       // keysByYear: [[year, [k…]], …] → Map k → feature
  const ids = [...new Set(keysByYear.map(([y]) => eraOf(eras, y)))];
  const tabs = await Promise.all(ids.map(loadEra));
  const out = new Map();
  keysByYear.forEach(([y, ks]) => {
    const tab = tabs[ids.indexOf(eraOf(eras, y))];
    for (const k of ks) {
      if (out.has(k)) continue;
      let e = tab.get(k) || tabs.map(t => t.get(k)).find(Boolean);
      if (!e) continue;
      if (!e.f) { e.f = fixWinding(feature(e.j, e.g)); e.area = geoArea(e.f); }
      out.set(k, e);
    }
  });
  return out;
}
const circles = new Map();
function circle(km2, lon, lat) {                // equal-area circle: radius from the recorded area, on the sphere (R = 6,371 km)
  const key = `${km2}|${lon}|${lat}`;
  if (!circles.has(key)) {
    const deg = Math.sqrt(km2 / Math.PI) / 6371.0088 * 180 / Math.PI;
    const g = geoCircle().center([lon, lat]).radius(Math.min(deg, 60)).precision(2)();
    circles.set(key, { f: { type: 'Feature', geometry: g }, area: km2 / (6371.0088 ** 2) });
  }
  return circles.get(key);
}

// ---------- colours ----------
const css = n => getComputedStyle(document.documentElement).getPropertyValue(n).trim();
const dark = () => document.documentElement.dataset.theme === 'dark';
function hash(s) { let h = 2166136261; for (let i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); } return h >>> 0; }
// a stable colour per lineage (or per polity without one): the same state keeps its colour across the years (S523 D8 a).
// S557: set in OKLCH, so every hue has the same lightness and the same low chroma (HSL made the greens and pinks louder than the
// blues); quieter than before, to sit with the paper and the rating colours of the new design.
function oklch(L, C, h) {
  const a = C * Math.cos(h * Math.PI / 180), b = C * Math.sin(h * Math.PI / 180);
  const l = (L + .3963377774 * a + .2158037573 * b) ** 3, m = (L - .1055613458 * a - .0638541728 * b) ** 3, s = (L - .0894841775 * a - 1.291485548 * b) ** 3;
  const lin = [4.0767416621 * l - 3.3077115913 * m + .2309699292 * s, -1.2684380046 * l + 2.6097574011 * m - .3413193965 * s, -.0041960863 * l - .7034186147 * m + 1.707614701 * s];
  return 'rgb(' + lin.map(v => Math.round(255 * Math.max(0, Math.min(1, v <= .0031308 ? 12.92 * v : 1.055 * v ** (1 / 2.4) - .055)))).join(',') + ')';
}
function stateColour(id) {
  const h = hash(id), hue = (h % 3600) / 10, u = ((h >>> 12) % 9) / 8, v = ((h >>> 20) % 8) / 7;
  return dark() ? oklch(.44 + .08 * u, .038 + .018 * v, hue) : oklch(.79 + .07 * u, .042 + .022 * v, hue);
}
// the category colours (government, religion): the same hues with three quarters of their chroma (S557)
function mute(hex) {
  const [r, g, b] = [1, 3, 5].map(i => parseInt(hex.slice(i, i + 2), 16) / 255).map(c => c <= .04045 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4);
  const l = Math.cbrt(.4122214708 * r + .5363325363 * g + .0514459929 * b), m = Math.cbrt(.2119034982 * r + .6806995451 * g + .1073969566 * b), s = Math.cbrt(.0883024619 * r + .2817188376 * g + .6299787005 * b);
  const L = .2104542553 * l + .793617785 * m - .0040720468 * s, A = 1.9779984951 * l - 2.428592205 * m + .4505937099 * s, B = .0259040371 * l + .7827717662 * m - .808675766 * s;
  return oklch(L, Math.hypot(A, B) * .75, Math.atan2(B, A) * 180 / Math.PI);
}
const GOV = [['gov.mon', '#C98F6E', '#9A5F43'], ['gov.confed.tribal', '#D3B266', '#9C7E35'], ['gov.rep', '#86A9CB', '#4F7496'], ['gov.party', '#CF7C7C', '#9A4646'],
  ['gov.auth', '#A496C1', '#6C5F8E'], ['gov.theocracy', '#86B89E', '#4E826A'], ['gov.provisional', '#C3BBAC', '#6F685D']];
function govGroup(id) {
  const G = S.data.vocab.government_types;
  for (let x = id; x; x = G[x]?.parent) if (GOV.some(g => g[0] === x)) return x;
  return 'gov.provisional';
}
const REL = [['rel.catholicism', '#7F9CDB', '#4A6BB5'], ['rel.eastern_orthodoxy', '#B79AD3', '#7E62A0'], ['rel.oriental_orthodoxy', '#D49FC4', '#9E6790'],
  ['rel.protestantism', '#7FC0CF', '#47899A'], ['rel.christianity', '#C3CCDF', '#7C8699'],
  ['rel.sunni_islam', '#86BE8E', '#4D8757'], ['rel.shia_islam', '#5FA48A', '#2F725A'], ['rel.islam', '#B6CF8C', '#7C9652'], ['rel.judaism', '#E0C36E', '#A68A37'],
  ['rel.buddhism', '#E3A35F', '#AD6E2E'], ['rel.hinduism', '#E08870', '#A9543F'], ['rel.indian_religions', '#E7B796', '#AE7F60'],
  ['rel.east_asian_religions', '#D57F86', '#9E4A52'], ['rel.iranian_religions', '#C9A27E', '#94704F'], ['rel.steppe_siberian', '#A5B3BE', '#68757F'],
  ['rel.european_pre_christian', '#9DB59A', '#647C61'], ['rel.ancient_mediterranean', '#C7B693', '#8D7D5B'], ['rel.ancient_near_eastern', '#CDA887', '#93714F'],
  ['rel.african_traditional', '#B98F6A', '#81593A'], ['rel.american_indigenous', '#94B7A9', '#5A7F71'], ['rel.austronesian_pacific', '#86C2C1', '#4C8A89'],
  ['other', '#C3BBAC', '#6F685D']];
function relGroup(id) {
  const R = S.data.vocab.religions;
  for (let x = id; x; x = R[x]?.parent) if (REL.some(g => g[0] === x)) return x;
  return 'other';
}
const palCache = {};
const pal = (list, k) => { const e = list.find(g => g[0] === k) || list.at(-1), hex = dark() ? e[2] : e[1]; return palCache[hex] || (palCache[hex] = mute(hex)); };
const lastAt = (rows, y) => (rows || []).filter(r => (r[0] ?? -1e9) <= y && y <= (r[1] ?? PRESENT())).at(-1);

const COLOURS = ['state', 'score', 'gov', 'rel', 'region', ...['dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov_', 'soc'].map(d => 'd.' + d)];
const dimOf = c => c.slice(2).replace(/_$/, '');
function colourKey(r, year) {
  const c = M.colour;
  if (c === 'state') return ['state', r.p.lineage || r.p.id];
  if (c === 'score') return ['score', r.score];
  if (c === 'gov') { const g = lastAt(r.Y.g, year); return ['gov', g ? govGroup(g[2]) : null]; }
  if (c === 'rel') {
    const ls = (r.Y.l || []).filter(x => (x[0] ?? -1e9) <= year && year <= (x[1] ?? PRESENT())).sort((a, b) => a[3] - b[3]);
    return ['rel', ls.length ? relGroup(ls[0][2]) : null];
  }
  if (c === 'region') return ['region', r.p.region];
  const i = ['dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc'].indexOf(dimOf(c));
  return ['grade', r.ph && r.ph[3] ? r.ph[3][i] : null];
}
function colourOf(key) {
  const [k, v] = key;
  if (v === null || v === undefined) return dark() ? '#4A4E57' : '#D9D3C6';
  if (k === 'state') return stateColour(v);
  if (k === 'score') return scoreColor(v);
  if (k === 'gov') return pal(GOV, v);
  if (k === 'rel') return pal(REL, v);
  if (k === 'grade') return css('--g-' + v);
  if (k === 'region') {
    const c = CONTINENTS.find(c => c.regions.includes(v)), i = c ? c.regions.indexOf(v) : 0, n = c ? c.regions.length : 1;
    const mix = dark() ? 62 - 26 * i / Math.max(1, n - 1) : 34 + 30 * i / Math.max(1, n - 1);
    return `color-mix(in srgb, ${css('--c-' + (c ? c.id : 'none'))} ${mix.toFixed(0)}%, ${css('--card')})`;
  }
  return '#999';
}
// canvas does not take color-mix(): resolve any CSS colour through a 1-pixel probe
const probe = document.createElement('canvas').getContext('2d', { willReadFrequently: true });
const rgbCache = new Map();
function rgb(c) {
  if (rgbCache.has(c)) return rgbCache.get(c);
  const el = document.createElement('i'); el.style.color = c; el.style.display = 'none'; document.body.append(el);
  const v = getComputedStyle(el).color; el.remove();
  let out = v;
  if (!/^rgb/.test(v)) { probe.clearRect(0, 0, 1, 1); probe.fillStyle = v; probe.fillRect(0, 0, 1, 1); const d = probe.getImageData(0, 0, 1, 1).data; out = `rgb(${d[0]},${d[1]},${d[2]})`; }
  rgbCache.set(c, out);
  return out;
}

// hatch patterns (S529): diagonal lines for one ruling state, cross-hatching where several share the land
function hatchPattern(c2, col, k, cross) {
  const c = document.createElement('canvas'); c.width = c.height = 8; const x = c.getContext('2d');
  x.strokeStyle = col; x.lineWidth = 1.3; x.beginPath();
  for (const d of [-8, 0, 8]) { x.moveTo(d, 8); x.lineTo(d + 8, 0); if (cross) { x.moveTo(d, 0); x.lineTo(d + 8, 8); } }
  x.stroke();
  const p = c2.createPattern(c, 'repeat'); p.setTransform(new DOMMatrix().scaleSelf(1 / k)); return p;
}
// the hatched entries of a year, grouped by their ruling states (maps.json `h`, S529)
function hatchedAt(MJ, y) { return (MJ.h || []).filter(x => x[1] <= y && y <= x[2]); }

// shared with the polity page's Map tab (S528, politymap.js)
export { loadBase, shapes, circle, stateColour, rgb, css, dark, usePieces, hatchPattern, hatchedAt, colourKey, colourOf };

// ---------- the map ----------
export function yearMap(host, { onTap } = {}) {
  const LAYERS = [['names', 'm.names'], ['caps', 'm.caps'], ['hatch', 'm.hatch'], ['vass', 'm.vass'], ['evs', 'm.evs']];
  host.innerHTML = `<div class="ym-bar">
      <button type="button" class="ym-show" aria-expanded="${M.show}" aria-controls="ym-body">${t('m.map')}</button>
      <label class="sel"><span class="k">${t('m.colour')}</span><select id="ym-col">${COLOURS.map(c => `<option value="${c}"${c === M.colour ? ' selected' : ''}>${c.startsWith('d.') ? t('m.c.dim', t('dim.' + dimOf(c))) : t('m.c.' + c)}</option>`).join('')}</select></label>
      <details class="rp ym-ly"><summary><span>${t('m.layers')}</span></summary><div class="rp-panel">${LAYERS.map(([k, lab]) => `<label><input type="checkbox" id="ym-${k}"${M[k] ? ' checked' : ''}><span>${t(lab)}</span></label>`).join('')}</div></details>
      <span class="tog"><button type="button" class="ym-here" aria-pressed="false" title="${t('m.here.t')}">${t('m.here')}</button></span>
    </div>
    <div id="ym-body" class="ym-body"${M.show ? '' : ' hidden'}>
      <div class="ym-frame"><canvas class="ym-cv" role="img"></canvas>
        <span class="ym-zoom"><button type="button" data-z="in" aria-label="${t('m.zin')}" title="${t('m.zin')}">+</button><button type="button" data-z="out" aria-label="${t('m.zout')}" title="${t('m.zout')}">−</button><button type="button" data-z="reset" aria-label="${t('m.zreset')}" title="${t('m.zreset')}">⟲</button></span><div class="ym-hint" hidden></div><p class="ym-load" hidden>${t('loading')}</p></div>
      <div class="ym-legend" aria-live="polite"></div>
      <div class="ym-who" aria-live="polite" hidden></div>
      <details class="ym-how"><summary>${t('m.how')}</summary><div class="ym-how-b"></div></details>
    </div>`;
  const body = host.querySelector('.ym-body'), frame = host.querySelector('.ym-frame'), cv = host.querySelector('canvas'), ctx = cv.getContext('2d');
  const pick = document.createElement('canvas'), pctx = pick.getContext('2d', { willReadFrequently: true });
  const hint = host.querySelector('.ym-hint'), loadEl = host.querySelector('.ym-load');
  const proj = geoEqualEarth(), path = geoPath(proj, ctx), ppath = geoPath(proj, pctx), bpath = geoPath(proj), grat = geoGraticule10();
  let W = 0, H = 0, dpr = 1, k = 1, tx = 0, ty = 0, kmin = 1, box = [[0, 0], [1, 1]], viewSet = false;
  let year = null, rows = [], vis = null, items = [], hover = null, pickDirty = true, seq = 0, MJ = null, B = null;
  let hats = [], groups = [], links = [], evs = [], evAll = [], AD = null, hereMode = false, herePt = null;
  const hl = document.createElement('canvas'), hctx = hl.getContext('2d'), hpath = geoPath(proj, hctx);

  const size = () => {
    const w = Math.round(frame.clientWidth); if (!w) return false;
    // S558 (Xuhui): a phone shows the whole world too, across the full width of the screen (the frame was taller than the world's
    // shape there and opened zoomed to its height, so the Americas and the Pacific were cut off); zoom by pinch or the buttons
    const h = Math.round(w < 600 ? w / 2.05 : Math.min(w / 2.05, innerHeight * 0.68, 640));
    if (w === W && h === H) return false;
    W = w; H = h; dpr = Math.min(2, devicePixelRatio || 1);
    cv.width = W * dpr; cv.height = H * dpr; cv.style.height = H + 'px'; hl.width = cv.width; hl.height = cv.height;
    pick.width = W; pick.height = H;
    const hw = Math.min(H, W / 2.05);
    proj.fitExtent([[4, 4], [W - 4, hw - 4]], { type: 'Sphere' });
    box = geoPath(proj).bounds({ type: 'Sphere' });
    kmin = Math.max(1, H / (box[1][1] - box[0][1] + 8));
    for (const it of items) it.lb = null;
    viewSet = false; home(); restore(); return true;
  };
  // keep the world in view: centred when it is smaller than the frame, otherwise no empty margin beyond its edge
  const clampT = () => {
    const ax = (v, lo, hi, span) => (hi - lo) * k <= span ? (span - (hi - lo) * k) / 2 - lo * k : Math.min(-lo * k, Math.max(span - hi * k, v));
    tx = ax(tx, box[0][0], box[1][0], W); ty = ax(ty, box[0][1], box[1][1], H);
  };
  // the opening view: the whole world, or on a phone the frame's height, centred where most of the year's polities are
  function home() {
    k = kmin;
    let cx = (box[0][0] + box[1][0]) / 2;
    if (k > 1 && items.length) { const xs = items.map(it => it.cap ? proj([it.cap.lon, it.cap.lat])?.[0] : null).filter(x => x !== null && x !== undefined).sort((a, b) => a - b); if (xs.length) cx = xs[xs.length >> 1]; }
    tx = W / 2 - cx * k; ty = 0; clampT(); cv.style.touchAction = k > 1 ? 'none' : 'pan-y'; viewSet = items.length > 0;
  }
  // the zoom and centre in use are kept, and come back when the page is opened again (Back from a polity's page)
  const keep = () => { const c = proj.invert([(W / 2 - tx) / k, (H / 2 - ty) / k]); KEEP.view = k > kmin * 1.001 && c && isFinite(c[0]) ? { f: k / kmin, c } : null; };
  function restore() {
    const v = KEEP.view; if (!v) return;
    const p = proj(v.c); if (!p) return;
    k = Math.max(kmin, Math.min(16 * kmin, kmin * v.f)); tx = W / 2 - p[0] * k; ty = H / 2 - p[1] * k; clampT(); cv.style.touchAction = k > 1 ? 'none' : 'pan-y'; viewSet = true;
  }
  const zoomAt = (f, mx, my, fast) => { const k2 = Math.max(kmin, Math.min(16 * kmin, k * f)); tx = mx - (mx - tx) * k2 / k; ty = my - (my - ty) * k2 / k; k = k2; clampT(); cv.style.touchAction = k > 1 ? 'none' : 'pan-y'; pickDirty = true; keep(); fast ? quick() : (snap = null, frameDraw()); };

  // ---- items for the year ----
  function resolve() {
    const P = MJ.polities, out = [];
    for (const r of rows) {
      const seg = (P[r.p.id]?.s || []).find(s => s[0] <= year && year <= s[1]);
      if (!seg) continue;
      const it = { r, mode: seg[2], key: colourKey(r, year) };
      if (seg[2] === 'f') it.ks = seg[3];
      else if (seg[2] === 'n') { it.ks = seg[3]; it.near = seg[4]; }
      else if (seg[2] === 'c') { const [a, lon, lat, pl, o] = seg[3]; Object.assign(it, { km2: a, lon, lat, place: pl, other: o === 'other' }); }
      else if (seg[2] === 'p') { const [lon, lat, pl, o] = seg[3]; Object.assign(it, { lon, lat, place: pl, other: o === 'other' }); }
      const c = capsAt(r.Y.c, year)[0], pl = it.place || (c && c[2]), P_ = pl && S.data.vocab.places[pl];
      if (P_ && P_.lat !== undefined) it.cap = { id: pl, lon: P_.lon, lat: P_.lat, prec: P_.coord_precision || '' };
      out.push(it);
    }
    return out;
  }
  // S533: a failure shows a line in the frame instead of leaving 'Loading…' (1809-1820 failed silently until S533)
  async function build() {
    const my = ++seq;
    try { await build1(my); }
    catch (e) {
      console.error('Year map', year, e);
      if (my === seq) { loadEl.textContent = t('m.err'); loadEl.classList.add('ym-err'); loadEl.hidden = false; }
    }
  }
  async function build1(my) {
    loadEl.textContent = t('loading'); loadEl.classList.remove('ym-err');
    loadEl.hidden = false;
    [MJ, B] = await Promise.all([MJ || load('maps'), loadBase()]);
    usePieces(MJ.pe);
    const its = resolve();
    const need = [];
    for (const it of its) if (it.ks) need.push([it.mode === 'n' ? it.near : year, it.ks]);
    const H_ = hatchedAt(MJ, year);
    if (H_.length) { need.push([year, H_.map(x => x[0])]); AD = AD || await load('administrations'); }
    const shp = await shapes(MJ.eras, need);
    if (my !== seq) return;
    for (const it of its) {
      if (it.ks) {
        it.fs = it.ks.map(k => shp.get(k)).filter(Boolean);
        it.area = it.fs.reduce((a, e) => a + e.area, 0);
        const big = it.fs.reduce((a, e) => !a || e.area > a.area ? e : a, null);
        if (!it.fs.length) { it.mode = 'x'; continue; }   // S533: nothing to draw (before labelPart, which needs a shape)
        it.big = big; it.lp = big && MJ.lp[big.g.id];
        labelPart(it);
      } else if (it.mode === 'c') { it.circ = circle(it.km2, it.lon, it.lat); it.area = it.circ.area; }
      else it.area = 0;
    }
    items = its.filter(it => it.mode !== 'x').sort((a, b) => b.area - a.area);
    items.forEach((it, i) => it.pid = i + 1);
    // the hatched layer: one group per ruling state (or set of states), drawn under the territories
    const byRow = new Map(its.map(it => [it.r.p.id, it.r]));
    const G = new Map();
    hats = H_.map(x => ({ k: x[0], owners: x[3], kind: x[4], ref: x[5], e: shp.get(x[0]) })).filter(h => h.e);
    hats.forEach((h, i) => {
      h.pid = items.length + 1 + i;
      h.gk = h.owners.length === 1 ? h.owners[0] : '*' + h.owners.join(',');
      if (!G.has(h.gk)) G.set(h.gk, { key: h.gk, owners: h.owners, row: h.owners.length === 1 ? byRow.get(h.owners[0]) : null, hs: [] });
      G.get(h.gk).hs.push(h);
    });
    groups = [...G.values()];
    for (const h of hats) h.g = G.get(h.gk);
    // vassal and member links: from the vassal's capital to its overlord's (years.json `v`)
    const capOf = new Map(items.filter(it => it.cap).map(it => [it.r.p.id, it]));
    links = [];
    for (const it of items) for (const v of it.r.Y.v || []) if ((v[0] ?? -1e9) <= year && year <= (v[1] ?? PRESENT()) && capOf.has(v[3]) && it.cap) links.push({ a: it, b: capOf.get(v[3]), type: v[2] });
    setEvents(evAll);
    loadEl.hidden = true; pickDirty = true;
    if (!viewSet) { home(); restore(); }
    draw(); legend(); how();
    if (KEEP.who && !herePt) { hereMode = true; hereBtn.setAttribute('aria-pressed', 'true'); whoHere(KEEP.who); }
  }

  // the shape's label point is the pole of the largest part; for a realm drawn with land far from its capital (Dutch
  // Republic 1750 with the Indies, Portugal 1914 with Angola, Denmark with Greenland) the name goes on the part with the capital
  function labelPart(it) {
    if (!it.big) return;
    it.lf = it.big.f;
    if (!it.cap || !it.lp || geoDistance(it.lp, [it.cap.lon, it.cap.lat]) < 0.35) return;
    const c = [it.cap.lon, it.cap.lat], parts = [];
    for (const e of it.fs) { const g = e.f.geometry; for (const P of g.type === 'Polygon' ? [g.coordinates] : g.type === 'MultiPolygon' ? g.coordinates : []) parts.push({ type: 'Feature', geometry: { type: 'Polygon', coordinates: P } }); }
    let best = parts.find(f => geoContains(f, c));
    if (!best) best = parts.map(f => [geoDistance(geoCentroid(f), c), f]).sort((a, b) => a[0] - b[0])[0]?.[1];
    if (best) { it.lf = best; const ct = geoCentroid(best); it.lp = geoContains(best, ct) ? ct : c; }
  }
  // ---- drawing ----
  let raf = 0, snap = null, settle = 0;
  const frameDraw = () => { if (!raf) raf = requestAnimationFrame(() => { raf = 0; draw(); }); };
  // while the view moves, the last full frame is shifted and scaled (cheap); the full drawing follows when it rests
  function quick() {
    if (!snap) { snap = { c: document.createElement('canvas'), k, tx, ty }; snap.c.width = cv.width; snap.c.height = cv.height; snap.c.getContext('2d').drawImage(cv, 0, 0); }
    if (!raf) raf = requestAnimationFrame(() => {
      raf = 0; if (!snap) return draw();
      const f = k / snap.k;
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.fillStyle = css('--map-out'); ctx.fillRect(0, 0, cv.width, cv.height);
      ctx.drawImage(snap.c, dpr * (tx - snap.tx * f), dpr * (ty - snap.ty * f), cv.width * f, cv.height * f);
    });
    clearTimeout(settle); settle = setTimeout(() => { if (!drag && !pinch) rest(); }, 140);
  }
  function rest() { snap = null; pickDirty = true; frameDraw(); }
  function draw() {
    if (!B || !W) return;
    snap = null;
    const C = { paper: css('--paper'), land: css('--map-land'), sea: css('--map-sea'), coast: css('--map-coast'), ink: css('--ink'), ink3: css('--ink-3'), rule: css('--rule'), blue: css('--blue') };
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    ctx.setTransform(dpr * k, 0, 0, dpr * k, dpr * tx, dpr * ty);
    const lw = px => px / k;
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.fillStyle = C.sea; ctx.fill();
    ctx.beginPath(); path(grat); ctx.strokeStyle = C.rule; ctx.globalAlpha = .55; ctx.lineWidth = lw(.5); ctx.stroke(); ctx.globalAlpha = 1;
    ctx.beginPath(); path(B.land); ctx.fillStyle = C.land; ctx.fill(); ctx.strokeStyle = C.coast; ctx.lineWidth = lw(.7); ctx.stroke();      // S557: a coast line, so land reads on dark paper too
    ctx.beginPath(); path(B.lakes); ctx.fillStyle = C.sea; ctx.fill();
    ctx.beginPath(); path(B.rivers); ctx.strokeStyle = C.blue; ctx.globalAlpha = .28; ctx.lineWidth = lw(.6); ctx.stroke(); ctx.globalAlpha = 1;
    if (M.hatch && groups.length) drawHatched(C, lw);
    for (const it of items) {
      const dim = vis && !vis.has(it.r.p.id), col = rgb(colourOf(it.key));
      const fa = it.mode === 'f' ? .86 : it.mode === 'n' ? .5 : it.mode === 'c' ? .38 : 0;
      ctx.beginPath();
      if (it.fs) for (const e of it.fs) path(e.f); else if (it.circ) path(it.circ.f);
      if (it.mode !== 'p') {
        ctx.fillStyle = col; ctx.globalAlpha = dim ? fa * .2 : fa; ctx.fill('evenodd');
        ctx.globalAlpha = dim ? .15 : it.mode === 'f' ? .55 : .7;
        ctx.strokeStyle = it.mode === 'f' ? C.ink3 : C.ink; ctx.lineWidth = lw(it.mode === 'f' ? .5 : .8);
        ctx.setLineDash(it.mode === 'f' ? [] : [lw(3), lw(2.5)]); ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
      }
      if (hover === it) { ctx.strokeStyle = C.ink; ctx.lineWidth = lw(2); ctx.setLineDash([]); ctx.stroke(); }
    }
    if (M.vass && links.length) {                  // vassal and member links: dashed great-circle lines between capitals
      for (const l of links) {
        if (vis && !vis.has(l.a.r.p.id) && !vis.has(l.b.r.p.id)) continue;
        ctx.beginPath(); path({ type: 'LineString', coordinates: [[l.a.cap.lon, l.a.cap.lat], [l.b.cap.lon, l.b.cap.lat]] });
        ctx.strokeStyle = C.ink; ctx.globalAlpha = hover === l.a || hover === l.b ? .9 : .5; ctx.lineWidth = lw(l.type === 'vassal_of' ? 1 : .8);
        ctx.setLineDash(l.type === 'vassal_of' ? [lw(4), lw(3)] : [lw(1), lw(2.5)]); ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
      }
    }
    ctx.beginPath(); path({ type: 'Sphere' }); ctx.strokeStyle = C.ink3; ctx.lineWidth = lw(.8); ctx.stroke();
    // screen space: capitals and names stay the same size at every zoom
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const scr = (lon, lat) => { const p = proj([lon, lat]); return p ? [p[0] * k + tx, p[1] * k + ty] : null; };
    if (M.evs) for (const e of evs) {             // event pins: small diamonds
      const p = scr(e.lon, e.lat); if (!p || p[0] < -5 || p[1] < -5 || p[0] > W + 5 || p[1] > H + 5) continue;
      ctx.beginPath(); ctx.moveTo(p[0], p[1] - 5); ctx.lineTo(p[0] + 4, p[1]); ctx.lineTo(p[0], p[1] + 5); ctx.lineTo(p[0] - 4, p[1]); ctx.closePath();
      ctx.fillStyle = hover === e ? C.ink : css('--accent') || C.ink; ctx.fill(); ctx.strokeStyle = C.paper; ctx.lineWidth = 1.2; ctx.stroke();
    }
    if (herePt) { const p = scr(herePt[0], herePt[1]); if (p) { ctx.beginPath(); ctx.arc(p[0], p[1], 6, 0, 2 * Math.PI); ctx.strokeStyle = C.ink; ctx.lineWidth = 2; ctx.stroke(); ctx.beginPath(); ctx.moveTo(p[0] - 10, p[1]); ctx.lineTo(p[0] + 10, p[1]); ctx.moveTo(p[0], p[1] - 10); ctx.lineTo(p[0], p[1] + 10); ctx.lineWidth = 1; ctx.stroke(); } }
    if (M.caps) for (const it of items) {
      if (!it.cap || (vis && !vis.has(it.r.p.id))) continue;
      const p = scr(it.cap.lon, it.cap.lat); if (!p || p[0] < -5 || p[1] < -5 || p[0] > W + 5 || p[1] > H + 5) continue;
      capMark(ctx, p, it.cap.prec, C, hover === it);
    }
    if (M.names) labels(scr, C);
  }
  // colonies, dependencies and occupied land: an offscreen layer, so that overlapping pieces of one state do not darken
  function drawHatched(C, lw) {
    hctx.setTransform(1, 0, 0, 1, 0, 0); hctx.clearRect(0, 0, hl.width, hl.height);
    hctx.setTransform(dpr * k, 0, 0, dpr * k, dpr * tx, dpr * ty);
    // colonial shapes first, then pieces of a realm's own shape, then administered polities: an occupation drawn over a
    // colony shows (the Dutch East Indies under Japan in 1942)
    const sty = new Map();
    for (const g of groups) {
      const dim = vis && !g.owners.some(o => vis.has(o));
      const col = g.row ? rgb(colourOf(colourKey(g.row, year))) : rgb(C.ink3);
      const tint = rgb(`color-mix(in srgb, ${col} ${dim ? 12 : 38}%, ${C.land})`), ink = rgb(`color-mix(in srgb, ${col} 72%, ${C.ink})`);
      sty.set(g, { tint, pat: hatchPattern(hctx, dim ? tint : ink, k, !g.row) });
    }
    const RANK = { c: 0, s: 1, d: 2 };
    for (const h of [...hats].sort((a, b) => RANK[a.kind] - RANK[b.kind])) {
      const { tint, pat } = sty.get(h.g);
      hctx.beginPath(); hpath(h.e.f); hctx.fillStyle = tint; hctx.fill('evenodd');
      hctx.save(); hctx.clip('evenodd'); hctx.fillStyle = pat; hctx.fillRect(-2e4, -2e4, 4e4, 4e4); hctx.restore();
    }
    // the territories drawn on top are not fully opaque: cut the hatching out beneath them (a composite with the home)
    hctx.globalCompositeOperation = 'destination-out'; hctx.fillStyle = '#000';
    for (const it of items) if (it.fs && it.mode === 'f') { hctx.beginPath(); for (const e of it.fs) hpath(e.f); hctx.fill('evenodd'); }
    hctx.globalCompositeOperation = 'source-over';
    ctx.save(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.globalAlpha = .9; ctx.drawImage(hl, 0, 0); ctx.restore();
    if (hover && hover.g) { ctx.beginPath(); for (const h of hover.g.hs) path(h.e.f); ctx.strokeStyle = C.ink; ctx.lineWidth = lw(1.4); ctx.setLineDash([lw(3), lw(2)]); ctx.stroke(); ctx.setLineDash([]); }
  }
  function setEvents(list) {
    evAll = list || [];
    evs = evAll.map(([id, e]) => { const P_ = e.place && S.data.vocab.places[e.place]; return P_ && P_.lat !== undefined ? { id, e, lon: P_.lon, lat: P_.lat, place: e.place } : null; }).filter(Boolean);
    evs.forEach((e, i) => e.pid = items.length + hats.length + 1 + i);
  }
  function capMark(c, p, prec, C, hi) {
    c.beginPath();
    // S558: on a phone the whole world is 390 px wide; at that scale the marks are drawn at 0.6 of their size and grow back as the map is zoomed
    const f = W < 600 ? Math.min(1, .6 + .2 * (k - 1)) : 1;
    if (prec === 'region') { c.arc(p[0], p[1], 4 * f, 0, 2 * Math.PI); c.setLineDash([2, 2]); c.strokeStyle = C.ink; c.lineWidth = 1.1; c.fillStyle = C.paper; c.globalAlpha = .7; c.fill(); c.globalAlpha = 1; c.stroke(); c.setLineDash([]); }
    else if (prec === 'approx') { c.arc(p[0], p[1], 2.8 * f, 0, 2 * Math.PI); c.fillStyle = C.paper; c.fill(); c.strokeStyle = C.ink; c.lineWidth = 1.2 * f; c.stroke(); }
    else { c.arc(p[0], p[1], (hi ? 3.4 : 2.4) * f, 0, 2 * Math.PI); c.fillStyle = C.ink; c.fill(); c.strokeStyle = C.paper; c.lineWidth = f; c.stroke(); }
  }
  function labels(scr, C) {
    const fam = getComputedStyle(document.body).fontFamily, placed = [];
    const byScore = [...items].filter(it => !(vis && !vis.has(it.r.p.id)) && it.mode !== 'p').sort((a, b) => b.area - a.area);
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.lineJoin = 'round';
    for (const it of byScore) {
      let at, wpx, hpx;
      const b = it.lb || (it.lb = bpath.bounds(it.fs ? it.lf : it.circ.f));
      wpx = (b[1][0] - b[0][0]) * k; hpx = (b[1][1] - b[0][1]) * k;
      if (it.fs) at = it.lp ? scr(it.lp[0], it.lp[1]) : null;
      else if (it.circ) {
        at = scr(it.lon, it.lat);
        if (at) at = [at[0], at[1] - Math.min(hpx / 2 - 6, 9)];
      }
      if (!at || wpx < 18 || hpx < 9) continue;
      const big = wpx > 140 && hpx > 40, zh = S.lang === 'zh', fs = big ? 13 : zh ? 12 : 11.5;
      ctx.font = `${big && !zh ? 600 : 500} ${fs}px ${fam}`;       // S557: the weights of the page (names are 500); Chinese is never bold
      let txt = label(it.r); let tw = ctx.measureText(txt).width;
      if (tw > wpx * 1.35 + 24) continue;
      const box = [at[0] - tw / 2 - 2, at[1] - fs / 2 - 1, at[0] + tw / 2 + 2, at[1] + fs / 2 + 1];
      if (box[0] < 2 || box[2] > W - 2 || box[1] < 2 || box[3] > H - 2) continue;
      if (placed.some(q => q[0] < box[2] && box[0] < q[2] && q[1] < box[3] && box[1] < q[3])) continue;
      placed.push(box);
      ctx.strokeStyle = C.paper; ctx.lineWidth = 2.6; ctx.globalAlpha = .8; ctx.strokeText(txt, at[0], at[1]); ctx.globalAlpha = 1;
      ctx.fillStyle = C.ink; ctx.fillText(txt, at[0], at[1]);
    }
  }
  // names on the map: the polity's own label without its qualifier (Achaemenid Empire, not the year's "Parsa"); the hover card
  // gives the name in use that year, as the list does
  const label = r => { const q = S.lang === 'zh' ? r.p.qzh : r.p.qen, f = r.p[S.lang] || ''; return q ? f.replace(S.lang === 'zh' ? `（${q}）` : ` (${q})`, '') : f; };

  // ---- picking: an offscreen canvas painted with one colour per item ----
  function paintPick() {
    pctx.setTransform(1, 0, 0, 1, 0, 0); pctx.clearRect(0, 0, W, H);
    pctx.setTransform(k, 0, 0, k, tx, ty);
    if (M.hatch) for (const h of [...hats].sort((a, b) => ({ c: 0, s: 1, d: 2 })[a.kind] - ({ c: 0, s: 1, d: 2 })[b.kind])) { pctx.beginPath(); ppath(h.e.f); pctx.fillStyle = '#' + h.pid.toString(16).padStart(6, '0'); pctx.fill('evenodd'); }
    for (const it of items) {
      if (it.mode === 'p') continue;
      pctx.beginPath(); if (it.fs) for (const e of it.fs) ppath(e.f); else ppath(it.circ.f);
      pctx.fillStyle = '#' + it.pid.toString(16).padStart(6, '0'); pctx.fill('evenodd');
    }
    pctx.setTransform(1, 0, 0, 1, 0, 0);
    if (M.caps) for (const it of items) if (it.cap) {
      const p = proj([it.cap.lon, it.cap.lat]); if (!p) continue;
      pctx.beginPath(); pctx.arc(p[0] * k + tx, p[1] * k + ty, 6, 0, 2 * Math.PI); pctx.fillStyle = '#' + it.pid.toString(16).padStart(6, '0'); pctx.fill();
    }
    if (M.evs) for (const e of evs) {
      const p = proj([e.lon, e.lat]); if (!p) continue;
      pctx.beginPath(); pctx.arc(p[0] * k + tx, p[1] * k + ty, 6, 0, 2 * Math.PI); pctx.fillStyle = '#' + e.pid.toString(16).padStart(6, '0'); pctx.fill();
    }
    pickDirty = false;
  }
  function at(ev) {
    if (pickDirty) paintPick();
    const b = cv.getBoundingClientRect(), x = Math.round(ev.clientX - b.left), y = Math.round(ev.clientY - b.top);
    if (x < 0 || y < 0 || x >= W || y >= H) return null;
    const d = pctx.getImageData(x, y, 1, 1).data; if (d[3] < 255) return null;
    const id = (d[0] << 16) | (d[1] << 8) | d[2];
    if (id > items.length + hats.length) { const e = evs[id - items.length - hats.length - 1]; return e && e.pid === id ? e : null; }
    if (id > items.length) { const h = hats[id - items.length - 1]; return h && h.pid === id && !(vis && !h.owners.some(o => vis.has(o))) ? h : null; }
    const it = items[id - 1];
    return it && it.pid === id && !(vis && !vis.has(it.r.p.id)) ? it : null;
  }
  const plink = (id, y) => `<a href="#/polity/${id}/${y}">${esc(pname(id))}</a>`;
  // the cards under the pointer (a sheet on a phone): the name, then each fact under its own label (design rule 2)
  const line = (k, v) => v ? `<div><dt>${k}</dt><dd>${v}</dd></div>` : '';
  function hatchCard(h, link) {
    const ow = h.owners, sep = S.lang === 'zh' ? '、' : ', ';
    let adm = [];
    if (h.kind === 'd') adm = h.ref.map(a => AD?.[a]).filter(Boolean);
    else if (h.kind === 's' && AD) adm = Object.values(AD).filter(a => a.start <= year && year <= (a.end ?? PRESENT()) && (a.admin || []).some(x => ow.includes(x)) && (a.countries || []).includes(h.ref));
    const L_ = a => S.lang === 'zh' ? a.name_zh || a.name_en : a.name_en;
    const head = h.kind === 'd' && adm.length === 1 ? esc(L_(adm[0])) : t('m.h.of', ow.map(pname).map(esc).join(sep));
    const how = h.kind === 's' ? t('m.h.s', h.ref ? term('countries', h.ref) : '—') : h.kind === 'c' ? t('m.h.c', MJ.hn?.[h.k] || '') : t('m.h.d');
    return `<div class="pc ym-card"><div class="pc-h"><b>${head}</b></div>
      <dl>${line(t('m.h.who'), ow.map(o => link ? plink(o, year) : esc(pname(o))).join(sep))}
        ${line(t('m.h.adm', adm.length), adm.slice(0, 6).map(a => `${esc(L_(a))}<span class="x">${esc(en('admin_type', a.type))}</span>`).join(sep) + (adm.length > 6 ? ' …' : ''))}
        ${line(t('m.map'), how)}</dl>
      ${ow.length === 1 && link ? `<a class="btn" href="#/polity/${ow[0]}/${year}">${t('y.open', fy(year))}</a>` : ''}</div>`;
  }
  function eventCard(e) {
    const E = e.e, sep = S.lang === 'zh' ? '、' : ', ';
    return `<div class="pc ym-card"><div class="pc-h"><b>${esc(S.lang === 'zh' ? E.name_zh || E.name_en : E.name_en)}</b></div>
      <dl>${line(t('col.type'), esc(term('event_types', E.type)))}${line(t('col.years'), `<span class="num">${E.end && E.end !== E.start ? fr(E.start, E.end) : fr(E.start, E.start)}</span>`)}
        ${line(t('m.place'), esc(term('places', e.place)))}${line(t('pal.polities'), (E.polities || []).slice(0, 5).map(x => esc(pname(x.id))).join(sep))}</dl></div>`;
  }
  const anyCard = (x, link) => x.g ? hatchCard(x, link) : x.e && x.id ? eventCard(x) : card(x, link);
  function card(it, link) {
    const { r } = it, ph = r.ph, ldr = r.lead ? r.lead.map(x => S.lang === 'zh' ? x[5] : x[4]).join(S.lang === 'zh' ? '、' : ', ') : '';
    const nm = lastAt(r.Y.n, year), yn = nm ? (S.lang === 'zh' ? nm[3] : nm[2]) : null;
    const how = it.mode === 'f' ? t('m.k.f') : it.mode === 'n' ? t('m.k.n2', fy(it.near)) : it.mode === 'c' ? t('m.k.c2', fmtArea(it.km2 / 1000)) : t('m.k.p');
    const cap = it.cap ? `${esc(term('places', it.cap.id))}${it.cap.prec ? `<span class="x">${esc(en('coord_precision', it.cap.prec))}</span>` : ''}${it.other ? `<span class="x">${t('m.other')}</span>` : ''}` : '';
    return `<div class="pc ym-card"><div class="pc-h"><b>${yn && yn !== r.p[S.lang] ? `${esc(yn)}<span class="q">${esc(r.p[S.lang])}</span>` : nameHtml(r.p)}</b>${scoreBlock(r.score)}</div>
      ${ph && ph[3] ? gstrip(ph[3]) : ''}
      <dl>${line(t('col.years'), `<span class="num">${fr(r.p.start, r.p.end)}</span>`)}${line(t('col.region'), esc(term('regions', r.p.region)))}${line(t('p.phase'), ph ? esc((S.lang === 'zh' ? ph[5] : ph[4]) || '') : '')}
        ${line(t('m.ruler', r.lead?.length || 1), esc(ldr))}${line(t('p.capital'), cap)}${line(t('m.map'), how)}</dl>
      ${link ? `<a class="btn" href="#/polity/${r.p.id}/${year}">${t('y.open', fy(year))}</a>` : ''}</div>`;
  }

  // ---- pointer: hover card, click → the polity page at this year; drag to pan, Ctrl/⌘ + wheel or pinch to zoom ----
  const pts = new Map(); let drag = null, moved = false, pinch = null;
  cv.style.touchAction = 'pan-y';
  cv.addEventListener('pointerdown', ev => {
    pts.set(ev.pointerId, [ev.clientX, ev.clientY]); moved = false;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), k }; drag = null; return; }
    if (k > 1 || ev.pointerType === 'mouse') { drag = { x: ev.clientX, y: ev.clientY, tx, ty }; cv.setPointerCapture(ev.pointerId); }
  });
  cv.addEventListener('pointermove', ev => {
    if (pts.has(ev.pointerId)) pts.set(ev.pointerId, [ev.clientX, ev.clientY]);
    if (pinch && pts.size === 2) {
      const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), r = cv.getBoundingClientRect();
      zoomAt(pinch.k * d / pinch.d / k, (a[0] + b[0]) / 2 - r.left, (a[1] + b[1]) / 2 - r.top, true); moved = true; return;
    }
    if (drag && (Math.abs(ev.clientX - drag.x) + Math.abs(ev.clientY - drag.y) > 4 || moved)) {
      moved = true; tx = drag.tx + ev.clientX - drag.x; ty = drag.ty + ev.clientY - drag.y; clampT(); pickDirty = true; keep(); tip(null); quick(); return;
    }
    if (TOUCH || ev.pointerType !== 'mouse') return;
    if (hereMode) { cv.style.cursor = 'crosshair'; return; }
    const it = at(ev);
    if (it !== hover) { hover = it; cv.style.cursor = it ? 'pointer' : k > 1 ? 'grab' : ''; frameDraw(); }
    tip(it ? anyCard(it) : null, ev);
  });
  const up = ev => {
    pts.delete(ev.pointerId); if (pts.size < 2) pinch = null;
    const wasDrag = drag && moved; drag = null;
    if (snap) rest();
    if (ev.type !== 'pointerup' || wasDrag || moved) return;
    if (hereMode) { const b = cv.getBoundingClientRect(), xy = proj.invert([(ev.clientX - b.left - tx) / k, (ev.clientY - b.top - ty) / k]); if (xy && isFinite(xy[0])) whoHere(xy); return; }
    const it = at(ev);
    if (ev.pointerType === 'mouse' && !TOUCH) {
      if (it && it.r) go(`#/polity/${it.r.p.id}/${year}`);
      else if (it && it.g && it.owners.length === 1) go(`#/polity/${it.owners[0]}/${year}`);
    }
    else if (it) { hover = it; frameDraw(); sheet(anyCard(it, true)); if (it.r) onTap?.(it.r.p.id); }
    else { hover = null; frameDraw(); sheet(null); }
  };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('pointerleave', () => { if (!drag) { tip(null); if (hover) { hover = null; frameDraw(); } } });
  let hintT = 0;
  cv.addEventListener('wheel', ev => {
    if (!(ev.ctrlKey || ev.metaKey)) { hint.textContent = t('m.wheel'); hint.hidden = false; clearTimeout(hintT); hintT = setTimeout(() => hint.hidden = true, 1300); return; }
    ev.preventDefault(); const r = cv.getBoundingClientRect(); zoomAt(Math.exp(-ev.deltaY * 0.0022), ev.clientX - r.left, ev.clientY - r.top, true);
  }, { passive: false });
  host.querySelectorAll('[data-z]').forEach(b => b.onclick = () => {
    const z = b.dataset.z; if (z === 'reset') { KEEP.view = null; home(); frameDraw(); } else zoomAt(z === 'in' ? 1.6 : 1 / 1.6, W / 2, H / 2);
    pickDirty = true;
  });

  // ---- controls ----
  host.querySelector('.ym-show').onclick = e => {
    M.show = !M.show; save(); body.hidden = !M.show; e.currentTarget.setAttribute('aria-expanded', M.show);
    if (M.show) { size(); if (year !== null) build(); }
  };
  const colSel = host.querySelector('#ym-col');
  colSel.onchange = e => { M.colour = e.target.value; save(); fitSel(colSel, 230); for (const it of items) it.key = colourKey(it.r, year); draw(); legend(); };
  fitSel(colSel, 230); document.fonts?.ready.then(() => { if (colSel.isConnected) fitSel(colSel, 230); });
  closeOutside(host.querySelector('.ym-ly'));
  host.querySelector('#ym-names').onchange = e => { M.names = e.target.checked; save(); draw(); };
  host.querySelector('#ym-caps').onchange = e => { M.caps = e.target.checked; save(); pickDirty = true; draw(); legend(); };
  host.querySelector('#ym-hatch').onchange = e => { M.hatch = e.target.checked; save(); pickDirty = true; draw(); legend(); };
  host.querySelector('#ym-vass').onchange = e => { M.vass = e.target.checked; save(); draw(); legend(); };
  host.querySelector('#ym-evs').onchange = e => { M.evs = e.target.checked; save(); pickDirty = true; draw(); legend(); };
  const hereBtn = host.querySelector('.ym-here'), who = host.querySelector('.ym-who');
  hereBtn.onclick = () => {
    hereMode = !hereMode; hereBtn.setAttribute('aria-pressed', hereMode);
    cv.style.cursor = hereMode ? 'crosshair' : ''; tip(null); hover = null;
    if (hereMode) { who.hidden = false; if (!herePt) who.innerHTML = `<p class="ym-who-p">${t('m.here.hint')}</p>`; }
    else { herePt = null; whoOut = null; KEEP.who = null; who.hidden = true; }
    draw();
  };

  // ---- "Who ruled here?" (S529): the shapes holding the half-degree cell of the point, through all years ----
  const tiles = {};
  let kIndex = null;
  function indexShapes() {                          // shape or piece -> [[pid, from, to, mode]] from maps.json
    const X = new Map(), add = (k, v) => { if (!X.has(k)) X.set(k, []); X.get(k).push(v); };
    for (const [pid, P] of Object.entries(MJ.polities)) for (const s of P.s) {
      if (s[2] === 'f') for (const k of s[3]) add(k, [pid, s[0], s[1], 'f']);
      else if (s[2] === 'n') for (const k of s[3]) add(k, [pid, s[0], s[1], 'n']);
    }
    for (const h of MJ.h || []) for (const o of h[3]) add(h[0], [o, h[1], h[2], 'h', h[3].length > 1 ? h[3] : null]);
    return X;
  }
  async function whoHere(ll) {
    herePt = ll; KEEP.who = ll; draw();
    const H0 = MJ.here; if (!H0) return;
    const n = H0.tile_deg / H0.cell_deg, i = Math.floor((ll[0] + 180) / H0.cell_deg), j = Math.floor((ll[1] + 90) / H0.cell_deg);
    const key = `${Math.floor(i / n)}_${Math.floor(j / n)}`;
    who.hidden = false; who.innerHTML = `<p class="ym-who-p">${t('loading')}</p>`;
    let T = tiles[key];
    if (T === undefined) T = tiles[key] = (H0.names || []).includes(key) ? await getJ(`${GEO}here/${key}.json`).catch(() => null) : null;
    kIndex = kIndex || indexShapes();
    const raw = T?.c[String((j % n) * n + (i % n))] || [], ids = [];
    for (let q = 0; q < raw.length; q++) { if (raw[q + 1] < 0) { for (let z = 0; z <= -raw[q + 1]; z++) ids.push(raw[q] + z); q++; } else ids.push(raw[q]); }
    const runs = [];
    for (const k of ids) for (const r of kIndex.get(k) || []) runs.push(r);
    for (const [pid, P] of Object.entries(MJ.polities)) for (const s of P.s) if (s[2] === 'c' && geoDistance([s[3][1], s[3][2]], ll) * 6371.0088 <= Math.sqrt(s[3][0] / Math.PI)) runs.push([pid, s[0], s[1], 'c']);
    // merge consecutive runs of one polity and mode
    runs.sort((a, b) => a[0].localeCompare(b[0]) || a[3].localeCompare(b[3]) || a[1] - b[1]);
    let out = [];
    for (const r of runs) { const l = out.at(-1); if (l && l[0] === r[0] && l[3] === r[3] && r[1] <= l[2] + 1 + (l[2] === -1)) l[2] = Math.max(l[2], r[2]); else out.push([...r]); }
    // a composite of the realm with its colonies also holds its home: a hatched run inside the polity's own territory is dropped
    const own = out.filter(r => r[3] === 'f' || r[3] === 'n');
    out = out.filter(r => r[3] !== 'h' || !own.some(o => o[0] === r[0] && o[1] <= r[1] && r[2] <= o[2]));
    // as on the map, hatching lies under territories: the years in which another polity's territory holds the point are
    // taken out of a hatched run (Cliopatria keeps some modern shapes for decades, e.g. France 1961–2023 with Algeria)
    const terr = out.filter(r => r[3] === 'f');
    out = out.flatMap(r => {
      if (r[3] !== 'h') return [r];
      let segs = [[r[1], r[2]]];
      for (const o of terr) if (o[0] !== r[0]) segs = segs.flatMap(([a, b]) => o[2] < a || o[1] > b ? [[a, b]] : [[a, o[1] === 1 ? -1 : o[1] - 1], [o[2] === -1 ? 1 : o[2] + 1, b]].filter(([x, y]) => x <= y));
      return segs.map(([a, b]) => [r[0], a, b, 'h', r[4]]);
    });
    // S530: a nearby year's territory only stands in for a missing map; it gives way to any other polity's own territory
    // that year (Qing 1912 against the Republic of China), and joins the same polity's territory runs into one line
    out = out.flatMap(r => {
      if (r[3] !== 'n') return [r];
      let segs = [[r[1], r[2]]];
      for (const o of terr) if (o[0] !== r[0]) segs = segs.flatMap(([a, b]) => o[2] < a || o[1] > b ? [[a, b]] : [[a, o[1] === 1 ? -1 : o[1] - 1], [o[2] === -1 ? 1 : o[2] + 1, b]].filter(([x, y]) => x <= y));
      return segs.map(([a, b]) => [r[0], a, b, 'n']);
    });
    const nx = y => y === -1 ? 1 : y + 1, fn = m => m === 'f' || m === 'n';
    out.sort((a, b) => a[0].localeCompare(b[0]) || a[1] - b[1]);
    const joined = [];
    for (const r of out) {
      const l = joined.findLast(x => x[0] === r[0] && fn(x[3]));
      if (fn(r[3]) && l && r[1] <= nx(l[2])) { l[2] = Math.max(l[2], r[2]); if (r[3] === 'f') l[3] = 'f'; }
      else joined.push([...r]);
    }
    // after joining, a hatched run inside the same polity's territory is dropped again (England 1066–1648 drawn from two runs)
    out = joined.filter(r => r[3] !== 'h' || !joined.some(o => o[0] === r[0] && o[3] === 'f' && o[1] <= r[1] && r[2] <= o[2]));
    out.sort((a, b) => a[1] - b[1] || b[2] - a[2] || a[0].localeCompare(b[0]));
    const lat = ll[1], lon = ll[0], fmtLL = `${Math.abs(lat).toFixed(1)}° ${lat >= 0 ? 'N' : 'S'}, ${Math.abs(lon).toFixed(1)}° ${lon >= 0 ? 'E' : 'W'}`;
    whoOut = out; whoLL = fmtLL; whoRender();
  }
  // S534 (item 1): the answer as a timeline (one row per polity on a time axis, the queried year marked) or a table
  let whoOut = null, whoLL = '', whoView = (() => { try { return localStorage.getItem('hp-who') || 'tl'; } catch (e) { return 'tl'; } })();
  const trim = lo => {
    const B = [-3500, -1000, 0, 500, 1000, 1500, 1800, 1900, PRESENT()], Wt = [1.0, 1.15, 0.85, 0.95, 1.15, 1.15, 0.75, 0.85];
    let i = 0; while (i < B.length - 2 && B[i + 1] <= lo) i++;
    const b = B.slice(i), w = Wt.slice(i); b[0] = Math.max(b[0], Math.floor((lo - 30) / 100) * 100);
    return [b, w];
  };
  function whoTimeline(out) {
    const W = Math.max(300, who.clientWidth - 26), narrow = W < 560, NAME = narrow ? 112 : 190, RH = 20, T = 22;
    const rowsBy = new Map();
    for (const r of out) { if (!rowsBy.has(r[0])) rowsBy.set(r[0], []); rowsBy.get(r[0]).push(r); }
    const rws = [...rowsBy.entries()].sort((a, b) => Math.min(...a[1].map(r => r[1])) - Math.min(...b[1].map(r => r[1])));
    const lo = Math.min(...out.map(r => r[1]), year), hi = PRESENT();
    const x = lo < 800 ? timeScale(NAME + 6, W - 6, ...trim(lo)) : linScale(Math.floor((lo - 20) / 50) * 50, hi, NAME + 6, W - 6);
    const H = T + rws.length * RH + 6, cont = pid => contId(S.byId?.[pid]?.region);
    const ticks = x.ticks.filter(v => v >= lo - 50 && v <= hi);
    const lab = []; let lastX = -1e9; for (const v of ticks) { const px = x(v); if (px - lastX >= 46) { lab.push(v); lastX = px; } }
    const bars = rws.map(([pid, rs], i) => {
      const y = T + i * RH, now = rs.some(r => r[1] <= year && year <= endOf(r[2]));
      const segs = rs.map(r => { const a = x(r[1]), b = Math.max(a + 3, x(endOf(r[2]))); return `<rect class="wt-${r[3]}" x="${a.toFixed(1)}" y="${y + 3}" width="${(b - a).toFixed(1)}" height="${RH - 7}" rx="2"><title>${esc(pname(pid))} · ${fr(r[1], r[2])} · ${esc(t('m.here.' + r[3]))}</title></rect>`; }).join('');
      return `<a href="#/polity/${pid}/${rs[0][1]}/map" class="wt-row c-${cont(pid)}${now ? ' now' : ''}"><rect class="wt-hit" x="0" y="${y}" width="${W}" height="${RH}"></rect>
        <text x="${NAME - 6}" y="${y + RH / 2 + 4}" text-anchor="end">${esc(clip(pname(pid), narrow ? 15 : 27))}</text>${segs}</a>`;
    }).join('');
    const yx = x(year);
    return `<svg class="wt" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" role="group" aria-label="${esc(t('m.here.at', whoLL))}">
      <defs><pattern id="wt-hatch" patternUnits="userSpaceOnUse" width="5" height="5" patternTransform="rotate(45)"><rect width="5" height="5" class="wt-hbg"></rect><line x1="0" y1="0" x2="0" y2="5" class="wt-hl"></line></pattern></defs>
      ${lab.map(v => `<line class="wt-grid" x1="${x(v)}" x2="${x(v)}" y1="${T - 4}" y2="${H}"></line><text class="wt-tick" x="${x(v)}" y="${T - 8}" text-anchor="middle">${fy(v)}</text>`).join('')}
      ${bars}
      <line class="wt-year" x1="${yx}" x2="${yx}" y1="${T - 4}" y2="${H}"></line>
    </svg>`;
  }
  const clip = (s, n) => [...s].length > n ? [...s].slice(0, n - 1).join('') + '…' : s;
  function whoTable(out) {
    return `<div class="tb-wrap"><table class="all wt-tbl"><thead><tr><th scope="col">${t('col.years')}</th><th scope="col">${t('col.name')}</th><th scope="col">${t('m.here.how')}</th></tr></thead><tbody>
      ${out.map(r => { const len = endOf(r[2]) - r[1] - (r[1] < 0 && endOf(r[2]) > 0 ? 1 : 0);
        return `<tr${r[1] <= year && year <= endOf(r[2]) ? ' class="now"' : ''}><td class="yrs num">${fr(r[1], r[2])}${len > 0 ? `<span class="len">${t('ru.len', len)}</span>` : ''}</td><td class="nm"><a href="#/polity/${r[0]}/${r[1]}/map">${esc(pname(r[0]))}</a></td><td class="how">${esc(t('m.here.' + r[3]))}</td></tr>`; }).join('')}</tbody></table></div>`;
  }
  function whoRender() {
    const out = whoOut, H0 = MJ.here; if (!out) return;
    const key = '<span class="wt-key">' + ['f', 'n', 'h', 'c'].filter(m => out.some(r => r[3] === m)).map(m => `<span><svg width="18" height="10"><rect class="wt-${m}" x="1" y="1" width="16" height="8" rx="2"></rect></svg>${esc(t('m.here.' + m))}</span>`).join('') + '</span>';
    who.innerHTML = `<div class="ym-who-h"><b>${t('m.here.at', whoLL)}</b><span class="ym-who-c">${out.length ? `<span class="vsw sm" role="group"><button type="button" data-wv="tl" aria-pressed="${whoView === 'tl'}">${t('m.here.tl')}</button><button type="button" data-wv="tb" aria-pressed="${whoView === 'tb'}">${t('m.here.tb')}</button></span>` : ''}
        <button type="button" class="plain ym-who-x">${t('m.here.close')}</button></span></div>
      ${out.length ? (whoView === 'tl' ? `<div class="wt-wrap">${whoTimeline(out)}</div>${key}` : whoTable(out)) : `<p class="ym-who-p">${t('m.here.none')}</p>`}`;
    who.querySelector('.ym-who-x').onclick = () => { herePt = null; whoOut = null; KEEP.who = null; who.hidden = true; hereMode = false; hereBtn.setAttribute('aria-pressed', 'false'); cv.style.cursor = ''; draw(); };
    who.querySelectorAll('[data-wv]').forEach(b => b.onclick = () => { whoView = b.dataset.wv; try { localStorage.setItem('hp-who', whoView); } catch (e) {} whoRender(); });
  }
  host.__who = whoHere;                              // test hook (Playwright): host.__who([lon, lat])
  host.__zoom = () => k / kmin;                       // test hook: the zoom in use (1 = the opening view)
  const ro = new ResizeObserver(() => { if (M.show && size()) { pickDirty = true; draw(); } });
  ro.observe(frame);

  function sw(col, cls = '') { return `<i class="sw ${cls}" style="--sw:${col}"></i>`; }
  function legend() {
    const L = [], C = { ink: css('--ink') };
    const seen = new Map(); for (const it of items) if (!(vis && !vis.has(it.r.p.id))) seen.set(JSON.stringify(it.key), (seen.get(JSON.stringify(it.key)) || 0) + 1);
    const keys = [...seen.keys()].map(s => JSON.parse(s));
    if (M.colour === 'score') L.push(`<span class="k">${t('ov.leg')}</span><span class="ym-ramp num"><span>20</span><i style="background:linear-gradient(90deg,${[20, 35, 50, 60, 70, 85].map(scoreColor).join(',')})"></i><span>90+</span></span>`);
    else if (M.colour.startsWith('d.')) L.push(`<span class="k">${t('dim.' + dimOf(M.colour))}</span>`, ...['S', 'A', 'B', 'C', 'D'].map(g => `<span>${sw(`var(--g-${g})`)}${g}</span>`));
    else if (M.colour === 'gov') L.push(...GOV.filter(g => keys.some(k => k[1] === g[0])).map(g => `<span>${sw(pal(GOV, g[0]))}${esc(term('government_types', g[0]))}</span>`));
    else if (M.colour === 'rel') L.push(...REL.filter(g => keys.some(k => k[1] === g[0])).map(g => `<span>${sw(pal(REL, g[0]))}${esc(g[0] === 'other' ? t('m.r.other') : g[0] === 'rel.christianity' ? t('m.r.chr') : g[0] === 'rel.islam' ? t('m.r.isl') : g[0] === 'rel.indian_religions' ? t('m.r.ind') : term('religions', g[0]))}</span>`));
    else if (M.colour === 'region') L.push(...CONTINENTS.filter(c => keys.some(k => c.regions.includes(k[1]))).map(c => `<span>${sw(`var(--c-${c.id})`)}${c[S.lang]}</span>`));
    if (keys.some(k => k[1] === null || k[1] === undefined) && M.colour !== 'state') L.push(`<span>${sw(dark() ? '#4A4E57' : '#D9D3C6')}${t('m.nodata')}</span>`);
    const modes = new Set(items.map(it => it.mode));
    const K = [modes.has('f') && `<span>${sw('var(--ink-3)', 'f')}${t('m.k.f')}</span>`, modes.has('n') && `<span>${sw('var(--ink-3)', 'n')}${t('m.k.n')}</span>`,
      modes.has('c') && `<span>${sw('var(--ink-3)', 'c')}${t('m.k.c')}</span>`,
      M.caps && `<span><i class="pin"></i>${t('m.caps')}</span>`, M.caps && items.some(it => it.cap?.prec === 'approx') && `<span><i class="pin a"></i>${esc(en('coord_precision', 'approx'))}</span>`,
      M.caps && items.some(it => it.cap?.prec === 'region') && `<span><i class="pin r"></i>${esc(en('coord_precision', 'region'))}</span>`,
      M.hatch && groups.some(g => g.row) && `<span><i class="sw h"></i>${t('m.k.h')}</span>`, M.hatch && groups.some(g => !g.row) && `<span><i class="sw hx"></i>${t('m.k.hx')}</span>`,
      M.vass && links.some(l => l.type === 'vassal_of') && `<span><i class="ln"></i>${t('m.k.v')}</span>`, M.vass && links.some(l => l.type === 'member_of') && `<span><i class="ln mb"></i>${t('m.k.mb')}</span>`,
      M.evs && evs.length && `<span><i class="ev-d"></i>${t('m.k.e', evs.length)}</span>`].filter(Boolean);
    host.querySelector('.ym-legend').innerHTML = (L.length ? `<div class="ym-lg">${L.join('')}</div>` : '') + `<div class="ym-lg ym-modes">${K.join('')}</div>`;
    cv.setAttribute('aria-label', t('m.aria', fy(year), items.length));
  }
  function how() {
    const n = m => items.filter(it => it.mode === m).length;
    host.querySelector('.ym-how-b').innerHTML = `<p>${t('m.how1', fy(year), n('f'), n('n'), n('c') + n('p'), MJ.near_years)}</p><p>${t('m.how3', groups.filter(g => g.row).length, groups.filter(g => !g.row).length)}</p><p>${t('m.how2')}</p>${MJ.here ? `<p>${t('m.here.note', MJ.here.cell_deg)}</p>` : ''}<p class="cr">${esc(S.lang === 'zh' ? MJ.credit_zh : MJ.credit_en)}</p>`;
  }

  return {
    // rows: Query by Year's rows of the year ({p, Y, ph, score, lead}); vis: the ids the list's filters keep (null: all)
    update(y, rs, v) { year = y; rows = rs; vis = v; if (!M.show) return; size(); build(); },
    filter(v) { vis = v; pickDirty = true; hover = null; tip(null); if (M.show && items.length) { draw(); legend(); } },
    // the year's events (Query by Year's side panel loads them): pins where the event has a place
    events(list, y) { if (y !== undefined && y !== year) return; setEvents(list); pickDirty = true; if (M.show && items.length) { draw(); legend(); } },
  };
}
