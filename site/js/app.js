// Historical Polities v2 — app shell: data, language, router, shared helpers (S386; redesigned S387; redesign R2, S555:
// every view is an entry in the browser's history and Back returns to the scroll position left; the search is a palette, search.js)
import { T } from './i18n.js';

export const S = {
  lang: (localStorage.getItem('hp-lang') === 'zh') ? 'zh' : 'en',
  data: {},          // cached JSON by name
  polity: {},        // cached polity files by id
};
const DATA = 'data/';
export const TOUCH = matchMedia('(hover: none)').matches;

// ---------- data ----------
const inflight = {};
export function load(name) {
  if (S.data[name]) return Promise.resolve(S.data[name]);
  if (!inflight[name]) inflight[name] = fetch(DATA + name + '.json').then(r => {
    if (!r.ok) throw new Error(`${name}.json: HTTP ${r.status}`);
    return r.json();
  }).then(j => (S.data[name] = j)).catch(e => { delete inflight[name]; throw e; });   // S533: retried next time
  return inflight[name];
}
export async function loadPolity(id) {
  if (S.polity[id]) return S.polity[id];
  const r = await fetch(`${DATA}polity/${id}.json`);
  if (!r.ok) return null;
  return (S.polity[id] = await r.json());
}
export async function core() {
  const [index, vocab, meta] = await Promise.all([load('index'), load('vocab'), load('meta')]);
  if (!S.byId) { S.byId = {}; for (const p of index) S.byId[p.id] = p; }
  return { index, vocab, meta };
}

// ---------- language ----------
export const t = (k, ...a) => { const e = T[k]; if (!e) return k; const s = e[S.lang] ?? e.en; return typeof s === 'function' ? s(...a) : s; };
export const L = (o, base = 'name') => o ? (o[`${base}_${S.lang}`] || o[`${base}_en`] || o[S.lang] || o.en || '') : '';
// the name in the other language: the 中文 page shows the English beside the Chinese; the English page shows no Chinese (S520 #14)
export const other = (o, base = 'name') => o && S.lang === 'zh' ? (o[`${base}_en`] || o.en || '') : '';
export function term(group, id) {
  const v = S.data.vocab?.[group]?.[id];
  return v ? (v[S.lang] || v.en) : (id || '');
}
export const en = (field, val) => { const e = S.data.vocab?.enums?.[field]?.[val]; return e ? (e[S.lang] || e.en) : val; };
export const pname = id => { const p = S.byId?.[id]; return p ? p[S.lang] : id; };
// a polity's name with its qualifier set apart (smaller and faded) instead of in brackets
export function nameHtml(p) {
  if (!p) return '';
  const q = S.lang === 'zh' ? p.qzh : p.qen, full = p[S.lang] ?? (S.lang === 'zh' ? p.label_zh : p.label_en) ?? '';
  if (!q) return esc(full);
  const base = S.lang === 'zh' ? full.replace(`（${q}）`, '') : full.replace(` (${q})`, '');
  return `${esc(base)}<span class="q">${esc(q)}</span>`;
}

