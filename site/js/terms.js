// Explore blocks for classifications (S540; S538 D9 a): languages, religions, ethnic groups, government types.
// A tree of the vocabulary with polity counts, and a page per term with its polities (years, role or band, primary marker).
import { S, t, route, load, esc, fr, term, en, avatar, nameHtml, endOf, fmtNum } from './app.js';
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
const TS = {};     // per axis: query, year
route(/^\/(languages|religions|peoples|government)$/, async (m, main, live) => {
  const ax = m[1], A = AXES[ax], st = TS[ax] ??= { q: '', year: '' };
  main.innerHTML = `<div class="page">${subnav(ax)}<p class="loading">${t('loading')}</p></div>`;
  const AT = await load('attributes'); if (!live()) return;
  const rows = AT[A.attr] || {}, { V, kids, desc } = treeOf(A.voc);
  document.title = `${t('x.' + ax)} · Historical Polities`;
  main.innerHTML = `<div class="page">${subnav(ax)}<h1 class="h1">${t('x.' + ax)}</h1><p class="lede">${t('tm.lede.' + ax)}</p>
    <div class="ctl"><label class="fld grow"><input type="search" id="t-q" value="${esc(st.q)}" placeholder="${t('tm.find')}" aria-label="${t('tm.find')}"></label>
      <label class="fld"><span class="k">${t('tm.year')}</span><input type="text" id="t-y" inputmode="numeric" size="7" value="${esc(st.year)}" placeholder="${t('e.from.ph')}"></label>
      <button class="btn ghost" id="t-open">${t('tm.open')}</button><button class="btn ghost" id="t-shut">${t('tm.shut')}</button><span class="count" id="t-n"></span></div>
    <div class="ttree" id="t-tree"></div></div>`;
  const host = main.querySelector('#t-tree');
  const render = () => {
    const y = parse(st.year), q = st.q.trim().toLowerCase();
    const pols = {};                       // term -> set of polities (own rows)
    for (const [id, rs] of Object.entries(rows)) { const s = new Set(); for (const r of rs) if (y === null || covers(r, y)) s.add(r[0]); if (s.size) pols[id] = s; }
    const n = {};                          // term -> polities in its subtree
    for (const id of Object.keys(V)) { const s = new Set(); for (const d of desc[id]) for (const p of pols[d] || []) s.add(p); n[id] = s.size; }
    const hit = id => !q || [V[id].en, V[id].zh, id].some(x => (x || '').toLowerCase().includes(q));
    const show = id => n[id] > 0 && desc[id].some(d => hit(d) && (pols[d]?.size || STRUCT.has(V[d].level) || kids[d]));
    const order = ids => ids.filter(show).sort((a, b) => n[b] - n[a] || term(A.voc, a).localeCompare(term(A.voc, b), S.lang === 'zh' ? 'zh-CN' : 'en'));
    const node = id => {
      const ch = order(kids[id] || []), lv = V[id].level, o = otherName(A.voc, id);
      const head = `<a href="#/term/${id}">${esc(term(A.voc, id))}</a>${o ? `<span class="o">${esc(o)}</span>` : ''}${lv ? `<span class="lv">${esc(en('vocab_level', lv))}</span>` : ''}<span class="num">${n[id]}</span>`;
      if (!ch.length) return `<li><div class="tn leaf">${head}</div></li>`;
      const open = !!q;                    // a toggle beside the link: a link inside a <summary> is nested-interactive (axe)
      return `<li><div class="tn"><button type="button" class="tg" aria-expanded="${open}" aria-label="${esc(term(A.voc, id))}"></button>${head}</div><ul${open ? '' : ' hidden'}>${ch.map(node).join('')}</ul></li>`;
    };
    const roots = order(kids[''] || []);
    // terms that stand alone at the root (an isolate, an unclassified language, a people not grouped by language) go last, together
    const grouped = roots.filter(id => (kids[id] || []).length), single = roots.filter(id => !(kids[id] || []).length);
    host.innerHTML = (grouped.length ? `<ul class="tl">${grouped.map(node).join('')}</ul>` : '')
      + (single.length ? `<h2 class="tsec">${t(ax === 'government' ? 'tm.other.gov' : 'tm.other.' + ax)}</h2><ul class="tl flat">${single.map(node).join('')}</ul>` : '')
      || `<p class="dim">${t('y.none')}</p>`;
    const all = new Set(); for (const id of Object.keys(pols)) for (const p of pols[id]) all.add(p);
    main.querySelector('#t-n').textContent = t('tm.count', all.size, Object.keys(pols).length);
  };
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
  if (!found) return `<div class="page"><h1>${t('err.nf')}</h1></div>`;
  const [ax, A] = found;
  if (lastTerm !== id) { Object.assign(TF, { sub: true, role: '', year: '', shown: 200 }); lastTerm = id; }
  main.innerHTML = `<div class="page">${subnav(ax)}<p class="loading">${t('loading')}</p></div>`;
  const AT = await load('attributes'); if (!live()) return;
  const { V, kids, desc } = treeOf(A.voc), v = V[id];
  if (!v) { main.innerHTML = `<div class="page">${subnav(ax)}<h1 class="h1">${t('err.nf')}</h1><p><a href="#/${ax}">${t('x.' + ax)}</a></p></div>`; return; }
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
  main.innerHTML = `<div class="page">${subnav(ax)}
    <nav class="crumbs" aria-label="${t('tm.parents')}"><a href="#/${ax}">${t('x.' + ax)}</a>${chain.map(p => ` › <a href="#/term/${p}">${esc(term(A.voc, p))}</a>`).join('')}</nav>
    <header class="xhero"><div><h1>${esc(term(A.voc, id))}${o ? ` <span class="o">${esc(o)}</span>` : ''}</h1>
      <p class="lede">${v.level ? `<span class="lv">${esc(en('vocab_level', v.level))}</span> ` : ''}${esc(note)}</p>${codes.length ? `<p class="small dim codes">${codes.join(' · ')}</p>` : ''}</div>
      <dl class="stats"><div><dt>${t('lin.s.pol')}</dt><dd id="t-np">–</dd></div></dl></header>
    ${children.length ? `<div class="tkids" aria-label="${t('tm.children')}">${children.map(c => `<a href="#/term/${c}">${esc(term(A.voc, c))}<span class="num">${deepN(c)}</span></a>`).join('')}</div>` : ''}
    <div class="ctl">${desc[id].length > 1 ? `<label class="chk"><input type="checkbox" id="t-sub"${TF.sub ? ' checked' : ''}> ${t('tm.sub')}</label>` : ''}
      <label class="fld" id="t-rolef"><span class="k">${t('tm.role')}</span><select id="t-role"></select></label>
      <label class="fld"><span class="k">${t('tm.year')}</span><input type="text" id="t-y" inputmode="numeric" size="7" value="${esc(TF.year)}" placeholder="${t('e.from.ph')}"></label>
      <span class="count" id="t-n"></span></div>
    <p class="hint-scroll">${t('hint.scroll')}</p><div class="chain packed" id="pk"></div>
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
    main.querySelector('.hint-scroll').hidden = !pols.length || pols.length > CHART_MAX; pk.hidden = !pols.length;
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
