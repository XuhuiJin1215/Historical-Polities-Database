// Explore: the hub for lineages, personal unions, events, today's countries and the candidates not included (S387)
import { S, t, L, CONTINENTS, REGION_ORDER, continentOf, contId, regionRank, inRegions, regionPicker, wireRegionPicker, route, core, load, esc, fr, fy, term, en, timeScale, linScale, scoreColor,
         scoreBlock, svgEl, tip, sheet, TOUCH, polityCard, avatar, nameHtml, plink, fmtNum, PRESENT, endOf } from './app.js';
import { evKind } from './polity.js';

const has = v => v !== null && v !== undefined;
const TABS = [['lineages', '#/lineages'], ['unions', '#/unions'], ['events', '#/events'], ['countries', '#/countries'],
              ['languages', '#/languages'], ['religions', '#/religions'], ['peoples', '#/peoples'], ['government', '#/government'],   // S540 (terms.js)
              ['excluded', '#/excluded']];
export const subnav = cur => `<nav class="subnav" aria-label="${t('nav.explore')}"><a class="up" href="#/explore">${t('nav.explore')}</a>${TABS.map(([k, h]) => `<a href="${h}"${k === cur ? ' aria-current="page"' : ''}>${t('x.' + k)}</a>`).join('')}</nav>`;

// the Explore home is in xhome.js (S547: Discover strip and three shelves; S542 D6 d)

// ---------- events ----------
const EV = { q: '', regions: new Set(), kinds: new Set(['pol', 'war', 'ter', 'dip', 'soc']), from: '', shown: 150 };
let evRows = null;
route(/^\/events$/, async (m, main, live) => {
  await core();
  main.innerHTML = `<div class="page">${subnav('events')}<p class="loading">${t('loading')}</p></div>`;
  const E = await load('events'); if (!live()) return;
  evRows ??= Object.entries(E).map(([id, e]) => ({ id, e, kind: evKind(e.type), regs: [...new Set((e.polities || []).map(x => S.byId[x.id]?.region).filter(Boolean))],
    txt: (e.name_en + ' ' + (e.name_zh || '')).toLowerCase() })).sort((a, b) => a.e.start - b.e.start || (a.e.month ?? 13) - (b.e.month ?? 13) || (a.e.day ?? 32) - (b.e.day ?? 32));
  main.innerHTML = `<div class="page">${subnav('events')}
    <div class="ctl"><div class="chipset" role="group" aria-label="${t('col.type')}">${['pol', 'war', 'ter', 'dip', 'soc'].map(k => `<button data-kind="${k}" aria-pressed="${EV.kinds.has(k)}"><i class="mk ek-${k}"></i>${t('ek.' + k)}</button>`).join('')}</div>
      ${regionPicker('e-reg', EV.regions)}
      <label class="fld"><span class="k">${t('e.from')}</span><input type="text" id="e-from" inputmode="numeric" size="7" value="${esc(EV.from)}" placeholder="${t('e.from.ph')}"></label>
      <label class="fld grow"><input type="search" id="e-q" value="${esc(EV.q)}" placeholder="${t('e.find')}" aria-label="${t('e.find')}"></label><span class="count" id="e-n"></span></div>
    <div class="evlist" id="e-list"></div><div class="more" id="e-more"></div></div>`;
  const list = main.querySelector('#e-list'), more = main.querySelector('#e-more');
  const parse = v => { const m2 = String(v).trim().match(/^(前|-)?\s*(\d+)\s*(bce|bc|前)?$/i); return m2 ? (m2[1] || m2[3] ? -1 : 1) * +m2[2] : null; };
  const render = () => {
    const q = EV.q.toLowerCase(), from = parse(EV.from);
    const rs = evRows.filter(r => EV.kinds.has(r.kind) && (!EV.regions.size || r.regs.some(g => EV.regions.has(g))) && (from === null || (r.e.end ?? r.e.start) >= from) && (!q || r.txt.includes(q)));
    main.querySelector('#e-n').textContent = t('e.count', rs.length);
    let lastC = null;
    list.innerHTML = rs.slice(0, EV.shown).map(({ id, e, kind }) => {
      const cen = Math.floor((e.start < 0 ? e.start : e.start - 1) / 100), head = cen !== lastC ? `<h3 class="cen">${t('e.century', cen)}</h3>` : ''; lastC = cen;
      const note = L(e, 'note');
      return `${head}<div class="ev"><div class="when"><a href="#/year/${e.start}"><b>${has(e.end) && e.end !== e.start ? fr(e.start, e.end) : fy(e.start) + (S.lang === 'zh' ? '年' : '')}</b></a></div><span class="mk ek-${kind}"></span><div>
        <div class="nm">${esc(L(e))}</div><div class="meta">${esc(term('event_types', e.type))}${e.ongoing ? ' · ' + t('e.ongoing') : ''}</div>
        <div class="meta who">${(e.polities || []).slice(0, 8).map(x => plink(x.id)).join(S.lang === 'zh' ? '、' : ', ')}</div>${note ? `<p class="note">${esc(note)}</p>` : ''}</div></div>`; }).join('') || `<p class="dim">${t('e.none')}</p>`;
    more.innerHTML = rs.length > EV.shown ? `<button class="btn ghost">${t('tbl.more', rs.length - EV.shown)}</button>` : '';
    more.firstChild && (more.firstChild.onclick = () => { EV.shown += 300; render(); });
  };
  main.querySelectorAll('[data-kind]').forEach(b => b.onclick = () => { const k = b.dataset.kind; EV.kinds.has(k) ? EV.kinds.delete(k) : EV.kinds.add(k); b.setAttribute('aria-pressed', EV.kinds.has(k)); EV.shown = 150; render(); });
  wireRegionPicker(main, 'e-reg', EV.regions, () => { EV.shown = 150; render(); });
  main.querySelector('#e-q').oninput = ev => { EV.q = ev.target.value; EV.shown = 150; render(); };
  main.querySelector('#e-from').onchange = ev => { EV.from = ev.target.value; EV.shown = 150; render(); };
  render();
}, 'explore');