// ---------- years ----------
export const PRESENT = () => S.data.meta?.present_year ?? new Date().getFullYear();
export function fy(y, prec) {
  if (y === null || y === undefined) return S.lang === 'zh' ? '今' : 'present';
  const c = prec === 'circa' ? (S.lang === 'zh' ? '约' : 'c. ') : '';
  if (S.lang === 'zh') return y < 0 ? `${c}前${-y}` : `${c}${y}`;
  return y < 0 ? `${c}${-y} BCE` : `${c}${y}`;
}
export function fr(s, e, sp, ep) {
  if (s === e && s !== null && s !== undefined) return fy(s, sp) + (S.lang === 'zh' ? '年' : '');
  const a = fy(s, sp), b = (e === null || e === undefined) ? fy(null) : fy(e, ep);
  if (S.lang === 'zh') return `${a}—${b}${e === null || e === undefined ? '' : '年'}`;
  if (s < 0 && e !== null && e !== undefined && e < 0) return `${a.replace(' BCE', '')}–${b}`;
  return `${a}–${b}`;
}
// a ruler's years: an unknown start or end is shown as "?", never as "present" (S387)
export function frRuler(r, incumbent) {
  const has = v => v !== null && v !== undefined;
  const q = '?', dash = S.lang === 'zh' ? '—' : '–';
  if (!has(r.start) && !has(r.end)) return '–';
  if (!has(r.start)) return `${q}${dash}${fy(r.end, r.end_precision)}`;
  if (!has(r.end)) return incumbent ? fr(r.start, null, r.start_precision) : `${fy(r.start, r.start_precision)}${dash}${q}`;
  return fr(r.start, r.end, r.start_precision, r.end_precision);
}
export const endOf = e => (e === null || e === undefined) ? PRESENT() : e;
// the capitals of a year from the year data's `c` rows [start, end, place, rank?] (S557; rank 0 seat, 1 official capital,
// 2 secondary, 3 centre): the seat first, of two seats the later one. mainCaps: seat and official capital, or all if neither
export const capsAt = (rows, y) => (rows || []).filter(r => (r[0] ?? -1e9) <= y && y <= (r[1] ?? PRESENT()))
  .sort((a, b) => (a[3] || 0) - (b[3] || 0) || (b[0] ?? -1e9) - (a[0] ?? -1e9));
export const mainCaps = xs => { const m = xs.filter(r => (r[3] || 0) <= 1); return m.length ? m : xs; };

// piecewise-linear time scale: segments get widths by weight, so the long ancient millennia do not swamp the modern centuries
export function timeScale(x0, x1, breaks = [-3500, -1000, 0, 500, 1000, 1500, 1800, 1900, PRESENT()],
                          weights = [1.0, 1.15, 0.85, 0.95, 1.15, 1.15, 0.75, 0.85]) {
  const tot = weights.reduce((a, b) => a + b, 0), cum = [0];
  weights.forEach(w => cum.push(cum[cum.length - 1] + w / tot));
  const f = y => {
    y = Math.max(breaks[0], Math.min(breaks[breaks.length - 1], y));
    let i = 0; while (i < breaks.length - 2 && y > breaks[i + 1]) i++;
    const u = cum[i] + (cum[i + 1] - cum[i]) * (y - breaks[i]) / (breaks[i + 1] - breaks[i]);
    return x0 + u * (x1 - x0);
  };
  f.invert = x => {
    const u = (x - x0) / (x1 - x0);
    let i = 0; while (i < cum.length - 2 && u > cum[i + 1]) i++;
    return Math.round(breaks[i] + (breaks[i + 1] - breaks[i]) * (u - cum[i]) / (cum[i + 1] - cum[i]));
  };
  f.ticks = [-3000, -1500, -500, 0, 500, 1000, 1200, 1400, 1500, 1600, 1700, 1800, 1850, 1900, 1950, 2000];
  return f;
}
export function linScale(a, b, x0, x1) {
  const f = y => x0 + (y - a) * (x1 - x0) / Math.max(1, b - a);
  f.invert = x => Math.round(a + (x - x0) * (b - a) / (x1 - x0));
  const span = b - a, steps = [1, 2, 5, 10, 20, 25, 50, 100, 200, 250, 500, 1000];
  const st = steps.find(s => span / s <= 10) || 1000;
  f.ticks = []; for (let y = Math.ceil(a / st) * st; y <= b; y += st) f.ticks.push(y);
  return f;
}

