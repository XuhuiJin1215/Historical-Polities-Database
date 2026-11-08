"""S62 — Stage 2.14 close, batch C2 step 2: I2 v1.22 (sovereignty under external control) applied.

Applies the rule chosen in S61 (Option B, functional: T1 foreign relations, T2 government, T3 states created by a patron;
agency and limits pass) to the cases collected from the S41–S59 consistency items. Decisions D3–D13 of the S61 report,
all approved by Xuhui (2026-11-07); D3 = Statute of Westminster dates, D3a = 1942 for Australia (Xuhui).
The standards text (v1.22) is edited in docs/standards.md, not here.
Facts checked against English Wikipedia (November 2026): see notes/sessions/2026-11-07-S62-C2-I2-application.md.

Run from the repo root:  python changes/S62_C2_I2.py   then  python scripts/validate.py
"""
import os, sys, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

# ---- decisions (reports S61, S62) --------------------------------------------------------------------------------------
DOMINION = 'statute'    # D3: 'statute' = each dominion from the year the Statute of Westminster took effect for it (Canada,
                        #     Irish Free State, South Africa 1931; Australia 1942 (D3a); New Zealand 1947) (Xuhui);
                        #     'keep' = counted from creation (notes only)
COOK = 1973             # D4: 1973 = Cook Islands from the Kirk–Henry letters (first treaty as a separate party); 'keep' = 1965
OCCUPATION = 'end'      # D5: 'end' = FRG 1955, GDR 1954, Austria 1955 (end of occupation authority, T2, as Japan 1952);
                        #     'keep' = counted from their founding (notes only)
NAPOLEON = 't3'         # D6: 't3' = remove 9 clients (Ligurian, Helvetic, Valais, Etruria, Holland, Joseph's Spain, Napoleonic Naples,
                        #     Duchy of Warsaw, Septinsular); Batavian ends 1798; Italian Republic from 1802; Kingdom of Italy, Swiss
                        #     Mediation, Rhine members kept; 'keep' = all kept (notes only)
MEXICO = 'remove'       # D7: 'remove' = Second Mexican Empire excluded (T3); 'keep'
AFGHAN = 'gap'          # D8: 'gap' = dependency gap 1879–1919 (Gandamak to Rawalpindi); 'keep' = continuous
BHUTAN = 'gap'          # D9: 'gap' = dependency gap 1910–1971 (Punakha to UN membership); 'keep' = continuous (S21)
ZAR = 1884              # D10: 1884 = second span from the London Convention (Pretoria Convention 1881–1884 = T1); 'keep' = 1881
MONACO = 1861           # D11: 1861 = from the Franco-Monegasque Treaty (Sardinian protectorate 1815–1860, T1); 'keep' = 1814
HAITI = 'gap'           # D12: 'gap' = gap 1915–1934 (US occupation, binding treaty officials, T2); 'phase' = keep as a phase

d = Data('.', session='S62')
W = 'enwiki'
RULE = 'I2 v1.22 (S62)'

CAN, AUS, NZL, ZAF, IFS = 'P01029', 'P01049', 'P01055', 'P01058', 'P01085'
COK, NIU, ISL = 'P01206', 'P01247', 'P01080'
FRG, GDR, AUT2 = 'P01137', 'P01136', 'P01113'
BAT, ITR, ITK, FRE, SWM, OSC, NLD = 'P00905', 'P00907', 'P00923', 'P00920', 'P01431', 'P01430', 'P00950'
LIG, HEL, VAL, ETR, HOL, JOS, NAP, WAR, SEP = 'P00908', 'P00910', 'P00916', 'P00913', 'P00925', 'P00935', 'P01425', 'P00934', 'P00912'
MEX2, MEX = 'P01023', 'P00999'
AFG, BTN, ZAR_, MCO, HTI = 'P00965', 'P01054', 'P01010', 'P00948', 'P00927'
CUB, PAN, NIC, BIH, VEN, ESP_F = 'P01051', 'P01052', 'P00986', 'P01326', 'P01342', 'P01106'


def alive():
    return {p['polity_id'] for p in d.t['polities']}


def END(e):
    return 9999 if e == '' else int(e)


def span(pid, n=1, **kw):
    d.set_span(pid, n, source=W, drop_phases=True, **kw)


def rid(pid, name, start=None):
    for r in d.rulers(pid):
        if r['name_en'] == name and (start is None or r['start'] == str(start)):
            return r['ruler_id']
    raise SystemExit(f'ruler not found: {pid} {name} {start}')


def fix_stub(pid):
    """After a start moves to the last year of the first phase, fold the one-year stub into the next phase."""
    ph = d.phases(pid)
    if len(ph) > 1 and ph[0]['start'] == ph[0]['end'] and int(ph[1]['start']) == int(ph[0]['end']) + 1:
        p, q = ph[0], ph[1]
        d._note('delete_row', p['phase_id'], f'phases: {json.dumps(p, ensure_ascii=False)} (one-year remainder after the start '
                f'moved, {RULE}; its year joins {q["phase_id"]})', W)
        d.t['phases'].remove(p)
        d._drop_scope(p['phase_id'], 'phase removed (start moved)')
        d._note('set_phase', q['phase_id'], f'start {q["start"]} -> {p["start"]} ({RULE})', W)
        q['start'] = p['start']
        d._touch('phases')