// ---------- today's countries: which historical polities stood on the land of a present-day country ----------
function byCountry(index) {
  const m = {};
  for (const p of index) for (const c of (p.countries || [])) (m[c] ??= []).push(p);
  return m;
}
// each of today's countries sits in its UN M49 continent (vocab/countries.csv, S520 D10 a), not where most of its polities were
const homeCont = (code, ps) => S.data.vocab?.countries?.[code]?.continent || contId(ps[0].region);
route(/^\/countries$/, async () => {
  const { index } = await core();
  const M = byCountry(index), groups = {};
  for (const [code, ps] of Object.entries(M)) (groups[homeCont(code, ps)] ??= []).push({ code, ps, name: term('countries', code) });
  return `<div class="page">${subnav('countries')}<p class="lede">${t('c.lede')}</p>
    ${CONTINENTS.map(c => groups[c.id] ? `<section class="cgroup c-${c.id}"><h2><span>${c[S.lang]}</span><span class="n">${groups[c.id].length}</span></h2><div class="cgrid">${groups[c.id].sort((a, b) => a.name.localeCompare(b.name, S.lang === 'zh' ? 'zh-CN' : 'en'))
      .map(g => `<a href="#/country/${g.code}"><b>${esc(g.name)}</b><span class="num">${g.ps.length}</span></a>`).join('')}</div></section>` : '').join('')}</div>`;
}, 'explore');