// ---------- continents and regions (Xuhui's order, S387) ----------
export const CONTINENTS = [
  { id: 'oceania', en: 'Oceania', zh: '大洋洲', regions: ['reg.polynesia', 'reg.melanesia', 'reg.micronesia', 'reg.australia'] },
  { id: 'asia', en: 'Asia', zh: '亚洲', regions: ['reg.southeast_asia', 'reg.east_asia', 'reg.south_asia', 'reg.central_asia', 'reg.north_asia', 'reg.west_asia'] },
  { id: 'europe', en: 'Europe', zh: '欧洲', regions: ['reg.east_europe', 'reg.north_europe', 'reg.central_europe', 'reg.west_europe', 'reg.south_europe'] },
  { id: 'africa', en: 'Africa', zh: '非洲', regions: ['reg.north_africa', 'reg.east_africa', 'reg.central_africa', 'reg.west_africa', 'reg.south_africa'] },
  { id: 'america', en: 'America', zh: '美洲', regions: ['reg.south_america', 'reg.caribbean', 'reg.central_america', 'reg.north_america'] },
];
export const REGION_ORDER = CONTINENTS.flatMap(c => c.regions);
const CONT_OF = {}; for (const c of CONTINENTS) for (const r of c.regions) CONT_OF[r] = c;
export const continentOf = reg => CONT_OF[reg] || null;
export const contId = reg => CONT_OF[reg]?.id || 'none';
export function regionsSorted(vocab) {
  const ks = Object.keys(vocab.regions), rank = k => { const i = REGION_ORDER.indexOf(k); return i < 0 ? 99 : i; };
  return ks.sort((a, b) => rank(a) - rank(b)).map(k => [k, vocab.regions[k]]);
}
export const regionRank = reg => { const i = REGION_ORDER.indexOf(reg); return i < 0 ? 99 : i; };
export const inRegions = (set, p) => !set.size || set.has(p.region);          // one region per polity (S520 D2)

// A continent → region picker with multiple selection. `sel` is a Set of region ids; empty means all.
export function regionPicker(id, sel) {
  const lab = () => {
    if (!sel.size) return t('f.all');
    const whole = CONTINENTS.filter(c => c.regions.every(r => sel.has(r)));
    const rest = [...sel].filter(r => !whole.some(c => c.regions.includes(r)));
    const parts = [...whole.map(c => c[S.lang]), ...rest.map(r => term('regions', r))];
    return parts.length <= 2 ? parts.join(S.lang === 'zh' ? '、' : ', ') : t('f.nregions', sel.size);
  };
  return `<details class="rp" id="${id}"><summary><span class="k">${t('f.region')}</span><b class="rp-lab">${esc(lab())}</b></summary>
    <div class="rp-panel"><div class="rp-top"><button type="button" class="link" data-rp="clear">${t('f.allregions')}</button></div>
    <div class="rp-grid">${CONTINENTS.map(c => `<fieldset class="rp-c c-${c.id}"><label class="rp-ch"><input type="checkbox" data-cont="${c.id}"${c.regions.every(r => sel.has(r)) ? ' checked' : ''}><span>${c[S.lang]}</span></label>
      ${c.regions.map(r => `<label><input type="checkbox" data-reg="${r}"${sel.has(r) ? ' checked' : ''}><span>${esc(term('regions', r))}</span></label>`).join('')}</fieldset>`).join('')}</div></div></details>`;
}
export function wireRegionPicker(root, id, sel, onChange) {
  const el = root.querySelector('#' + id); if (!el) return;
  const sync = () => {
    el.querySelectorAll('[data-reg]').forEach(i => i.checked = sel.has(i.dataset.reg));
    for (const c of CONTINENTS) {
      const box = el.querySelector(`[data-cont="${c.id}"]`), n = c.regions.filter(r => sel.has(r)).length;
      box.checked = n === c.regions.length; box.indeterminate = n > 0 && n < c.regions.length;
    }
    const tmp = document.createElement('div'); tmp.innerHTML = regionPicker('x', sel);
    el.querySelector('.rp-lab').textContent = tmp.querySelector('.rp-lab').textContent;
    el.classList.toggle('on', sel.size > 0);
  };
  el.addEventListener('change', ev => {
    const i = ev.target;
    if (i.dataset.reg) i.checked ? sel.add(i.dataset.reg) : sel.delete(i.dataset.reg);
    if (i.dataset.cont) { const c = CONTINENTS.find(c => c.id === i.dataset.cont); c.regions.forEach(r => i.checked ? sel.add(r) : sel.delete(r)); }
    sync(); onChange();
  });
  el.querySelector('[data-rp="clear"]').onclick = () => { sel.clear(); sync(); onChange(); };
  const away = ev => { if (!document.body.contains(el)) return document.removeEventListener('pointerdown', away); if (el.open && !el.contains(ev.target)) el.open = false; };
  document.addEventListener('pointerdown', away);
  sync();
}