def fit(pid, why, delete=(), split=False):
    """Clip or delete rulers, names and dated attributes left outside the polity's spans by this session (A.7)."""
    sp = [(int(s['start']), END(s['end']), s['end'] == '') for s in d.spans(pid)]
    for r in list(d.rulers(pid)):
        a = int(r['start']) if r['start'] else int(r['end'])
        b = END(r['end']) if r['end'] else a
        if r['ruler_id'] in delete:
            d.delete_ruler(r['ruler_id'], source=W, reason=f'left office before the polity qualifies ({why}); named in the span note')
            continue
        if any(s <= a and b <= e for s, e, _ in sp):
            continue
        ov = [(min(b, e) - max(a, s), s, e, o) for s, e, o in sp if not (b < s or a > e)]
        if not ov:
            d.delete_ruler(r['ruler_id'], source=W, reason=f'outside the spans after {why}; named in the span note')
            continue
        _, s, e, o = max(ov)
        kw = {}
        if a < s:
            kw['start'] = s
        if b > e:
            kw['end'] = e
        d.set_ruler(r['ruler_id'], source=W, reason=f'clipped to the span (A.7; {why})', **kw)
    lo, hi = sp[0][0], sp[-1][1]
    for name in ('polity_names', 'polity_attributes'):
        for r in [r for r in d.t[name] if r['polity_id'] == pid and (r['start'] or r['end'])]:
            a = int(r['start']) if r['start'] else lo
            b = END(r['end'])
            if not any(min(b, e) - max(a, s) > 0 or (s <= a and b <= e) for s, e, _ in sp):
                d._note('delete_row', pid, f'{name}: {json.dumps(r, ensure_ascii=False)} (outside the spans, {why})', W)
                d.t[name].remove(r)
                d._touch(name)
                continue
            segs = [(max(a, s_), min(b, e_), o) for s_, e_, o in sp if min(b, e_) - max(a, s_) > 0 or (s_ <= a and b <= e_)]
            if split and len(segs) > 1 and r.get('is_primary') != 'true':   # a row across a gap is split into one row per span (V10)
                d._note('delete_row', pid, f'{name}: {json.dumps(r, ensure_ascii=False)} (split at the gaps, {why})', W)
                i = d.t[name].index(r)
                d.t[name].remove(r)
                for k, (x, y, o) in enumerate(segs):
                    q = dict(r)
                    q['start'] = str(x) if (r['start'] or k) else ''
                    q['end'] = '' if (o and y == 9999) else str(y)
                    d.t[name].insert(i + k, q)
                    d._note('add_row', pid, f'{name}: {json.dumps(q, ensure_ascii=False)} (split at the gaps)', W)
                d._touch(name)
                continue
            old = (r['start'], r['end'])          # clip only the outer ends; a name may run across a gap
            if r['start'] and a < lo:
                r['start'] = str(lo)
            if b > hi:
                r['end'] = '' if sp[-1][2] else str(hi)
            if (r['start'], r['end']) != old:
                d._note('set_row', pid, f'{name}: {old} -> {(r["start"], r["end"])} ({why})', W)
                d._touch(name)


def note(pid, n, en, zh):
    d.set_span(pid, n, source=W, note_en=en, note_zh=zh)


def swap(pid, n, pairs):
    """Replace parts of a span note (pairs of (old, new) for EN and ZH)."""
    s = next(s for s in d.spans(pid) if s['span_no'] == str(n))
    en, zh = s['note_en'], s['note_zh']
    for old, new in pairs:
        if old in en:
            en = en.replace(old, new)
        elif old in zh:
            zh = zh.replace(old, new)
        else:
            raise SystemExit(f'{pid}#{n}: text not found: {old[:60]}')
    note(pid, n, en, zh)


def lineage_note(lid, en, zh):
    row = next(r for r in d.t['lineages'] if r['lineage_id'] == lid)
    d._note('set_lineage', lid, f'note: {row["note_en"]} -> {en}', W)
    row['note_en'], row['note_zh'] = en, zh
    d._touch('lineages')


def relation(a, b, t, start='', **kw):
    if a in alive() and b in alive() and not any(r['from_id'] == a and r['to_id'] == b and r['type'] == t for r in d.t['relations']):
        d.add_relation(a, b, t, start=start, source=W, **kw)


# ---- D3 Dominions: Statute of Westminster ----------------------------------------------------------------------------------
if DOMINION == 'statute':
    span(CAN, start=1931,
         note_en='Canada from the Statute of Westminster (in force 11 December 1931), which ended the imperial Parliament\'s power to '
                 'legislate for it and confirmed its equal status in external affairs (I2 v1.22 T1, S62). Nominal start: 1867 (Dominion '
                 'formed by the British North America Act, 1 July 1867; self-governing, but Britain conducted its foreign relations and '
                 'declared war for it in 1914). Steps before 1931: own signature at Versailles (1919), refusal of the Chanak call (1922), '
                 'the Halibut Treaty signed alone (1923), the Balfour Declaration (1926) and its own legation in Washington (1927). '
                 'Patriation of the constitution (1982) is a phase. Governor General Louise Arbour from 8 June 2026.',
         note_zh='加拿大，自《威斯敏斯特法》生效（1931年12月11日）起：该法终止帝国议会为其立法之权，确认其对外事务之平等地位（I2 v1.22 T1，S62）。'
                 '名义起始：1867年（1867年7月1日依《英属北美法》成立自治领；内政自治，但外交由英国主持，1914年由英国代为宣战）。1931年前之步骤：'
                 '自行签署凡尔赛和约（1919年）、拒绝查纳克之召（1922年）、单独签订《比目鱼条约》（1923年）、《贝尔福宣言》（1926年）及自设'
                 '驻华盛顿使馆（1927年）。1982年宪法本土化为阶段。2026年6月8日起路易丝·阿尔布尔任总督。')
    fix_stub(CAN)
    fit(CAN, f'{RULE}: Canada from 1931', delete={rid(CAN, 'Freeman Freeman-Thomas')})
    span(AUS, start=1942,
         note_en='Commonwealth of Australia from the Statute of Westminster Adoption Act (assent 9 October 1942), which adopted the '
                 'Statute of Westminster with effect backdated to 3 September 1939 (I2 v1.22 T1, S62; D3a: the year of adoption, Xuhui). '
                 'Nominal start: 1901 (federation, 1 January 1901). Before adoption, Britain\'s declaration of war bound Australia in '
                 '1914, and in September 1939 Menzies announced that Australia was at war as a consequence of Britain\'s declaration. '
                 'Prime Minister Anthony Albanese since 2022; Governor-General Sam Mostyn since July 2024.',
         note_zh='澳大利亚联邦，自《采纳威斯敏斯特法法》（1942年10月9日御准）起：该法采纳《威斯敏斯特法》，效力追溯至1939年9月3日（I2 v1.22 T1，'
                 'S62；D3a：以采纳之年为准，Xuhui）。名义起始：1901年（1901年1月1日联邦成立）。采纳之前，英国宣战于1914年即约束澳大利亚；1939年'
                 '9月孟席斯宣布澳大利亚因英国宣战而处于战争状态。总理安东尼·阿尔巴尼斯（2022年起）；总督萨姆·莫斯廷（2024年7月起）。')
    fit(AUS, f'{RULE}: Australia from 1942')
    span(NZL, start=1947,
         note_en='New Zealand from the Statute of Westminster Adoption Act (25 November 1947) (I2 v1.22 T1, S62). Nominal start: 1907 '
                 '(dominion status, 26 September 1907). Before adoption New Zealand already declared war on Germany itself (3 September '
                 '1939) and was a founding member of the United Nations (1945); the legal date is used for all dominions (S62). '
                 'Governor-General Dame Cindy Kiro since 2021 (term extended to 31 March 2027); Prime Minister Christopher Luxon since '
                 '2023 (general election of 7 November 2026; official results due 27 November).',
         note_zh='新西兰，自《采纳威斯敏斯特法法》（1947年11月25日）起（I2 v1.22 T1，S62）。名义起始：1907年（1907年9月26日取得自治领地位）。'
                 '采纳之前新西兰已自行对德宣战（1939年9月3日），并为联合国创始会员国（1945年）；各自治领一律采用法定日期（S62）。总督辛迪·基罗'
                 '（2021年起，任期延至2027年3月31日）；总理克里斯托弗·拉克森（2023年起；2026年11月7日大选，正式结果11月27日公布）。')
    fit(NZL, f'{RULE}: New Zealand from 1947', delete={rid(NZL, 'Cyril Newall')})
    span(ZAF, start=1931,
         note_en='Union of South Africa from the Statute of Westminster (in force 11 December 1931; confirmed by the Status of the Union '
                 'Act, 1934) (I2 v1.22 T1, S62). Nominal start: 1910 (self-governing dominion uniting the Cape, Natal, Transvaal and '
                 'Orange River colonies, 31 May 1910). Ends with the republic (31 May 1961, R1).',
         note_zh='南非联邦，自《威斯敏斯特法》生效（1931年12月11日；1934年《联邦地位法》确认）起（I2 v1.22 T1，S62）。名义起始：1910年'
                 '（1910年5月31日联合开普、纳塔尔、德兰士瓦与奥兰治河殖民地之自治领）。1961年5月31日成立共和国而止（R1）。')
    fit(ZAF, f'{RULE}: South Africa from 1931', delete={rid(ZAF, 'Alexander Cambridge')})
    span(IFS, start=1931,
         note_en='Irish Free State from the Statute of Westminster (in force 11 December 1931) (I2 v1.22 T1, S62). Nominal start: 1922 '
                 '(dominion under the Anglo-Irish Treaty, constitution of 6 December 1922; the Provisional Government of January–December '
                 '1922 prepared it). Before 1931 it already had its own army, revenue and diplomatic service (League of Nations 1923, '
                 'legation in Washington 1924), but the legal date is used for all dominions (S62). Ends 1937: replaced by the '
                 'Constitution of Ireland (29 December 1937), which renamed the state and created an elected presidency (v1.19 (c)).',
         note_zh='爱尔兰自由邦，自《威斯敏斯特法》生效（1931年12月11日）起（I2 v1.22 T1，S62）。名义起始：1922年（依英爱条约为自治领，1922年'
                 '12月6日宪法；1922年1—12月临时政府为其筹备）。1931年前已有本国军队、财政与外交机构（1923年加入国际联盟，1924年驻华盛顿使馆），'
                 '但各自治领一律采用法定日期（S62）。1937年终：爱尔兰宪法（1937年12月29日）取而代之，更改国名并设民选总统（v1.19 (c)）。')
    fix_stub(IFS)
    fit(IFS, f'{RULE}: Irish Free State from 1931')
    rel = next(r for r in d.t['relations'] if r['from_id'] == IFS and r['to_id'] == 'P00859' and r['type'] == 'split_from')
    d._note('set_relation', f'{IFS};P00859', f'split_from start {rel["start"]} -> ∅ (the split of 1922 precedes the span, which starts '
            f'1931; relations across a nominal start carry no year, S53)', W)
    rel['start'] = ''
    rel['note_en'] = 'dominion from 6 December 1922; sovereign from the Statute of Westminster (1931)'
    rel['note_zh'] = '1922年12月6日成为自治领；自《威斯敏斯特法》（1931年）起拥有主权'
    d._touch('relations')
    lineage_note('L0049', 'The Irish Free State (1931; dominion from 1922) and Ireland (1937).',
                 '爱尔兰自由邦（1931年；1922年起为自治领）与爱尔兰（1937年）。')