// polities packed into lanes on a time axis; named when there is room
export function packed(host, pols) {
  const W = Math.max(680, host.clientWidth), named = pols.length <= 90, BH = named ? 16 : 7, RH = named ? 24 : 9, T = 24;
  const lo = Math.min(...pols.map(p => p.start)), hi = PRESENT();
  const x = lo < 800 ? timeScale(8, W - 8, ...trim(lo)) : linScale(Math.floor((lo - 20) / 50) * 50, hi, 8, W - 8);
  const cw = S.lang === 'zh' ? 12.5 : 6.4, lanes = [], placed = [];
  for (const p of pols) {
    const a = x(p.start), b = Math.max(a + 2, x(endOf(p.end))), nm = p[S.lang], w = named ? nm.length * cw + 10 : 0;
    const inside = named && !p.on && b - a > w + 6, right = named && !inside && b + w < W - 4;
    const from = named && !inside && !right ? a - w : a, to = right ? b + w : b;
    let r = lanes.findIndex(e => e + 4 < from); if (r < 0) { r = lanes.length; lanes.push(0); }
    lanes[r] = to; placed.push({ p, a, b, r, nm, inside, right });
  }
  const H = T + lanes.length * RH + 6;
  const svg = svgEl('svg', { viewBox: `0 0 ${W} ${H}`, height: H, role: 'img', 'aria-label': t('pk.label', pols.length), style: `width:${W}px` });
  host.tabIndex = 0;                        // a scrolled region must take the keyboard (axe; S540)
  const ax = svgEl('g', { class: 'axis' }); svg.append(ax);
  let lastX = -99;
  for (const tk of x.ticks) { const xx = x(tk); if (tk < lo - 300 || xx - lastX < 46) continue; lastX = xx; ax.append(svgEl('line', { x1: xx, x2: xx, y1: 16, y2: H }));
    const tx = svgEl('text', { x: xx, y: 11, 'text-anchor': 'middle' }); tx.textContent = fy(tk); ax.append(tx); }
  for (const { p, a, b, r, nm, inside, right } of placed) {
    const y = T + r * RH, g = svgEl('g', { class: 'row', 'data-id': p.id });
    const phs = p.phases?.length ? p.phases : [[p.start, p.end, p.overall]];
    if (p.on) {
      // a term page (S542): the polity's whole span as a dashed outline, its years with the term coloured by phase score
      g.append(svgEl('rect', { class: 'off', x: a + .5, y: y + .5, width: Math.max(1, b - a - 1), height: BH - 1 }));
      for (const [s0, e0] of p.on) for (const [s, e, sc] of phs) {
        const lo2 = Math.max(s0, s), hi2 = Math.min(endOf(e0), endOf(e)); if (hi2 < lo2) continue;
        const a2 = x(lo2), b2 = Math.max(a2 + 1, x(hi2)); g.append(svgEl('rect', { x: a2, y, width: b2 - a2, height: BH, fill: scoreColor(sc) })); }
    } else for (const [s, e, sc] of phs) { const a2 = x(s), b2 = Math.max(a2 + 1, x(e ?? PRESENT())); g.append(svgEl('rect', { x: a2, y, width: b2 - a2, height: BH, fill: scoreColor(sc) })); }
    if (named) { const tx = svgEl('text', { class: inside ? 'in' : 'lab', x: inside ? a + 5 : right ? b + 5 : a - 5, y: y + 12, 'text-anchor': inside || right ? 'start' : 'end' });
      tx.textContent = nm; g.append(tx); }
    svg.append(g);
  }
  host.replaceChildren(svg);
  svg.addEventListener('click', ev => { const g = ev.target.closest('[data-id]'); if (!g) return; if (TOUCH) sheet(polityCard(S.byId[g.dataset.id], true)); else location.hash = '#/polity/' + g.dataset.id; });
  svg.addEventListener('mousemove', ev => { const g = ev.target.closest('[data-id]'); tip(g ? polityCard(S.byId[g.dataset.id]) : null, ev); });
  svg.addEventListener('mouseleave', () => tip(null));
}
// the piecewise scale, cut to start shortly before the first polity
function trim(lo) {
  const B = [-3500, -1000, 0, 500, 1000, 1500, 1800, 1900, PRESENT()], Wt = [1.0, 1.15, 0.85, 0.95, 1.15, 1.15, 0.75, 0.85];
  let i = 0; while (i < B.length - 2 && B[i + 1] <= lo) i++;
  const b = B.slice(i), w = Wt.slice(i); b[0] = Math.max(b[0], Math.floor((lo - 30) / 100) * 100);
  return [b, w];
}
route(/^\/country\/([A-Z]{2,4})$/, async (m, main, live) => {
  const { index, vocab } = await core();
  const code = m[1], ps = (byCountry(index)[code] || []).sort((a, b) => a.start - b.start || endOf(a.end) - endOf(b.end));
  if (!ps.length) return `<div class="page">${subnav('countries')}<h1 class="h1">${esc(term('countries', code))}</h1><p class="dim">${t('c.none')}</p></div>`;
  const now = ps.filter(p => p.end === undefined), top = [...ps].sort((a, b) => (b.overall ?? 0) - (a.overall ?? 0))[0];
  const A = await load('administrations'); if (!live()) return;
  const ad = Object.values(A).filter(a => (a.countries || []).includes(code)).sort((a, b) => a.start - b.start);
  document.title = `${term('countries', code)} · Historical Polities`;
  main.innerHTML = `<div class="page">${subnav('countries')}
    <header class="xhero"><div><h1>${esc(term('countries', code))}</h1><p class="lede">${t('c.sub')}</p></div>
      <dl class="stats"><div><dt>${t('lin.s.pol')}</dt><dd>${ps.length}</dd></div><div><dt>${t('c.first')}</dt><dd>${fy(ps[0].start)}</dd></div>
        ${now.length ? `<div><dt>${t('c.now')}</dt><dd class="txt">${now.map(p => plink(p.id)).join('<br>')}</dd></div>` : ''}</dl></header>
    <p class="hint-scroll">${t('hint.scroll')}</p><div class="chain packed" id="pk"></div>
    <div class="tbl-wrap"><table class="tbl big"><thead><tr><th colspan="2">${t('col.name')}</th><th class="r">${t('col.years')}</th><th>${t('col.region')}</th><th>${t('c.also')}</th><th class="r">${t('col.overall')}</th></tr></thead><tbody>
      ${ps.map(p => `<tr><td class="av">${avatar(p, p.flag, 'sm')}</td><td class="nm"><a href="#/polity/${p.id}">${nameHtml(p)}</a></td><td class="r">${fr(p.start, p.end)}</td>
        <td><span class="rtag c-${contId(p.region)}">${esc(term('regions', p.region))}</span></td>
        <td class="small dim">${p.countries.filter(c => c !== code).slice(0, 6).map(c => `<a href="#/country/${c}">${esc(term('countries', c))}</a>`).join(S.lang === 'zh' ? '、' : ', ')}${p.countries.length > 7 ? ' …' : ''}</td>
        <td class="r">${scoreBlock(p.overall)}</td></tr>`).join('')}</tbody></table></div>
    ${ad.length ? `<details class="fold"><summary>${t('c.admins', ad.length)}</summary>${ad.map(a => `<div class="srow"><b class="num">${fr(a.start, a.end)}</b> ${esc(L(a))} <span class="faint">${esc(en('admin_type', a.type))}${a.admin?.length ? ' · ' + a.admin.map(x => plink(x)).join(', ') : ''}</span></div>`).join('')}</details>` : ''}</div>`;
  packed(main.querySelector('#pk'), ps);
}, 'explore');

