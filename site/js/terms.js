// Explore blocks for classifications (S540; S538 D9 a): languages, religions, ethnic groups, government types.
// A tree of the vocabulary with polity counts, and a page per term with its polities (years, role or band, primary marker).
import { S, t, route, load, esc, fr, fy, term, en, avatar, nameHtml, endOf, fmtNum, timeScale, PRESENT } from './app.js';
import { subnav, packed } from './explore.js';

export const AXES = {
  languages: { attr: 'language', voc: 'languages', pre: 'lang.' },
  religions: { attr: 'religion', voc: 'religions', pre: 'rel.' },
  peoples: { attr: 'ethnic_group', voc: 'ethnic_groups', pre: 'eth.' },
  government: { attr: 'government_type', voc: 'government_types', pre: 'gov.' },
};
const axisOf = id => Object.entries(AXES).find(([, a]) => id.startsWith(a.pre));
const STRUCT = new Set(['family', 'branch', 'grouping']);
const STATUS = ['ruling', 'official', 'liturgical'];
const PREV = ['predominant', 'majority', 'major', 'minor', 'small', 'minimal'];
const roleLab = (r, attr) => { if (!r) return ''; const e = S.data.vocab?.enums?.['attribute_role_' + attr]?.[r]; return e ? (e[S.lang] || e.en) : en('attribute_role', r); };
const otherName = (voc, id) => S.lang === 'zh' ? (S.data.vocab?.[voc]?.[id]?.en || '') : '';   // EN beside 中文, never the reverse (S520)
const parse = v => { const m = String(v).trim().match(/^(前|-)?\s*(\d+)\s*(bce|bc|前)?$/i); return m ? (m[1] || m[3] ? -1 : 1) * +m[2] : null; };

// the vocabulary as a tree: children by parent, and every term's set of descendants (itself included)
function treeOf(voc) {
  const V = S.data.vocab?.[voc] || {}, kids = {};
  for (const [id, v] of Object.entries(V)) (kids[v.parent || ''] ??= []).push(id);
  const desc = {};
  const walk = id => desc[id] ??= [id, ...(kids[id] || []).flatMap(walk)];
  Object.keys(V).forEach(walk);
  return { V, kids, desc };
}
// a row's years, the polity's own where the row leaves them open
const rowYears = ([pid, , s, e]) => { const p = S.byId[pid]; return [s ?? p?.start, e ?? (s === null || s === undefined ? p?.end : e) ?? p?.end]; };
const covers = (row, y) => { const [a, b] = rowYears(row); return a <= y && y <= endOf(b); };