# ---- D4 free association ---------------------------------------------------------------------------------------------------
if COOK == 1973:
    span(COK, start=1973,
         note_en='Cook Islands from the Kirk–Henry exchange of letters (1973), which affirmed that free association does not restrict '
                 'its powers of self-government; in April 1973 it signed the agreement establishing the South Pacific Bureau for Economic '
                 'Co-operation as a party separate from New Zealand, its first treaty in its own right. New Zealand acts in external '
                 'affairs and defence on its behalf (agency, I2 v1.22 T1, S62); the UN Secretariat recognised its full treaty-making '
                 'capacity in 1992, and the Joint Centenary Declaration (2001) confirmed that New Zealand acts only at its request. '
                 'Nominal start: 1965 (self-government in free association with New Zealand, 4 August 1965). Prime Minister Mark Brown '
                 'since 2020 (re-elected August 2026).',
         note_zh='库克群岛，自1973年柯克—亨利换文起：换文确认自由联系不限制其自治权；1973年4月以独立于新西兰之缔约方签署《南太平洋经济合作局协定》，'
                 '为其首个以自身名义缔结之条约。新西兰代其处理对外事务与防务（代理，I2 v1.22 T1，S62）；联合国秘书处于1992年承认其完全缔约能力，'
                 '《百年联合宣言》（2001年）确认新西兰仅应其请求行事。名义起始：1965年（1965年8月4日起与新西兰自由联系之自治）。总理马克·布朗'
                 '（2020年起，2026年8月连任）。')
    fit(COK, f'{RULE}: Cook Islands from 1973')
note(NIU, 1, 'Niue as a self-governing state in free association with New Zealand from 19 October 1974, constituted after the Kirk–Henry '
             'letters had settled that New Zealand acts in its external affairs on the associated state\'s behalf (agency, I2 v1.22 T1, '
             'S62); full treaty-making capacity recognised by the UN Secretariat (1994). Prime Minister Dalton Tagelagi since 2020 '
             '(re-elected May 2026).',
     '纽埃，自1974年10月19日起为与新西兰自由联系之自治国家；成立时柯克—亨利换文已确立新西兰代联系国处理对外事务（代理，I2 v1.22 T1，S62）；'
     '联合国秘书处承认其完全缔约能力（1994年）。总理道尔顿·塔格拉吉（2020年起，2026年5月连任）。')
swap(ISL, 1, [('Denmark conducted its foreign affairs on its behalf and guarded its fisheries, which goes to the 2.14 I2 review with the '
               'dominions.',
               'Denmark administered its foreign affairs on its behalf (Act of Union art. 7: treaties did not bind Iceland without its '
               'consent, and Iceland could send its own envoys; first embassy 1920) and guarded its fisheries: agency, not a loss of '
               'sovereignty (I2 v1.22 T1, S62).'),
              ('丹麦代其处理外交并护卫渔区，此点与自治领一并列入2.14之I2复核。',
               '丹麦代其处理外交（联合法第7条：条约未经冰岛同意不约束冰岛，冰岛可自派使节；1920年设首个使馆）并护卫渔区：属代理，非丧失主权'
               '（I2 v1.22 T1，S62）。')])