// ---------- not included: the candidates screened out, each with its reason ----------
const XO = { i1: 'dep', i2_t1: 'dep', i2_t2: 'dep', i2_t3: 'dep', i5_v1: 'dep', i5_v2: 'dep', i5_v3: 'dep', i3: 'brief', i4: 'evid', filter: 'small', non_polity: 'nonp', removed: 'removed', defer: 'evid' };
const XF = { q: '', regions: new Set(), why: '', open: new Set() };
// grouped by region as in Query by Year, every region folded until opened; a search opens the regions it finds in (S542, Xuhui #5)
const xrow = ({ x, why }) => `<details class="xrow" data-x="${x.id}"><summary><b class="xn">${esc(L(x) || x.id)}</b><span class="num xy">${has(x.start) ? fr(x.start, x.end, x.start_precision, x.end_precision) : ''}</span>
  <span class="xw w-${why}">${t('xc.' + why)}</span></summary>
  <div class="xbody"><p>${esc(L(x, 'reason'))}</p><p class="small dim">${esc(en('exclusion_outcome', x.outcome) || '')}${x.related && S.byId[x.related] ? ` · ${t('xc.see')} ${plink(x.related)}` : ''}</p></div></details>`;
route(/^\/excluded(?:\/(X\d{4}))?$/, async (m, main, live) => {      // S552: #/excluded/X1234 opens one row (old links of removed polities)
  await core();
  main.innerHTML = `<div class="page">${subnav('excluded')}<p class="loading">${t('loading')}</p></div>`;
  const X = await load('exclusions'); if (!live()) return;
  const rows = X.map(x => ({ x, why: XO[x.outcome] || 'dep', txt: [x.name_en, x.name_zh, x.reason_en, x.reason_zh].filter(Boolean).join(' ').toLowerCase() }))   // S455 D3: member lists moved into the reason stay findable
    .sort((a, b) => (a.x.start ?? 9e9) - (b.x.start ?? 9e9) || (L(a.x) || '').localeCompare(L(b.x) || ''));
  const target = m[1] && rows.find(r => r.x.id === m[1]);
  if (target) { XF.q = ''; XF.why = ''; XF.regions.clear(); XF.open.add(target.x.region || ''); }
  const cats = ['dep', 'brief', 'evid', 'small', 'nonp', 'removed'].filter(c => rows.some(r => r.why === c));   // S552: removed polities are listed by the test they fail
  main.innerHTML = `<div class="page">${subnav('excluded')}<p class="lede">${t('xc.lede')}</p>
    <div class="ctl">${regionPicker('x-reg', XF.regions)}
      <label class="fld"><span class="k">${t('xc.why')}</span><select id="x-why"><option value="">${t('f.all')}</option>${cats.map(c => `<option value="${c}"${XF.why === c ? ' selected' : ''}>${t('xc.' + c)}</option>`).join('')}</select></label>
      <label class="fld grow"><input type="search" id="x-q" value="${esc(XF.q)}" placeholder="${t('f.find.ph')}" aria-label="${t('f.find.ph')}"></label><span class="count" id="x-n"></span>
      <button class="btn ghost" id="x-all">${t('y.expand')}</button><button class="btn ghost" id="x-none">${t('y.collapse')}</button></div>
    <div class="xgroups" id="x-list"></div></div>`;
  const list = main.querySelector('#x-list');
  let groups = [];
  const render = () => {
    const q = XF.q.toLowerCase();
    const rs = rows.filter(r => (!XF.why || r.why === XF.why) && (!XF.regions.size || XF.regions.has(r.x.region)) && (!q || r.txt.includes(q)));
    main.querySelector('#x-n').textContent = t('f.count', rs.length);
    const known = new Set(REGION_ORDER);
    groups = [...REGION_ORDER.map(k => ({ k, c: contId(k), rs: rs.filter(r => r.x.region === k) })),
              { k: '', c: 'none', rs: rs.filter(r => !known.has(r.x.region) && r.why !== 'removed') },
              { k: '@removed', c: 'none', rs: rs.filter(r => !known.has(r.x.region) && r.why === 'removed') }].filter(g => g.rs.length);   // polities removed on review carry no region
    list.innerHTML = groups.map((g, i) => { const open = !!q || XF.open.has(g.k);
      return `<details class="qy-region xgroup c-${g.c}" data-i="${i}"${open ? ' open' : ''}><summary><h2><span>${esc(g.k === '@removed' ? t('xc.removed') : g.k ? term('regions', g.k) : t('xc.noreg'))}</span><span class="n">${g.rs.length}</span></h2></summary>
        <div class="xlist">${open ? g.rs.map(xrow).join('') : ''}</div></details>`; }).join('') || `<p class="dim">${t('y.none')}</p>`;
  };
  // a region's rows are written when it is first opened
  list.addEventListener('toggle', ev => {
    const d = ev.target; if (!d.matches?.('details.xgroup')) return;
    const g = groups[+d.dataset.i]; if (!g) return;
    if (d.open) { if (!XF.q) XF.open.add(g.k); const box = d.querySelector('.xlist'); if (!box.firstChild) box.innerHTML = g.rs.map(xrow).join(''); }
    else if (!XF.q) XF.open.delete(g.k);
  }, true);
  wireRegionPicker(main, 'x-reg', XF.regions, render);
  main.querySelector('#x-why').onchange = ev => { XF.why = ev.target.value; render(); };
  main.querySelector('#x-q').oninput = ev => { XF.q = ev.target.value; render(); };
  main.querySelector('#x-all').onclick = () => list.querySelectorAll('details.xgroup').forEach(d => d.open = true);
  main.querySelector('#x-none').onclick = () => { XF.open.clear(); list.querySelectorAll('details.xgroup').forEach(d => d.open = false); };
  render();
  if (target) { const d = list.querySelector(`details.xrow[data-x="${target.x.id}"]`); if (d) { d.open = true; setTimeout(() => { if (!live()) return; d.scrollIntoView({ block: 'center' }); d.querySelector('summary').focus({ preventScroll: true }); }, 0); } }   // after the router's scroll to the top
}, 'explore');