// ---------- the tree page of one axis ----------
// S552 (Xuhui #6): the tree with branch lines, a colour per family and a bar per count, under an overview picture that the
// reader switches: Shape (the classification as nested blocks, widths by polities; a click opens a branch) or Through time
// (polities with each family, year by year; a click sets the year). Both read the same counts as the tree.
const PAL = ['var(--madder)', 'var(--c-europe)', 'var(--ochre)', 'var(--verdigris)', 'var(--violet)', 'var(--c-oceania)', 'var(--c-africa)', 'var(--c-america)'];
const TS = {};     // per axis: query, year, overview view, shape focus
// S559 follow-up (Xuhui): a block's name is shown whole or not at all — on one line, or broken once at a space, hyphen or slash
// (Chinese: anywhere), measured in the chart's own type; never cut short with an ellipsis. Every block's name and count can be
// read in the line beside the view switch when the pointer or the focus is on it.
let MC;
const tw = s => { MC ||= Object.assign(document.createElement('canvas').getContext('2d'), { font: `600 13px ${getComputedStyle(document.body).fontFamily}` }); return MC.measureText(s).width * 1.03; };
function fitLabel(nm, avail) {
  if (tw(nm) <= avail) return [nm];
  const zh = /[\u3400-\u9fff]/.test(nm); let best = null;
  for (let i = 1; i < nm.length; i++) {
    if (!(zh || nm[i] === ' ' || '-/'.includes(nm[i - 1]))) continue;
    const a = nm.slice(0, i).trim(), b = nm.slice(i).trim(), w = Math.max(tw(a), tw(b));
    if (a && b && w <= avail && (!best || w < best.w)) best = { w, l: [a, b] };
  }
  return best ? best.l : null;
}
function icicle(id0, ctx, W) {                      // nested blocks of the subtree under id0 ('' = the whole axis), four levels deep
  const { V, n, kidsOf, colour } = ctx, RH = 40, DEPTH = 4, out = [], labs = [];
  const lay = (id, x, w, dep) => {
    const ch = kidsOf(id); if (!ch.length || dep >= DEPTH) return;
    const tot = ch.reduce((a, c) => a + n[c], 0) || 1;
    let cx = x;
    for (const c of ch) {
      const cw = w * n[c] / tot;
      if (cw >= 0.6) {
        const nm = term(ctx.voc, c), big = cw > 46, more = kidsOf(c).length > 0;
        out.push(`<g class="ic${more ? ' more' : ''}" data-id="${c}" tabindex="${big ? 0 : -1}" role="${more ? 'button' : 'link'}" aria-label="${esc(nm)} · ${t('tm.pols', n[c])}"><title>${esc(nm)} · ${t('tm.pols', n[c])}</title>
          <rect x="${(cx + .5).toFixed(1)}" y="${dep * RH + .5}" width="${Math.max(.1, cw - 1).toFixed(1)}" height="${RH - 1}" style="fill:${colour(c)};opacity:${[1, .72, .52, .38][dep]}"></rect></g>`);
        // the label is drawn apart from the block, hidden from assistive technology: the block's name is the full one (axe)
        const lines = cw > 26 ? fitLabel(nm, cw - 12) : null;
        if (lines) {
          const last = lines[lines.length - 1], cnt = tw(last + ' ' + fmtNum(n[c], 0)) <= cw - 12 ? `<tspan class="ct"> ${fmtNum(n[c], 0)}</tspan>` : '';
          const y0 = dep * RH + (lines.length === 1 ? 25 : 17);
          labs.push(`<text class="${dep < 2 ? 'on' : ''}" aria-hidden="true">${lines.map((l, k) => `<tspan x="${(cx + 6).toFixed(1)}" y="${y0 + k * 15}">${esc(l)}</tspan>`).join('')}${cnt}</text>`);
        }
        lay(c, cx, cw, dep + 1);
      }
      cx += cw;
    }
  };
  lay(id0, 0, W, 0);
  const levels = Math.min(DEPTH, (function d(id) { const ch = kidsOf(id); return ch.length ? 1 + Math.max(...ch.map(d)) : 0; })(id0));
  return `<svg viewBox="0 0 ${W} ${Math.max(1, levels) * RH}" class="ticicle" preserveAspectRatio="none" role="group" aria-label="${t('tm.v.shape')}">${out.join('')}${labs.join('')}</svg>`;
}
function stream(ctx, roots, years, W) {             // polities with each family, every 20 years; the eight largest and the rest
  const { rows, desc, colour } = ctx, H = 190, x = timeScale(40, W - 8), B = 172;
  const top = roots.slice(0, 8), rest = roots.slice(8);
  const ivs = fam => { const per = {}; for (const d of desc[fam]) for (const r of rows[d] || []) { const [a, b] = rowYears(r); (per[r[0]] ??= []).push([a, endOf(b)]); } return Object.values(per); };
  const series = top.map(f => ivs(f)); if (rest.length) series.push(rest.flatMap(f => ivs(f)));
  const cnt = years.map(y => series.map(ps => ps.reduce((k, iv) => k + (iv.some(([a, b]) => a <= y && y <= b) ? 1 : 0), 0)));
  const max = Math.max(1, ...cnt.map(c => c.reduce((a, b) => a + b, 0)));
  const yv = v => B - (B - 10) * v / max;
  const paths = series.map((_, i) => { const lo = [], hi = [];
    years.forEach((yr, j) => { const below = cnt[j].slice(0, i).reduce((a, b) => a + b, 0); lo.push(`${x(yr).toFixed(1)},${yv(below).toFixed(1)}`); hi.push(`${x(yr).toFixed(1)},${yv(below + cnt[j][i]).toFixed(1)}`); });
    return `<path d="M${lo.join('L')}L${hi.reverse().join('L')}Z" style="fill:${i < top.length ? colour(top[i]) : 'var(--rule)'}"></path>`; }).join('');
  const ticks = (W < 600 ? [-3000, 0, 1000, 1500, 2000] : [-3000, -1000, 0, 500, 1000, 1500, 1800, 2000]).map(v => `<line x1="${x(v)}" x2="${x(v)}" y1="${B}" y2="${B + 4}" class="tk"></line><text x="${x(v)}" y="${B + 15}" text-anchor="middle" class="ax">${fy(v)}</text>`).join('');
  const yt = [0, Math.round(max / 2), max].map(v => `<text x="34" y="${yv(v) + 3}" text-anchor="end" class="ax">${v}</text><line x1="38" x2="${W - 8}" y1="${yv(v)}" y2="${yv(v)}" class="gl"></line>`).join('');
  const leg = [...top.map(f => `<span><i style="background:${colour(f)}"></i>${esc(term(ctx.voc, f))}</span>`), rest.length ? `<span><i style="background:var(--rule)"></i>${t('xh.other')}</span>` : ''].join('');
  return { svg: `<svg viewBox="0 0 ${W} ${H}" class="tstream" role="img" aria-label="${t('tm.v.time')}">${yt}${paths}<line x1="40" x2="${W - 8}" y1="${B}" y2="${B}" class="base"></line>${ticks}<line class="cur" y1="6" y2="${B}" x1="-10" x2="-10"></line><rect class="hit" x="40" y="0" width="${W - 48}" height="${B}"></rect></svg>`, leg, x };
}
route(/^\/(languages|religions|peoples|government)$/, async (m, main, live) => {
  const ax = m[1], A = AXES[ax], st = TS[ax] ??= { q: '', year: '', view: 'shape', focus: '' };
  main.innerHTML = `<div class="page wide xp">${subnav(ax)}<p class="loading">${t('loading')}</p></div>`;
  const AT = await load('attributes'); if (!live()) return;
  const rows = AT[A.attr] || {}, { V, kids, desc } = treeOf(A.voc);
  document.title = `${t('x.' + ax)} · Historical Polities`;
  main.innerHTML = `<div class="page wide xp">${subnav(ax)}<h1 class="h1">${t('x.' + ax)}</h1>
    <section class="tover"><div class="tover-h"><div class="seg" role="group" aria-label="${t('tm.view')}"><button type="button" data-v="shape">${t('tm.v.shape')}</button><button type="button" data-v="time">${t('tm.v.time')}</button></div>
      <nav class="tcrumb small" aria-label="${t('tm.parents')}"></nav><span class="small dim tover-cap"></span></div><div class="tover-pic"></div><div class="tleg small"></div></section>
    <div class="ctl"><label class="fld grow"><input type="search" id="t-q" value="${esc(st.q)}" placeholder="${t('tm.find')}" aria-label="${t('tm.find')}"></label>
      <label class="fld"><span class="k">${t('tm.year')}</span><input type="text" id="t-y" inputmode="numeric" size="7" value="${esc(st.year)}" placeholder="${t('e.from.ph')}"></label>
      <button class="btn ghost" id="t-open">${t('tm.open')}</button><button class="btn ghost" id="t-shut">${t('tm.shut')}</button><span class="count" id="t-n"></span></div>
    <div class="ttree" id="t-tree"></div></div>`;
  const host = main.querySelector('#t-tree'), pic = main.querySelector('.tover-pic'), leg = main.querySelector('.tleg'), crumb = main.querySelector('.tcrumb'), cap = main.querySelector('.tover-cap');
  const rootOf = {}; for (const id of Object.keys(V)) { let r = id, k = 0; while (V[r]?.parent && k++ < 12) r = V[r].parent; rootOf[id] = r; }
  let ctx = null, years = [];
  for (let y = -3000; y <= PRESENT(); y += 20) years.push(y); if (years.at(-1) !== PRESENT()) years.push(PRESENT());
  const render = () => {
    const y = parse(st.year), q = st.q.trim().toLowerCase();
    const pols = {};                       // term -> set of polities (own rows)
    for (const [id, rs] of Object.entries(rows)) { const s = new Set(); for (const r of rs) if (y === null || covers(r, y)) s.add(r[0]); if (s.size) pols[id] = s; }
    const n = {};                          // term -> polities in its subtree
    for (const id of Object.keys(V)) { const s = new Set(); for (const d of desc[id]) for (const p of pols[d] || []) s.add(p); n[id] = s.size; }
    const hit = id => !q || [V[id].en, V[id].zh, id].some(x => (x || '').toLowerCase().includes(q));
    const show = id => n[id] > 0 && desc[id].some(d => hit(d) && (pols[d]?.size || STRUCT.has(V[d].level) || kids[d]));
    const order = ids => ids.filter(show).sort((a, b) => n[b] - n[a] || term(A.voc, a).localeCompare(term(A.voc, b), S.lang === 'zh' ? 'zh-CN' : 'en'));
    const roots = order(kids[''] || []);
    const grouped = roots.filter(id => (kids[id] || []).length), single = roots.filter(id => !(kids[id] || []).length);
    // a colour per family, kept by the whole-axis order so it does not change with the year or a search
    if (!ctx) { const all = Object.keys(V).filter(id => !V[id].parent);
      const tot = {}; for (const r of all) tot[r] = new Set(desc[r].flatMap(d => (rows[d] || []).map(x => x[0]))).size;
      all.sort((a, b) => tot[b] - tot[a]); ctx = { col: Object.fromEntries(all.map((r, i) => [r, i < PAL.length ? PAL[i] : 'var(--ink-3)'])), fams: all.filter(r => tot[r]) }; }
    const colour = id => ctx.col[rootOf[id]] || 'var(--ink-3)';
    const maxN = Math.max(1, ...roots.map(r => n[r]));
    const node = (id, depth) => {
      const ch = order(kids[id] || []), lv = V[id].level, o = otherName(A.voc, id), w = Math.max(1.5, 100 * n[id] / maxN);
      const head = `<a href="#/term/${id}">${esc(term(A.voc, id))}</a>${o ? `<span class="o">${esc(o)}</span>` : ''}${lv ? `<span class="lv">${esc(en('vocab_level', lv))}</span>` : ''}<span class="tbar" aria-hidden="true"><i style="width:${w.toFixed(1)}%"></i></span><span class="num">${fmtNum(n[id], 0)}</span>`;
      if (!ch.length) return `<li data-id="${id}"><div class="tn leaf">${head}</div></li>`;
      const open = !!q || (depth === 0 && grouped.length === 1);   // a toggle beside the link: a link inside a <summary> is nested-interactive (axe)
      return `<li data-id="${id}"><div class="tn"><button type="button" class="tg" aria-expanded="${open}" aria-label="${esc(term(A.voc, id))}"></button>${head}</div><ul${open ? '' : ' hidden'}>${ch.map(c => node(c, depth + 1)).join('')}</ul></li>`;
    };
    host.innerHTML = (grouped.length ? `<ul class="tl tree">${grouped.map(id => node(id, 0).replace('<li ', `<li style="--fc:${colour(id)}" `)).join('')}</ul>` : '')
      + (single.length ? `<h2 class="tsec">${t(ax === 'government' ? 'tm.other.gov' : 'tm.other.' + ax)}</h2><ul class="tl flat">${single.map(id => node(id, 0)).join('')}</ul>` : '')
      || `<p class="dim">${t('y.none')}</p>`;
    const all = new Set(); for (const id of Object.keys(pols)) for (const p of pols[id]) all.add(p);
    main.querySelector('#t-n').textContent = t('tm.count', all.size, Object.keys(pols).length);
    // the overview
    main.querySelectorAll('.tover [data-v]').forEach(b => b.setAttribute('aria-pressed', b.dataset.v === st.view));
    const kidsOf = id => id ? order(kids[id] || []) : grouped;
    if (st.focus && !show(st.focus)) st.focus = '';
    const c = { V, n, kidsOf, colour, voc: A.voc, rows, desc }, Wd = Math.max(320, Math.round(pic.clientWidth || 1000));   // drawn at its own width: text stays 13 px on a phone
    if (st.view === 'shape') {
      const chain = []; for (let p = st.focus; p; p = V[p]?.parent) chain.unshift(p);
      crumb.innerHTML = chain.length ? `<a href="#" data-f="">${t('tm.all')}</a>${chain.map(p => ` › <a href="#" data-f="${p}">${esc(term(A.voc, p))}</a>`).join('')}` : '';
      cap.textContent = '';                                                  // S559 (S558 D8 a): the Shape view carries no line
      pic.innerHTML = icicle(st.focus, c, Wd); leg.innerHTML = '';
    } else {
      crumb.innerHTML = ''; cap.textContent = '';                            // S559 D5 a: nor does the Through time view
      const S2 = stream(c, ctx.fams.filter(f => roots.includes(f) || !q), years, Wd);
      pic.innerHTML = S2.svg; leg.innerHTML = S2.leg;
      const svg = pic.querySelector('svg'), cur = svg.querySelector('.cur');
      if (y !== null) { cur.setAttribute('x1', S2.x(y)); cur.setAttribute('x2', S2.x(y)); }
      svg.querySelector('.hit').addEventListener('click', ev => {
        const r = svg.getBoundingClientRect(), vx = (ev.clientX - r.left) * Wd / r.width, yr = Math.round(S2.x.invert(vx));
        st.year = String(yr); main.querySelector('#t-y').value = fy(yr).replace(' BCE', ' BCE'); render(); });
    }
  };
  const openPath = id => {                 // open the tree down to a term, mark it and bring it into view
    const li = host.querySelector(`li[data-id="${CSS.escape(id)}"]`); if (!li) return;
    for (let p = li; p && p !== host; p = p.parentElement) if (p.tagName === 'UL' && p.hidden) { p.hidden = false; p.previousElementSibling?.querySelector('.tg')?.setAttribute('aria-expanded', 'true'); }
    const b = li.querySelector(':scope > .tn > .tg'); if (b) { b.setAttribute('aria-expanded', 'true'); b.parentNode.nextElementSibling.hidden = false; }
    host.querySelectorAll('.tn.hl').forEach(e => e.classList.remove('hl')); li.querySelector(':scope > .tn').classList.add('hl');
    li.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
  };
  pic.addEventListener('click', ev => { const g = ev.target.closest('g.ic'); if (!g) return;
    if (g.classList.contains('more')) { st.focus = g.dataset.id; render(); openPath(g.dataset.id); } else location.hash = '#/term/' + g.dataset.id; });
  pic.addEventListener('keydown', ev => { if (ev.key === 'Enter') ev.target.closest('g.ic')?.dispatchEvent(new MouseEvent('click', { bubbles: true })); });
  // the block under the pointer or the focus: its whole name and count, in the line beside the view switch (nothing moves)
  const read = ev => { const g = ev.target.closest?.('g.ic'); cap.textContent = g ? g.getAttribute('aria-label') : ''; };
  pic.addEventListener('pointerover', read); pic.addEventListener('focusin', read);
  pic.addEventListener('pointerleave', () => { cap.textContent = ''; }); pic.addEventListener('focusout', () => { cap.textContent = ''; });
  crumb.addEventListener('click', ev => { const a = ev.target.closest('[data-f]'); if (!a) return; ev.preventDefault(); st.focus = a.dataset.f; render(); });
  main.querySelectorAll('.tover [data-v]').forEach(b => b.onclick = () => { st.view = b.dataset.v; render(); });
  main.querySelector('#t-q').oninput = ev => { st.q = ev.target.value; render(); };
  main.querySelector('#t-y').onchange = ev => { st.year = ev.target.value; render(); };
  const setOpen = (b, on) => { b.setAttribute('aria-expanded', on); b.parentNode.nextElementSibling.hidden = !on; };
  host.addEventListener('click', ev => { const b = ev.target.closest('.tg'); if (b) setOpen(b, b.getAttribute('aria-expanded') !== 'true'); });
  main.querySelector('#t-open').onclick = () => host.querySelectorAll('.tg').forEach(b => setOpen(b, true));
  main.querySelector('#t-shut').onclick = () => host.querySelectorAll('.tg').forEach(b => setOpen(b, false));
  render();
}, 'explore');