# ---- D5 occupation-era states ------------------------------------------------------------------------------------------------
if OCCUPATION == 'end':
    span(FRG, start=1955,
         note_en='Federal Republic of Germany from the Paris Agreements (in force 5 May 1955), which ended the Occupation Statute and '
                 'the Allied High Commission (I2 v1.22 T2, S62, as Japan 1952). Nominal start: 1949 (Basic Law, 23 May 1949, in the three '
                 'western zones; under the Occupation Statute the High Commission reserved foreign affairs (a foreign ministry only from '
                 '1951) and could veto legislation). The Allies kept rights over Berlin and Germany as a whole until the Two Plus Four '
                 'Treaty (1991). The accession of the GDR (3 October 1990) enlarged the same state (§3.2).',
         note_zh='德意志联邦共和国，自巴黎协定生效（1955年5月5日）、占领法规与盟国高级委员会终止起（I2 v1.22 T2，S62，同日本1952年）。名义起始：1949年'
                 '（1949年5月23日于西方三占区施行基本法；依占领法规高级委员会保留外交权（1951年始设外交部）并可否决立法）。盟国对柏林及整个德国之权利'
                 '保留至“二加四条约”（1991年）。民主德国加入（1990年10月3日）为同一国家之扩大（§3.2）。')
    fit(FRG, f'{RULE}: FRG from 1955')
    span(GDR, start=1954,
         note_en='German Democratic Republic from the Soviet declaration of 25 March 1954, which recognised it as free to decide its '
                 'internal and external affairs and left the Soviet High Commissioner only security and four-power functions (I2 v1.22 '
                 'T2, S62); the treaty of 20 September 1955 completed it. Nominal start: 1949 (founded on 7 October 1949 in the Soviet '
                 'occupation zone, under the Soviet Control Commission). The SED\'s leading role was written into the constitution in '
                 '1968 and deleted on 1 December 1989; the last ten months (free elections of 18 March 1990, de Maizière government) are '
                 'a final phase (v1.20). Ends 1990: acceded to the Federal Republic (3 October 1990).',
         note_zh='德意志民主共和国，自苏联1954年3月25日声明起：声明承认其可自主决定内政外交，苏联高级专员仅保留安全与四国事务职能（I2 v1.22 T2，S62）；'
                 '1955年9月20日条约予以完成。名义起始：1949年（1949年10月7日于苏占区成立，受苏联管制委员会管辖）。1968年宪法写入统一社会党领导地位，'
                 '1989年12月1日删除；最后十个月（1990年3月18日自由选举、德梅齐埃政府）为末阶段（v1.20）。1990年终：加入联邦德国（1990年10月3日）。')
    fit(GDR, f'{RULE}: GDR from 1954')
    span(AUT2, start=1955,
         note_en='Republic of Austria (Second Republic) from the Austrian State Treaty (in force 27 July 1955), which ended the four-power '
                 'occupation and the Allied Council (I2 v1.22 T2, S62). Nominal start: 1945 (declaration of independence by Renner\'s '
                 'provisional government, 27 April 1945; the 1920/1929 constitution restored; under the control agreements of 1945 and '
                 '1946 the Allied Council could block its laws). Historiography counts a new republic (§3.3 criterion 4).',
         note_zh='奥地利共和国（第二共和国），自《奥地利国家条约》生效（1955年7月27日）、四国占领与盟国委员会终止起（I2 v1.22 T2，S62）。名义起始：1945年'
                 '（伦纳临时政府1945年4月27日独立宣言；恢复1920/1929年宪法；依1945、1946年管制协定盟国委员会可阻止其法律）。史学视为新共和国'
                 '（§3.3第4条）。')
    fix_stub(AUT2)
    fit(AUT2, f'{RULE}: Austria from 1955')
    lineage_note('L0042', 'The German Empire (from the North German Confederation, 1867), the German Reich of the Weimar Republic and Nazi '
                          'Germany (1918), and the Federal Republic (1955; Basic Law 1949). The Holy Roman Empire, Prussia and the GDR (a '
                          'parallel state, 1954–1990) are outside.',
                 '德意志帝国（源自1867年北德意志邦联）、魏玛共和国与纳粹德国时期之德意志国（1918年）及联邦德国（1955年；1949年基本法）。神圣罗马帝国、'
                 '普鲁士及民主德国（1954—1990年并立之国）不在此统绪内。')
    lineage_note('L0043', 'The Archduchy of Austria and Austrian Empire (1453), Austria-Hungary (1867), the First Republic (1918) and the '
                          'Second Republic (1955; proclaimed 1945).',
                 '奥地利大公国与奥地利帝国（1453年）、奥匈帝国（1867年）、第一共和国（1918年）与第二共和国（1955年；1945年宣布）。')