// a select is as wide as its chosen value, not as its longest option (the .sel controls of the Overview and Query by Year)
export function fitSel(el, max = 190) {
  const s = document.createElement('span'); s.style.cssText = 'position:absolute;visibility:hidden;white-space:nowrap;font:' + getComputedStyle(el).font;
  s.textContent = el.selectedOptions[0]?.textContent || ''; document.body.appendChild(s); el.style.width = Math.min(max, Math.ceil(s.offsetWidth) + 22) + 'px'; s.remove();
}
// a small panel under a control (details.rp) closes on a press outside it
export function closeOutside(el) {
  const away = ev => { if (!document.body.contains(el)) return document.removeEventListener('pointerdown', away); if (el.open && !el.contains(ev.target)) el.open = false; };
  document.addEventListener('pointerdown', away);
}

// ---------- grades and scores ----------
export const DIMS = ['dur', 'area', 'pop', 'econ', 'mil', 'cult', 'tech', 'gov', 'soc'];
export const gchip = (g, title) => g ? `<span class="g g-${g}"${title ? ` title="${esc(title)}"` : ''}>${g}</span>` : '<span class="g g-none">–</span>';
export function gstrip(grades) {
  if (!grades) return '';
  const get = typeof grades === 'string' ? (d, i) => grades[i] : d => grades[d];
  return `<span class="gstrip">${DIMS.map((d, i) => gchip(get(d, i), en('dimension', d))).join('')}</span>`;
}
// the nine grades with their dimension names written out: nothing depends on hovering (S387)
export function gradeTiles(grades) {
  if (!grades) return '';
  const get = typeof grades === 'string' ? (d, i) => grades[i] : d => grades[d];
  return `<div class="gtiles">${DIMS.map((d, i) => `<div class="gt g-${get(d, i)}"><b>${get(d, i) || '–'}</b><span>${t('dim.' + d)}</span></div>`).join('')}</div>`;
}
// sequential ramp for scores (20 = all D … 100 = all S): sand → madder (S555 D6 b). The five stops are tokens in site.css
// (--r20 … --r90, light and dark; S555), read once per theme, so the palette lives in one place with the grade colours.
const STOPS = [20, 40, 55, 70, 90], RAMP_FALLBACK = ['#E2DED5', '#CBBBA5', '#B6866C', '#944B40', '#631A22'];
const hexRgb = h => { const m = /^#?([0-9a-f]{6})$/i.exec((h || '').trim()); return m ? [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16)) : null; };
let rampFor = null, RAMP = null;
function ramp() {
  const th = document.documentElement.dataset.theme || 'light';
  if (rampFor !== th) { const cs = getComputedStyle(document.documentElement); RAMP = STOPS.map((v, i) => [v, hexRgb(cs.getPropertyValue('--r' + v)) || hexRgb(RAMP_FALLBACK[i])]); rampFor = th; }
  return RAMP;
}
function scoreRgb(s) {
  const R = ramp();
  if (s <= R[0][0]) return R[0][1];
  for (let i = 1; i < R.length; i++) if (s <= R[i][0]) {
    const [a, ca] = R[i - 1], [b, cb] = R[i], u = (s - a) / (b - a);
    return ca.map((c, j) => Math.round(c + (cb[j] - c) * u));
  }
  return R[R.length - 1][1];
}
export function scoreColor(s) {
  if (s === null || s === undefined) return 'var(--rule)';
  return `rgb(${scoreRgb(s).join(',')})`;
}
// text on a score colour: white or black, whichever contrasts more (WCAG luminance; with pure black one of the two
// always reaches 4.5:1, which near-black does not on the mid-ramp oranges; S518 accessibility pass)
const lum = rgb => { const [r, g, b] = rgb.map(c => { c /= 255; return c <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * g + .0722 * b; };
export const textOn = s => {
  if (s === null || s === undefined) return '#14181B';
  const L = lum(scoreRgb(s));
  return 1.05 / (L + .05) >= (L + .05) / .05 ? '#fff' : '#000';
};
export const scoreBlock = (s, cls = '') => `<span class="sb ${cls}" style="background:${scoreColor(s)};color:${s === null || s === undefined ? 'var(--ink-3)' : textOn(s)}">${s ?? '–'}</span>`;

// ---------- numbers ----------
export const esc = s => String(s ?? '').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const loc = () => S.lang === 'zh' ? 'zh-CN' : 'en-GB';
export const fmtNum = (n, d = 1) => (n === null || n === undefined) ? '–' : Number(n).toLocaleString(loc(), { maximumFractionDigits: d });
const sig = (n, d) => Number(n).toLocaleString(loc(), { maximumFractionDigits: d });
// area is stored in thousand km², population in millions; small polities must not round to 0 (S387)
export function fmtArea(k) {
  if (k === null || k === undefined) return '–';
  const km2 = k * 1000;
  if (S.lang === 'zh') return km2 >= 1e4 ? `${sig(km2 / 1e4, km2 >= 1e6 ? 0 : 1)}万 km²` : `${km2 < 1 ? '<1' : sig(km2, 0)} km²`;
  if (km2 >= 1e6) return `${sig(km2 / 1e6, 2)}M km²`;
  if (km2 >= 1e4) return `${sig(km2 / 1e3, 0)}k km²`;
  return `${km2 < 1 ? '<1' : sig(km2, 0)} km²`;
}
export function fmtPop(m) {
  if (m === null || m === undefined) return '–';
  const n = m * 1e6;
  if (S.lang === 'zh') return n >= 1e8 ? `${sig(n / 1e8, 2)}亿` : n >= 1e4 ? `${sig(n / 1e4, n >= 1e6 ? 0 : 1)}万` : `${sig(n, 0)}人`;
  if (n >= 1e6) return `${sig(m, m >= 10 ? 0 : 1)}M`;
  if (n >= 1e4) return `${sig(n / 1e3, 0)}k`;
  return sig(n, 0);
}

// ---------- notes ----------
// Displayed texts are stored clean (Stage M1g, S445–S450): the site shows them as they are, with no display-time filtering.
export function firstSentences(s, n = 2) {
  if (!s) return '';
  const parts = s.split(/(?<=[^\s.]{3}[.!?])\s+(?=[A-Z"“(])|(?<=[。！？])/);
  return parts.slice(0, n).join(' ');
}

// ---------- flags ----------
// Most polities have no flag. In lists they get a blank slot of the flag's width, so names stay aligned and nothing
// looks like a flag (S520 D1 a; the coloured initial "seal" of S387 is gone); the polity page shows no slot at all.
// initial() is kept for the lineage cards' numbering and other uses.
const GENERIC = /^(?:the |grand |great |united |first |second |third |later |former |northern |southern |eastern |western |upper |lower |old |new )*(?:kingdom|empire|sultanate|duchy|principality|republic|county|emirate|khanate|caliphate|state|states|imamate|confederation|federation|union|shogunate|dynasty|taifa|lordship|margraviate|landgraviate|bishopric|archbishopric|electorate|commonwealth|city|free city|chiefdom|despotate|beylik|viceroyalty|province|provinces|imamate|sharifate|nawabs?|house|crown|dominion|polity|league|order) of (?:the )?/i;
export function initial(p) {
  if (S.lang === 'zh') return [...(p.zh || p.label_zh || '?')][0];
  const n = (p.en || p.label_en || '?').replace(GENERIC, '');
  return ([...n].find(ch => /\p{L}/u.test(ch)) || '?').toUpperCase();
}
// no flag: a placeholder slot (S535, S534 D7 P2: a faint hatched box in lists; the polity page has no slot)
export const seal = (p, cls = '') => `<span class="fl none ${cls}" aria-hidden="true"></span>`;
// S535 (S534 D6 c): the evidence level as a mark after a polity's name: † tradition-attested, ‡ archaeologically inferred;
// documented polities (91 %) carry none. The full line sits at the top of the Sources tab.
export function tierMark(tier, where = 'h1') {
  if (tier !== 'B' && tier !== 'C') return '';
  const tt = esc(t('ev.' + tier));
  return `<sup class="evm${where === 'inl' ? ' inl' : ''}" title="${tt}"><span aria-hidden="true">${tier === 'B' ? '†' : '‡'}</span>${where === 'inl' ? '' : `<span class="sr-only"> (${esc(en('evidence_tier', tier))})</span>`}</sup>`;
}
// a flag is shown whole (never cropped), in a box of fixed height; a missing or broken image leaves the blank slot
export function avatar(p, src, cls = '') {
  if (!src) return seal(p, cls);
  return `<span class="fl ${cls}"><img src="${esc(src)}" alt="" loading="lazy" data-slot="1"></span>`;
}
addEventListener('error', ev => {
  const im = ev.target; if (!(im instanceof HTMLImageElement) || !im.dataset.slot) return;
  const box = im.closest('.fl'); if (!box) return im.remove();
  if (box.classList.contains('xl')) { box.closest('.hero-id')?.classList.add('noflag'); box.remove(); return; }    // the page: no slot
  box.classList.add('none'); im.remove();
}, true);
export const plink = (id, txt) => `<a href="#/polity/${id}">${txt !== undefined ? esc(txt) : nameHtml(S.byId?.[id]) || id}</a>`;
export function svgEl(tag, attrs = {}) { const e = document.createElementNS('http://www.w3.org/2000/svg', tag); for (const k in attrs) e.setAttribute(k, attrs[k]); return e; }

// ---------- details on demand: a tooltip for a mouse, a sheet at the foot of the screen for touch (S387) ----------
const tipEl = () => document.getElementById('tip');
export function tip(html, ev) {
  const el = tipEl(); if (!html || TOUCH) { el.hidden = true; return; }
  el.innerHTML = html; el.hidden = false;
  const w = el.offsetWidth, h = el.offsetHeight;
  let x = ev.clientX + 14, y = ev.clientY + 14;
  if (x + w > innerWidth - 8) x = ev.clientX - w - 14;
  if (y + h > innerHeight - 8) y = ev.clientY - h - 14;
  el.style.left = Math.max(4, x) + 'px'; el.style.top = Math.max(4, y) + 'px';
}
export function sheet(html) {
  const el = document.getElementById('sheet');
  if (!html) { el.hidden = true; return; }
  el.querySelector('.sheet-body').innerHTML = html; el.hidden = false;
}
// summary of a polity for tooltips and sheets
export function polityCard(p, withLink) {
  return `<div class="pc"><div class="pc-h">${seal(p, 'sm')}<div><b>${nameHtml(p)}</b><div class="pc-y">${fr(p.start, p.end)} · ${esc(term('regions', p.region))}</div></div>${scoreBlock(p.overall)}</div>
    ${p.grades ? gradeTiles(p.grades) : ''}${withLink ? `<a class="btn" href="#/polity/${p.id}">${t('open.page')}</a>` : ''}</div>`;
}

// ---------- router ----------
// S555 (design rule 6): every view is a history entry with a key of its own; the scroll position is kept per key (also over a
// reload) and comes back with Back and Forward, and after a redraw in place (language, theme). A new view opens at the top.
const routes = [];
// a row of tabs wider than the screen scrolls sideways: the open one is brought into it, the row alone moving (never the page)
export function intoRow(row, a) {
  if (row.scrollWidth <= row.clientWidth + 1) return;
  const pad = parseFloat(getComputedStyle(row).paddingLeft) || 0, R = row.getBoundingClientRect(), A = a.getBoundingClientRect();
  const l = A.left - R.left + row.scrollLeft - pad, r = A.right - R.left + row.scrollLeft + pad;
  if (l < row.scrollLeft) row.scrollLeft = l; else if (r > row.scrollLeft + row.clientWidth) row.scrollLeft = r - row.clientWidth;
}
export function route(re, fn, nav) { routes.push({ re, fn, nav }); }
try { history.scrollRestoration = 'manual'; } catch (e) {}
let pos = {}; try { pos = JSON.parse(sessionStorage.getItem('hp-scroll') || '{}'); } catch (e) {}
let seq = Date.now(), settling = false, moved = false;
const hkey = () => { try { return history.state?.k ?? null; } catch (e) { return null; } };
addEventListener('scroll', () => { const k = hkey(); if (k !== null && !settling) pos[k] = Math.round(scrollY); }, { passive: true });
addEventListener('pagehide', () => { try { const ks = Object.keys(pos).slice(-60), o = {}; for (const k of ks) o[k] = pos[k]; sessionStorage.setItem('hp-scroll', JSON.stringify(o)); } catch (e) {} });
for (const ev of ['wheel', 'touchstart', 'keydown', 'pointerdown']) addEventListener(ev, () => { moved = true; }, { passive: true, capture: true });
// a page can still be growing when its route returns (pictures, maps): try again for a moment, unless the reader has moved on
function settle(y, token) {
  let n = 0; moved = false;
  const step = () => {
    if (token !== current) return;
    window.scrollTo(0, y);
    if (Math.abs(scrollY - y) > 2 && n++ < 30 && !moved) setTimeout(step, 60); else { settling = false; const k = hkey(); if (k !== null) pos[k] = Math.round(scrollY); }
  };
  step();
}
export const reducedMotion = () => matchMedia('(prefers-reduced-motion: reduce)').matches;
let current = null, shownHash = null;
async function dispatch() {
  const h = decodeURIComponent(location.hash.replace(/^#/, '')) || '/';
  const main = document.getElementById('main');
  let back = hkey() !== null;                       // an entry seen before: Back, Forward, a reload or a redraw in place
  if (!back) { try { history.replaceState({ k: ++seq }, ''); } catch (e) {} }
  const k = hkey(), target = back ? (pos[k] || 0) : 0;
  settling = true;
  tip(null); sheet(null);
  document.dispatchEvent(new CustomEvent('hp-route'));
  for (const r of routes) {
    const m = h.match(r.re);
    if (!m) continue;
    document.querySelectorAll('[data-nav]').forEach(a => a.toggleAttribute('aria-current', false));
    if (r.nav) document.querySelector(`[data-nav="${r.nav}"]`)?.setAttribute('aria-current', 'page');
    const token = current = Symbol();
    document.title = 'Historical Polities';
    const render = async () => {
      try {
        await core();
        const html = await r.fn(m, main, () => token === current);
        if (token !== current) return;
        if (typeof html === 'string') main.innerHTML = html;
      } catch (e) {
        console.error(e);
        main.innerHTML = `<div class="page"><h1>${t('err.title')}</h1><p>${esc(e.message)}</p><p><a href="#/">${t('err.home')}</a></p></div>`;
      }
      if (token === current) { window.scrollTo(0, target); const cur = main.querySelector('.subnav [aria-current="page"]'); if (cur) intoRow(cur.parentNode, cur); }
    };
    // a short cross-fade between views (S553 D4 a), not for a redraw in place and not under reduced motion
    if (document.startViewTransition && !reducedMotion() && shownHash !== null && shownHash !== h) {
      const vt = document.startViewTransition(render);
      for (const pr of [vt.ready, vt.finished, vt.updateCallbackDone]) pr.catch(() => {});
      try { await vt.updateCallbackDone; } catch (e) {}
    } else await render();
    if (token !== current) return;
    shownHash = h;
    settle(target, token);
    return;
  }
  main.innerHTML = `<div class="page"><h1>${t('err.nf')}</h1><p><a href="#/">${t('err.home')}</a></p></div>`;
  settling = false; shownHash = h;
}
export const go = h => { if (location.hash !== h) location.hash = h; else dispatch(); };
// the address follows a control (a year slider): the entry stays the same one
export function replaceHash(h) { try { history.replaceState(history.state, '', h); } catch (e) {} shownHash = decodeURIComponent(h.replace(/^#/, '')) || '/'; }
// a step inside a page that Back should undo (a tab): a new entry, nothing redrawn
export function pushHash(h) {
  if (location.hash === h) return;
  try { history.pushState({ k: ++seq }, '', h); pos[seq] = Math.round(scrollY); } catch (e) { location.hash = h; }
  shownHash = decodeURIComponent(h.replace(/^#/, '')) || '/';
}

// ---------- chrome ----------
function applyLang() {
  document.documentElement.lang = S.lang === 'zh' ? 'zh-Hans' : 'en';
  document.getElementById('lang').textContent = S.lang === 'zh' ? 'EN' : '中文';
  document.getElementById('lang').setAttribute('aria-label', S.lang === 'zh' ? 'EN · 切换为英文' : '中文 · Switch to Chinese');   // the name starts with the visible text (S522, axe)
  document.querySelectorAll('[data-t]').forEach(e => e.textContent = t(e.dataset.t));
  document.querySelectorAll('[data-tp]').forEach(e => e.placeholder = t(e.dataset.tp));
  document.querySelectorAll('[data-ta]').forEach(e => e.setAttribute('aria-label', t(e.dataset.ta)));
  document.getElementById('theme').textContent = t(document.documentElement.dataset.theme === 'dark' ? 'theme.light' : 'theme.dark');
}
function colophon() {
  const m = S.data.meta; if (!m) return;
  document.getElementById('colophon').innerHTML =
    `<div><span>${t('colo.versions', m.standards_version, m.schema_version, m.rubric_version, m.site_version)}</span><span>${t('colo.built')} ${m.built.slice(0, 10)}</span>
     <a href="https://github.com/XuhuiJin1215/Historical-Polities-Database">GitHub</a></div>`;
}
document.getElementById('lang').addEventListener('click', () => {
  S.lang = S.lang === 'en' ? 'zh' : 'en';
  try { localStorage.setItem('hp-lang', S.lang); } catch (e) {}
  applyLang(); colophon(); dispatch();
});
document.getElementById('theme').addEventListener('click', () => {
  const d = document.documentElement, nt = d.dataset.theme === 'dark' ? 'light' : 'dark';
  d.dataset.theme = nt; try { localStorage.setItem('hp-theme', nt); } catch (e) {}
  document.querySelector('meta[name="theme-color"]')?.setAttribute('content', nt === 'dark' ? '#111416' : '#F5F6F4');
  applyLang(); dispatch();
});
document.querySelector('#sheet .sheet-x').addEventListener('click', () => sheet(null));

// pages register their routes on import
applyLang();
if (document.documentElement.dataset.theme === 'dark') document.querySelector('meta[name="theme-color"]')?.setAttribute('content', '#111416');
Promise.all(['overview', 'polity', 'year', 'lineage', 'explore', 'xhome', 'terms', 'about', 'search'].map(m => import(`./${m}.js`))).then(() => {
  addEventListener('hashchange', dispatch);
  core().then(colophon).catch(() => {});
  dispatch();
});
