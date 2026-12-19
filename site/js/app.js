// Historical Polities v2 — app shell: data, language, router, shared helpers (S386; redesigned S387)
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
// sequential ramp for scores (20 = all D … 100 = all S): pale → ochre → madder
const RAMP_L = [[20, [221, 216, 204]], [40, [196, 184, 146]], [55, [205, 148, 44]], [70, [183, 72, 40]], [90, [122, 22, 30]]];
const RAMP_D = [[20, [60, 63, 69]], [40, [111, 122, 107]], [55, [207, 161, 74]], [70, [212, 116, 79]], [90, [200, 67, 75]]];
function scoreRgb(s) {
  const R = document.documentElement.dataset.theme === 'dark' ? RAMP_D : RAMP_L;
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
  if (s === null || s === undefined) return '#14171F';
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
const routes = [];
export function route(re, fn, nav) { routes.push({ re, fn, nav }); }
let current = null;
async function dispatch() {
  const h = decodeURIComponent(location.hash.replace(/^#/, '')) || '/';
  const main = document.getElementById('main');
  tip(null); sheet(null);
  for (const r of routes) {
    const m = h.match(r.re);
    if (!m) continue;
    document.querySelectorAll('[data-nav]').forEach(a => a.toggleAttribute('aria-current', false));
    if (r.nav) document.querySelector(`[data-nav="${r.nav}"]`)?.setAttribute('aria-current', 'page');
    const token = current = Symbol();
    document.title = 'Historical Polities';
    try {
      await core();
      const html = await r.fn(m, main, () => token === current);
      if (token !== current) return;
      if (typeof html === 'string') main.innerHTML = html;
    } catch (e) {
      console.error(e);
      main.innerHTML = `<div class="page"><h1>${t('err.title')}</h1><p>${esc(e.message)}</p><p><a href="#/">${t('err.home')}</a></p></div>`;
    }
    window.scrollTo(0, 0);
    return;
  }
  main.innerHTML = `<div class="page"><h1>${t('err.nf')}</h1><p><a href="#/">${t('err.home')}</a></p></div>`;
}
export const go = h => { if (location.hash !== h) location.hash = h; else dispatch(); };
export function replaceHash(h) { history.replaceState(null, '', h); }

// ---------- chrome ----------
function applyLang() {
  document.documentElement.lang = S.lang === 'zh' ? 'zh-Hans' : 'en';
  document.getElementById('lang').textContent = S.lang === 'zh' ? 'EN' : '中文';
  document.getElementById('lang').setAttribute('aria-label', S.lang === 'zh' ? 'EN · 切换为英文' : '中文 · Switch to Chinese');   // the name starts with the visible text (S522, axe)
  document.querySelectorAll('[data-t]').forEach(e => e.textContent = t(e.dataset.t));
  document.querySelectorAll('[data-tp]').forEach(e => e.placeholder = t(e.dataset.tp));
  document.querySelectorAll('[data-ta]').forEach(e => e.setAttribute('aria-label', t(e.dataset.ta)));
}
function colophon() {
  const m = S.data.meta; if (!m) return;
  document.getElementById('colophon').innerHTML =
    `<span>${t('colo.built')} ${m.built.slice(0, 10)}</span><span>${t('colo.versions', m.standards_version, m.schema_version, m.rubric_version, m.site_version)}</span>
     <span><a href="https://github.com/XuhuiJin1215/Historical-Polities-Database">GitHub</a></span><span><a href="#/about">${t('nav.about')}</a></span>`;
}
function setupSearch() {
  const inp = document.getElementById('gsearch'), list = document.getElementById('gsearch-list');
  let items = [], sel = -1;
  const norm = s => s.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '');
  const render = () => {
    list.innerHTML = items.map((p, i) => `<li role="option" data-id="${p.id}" aria-selected="${i === sel}">${avatar(p, p.flag, 'sm')}<span class="n">${nameHtml(p)}</span><span class="yrs">${fr(p.start, p.end)}</span></li>`).join('');
    list.hidden = !items.length;
  };
  inp.addEventListener('input', async () => {
    const { index } = await core();
    const q = norm(inp.value.trim()); sel = -1;
    if (!q) { items = []; render(); return; }
    const sc = p => { const a = norm(p.en), b = p.zh; if (a.startsWith(q) || b.startsWith(q)) return 0; if (a.includes(q) || b.includes(q)) return 1; return 9; };
    items = index.map(p => [sc(p), p]).filter(x => x[0] < 9).sort((a, b) => a[0] - b[0] || (b[1].overall ?? 0) - (a[1].overall ?? 0)).slice(0, 14).map(x => x[1]);
    render();
  });
  inp.addEventListener('keydown', e => {
    if (e.key === 'ArrowDown') { sel = Math.min(items.length - 1, sel + 1); render(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); render(); e.preventDefault(); }
    else if (e.key === 'Enter' && items.length) { go('#/polity/' + items[Math.max(0, sel)].id); inp.value = ''; items = []; render(); inp.blur(); }
    else if (e.key === 'Escape') { items = []; render(); }
  });
  list.addEventListener('pointerdown', e => { const li = e.target.closest('li'); if (li) { e.preventDefault(); go('#/polity/' + li.dataset.id); inp.value = ''; items = []; render(); inp.blur(); } });
  inp.addEventListener('blur', () => setTimeout(() => { list.hidden = true; }, 150));
  addEventListener('keydown', e => { if (e.key === '/' && !/INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) { e.preventDefault(); inp.focus(); } });
}

document.getElementById('lang').addEventListener('click', () => {
  S.lang = S.lang === 'en' ? 'zh' : 'en';
  try { localStorage.setItem('hp-lang', S.lang); } catch (e) {}
  applyLang(); colophon(); dispatch();
});
document.getElementById('theme').addEventListener('click', () => {
  const d = document.documentElement, nt = d.dataset.theme === 'dark' ? 'light' : 'dark';
  d.dataset.theme = nt; try { localStorage.setItem('hp-theme', nt); } catch (e) {}
  dispatch();
});
document.querySelector('#sheet .sheet-x').addEventListener('click', () => sheet(null));

// pages register their routes on import
applyLang(); setupSearch();
Promise.all(['overview', 'polity', 'year', 'lineage', 'explore', 'xhome', 'terms', 'about'].map(m => import(`./${m}.js`))).then(() => {
  addEventListener('hashchange', dispatch);
  core().then(colophon).catch(() => {});
  dispatch();
});