# ---- D6 Napoleonic and Russian-protected clients (T3) ----------------------------------------------------------------------
T3 = ('I2 v1.22 T3 (S62): ', 'I2 v1.22 T3（S62）：')
if NAPOLEON == 't3':
    for pid, en, zh in (
            (LIG, 'Ligurian Republic (1797–1805): constitution and government installed by France (Convention of Mombello, 1797)',
             '利古里亚共和国（1797—1805年）：宪法与政府由法国扶立（1797年蒙贝洛协定）'),
            (HEL, 'Helvetic Republic (1798–1803): constitution imposed by France after its invasion; governments changed by '
                  'French-backed coups (1800–1802); it collapsed when French troops left (1802)',
             '海尔维第共和国（1798—1803年）：法国入侵后强加宪法；政府由法国支持之政变更替（1800—1802年）；法军撤离（1802年）即崩溃'),
            (VAL, 'Valais (Rhodanic) Republic (1802–1810): detached from the Helvetic Republic by Napoleon to secure the Simplon road, '
                  'under a French resident; annexed at will (1810)',
             '瓦莱（罗讷）共和国（1802—1810年）：拿破仑为控制辛普朗大道将其自海尔维第共和国分出，设法国驻扎官；1810年任意吞并'),
            (ETR, 'Kingdom of Etruria (1801–1807): Louis of Bourbon-Parma installed by the Treaty of Aranjuez (France and Spain); '
                  'annexed by France (1807)',
             '伊特鲁里亚王国（1801—1807年）：依阿兰胡埃斯条约（法、西）扶立波旁-帕尔马之路易；1807年为法国吞并'),
            (HOL, 'Kingdom of Holland (1806–1810): Louis Bonaparte installed as king by his brother; annexed when he resisted (1810)',
             '荷兰王国（1806—1810年）：拿破仑立其弟路易·波拿巴为王；路易抗命后于1810年被吞并'),
            (JOS, 'Kingdom of the Spains and the Indies (1808–1813): Joseph Bonaparte installed after the Bayonne abdications and held '
                  'up by French armies; Bourbon Spain continues through these years',
             '西班牙及印度群岛王国（1808—1813年）：巴约讷退位后扶立约瑟夫·波拿巴，赖法军维持；波旁西班牙于此期间延续'),
            (NAP, 'Kingdom of Naples (1806–1815): Joseph Bonaparte, then Joachim Murat, installed by Napoleon after the French conquest',
             '那不勒斯王国（1806—1815年）：法国征服后拿破仑先后立约瑟夫·波拿巴与若阿基姆·缪拉为王'),
            (WAR, 'Duchy of Warsaw (1807–1813): created at Tilsit with a constitution granted by Napoleon and the King of Saxony '
                  'chosen by him as duke; a French resident',
             '华沙公国（1807—1813年）：蒂尔西特和约所建，宪法由拿破仑颁授，公爵由其选定之萨克森国王出任；设法国驻扎官'),
            (SEP, 'Septinsular Republic (1800–1807): an Ottoman tributary under Russian protection and garrisons, its constitution of '
                  '1803 drafted under Russian supervision',
             '七岛共和国（1800—1807年）：奥斯曼纳贡国，受俄国保护并驻军，1803年宪法在俄国监督下起草')):
        d.remove_polity(pid, source=W, reason_en=T3[0] + en, reason_zh=T3[1] + zh)
    # Saxony–Warsaw union (U0037) loses its second member
    u = next(r for r in d.t['unions'] if r['union_id'] == 'U0037')
    for r in [r for r in d.t['union_members'] if r['union_id'] == 'U0037']:
        d._note('delete_row', 'U0037', f'union_members: {json.dumps(r, ensure_ascii=False)} (union removed with the Duchy of Warsaw)', W)
        d.t['union_members'].remove(r)
    d._note('delete_row', 'U0037', f'unions: {json.dumps(u, ensure_ascii=False)} (the Duchy of Warsaw is excluded, {RULE})', W)
    d.t['unions'].remove(u)
    d._touch('unions', 'union_members')

    span(BAT, end=1798,
         note_en='Proclaimed in the Batavian Revolution (19 January 1795) with the French army; the Treaty of The Hague (1795) bound it to '
                 'France and to pay for a French occupying army, but its own National Assembly (1796) governed and drafted a constitution. '
                 'Ends 1798: the coup of 22 January 1798, backed by the French envoy Delacroix and French troops, installed a radical '
                 'government and the constitution of 1798, and the counter-coup of 12 June 1798 had French consent; from then on its '
                 'governments and constitutions (1801 with General Augereau, 1805 Schimmelpenninck imposed by Napoleon) were installed by '
                 'France (I2 v1.22 T3, S62). Nominally continued as the Batavian Republic and Commonwealth until 1806, then the Kingdom '
                 'of Holland under Louis Bonaparte (1806–1810) and annexation to France (1810). Its collective executives are not entered '
                 'as rulers (A.3).',
         note_zh='巴达维亚革命（1795年1月19日）中在法军支持下成立；海牙条约（1795年）使其从属法国并负担法国驻军，但由本国国民议会（1796年）执政并起草宪法。'
                 '1798年终：1798年1月22日政变得法国使节德拉克鲁瓦与法军支持，扶立激进政府并施行1798年宪法，6月12日反政变亦经法国同意；此后其政府与宪法'
                 '（1801年借奥热罗将军，1805年拿破仑强立斯希梅尔彭宁克）皆由法国扶立（I2 v1.22 T3，S62）。名义上作为巴达维亚共和国与联邦延续至1806年，'
                 '继为路易·波拿巴之荷兰王国（1806—1810年），1810年并入法国。其集体执政机构不录为统治者（A.3）。')
    fit(BAT, f'{RULE}: Batavian Republic to 1798')
    relation(BAT, NLD, 'succeeded_by', note_en='across the French period (1798–1813)', note_zh='跨法国统治时期（1798—1813年）')
    lineage_note('L0051', 'The Dutch Republic (1581–1795), the Batavian Republic (1795–1798) and the Kingdom of the Netherlands (1813).',
                 '荷兰共和国（1581—1795年）、巴达维亚共和国（1795—1798年）与荷兰王国（1813年）。')
    span(ITR, start=1802,
         note_en='Italian Republic, from the Consulta of Lyon (January 1802), which gave the republic a new constitution with Napoleon as '
                 'president and Francesco Melzi d\'Eril as vice-president: a head of state shared with France under the republic\'s own '
                 'institutions (personal union, §3.2 v1.15; I2 v1.22 T3, S62). Nominal start: 1797 (Cisalpine Republic, created by '
                 'Napoleon from the Cispadane and Transpadane republics; its councils and directors were appointed and purged by the '
                 'French (1797–1798), and the Austro-Russian occupation of 1799–1800 interrupted it). Ends when Napoleon took the title '
                 'King of Italy (March 1805, R1).',
         note_zh='意大利共和国，自里昂协商会议（1802年1月）起：授共和国新宪法，拿破仑任总统、弗朗切斯科·梅尔齐·戴里尔任副总统，元首与法国共有而保有本国机构'
                 '（共主，§3.2 v1.15；I2 v1.22 T3，S62）。名义起始：1797年（奇萨尔皮纳共和国，拿破仑以奇斯帕达纳与特兰斯帕达纳共和国合建；其议会与督政官'
                 '由法国任命并清洗（1797—1798年），1799—1800年奥俄占领中断之）。1805年3月拿破仑称意大利国王而止（R1）。')
    fix_stub(ITR)
    fit(ITR, f'{RULE}: Italian Republic from 1802')
    swap(ITK, 1, [('Whether client states of this kind meet I2 is a 2.14 item',
                   'Kept under I2 v1.22 T3 (S62): Napoleon himself was king, a head shared with France over the kingdom\'s own '
                   'government, army and laws (personal union).'),
                  ('此类附庸国是否合乎I2留待2.14', '依I2 v1.22 T3保留（S62）：拿破仑本人为王，与法国共有元首而王国保有本国政府、军队与法律（共主）。')])
    swap(SWM, 1, [('a French client state, reviewed under I2 at 2.14.',
                   'Napoleon imposed the Act once as "Mediator" and bound the confederation by alliance and troop quotas, but the cantons '
                   'chose their own governments: kept under I2 v1.22 T3 (S62).'),
                  ('为法国附庸国，于2.14依I2复核。', '拿破仑以“调停者”身份一次性强加该法，并以同盟与兵额约束邦联，但各州自选政府：依I2 v1.22 T3保留（S62）。')])
    relation(OSC, SWM, 'succeeded_by', note_en='across the Helvetic Republic (1798–1803), a French client excluded under I2 T3',
             note_zh='跨海尔维第共和国（1798—1803年），法国附庸国，依I2 T3不计入')
    swap(OSC, 1, [('the Helvetic Republic was proclaimed.', 'the Helvetic Republic was proclaimed (a French client, not counted: I2 v1.22 '
                   'T3, S62).'),
                  ('海尔维第共和国成立。', '海尔维第共和国成立（法国附庸国，不计入：I2 v1.22 T3，S62）。')])
    lineage_note('L0050', 'The Old Swiss Confederacy (1291–1798), the Swiss Confederation of the Mediation and Restoration (1803–1848) '
                          'and the federal state (1848); the Helvetic Republic (1798–1803) was a French client (I2 T3).',
                 '旧瑞士邦联（1291—1798年）、调停与复辟时期之瑞士邦联（1803—1848年）及联邦国家（1848年）；海尔维第共和国（1798—1803年）为法国附庸国'
                 '（I2 T3）。')
    swap(FRE, 1, [('the Napoleonic client states are reviewed under I2 at 2.14.',
                   'of its client states only those with their own institutions under a head shared with France or chosen by themselves '
                   'are counted (Italian Republic 1802, Kingdom of Italy, Swiss Mediation, the Rhine Confederation members); those whose '
                   'rulers or governments Napoleon installed are not (I2 v1.22 T3, S62).'),
                  ('拿破仑附庸国于2.14依I2复核。', '其附庸国中，仅保有本国机构且元首与法国共有或自选者计入（1802年意大利共和国、意大利王国、调停时期瑞士、'
                   '莱茵邦联诸邦）；统治者或政府由拿破仑扶立者不计（I2 v1.22 T3，S62）。')])
    swap(ESP_F, 1, [('as Joseph Bonaparte\'s Spain was of Bourbon Spain.', 'held up by its own forces, unlike Joseph Bonaparte\'s '
                     'French-installed kingdom (1808–1813), which is not counted (I2 v1.22 T3).'),
                    ('如约瑟夫·波拿巴之西班牙之于波旁西班牙。', '依靠本国武力维持，与法国扶立之约瑟夫·波拿巴王国（1808—1813年，依I2 v1.22 T3不计入）不同。')])