// ---------- one term: where it sits in the tree, and every polity with it ----------
const TF = { sub: true, role: '', year: '', shown: 200 };
let lastTerm = null;
route(/^\/term\/((?:lang|rel|eth|gov)\.[a-z0-9_.]+)$/, async (m, main, live) => {
  const id = m[1], found = axisOf(id);
  if (!found) return `<div class="page wide xp"><h1>${t('err.nf')}</h1></div>`;
  const [ax, A] = found;
  if (lastTerm !== id) { Object.assign(TF, { sub: true, role: '', year: '', shown: 200 }); lastTerm = id; }
  main.innerHTML = `<div class="page wide xp">${subnav(ax)}<p class="loading">${t('loading')}</p></div>`;
  const AT = await load('attributes'); if (!live()) return;
  const { V, kids, desc } = treeOf(A.voc), v = V[id];
  if (!v) { main.innerHTML = `<div class="page wide xp">${subnav(ax)}<h1 class="h1">${t('err.nf')}</h1><p><a href="#/${ax}">${t('x.' + ax)}</a></p></div>`; return; }
  const rows = AT[A.attr] || {}, attr = A.attr;
  document.title = `${term(A.voc, id)} · Historical Polities`;
  const chain = []; for (let p = v.parent, k = 0; p && k < 10; p = V[p]?.parent, k++) chain.unshift(p);
  const deepN = d => new Set(desc[d].flatMap(x => (rows[x] || []).map(r => r[0]))).size;
  const children = (kids[id] || []).filter(c => deepN(c)).sort((a, b) => deepN(b) - deepN(a));
  const codes = [v.iso639_3 && `ISO 639-3 <b>${esc(v.iso639_3)}</b>`,
    v.glottocode && `Glottolog <a href="https://glottolog.org/resource/languoid/id/${esc(v.glottocode)}" rel="noopener">${esc(v.glottocode)}</a>`,
    v.wikidata && `Wikidata <a href="https://www.wikidata.org/wiki/${esc(v.wikidata)}" rel="noopener">${esc(v.wikidata)}</a>`].filter(Boolean);
  const own = k => v[`${k}_${S.lang}`] || v[`${k}_en`] || '';          // the term's own text, never its name as a fallback
  const note = own('definition') || own('note'), o = otherName(A.voc, id);
  main.innerHTML = `<div class="page wide xp">${subnav(ax)}
    <nav class="crumbs" aria-label="${t('tm.parents')}"><a href="#/${ax}">${t('x.' + ax)}</a>${chain.map(p => ` › <a href="#/term/${p}">${esc(term(A.voc, p))}</a>`).join('')}</nav>
    <header class="xhero"><div><h1>${esc(term(A.voc, id))}${o ? ` <span class="o">${esc(o)}</span>` : ''}</h1>
      <p class="lede">${v.level ? `<span class="lv">${esc(en('vocab_level', v.level))}</span> ` : ''}${esc(note)}</p>${codes.length ? `<p class="small dim codes">${codes.join(' · ')}</p>` : ''}</div>
      <dl class="stats"><div><dt>${t('lin.s.pol')}</dt><dd id="t-np">–</dd></div></dl></header>
    ${children.length ? `<div class="tkids" aria-label="${t('tm.children')}">${children.map(c => `<a href="#/term/${c}">${esc(term(A.voc, c))}<span class="num">${deepN(c)}</span></a>`).join('')}</div>` : ''}
    <div class="ctl">${desc[id].length > 1 ? `<label class="chk"><input type="checkbox" id="t-sub"${TF.sub ? ' checked' : ''}> ${t('tm.sub')}</label>` : ''}
      <label class="fld" id="t-rolef"><span class="k">${t('tm.role')}</span><select id="t-role"></select></label>
      <label class="fld"><span class="k">${t('tm.year')}</span><input type="text" id="t-y" inputmode="numeric" size="7" value="${esc(TF.year)}" placeholder="${t('e.from.ph')}"></label>
      <span class="count" id="t-n"></span></div>
    <div class="chain packed" id="pk"></div>
    <div class="tbl-wrap"><table class="tbl big"><thead><tr><th colspan="2">${t('col.name')}</th>${desc[id].length > 1 ? `<th>${t('tm.term')}</th>` : ''}<th>${t('tm.role')}</th><th class="r">${t('col.years')}</th><th class="r" title="${t('tm.primary.t')}">${t('tm.primary')}</th></tr></thead><tbody id="t-rows"></tbody></table></div>
    <div class="more" id="t-more"></div></div>`;
  const render = () => {
    const ids = TF.sub ? desc[id] : [id], y = parse(TF.year);
    let rs = ids.flatMap(d => (rows[d] || []).map(r => ({ r, d })));
    const roles = [...new Set(rs.map(x => x.r[1]).filter(Boolean))].sort((a, b) => [...STATUS, ...PREV].indexOf(a) - [...STATUS, ...PREV].indexOf(b));
    const sel = main.querySelector('#t-role');
    if (!roles.includes(TF.role)) TF.role = '';
    sel.innerHTML = `<option value="">${t('f.all')}</option>` + (roles.some(r => STATUS.includes(r)) && roles.some(r => PREV.includes(r)) ? `<option value="@s"${TF.role === '@s' ? ' selected' : ''}>${t('tm.status')}</option><option value="@p"${TF.role === '@p' ? ' selected' : ''}>${t('tm.prev')}</option>` : '')
      + roles.map(r => `<option value="${r}"${TF.role === r ? ' selected' : ''}>${esc(roleLab(r, attr))}</option>`).join('');
    main.querySelector('#t-rolef').hidden = !roles.length;
    rs = rs.filter(({ r }) => S.byId[r[0]] && (!TF.role || (TF.role === '@s' ? STATUS.includes(r[1]) : TF.role === '@p' ? PREV.includes(r[1]) : r[1] === TF.role)) && (y === null || covers(r, y)));
    rs.sort((a, b) => rowYears(a.r)[0] - rowYears(b.r)[0] || endOf(rowYears(a.r)[1]) - endOf(rowYears(b.r)[1]));
    // each polity's whole life is drawn; only the years it held the term are coloured (S542, Xuhui #6)
    const per = {}; for (const { r } of rs) { const [a, b] = rowYears(r), p = per[r[0]] ??= { ...S.byId[r[0]], on: [], first: a }; p.on.push([a, b]); p.first = Math.min(p.first, a); }
    const pols = Object.values(per).sort((a, b) => a.first - b.first || a.start - b.start || endOf(a.end) - endOf(b.end));
    main.querySelector('#t-np').textContent = fmtNum(pols.length, 0);
    main.querySelector('#t-n').textContent = t('tm.rows', rs.length, pols.length);
    const pk = main.querySelector('#pk'), CHART_MAX = 250;                  // a chart of a thousand lanes says nothing: narrow it first
    if (pols.length && pols.length <= CHART_MAX) packed(pk, pols); else pk.innerHTML = pols.length ? `<p class="dim small">${t('tm.chart.many', CHART_MAX)}</p>` : '';
    pk.hidden = !pols.length;
    main.querySelector('#t-rows').innerHTML = rs.slice(0, TF.shown).map(({ r, d }) => { const p = S.byId[r[0]], [a, b] = rowYears(r);
      return `<tr><td class="av">${avatar(p, p.flag, 'sm')}</td><td class="nm"><a href="#/polity/${p.id}">${nameHtml(p)}</a></td>
        ${desc[id].length > 1 ? `<td>${d === id ? esc(term(A.voc, d)) : `<a href="#/term/${d}">${esc(term(A.voc, d))}</a>`}</td>` : ''}
        <td>${r[1] ? `<span class="rolet b-${r[1]}">${esc(roleLab(r[1], attr))}</span>` : ''}</td><td class="r">${fr(a, b)}</td><td class="r">${r[4] ? '<span class="pm" aria-label="' + t('tm.primary.t') + '">●</span>' : ''}</td></tr>`; }).join('')
      || `<tr><td colspan="6" class="dim">${t('y.none')}</td></tr>`;
    const more = main.querySelector('#t-more');
    more.innerHTML = rs.length > TF.shown ? `<button class="btn ghost">${t('tbl.more', rs.length - TF.shown)}</button>` : '';
    more.firstChild && (more.firstChild.onclick = () => { TF.shown += 400; render(); });
  };
  main.querySelector('#t-sub')?.addEventListener('change', ev => { TF.sub = ev.target.checked; TF.shown = 200; render(); });
  main.querySelector('#t-role').onchange = ev => { TF.role = ev.target.value; TF.shown = 200; render(); };
  main.querySelector('#t-y').onchange = ev => { TF.year = ev.target.value; TF.shown = 200; render(); };
  render();
}, 'explore');