# ---- D7 Second Mexican Empire ------------------------------------------------------------------------------------------------
if MEXICO == 'remove':
    d.remove_polity(MEX2, source=W,
                    reason_en=T3[0] + 'Second Mexican Empire (1863–1867): Maximilian of Habsburg, an outsider, installed through an Assembly '
                              'of Notables convened under French occupation; it depended on French troops and money (Convention of '
                              'Miramar) and collapsed when they left',
                    reason_zh=T3[1] + '墨西哥第二帝国（1863—1867年）：法国占领下召集之显贵会议拥立外来之哈布斯堡家族马克西米利安；依赖法国军队与资金'
                              '（米拉马尔协定），法军撤离即崩溃')
    swap(MEX, 1, [('the Second Mexican Empire is a separate polity.',
                   'the Second Mexican Empire (1863–1867), with Maximilian installed under French occupation, is not counted (I2 v1.22 '
                   'T3, S62).'),
                  ('墨西哥第二帝国另立。', '法国占领下扶立马克西米利安之墨西哥第二帝国（1863—1867年）不计入（I2 v1.22 T3，S62）。')])
    lineage_note('L0056', 'Independent Mexico: the First Empire and the republic', '独立后之墨西哥：第一帝国与共和国')

# ---- D8 Afghanistan 1879–1919 ------------------------------------------------------------------------------------------------
if AFGHAN == 'gap':
    d.add_gap(AFG, last_year=1879, resume_year=1919, source=W,
              reason_en='Treaty of Gandamak (26 May 1879) to the Treaty of Rawalpindi (8 August 1919): Britain conducted Afghanistan\'s '
                        'foreign relations (I2 v1.22 T1); dependency gap (internal self-government kept)',
              note_en='After a dependency gap (1879–1919: by the Treaty of Gandamak (26 May 1879), confirmed by Abdur Rahman Khan (1880), '
                      'the amir conducted his relations with foreign states "in accordance with the advice and wishes of the British '
                      'Government" in return for a subsidy; Britain dealt with Russia over the borders (Panjdeh 1885, Pamir agreement '
                      '1895) and fixed the Durand Line (1893), while the amirs governed at home; I2 v1.22 T1, §3.3a v1.9, S62), Amanullah '
                      'Khan repudiated the treaty and after the Third Anglo-Afghan War the Treaty of Rawalpindi (8 August 1919) recognised '
                      'full independence. The same Barakzai house (§3.3a). Amanullah took the title of king (1926; v1.7); the Saqqawist '
                      'interlude of 1929 (nine months) is shorter than a year and not a gap; Nadir Shah\'s Musahiban line is a branch of '
                      'the Barakzai house (§3.2).',
              note_zh='经依附中断（1879—1919年：依《甘达马克条约》（1879年5月26日，1880年阿卜杜拉赫曼汗确认），埃米尔对外关系“依英国政府之建议与意愿”'
                      '处理以换取津贴；英国就边界与俄国交涉（1885年彭狄、1895年帕米尔协定）并划定杜兰线（1893年），埃米尔仍治理内政；I2 v1.22 T1，'
                      '§3.3a v1.9，S62）后，阿马努拉汗废除该约，第三次英阿战争后《拉瓦尔品第条约》（1919年8月8日）承认完全独立。同一巴拉克扎伊王室'
                      '（§3.3a）。阿马努拉于1926年改称国王（v1.7）；1929年萨卡维政权仅九个月，不足一年，不计为中断；纳迪尔沙之穆萨希班系为巴拉克扎伊'
                      '王室支系（§3.2）。')
    note(AFG, 2, 'After a gap (1839–1842: British occupation; Shah Shuja installed at Kabul (First Anglo-Afghan War)), Barakzai rule '
                 'restored after the British withdrawal (Akbar Khan 1842, Dost Mohammad 1843); same house (§3.3). Ends 1879: the Treaty '
                 'of Gandamak gave Britain control of Afghanistan\'s foreign relations (I2 v1.22 T1, S62).',
         '经中断（1839—1842年：英国占领；沙·舒贾被立于喀布尔（第一次英阿战争））后，英军撤离后巴拉克扎伊统治恢复（1842年阿克巴尔汗，1843年多斯特·'
         '穆罕默德）；同一王室（§3.3）。1879年止：《甘达马克条约》使英国掌控阿富汗外交（I2 v1.22 T1，S62）。')
    stub = next(p for p in d.phases(AFG) if p['start'] == '1879' and p['end'] == '1879')
    d.absorb_phase(stub['phase_id'], source=W, reason='one-year remainder before the dependency gap (S62)')
    fit(AFG, f'{RULE}: Afghan dependency gap 1879–1919', delete={rid(AFG, 'Mohammad Musa Khan'), rid(AFG, 'Habibullah Khan')}, split=True)

# ---- D9 Bhutan 1910–1971 -----------------------------------------------------------------------------------------------------
if BHUTAN == 'gap':
    note(BTN, 1, 'Kingdom of Bhutan from the election of Ugyen Wangchuck as hereditary Druk Gyalpo (17 December 1907). Ends 1910: by the '
                 'Treaty of Punakha (8 January 1910) Bhutan agreed "to be guided by the advice of the British Government in regard to '
                 'its external relations", while Britain undertook not to interfere in its internal administration (I2 v1.22 T1, S62; '
                 'reverses S21).',
         '不丹王国，自乌颜·旺楚克被推举为世袭龙王（1907年12月17日）起。1910年止：依《普那卡条约》（1910年1月8日），不丹同意“在对外关系上接受英国政府之'
         '指导”，英方承诺不干涉其内政（I2 v1.22 T1，S62；改变S21之判断）。')
    d.add_gap(BTN, last_year=1910, resume_year=1971, source=W,
              reason_en='Treaty of Punakha (1910) and Indo-Bhutan Treaty (1949): external relations guided by Britain, then India (I2 v1.22 '
                        'T1); dependency gap (internal self-government kept)',
              note_en='After a dependency gap (1910–1971: external relations under British "advice" by the Treaty of Punakha (1910), '
                      'then Indian "advice" by article 2 of the Indo-Bhutan Treaty (8 August 1949), while the Wangchuck kings governed at '
                      'home; I2 v1.22 T1, §3.3a v1.9, S62), Bhutan became a member of the United Nations (21 September 1971) and conducted '
                      'its own foreign relations (recognition of Bangladesh, December 1971). The same house and title (§3.3a). The advice '
                      'clause was replaced by the treaty of 2007; the constitution of 2008 (parliamentary democracy) is a phase (v1.4).',
              note_zh='经依附中断（1910—1971年：依《普那卡条约》（1910年）对外关系受英国“指导”，继依《印不条约》第2条（1949年8月8日）受印度“指导”，'
                      '旺楚克诸王仍治理内政；I2 v1.22 T1，§3.3a v1.9，S62）后，不丹加入联合国（1971年9月21日）并自主处理外交（1971年12月承认孟加拉国）。'
                      '同一王室与君号（§3.3a）。指导条款为2007年条约所取代；2008年宪法（议会民主）为阶段（v1.4）。')
    fit(BTN, f'{RULE}: Bhutan dependency gap 1910–1971', split=True)

# ---- D10 South African Republic 1881–1884 ----------------------------------------------------------------------------------
if ZAR == 1884:
    span(ZAR_, 2, start=1884,
         note_en='After a gap (1877–1884: British annexation as the Transvaal Colony (1877–1881), then the "Transvaal State" under the '
                 'Pretoria Convention (1881), self-governing under British suzerainty with its foreign relations conducted by Britain and '
                 'a British Resident (I2 v1.22 T1, S62)), the London Convention (27 February 1884) restored the name South African '
                 'Republic and its own foreign relations, subject only to a British veto on treaties with states other than the Orange '
                 'Free State (article IV; a limit, not control). The same republic and Volksraad that the Boers had proclaimed restored '
                 '(December 1880) and defended in the First Boer War (§3.3: seven years). British forces took Pretoria (1900) and annexed '
                 'it, but the government fought on in the field until the Treaty of Vereeniging (1902)',
         note_zh='经中断（1877—1884年：被英国吞并为德兰士瓦殖民地（1877—1881年），继依《比勒陀利亚协定》（1881年）为"德兰士瓦国"，在英国宗主权下自治，'
                 '外交由英国主持并设英国驻扎官（I2 v1.22 T1，S62））后，《伦敦协定》（1884年2月27日）恢复南非共和国之名及自主外交，仅与奥兰治自由邦以外'
                 '国家所订条约须经英国批准（第4条；属限制，非控制）。为布尔人宣布恢复（1880年12月）并于第一次布尔战争中捍卫之同一共和国与人民议会'
                 '（§3.3：七年）。1900年英军取比勒陀利亚并宣布吞并，然政府在野战中坚持至《弗里尼欣和约》（1902年）')
    fit(ZAR_, f'{RULE}: South African Republic from 1884')

# ---- D11 Monaco --------------------------------------------------------------------------------------------------------------
if MONACO == 1861:
    span(MCO, start=1861,
         note_en='Principality of Monaco from the Franco-Monegasque Treaty (2 February 1861), by which France recognised its sovereignty '
                 'and Monaco ceded Menton and Roquebrune, after the Sardinian protectorate ended (1860). Nominal start: 1297 (Grimaldi '
                 'seizure of Monaco; protectorate of Spain 1524–1641 and France 1641–1793; annexed by France 1793; restored to Honoré IV '
                 'by the Treaty of Paris, 1814; protectorate of the Kingdom of Sardinia 1815–1860 under the Treaty of Stupinigi (1817), '
                 'with a Sardinian garrison; I2 v1.22 T1, S62). The treaty of 17 July 1918 bound Monaco to exercise its sovereignty in '
                 'conformity with French interests and to agree its international relations and succession with France beforehand: a '
                 'veto over acts Monaco itself took, a limit and not control (I2 v1.22 T1); it was replaced by the treaty of 24 October '
                 '2002. UN member since 1993.',
         note_zh='摩纳哥亲王国，自法摩条约（1861年2月2日）起：撒丁保护（1860年）结束后，法国承认其主权，摩纳哥割让芒通与罗克布吕讷。名义起始：1297年'
                 '（格里马尔迪家族夺取摩纳哥；1524—1641年为西班牙、1641—1793年为法国保护国；1793年为法国吞并；1814年巴黎条约归还奥诺雷四世；1815—1860年'
                 '依斯图皮尼吉条约（1817年）为撒丁王国保护国并由其驻军；I2 v1.22 T1，S62）。1918年7月17日条约规定摩纳哥行使主权须符合法国利益，其国际关系'
                 '与继承须事先与法国协商：属对摩纳哥自身行为之否决，为限制而非控制（I2 v1.22 T1）；2002年10月24日条约取而代之。1993年起为联合国会员国。')
    fix_stub(MCO)
    fit(MCO, f'{RULE}: Monaco from 1861')

# ---- D12 Americas ----------------------------------------------------------------------------------------------------------------
if HAITI == 'gap':
    ph = d.phases(HTI)
    occ = next(p for p in ph if p['start'] == '1915')
    pre = next(p for p in ph if p['end'] == '1914')
    post = next(p for p in ph if p['start'] == '1935')
    d._note('delete_row', occ['phase_id'], f'phases: {json.dumps(occ, ensure_ascii=False)} (US occupation becomes a gap, {RULE})', W)
    d.t['phases'].remove(occ); d._drop_scope(occ['phase_id'], 'phase inside the new gap')
    d.set_phase(pre['phase_id'], end='1915', source=W, reason='to the US occupation (S62)')
    d.set_phase(post['phase_id'], start='1934', source=W, reason='from the end of the US occupation (S62)')
    d.add_gap(HTI, last_year=1915, resume_year=1934, source=W,
              reason_en='US occupation (28 July 1915 – 15 August 1934): US treaty officials with binding authority, legislature '
                        'dissolved 1917–1929 (I2 v1.22 T2); not a dependency gap (§3.3a v1.9)',
              note_en='After a gap (1915–1934: US occupation from 28 July 1915: under the treaty of 1915 American officials controlled the '
                      'customs, finances and gendarmerie with binding authority, the legislature was dissolved in 1917 and a constitution '
                      'drafted under US supervision adopted by plebiscite (1918); presidents were chosen under US control (Dartiguenave, '
                      'Borno, Roy); I2 v1.22 T2, S62; not a dependency gap, since the administration was American, §3.3a v1.9), the '
                      'republic resumed with the legislature elected in 1930 and the withdrawal of the last US Marines (15 August 1934): '
                      'the same republic after 19 years, never re-founded (§3.3; the order in force carried on into Vincent\'s constitution '
                      'of 1935). The Duvalier presidency for life (1957–1986) is a phase (v1.9). No elected president since the '
                      'assassination of Jovenel Moïse (2021): Prime Minister Ariel Henry, the Transitional Presidential Council (2024–2026) '
                      'and, from 7 February 2026, Prime Minister Alix Didier Fils-Aimé as sole executive.',
              note_zh='经中断（1915—1934年：1915年7月28日起美国占领；依1915年条约美国官员以有约束力之权限掌控海关、财政与宪兵，议会于1917年被解散，在美国'
                      '主导下起草之宪法经公投通过（1918年）；总统在美国控制下产生（达蒂格纳夫、博尔诺、鲁瓦）；I2 v1.22 T2，S62；行政实由美方掌握，故非依附'
                      '中断，§3.3a v1.9）后，1930年选出议会、末批美国海军陆战队撤离（1934年8月15日），共和国恢复：19年后之同一共和国，未经重建（§3.3；'
                      '现行秩序延续至文森特1935年宪法）。杜瓦利埃终身总统时期（1957—1986年）为阶段（v1.9）。若弗内尔·莫伊兹遇刺（2021年）后无民选总统：'
                      '先后由总理阿里埃尔·亨利、过渡总统委员会（2024—2026年）执政，2026年2月7日起总理阿利克斯·迪迪埃·菲斯-埃梅独掌行政权。')
    note(HTI, 2, 'After a gap (1849–1859: Faustin Soulouque\'s Second Empire of Haiti), the republic was re-established by Fabre Geffrard '
                 'and the constitution of 1846 put back in force (1859; §3.3). Ends 1915 (second span): US Marines landed on 28 July 1915 '
                 'after the killing of President Vilbrun Guillaume Sam, and the occupation took control of the government (I2 v1.22 T2, '
                 'S62).',
         '经中断（1849—1859年：福斯坦·苏鲁克之海地第二帝国）后，法布尔·热弗拉尔重建共和国，恢复1846年宪法（1859年；§3.3）。1915年止（第二段）：总统'
         '维尔布兰·纪尧姆·萨姆遇害后美国海军陆战队于1915年7月28日登陆，占领当局控制政府（I2 v1.22 T2，S62）。')
    fit(HTI, f'{RULE}: Haiti gap 1915–1934', delete={rid(HTI, 'Philippe Sudré Dartiguenave')}, split=True)
swap(CUB, 2, [('whether the republic meets I2 before then is part of the 2.14 item on client and protected states in the Americas.',
               'a limit, not control, so the republic meets I2 apart from the 1906–1909 gap, when the intervention replaced the government '
               '(I2 v1.22 T1–T2, S62).'),
              ('此前共和国是否符合I2列入2.14美洲附庸与保护国条目。', '属限制而非控制，故除干预取代政府之1906—1909年中断外，共和国符合I2（I2 v1.22 T1—T2，S62）。')])
swap(PAN, 1, [('whether this protectorate clause fails I2 is checked at 2.14 together with Cuba\'s Platt Amendment (B4).',
               'an intervention right, a limit and not control (I2 v1.22 T2, S62).'),
              ('此保护条款是否违反I2留待2.14与古巴《普拉特修正案》（B4）一并检查。', '属干预权，为限制而非控制（I2 v1.22 T2，S62）。')])
swap(NIC, 1, [('national governments continued, so no gap)', 'national governments continued and no foreign authority held supreme power '
               'over them, so no gap, I2 v1.22 T2, S62)'),
              ('本国政府延续，故无中断）', '本国政府延续，外国未掌最高权力，故无中断，I2 v1.22 T2，S62）')])
swap(VEN, 1, [('(US influence over the government is noted for the 2.14 I2 review).',
               '(installed by the Supreme Court and the National Assembly; the United States recognised her government in March 2026 '
               'and has strong influence over it, but holds no treaty control or occupation authority: a phase under I2 v1.22, S62, '
               'to be re-checked yearly).'),
              ('（美国对政府之影响记入2.14 I2复核）。', '（由最高法院与国民议会授权；美国于2026年3月承认其政府并具强大影响，但无条约控制或占领当局：依I2 v1.22'
               '为阶段，S62，每年复核）。')])

# ---- D13 Bosnia and Herzegovina ----------------------------------------------------------------------------------------------
swap(BIH, 1, [('The High Representative\'s powers to impose laws and dismiss officials (from 1997) are recorded here; the I1 question '
               'they raise goes to 2.14',
               'The High Representative\'s powers to impose laws and dismiss officials (Bonn powers, from 1997) belong to an '
               'internationally mandated authority enforcing the peace settlement in a state that conducts its own foreign relations '
               '(UN member since 1992), so they do not fail I2 (I2 v1.22 T2 exception, S62; disputed, as Kosovo 2008–2012)'),
              ('高级代表自1997年起可强制立法、罢免官员，记录于此；其所涉I1问题留待2.14',
               '高级代表自1997年起可强制立法、罢免官员（波恩权力），属在自主处理外交（1992年起为联合国会员国）之国家执行和平协定之国际授权机构，故不违反I2'
               '（I2 v1.22 T2例外，S62；有争议，同科索沃2008—2012年）')])

d.save()
print('S62 done; polities:', len(d.t['polities']), 'lineages:', len(d.t['lineages']), 'unions:', len(d.t['unions']),
      'rulers:', len(d.t['rulers']), 'relations:', len(d.t['relations']), 'spans:', len(d.t['spans']))
