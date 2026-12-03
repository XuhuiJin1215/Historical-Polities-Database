"""S369 — Stage 3 close session C3: the C2 rules applied (S368 D1–D8 all a, Xuhui 2026-12-02: "All a").
Standards v1.68 and rubric v2.2 are written in the same session (docs/standards.md, docs/standards-history.md, docs/rating-rubric.md,
scripts/build.py STANDARDS_VERSION and RUBRIC_VERSION); this script changes the data.

S368 outcomes applied here:
  D1 a  one test for the semi-presidential subtype, the constitution's dismissal test (Shugart & Carey 1992): France 1959– and Mongolia
        1990–2020 become premier-presidential (prime ministers added); every semi-presidential row names its subtype in its note.
  D2 a  president-parliamentary rows lose their prime ministers: Weimar 1919–1933, Portugal 1976–1982, Croatia 1991–2000, Armenia
        1991–2005, Georgia 2004–2013; subtype changes cut phases (Portugal 1982, Armenia 2005, Georgia 2013).
  D3 a  presidential republics list the president only (A.3): Yemen 1994–2022, Artsakh, Georgia 1991–1992 and 1995–2004, Azerbaijan
        1991–1993, South Ossetia, Abkhazia (Zambia 1990–1991 left).
  D4 a  the own-succession test for hereditary governors: the Zirids from 972 (X1207 and A0649 retired); Debdou tested and added;
        Chefchaouen tested and kept i1; the Maghrawa of Fez, the Dulafids and the Mukramids re-worded to the test.
  D5 a  the Tahirids (P00331) removed: they fail the second mark (holders served the caliph elsewhere; Khurasan's revenue remitted).
  D6 a  insurgent and proclaimed governments re-checked under the v1.57 I3 note: the First Philippine Republic ends 1899, Kenesary's
        khanate 1846; Glyndŵr's Wales and the Gagauz Republic kept with notes; the 56 records entered before S243 cite the note.
  D7 a, D8 a: rubric v2.2 (docs), the calibration plan (roadmap). No data here.

New calls of this session (W11: the script carries the a outcomes; see notes/sessions/2026-12-02-S369-C3.md):
  D1  Taiwan 1987–1997: 'a' gov.rep.parliamentary (president elected by the National Assembly to 1996, premier with the Legislative Yuan's
      consent and responsible to it, to the amendments of July 1997), the premiers Lee Huan, Hau Pei-tsun and Lien Chan added, phase cut
      1997 | 'b' semi-presidential (premier-presidential) 1987–1997, the same three rows.
  D2  Sri Lanka: 'a' premier-presidential 2015–2020 (the 19th Amendment, art. 46(2): no presidential dismissal; the 20th Amendment of
      October 2020 restored it): Wickremesinghe and Mahinda Rajapaksa added, phases cut at 2015 and 2020; after 2020 president-
      parliamentary as stored (the 21st Amendment of 2022 left unsettled) | 'b' president-parliamentary throughout (no change).
  D3  Prime-minister rows straddling a subtype or type change (Balsemão 1981–1983, Margaryan 2000–2007, Saeed 2018–2024): 'a' kept whole
      with a note | 'b' clipped to the years the type lists them.
  D4  Georgia's 2012 boundary: 'a' moved to 2013 (the amendments of March 2013 ended the president's power to dismiss the government) |
      'b' a short phase 2012–2013 (+1 phase).
  D5  Debdou: 'a' passes the own-succession test and is added (1430–1563, two phases, five emirs) | 'b' stays i1 (X1220).
  D6  Chefchaouen: 'a' fails the second mark (Ali ibn Rashid represented the Wattasid sultan in the north; his son Ibrahim was the
      Wattasid vizier at Fez); X1221 kept i1 with the reason re-worded | 'b' added 1471–1561.
  D7  First Philippine Republic: 'a' ends 1899 (army dispersed into guerrilla commands, 13 November 1899; Nominal end: 1901) | 'b' 1901 kept.
  D8  Kenesary's khanate: 'a' ends 1846 (driven out of the Middle Zhuz lands; a war band in Semirechye; Nominal end: 1847) | 'b' 1847 kept.
  D9  Glyndŵr's Wales: 'a' kept 1401–1409 (English garrisons only in besieged castles and boroughs: a frontier, not dual power) |
      'b' start 1403 (the south joined; −2 years).
  D10 Gagauz Republic: 'a' kept; the notes state that its proclamation as a union republic separate from the Moldavian SSR (1990) is a state
      proclamation, unlike the autonomies X0762, X0181, X0619, X0555 | 'b' removed (−1 polity).
  D11 Weimar 1919: 'a' Scheidemann's ministry (February–June 1919, before the constitution) goes with the other chancellors | 'b' kept.
Run from the repo root:  python changes/S369_C3_rules.py   then  python scripts/validate.py
"""
import csv, os, sys, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data
from nominal_labels import check as nl_check

d = Data('.', session='S369')
DATE = '2026-12-02'
W = 'enwiki'
TAG = ('C3 (S369): ', 'C3（S369）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'

# ------------------------------------------------------------------ sources (2026-12-02)
S = dict(
    SEMIW=('enwiki_semi_presidential_c3', 'English Wikipedia, "Weimar Constitution", "Constitution of Croatia", "Constitution of Portugal", '
           '"Constitution of Armenia", "Constitution of Georgia (country)", "Constitution of Finland", "Premier of the Republic of China", '
           '"2018 Sri Lankan constitutional crisis", "Twentieth Amendment to the Constitution of Sri Lanka", "Prime Minister of Sri Lanka", '
           '"Semi-presidential republic" (built-in browser, through the API, S369)', 'https://en.wikipedia.org/wiki/Semi-presidential_republic',
           'Weimar: the president "appointed and removed the chancellor"; "The constitution allowed the president to dismiss the chancellor even if '
           'he retained the confidence of the Reichstag". Croatia (amendments of 2000): the president "could also no longer appoint and dismiss the '
           'Prime Minister". Portugal (1982 revision): "restricting presidential ability to dismiss the government". Armenia: "According to the '
           'November 2005 Constitution, the president of the Republic appoints the prime minister based on the distribution of the seats in the '
           'National Assembly". Georgia: the 2004 amendments "strengthening the powers of the president to dismiss parliament and creating the post '
           'of prime minister". Taiwan: "the power of the Legislative Council to confirm the president\'s choice of premier was removed". Sri Lanka '
           '2018: Wickremesinghe "could not constitutionally be removed by the president".'),
    SEMIX=('semi_presidential_independent_c3', 'Independent sources on the dismissal clauses (2026-12-02, read through search extracts): '
           'CACI Analyst, 11 February 2004 (Georgia: the amendments "gave the President the right to dissolve Parliament ... and to dismiss the '
           'Cabinet of Ministers"); Jamestown Foundation, Eurasia Daily Monitor, March 2013 (Georgia: "the president will have no right to dismiss '
           'the government without parliament\'s consent"); Business Standard / PTI, 29 October 2018 and Daily FT, 19 April 2018 (Sri Lanka: '
           '"Under the 19th Amendment adopted in 2015, the president no longer has the power to remove the prime minister at his discretion"); '
           'Verité Research, January 2021 (Sri Lanka: "Under the 20A, the president has the power to unilaterally remove the prime minister"); '
           'Scandinavian Political Studies 4 (1969) (Finland: the Cabinet "made dependent on the confidence of Parliament (§36)"); Shugart and '
           'Carey, Presidents and Assemblies (1992), and Roper\'s list of premier-presidential regimes (Finland, France, Portugal after 1982)',
           'https://www.cacianalyst.org/publications/analytical-articles/item/8750-analytical-articles-caci-analyst-2004-2-11-art-8750.html',
           'Search extracts as quoted; the constitutional texts themselves were not read in full.'),
    FRW=('enwiki_france_pm_c3', 'English Wikipedia, "List of prime ministers of France" (the Fifth Republic table; built-in browser, through '
         'the API, S369)', 'https://en.wikipedia.org/wiki/List_of_prime_ministers_of_France',
         'Debré "8 January 1959 | 14 April 1962" ... Bayrou "13 December 2024 | 9 September 2025"; Lecornu "9 September 2025 | 6 October 2025" '
         '(Lecornu I) and "10 October 2025 | Incumbent" (Lecornu II).'),
    MNW=('enwiki_mongolia_pm_c3', 'English Wikipedia, "Prime Minister of Mongolia" and the articles of the prime ministers (built-in browser, '
         'through the API; Chinese names from Wikidata, S369)', 'https://en.wikipedia.org/wiki/Prime_Minister_of_Mongolia', ''),
    WSMN=('worldstatesmen_mongolia_c3', 'B. Cahoon, WorldStatesmen.org, "Mongolia" (Mongolia.htm: the chairmen of the Council of Ministers '
          'and the prime ministers), read 2026-12-02 (S369)', 'https://www.worldstatesmen.org/Mongolia.htm',
          '"21 Mar 1990 - 11 Sep 1990 Sharavyn Gungaadorj"; "Prime ministers 11 Sep 1990 - 21 Jul 1992 Dashiyn Byambasüren" ... "7 Jul 2016 - '
          '4 Oct 2017 Jargaltulgyn Erdenebat"; acting holders Tuyaa (8 days), Ulaan (7), Altankhuyag (1) and Terbishdagva (16) under a month.'),
    WSTW=('worldstatesmen_taiwan_c3', 'B. Cahoon, WorldStatesmen.org, "Taiwan" (the presidents of the Executive Yuan), read 2026-12-02 (S369)',
          'https://www.worldstatesmen.org/Taiwan.html',
          '"1 Jun 1989 - 1 Jun 1990 Lee Huan"; "1 Jun 1990 - 27 Feb 1993 Hau Pei-tsun"; "27 Feb 1993 - 1 Sep 1997 Lien Chan"; "1 Sep 1997 - '
          '20 May 2000 Siew Wan-chang".'),
    WSLK=('worldstatesmen_sri_lanka_c3', 'B. Cahoon, WorldStatesmen.org, "Sri Lanka" (the prime ministers), read 2026-12-02 (S369)',
          'https://www.worldstatesmen.org/Sri_Lanka.html',
          '"9 Jan 2015 - 26 Oct 2018 Ranil Wickremesinghe (3rd time) (continues in opposition)"; "26 Oct 2018 - 16 Dec 2018 Mahinda Rajapaksa '
          '(2nd time) (suspended from 3 Dec 2018)"; "16 Dec 2018 - 21 Nov 2019 Ranil Wickremesinghe (4th time)"; "21 Nov 2019 - 12 May 2022 '
          'Mahinda Rajapaksa (3rd time)".'),
    DBW=('enwiki_debdou_c3', 'English Wikipedia, "Principality of Debdou" (infobox and list of emirs, after Nehlil 1911 and Cour 1920), '
         '"Debdou", "Chefchaouen", "Ali ibn Rashid al-Alami", "Wattasid dynasty" (built-in browser, through the API, S369)',
         'https://en.wikipedia.org/wiki/Principality_of_Debdou',
         '"an autonomous hereditary viceroyalty that existed in eastern Morocco from 1430 to 1563"; "first established in 1430 as a governorate '
         'of Morocco"; "became fully autonomous when Muhammad ibn Ahmed was appointed Viceroy of Debdou by the Wattasid Sultan"; emirs Musa ibn '
         'Hammu 1430–1460, Ahmad ibn Musa 1460–1485, Muhammad ibn Ahmad 1485–1515, Muhammad II 1515–1550, Ammar 1550–1563; "In 1563, the Saadi '
         'Sultan Abdallah al-Ghalib overthrew the Ouartajin".'),
    DBX=('el_briga_debdou_c3', 'C. El Briga, "Debdou", Encyclopédie berbère 15 (1995), pp. 2254–2255 (OpenEdition, read in the built-in '
         'browser, S369)', 'https://doi.org/10.4000/encyclopedieberbere.2230',
         '"les Beni Ourtajjin de Debdou profitent à leur tour de la faiblesse des Wattasides ... pour se constituer en principauté indépendante qui, '
         'un moment, s\'étendit jusqu\'aux abords de Taza. Cet embryon d\'État ne disparut qu\'au milieu du xvie siècle, lorsque le second '
         'souverain saadide, Al Ghalib, imposa un gouverneur à Debdou".'),
    CHX=('chefchaouen_sources_c3', 'Chefchaouen: Africana (University of Kansas) on Sayyida al-Hurra ("ben Rashid and Al-Mandri represented '
         'the Wattasid king in the North"); Archnet "Mulay \'Ali ibn Rashid" (read through search extracts, S369)',
         'https://archnet.org/authorities/2883', ''),
    ZRW=('enwiki_zirids_c3', 'English Wikipedia, "Buluggin ibn Ziri", "Al-Mansur ibn Buluggin", "Badis ibn al-Mansur" (built-in browser, through '
         'the API, S369)', 'https://en.wikipedia.org/wiki/Buluggin_ibn_Ziri',
         'Buluggin "the first leader (r. 972–984) of the Sanhaja Berber dynasty of Zirids, serving as viceroy of Ifriqiya under the Fatimid '
         'Caliphs, and founding a dynasty"; al-Mansur "(r. 984–995)": "The vassal relationship to the Fatimids became increasingly loose"; Badis '
         '"third ruler of the Zirids in Ifriqiya from 996 to 1016"; "his right to rule was challenged by his great-uncle Zawi ibn Ziri".'),
    I3W=('enwiki_insurgent_recheck_c3', 'English Wikipedia, "First Philippine Republic", "Emilio Aguinaldo", "Philippine–American War", '
         '"Kenesary Qasymuly", "Kenesary\'s Rebellion", "Kamal Blockade", "Glyndŵr Rising", "Owain Glyndŵr", "Gagauz Republic" (built-in '
         'browser, through the API, S369)', 'https://en.wikipedia.org/wiki/First_Philippine_Republic',
         'Aguinaldo "had decided in a November 13 conference in Bayambang to disperse his army and begin guerrilla war"; "In 1846, under pressure '
         'from the Russians, Kenesary Khan was forced to leave the territory of the Middle Zhuz"; Glyndŵr: "In 1408 they seized Aberystwyth '
         'Castle, followed by Harlech Castle in February 1409, effectively ending Owain\'s territorial rule"; Gagauz: "The Gagauz Republic never '
         'declared itself formally independent".'),
    I3X=('kazakhstan_encyclopedia_kenesary_c3', 'Kazakhstan National Encyclopedia, vol. 3, "Kenessary Kassymov" (Kazinform, read through a '
         'search extract, S369)', 'https://www.inform.kz/en/kenessary-kassymov_a2191564',
         '"In 1846 Russian troops and Kazakh sultans who had accepted colonizer\'s policy drove him out of the lands belonging to the Small and '
         'Middle Zhuzs"; "Kenessary settled in the areas of the Senior Zhuz on the border with Kirgiz lands".'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(x for x in a if x).split(';')))
WSFR = 'worldstatesmen_france'

# ------------------------------------------------------------------ helpers
GOV = 'government_type'
SEMI, PRES, PARL = 'gov.rep.semi_presidential', 'gov.rep.presidential', 'gov.rep.parliamentary'
PPEN = ' Premier-presidential under the dismissal test (the president cannot dismiss the prime minister; A.3: president + head of government; C3, S368 D1 a).'
PPZH = '依罢免标准为总理—总统制（总统不能罢免总理；A.3：总统与政府首脑；C3，S368 D1 a）。'
PREN = ' President-parliamentary under the dismissal test (the president can dismiss the prime minister; A.3: president only; C3, S368 D1 a).'
PRZH = '依罢免标准为总统—议会制（总统可罢免总理；A.3：仅录总统；C3，S368 D1 a）。'


def attr(pid, value, start):
    return next(r for r in d.attributes(pid, GOV) if r['value_id'] == value and r['start'] == str(start))


def gov_note(pid, value, start, add_en, add_zh, src, end=None, replace=False):
    r = attr(pid, value, start)
    ben, bzh = r['note_en'].rstrip(), r['note_zh'].rstrip()
    if ben and not ben.endswith(('.', ')')):
        ben += '.'
    elif ben.endswith(')') and not ben.endswith('.)'):
        ben += '.'
    if bzh and not bzh.endswith('。'):
        bzh += '。'
    en = add_en.strip() if replace else (ben + ' ' + add_en.strip())
    zh = add_zh if replace else (bzh + add_zh)
    kw = {'note_en': en, 'note_zh': zh, 'source': X2(r['source'], src)}
    if end is not None:
        kw['end'] = str(end)
    d.set_attribute(pid, GOV, value, '', str(start), reason='C3 (S369): subtype under the dismissal test', **{k: v for k, v in kw.items() if k != 'source'},
                    source=kw['source'])


def drop(rid, why_en):
    d.delete_ruler(rid, reason=TAG[0] + why_en, source=W)


RCOLS = None


def grades_of(scope):
    r = next(x for x in d.t['ratings'] if x['scope_id'] == scope)
    keep = {k: v for k, v in r.items() if k not in ('scope_id', 'dur', 'area', 'pop', 'method', 'rubric_version', 'prompt_version', 'rated_on')}
    return keep, r


def rerate(scope, src_scope=None, note_en=None, note_zh=None, fresh=False):
    """Copy the qualitative grades of src_scope (default: the phase itself) onto scope; Duration, Area and Population are recomputed."""
    keep, r = grades_of(src_scope or scope)
    if note_en is not None:
        keep['note_en'], keep['note_zh'] = note_en, note_zh
    d.set_rating(scope, source=W, rubric_version=r['rubric_version'] or '2.1', prompt_version=r['prompt_version'] or 'rating-v1',
                 method=r['method'] or 'ai_assisted', rated_on=DATE if fresh else r['rated_on'], **keep)


def measure_like(new, old, **over):
    m = dict(next(x for x in d.t['measures'] if x['scope_id'] == old))
    m.pop('scope_id')
    m.update(over)
    d.set_measure(new, source=W, reason='C3 (S369): new phase', **m)


def phase_dicts(pid):
    return [dict(p) for p in sorted(d.phases(pid), key=lambda p: int(p['start']))]


def P(s, e, en, zh, nen, nzh):
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


def keepP(p):
    return {k: p[k] for k in ('start', 'end', 'name_en', 'name_zh', 'note_en', 'note_zh')}


def add_pm(pid, en, zh, s, e, src, cert, note_en, note_zh, title='title.prime_minister', sp='exact', ep='exact', **kw):
    return d.add_ruler(pid, role='head_of_government', title_id=title, name_en=en, name_zh=zh, start=s, end=e, source=src,
                       start_precision=sp, end_precision=ep if e != '' else '', certainty=cert, note_en=note_en, note_zh=note_zh,
                       reason='C3 (S369), S368 D1 a: premier-presidential under the dismissal test', **kw)


def note_ruler(rid, add_en, add_zh):
    r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    d.rename_ruler(rid, source=W, note_en=(r['note_en'].rstrip() + ' ' + add_en).strip(), note_zh=(r['note_zh'].rstrip() + add_zh),
                   reason='C3 (S369)')



def attr_start(pid, attribute, value, role, old, new, src, **fields):
    """Move an attribute row's start (its key column; set_attribute cannot take `start` as a field)."""
    r = d._attr_row(pid, attribute, value, role, str(old))
    r['start'] = str(new)
    d._touch('polity_attributes')
    d._note('set_attribute', pid, f'{d.label(pid)}: {attribute} {value} {role}: start {old} -> {new} (C3, S369)', src)
    if fields:
        d.set_attribute(pid, attribute, value, role, str(new), source=src, reason='C3 (S369)', **fields)


def span_note(pid, en, zh, src, **kw):
    s = next(x for x in d.spans(pid) if x['span_no'] == '1')
    bad = nl_check(en, zh)
    assert not bad, (pid, bad)
    d.set_span(pid, 1, source=X2(s['source'], src), note_en=en, note_zh=zh, **kw)


# =================================================================== D1–D3 (S368): semi-presidential subtypes and presidential rows
# ------------------------------------------------------------------ France 1959– (S368 D1 a): premier-presidential, 26 prime ministers
FRA = 'P01157'
FR_SRC = X2(W, FRW, WSFR, SEMIX)
for en, zh, s, e, dates in [
        ('Michel Debré', '米歇尔·德勃雷', 1959, 1962, '8 January 1959 – 14 April 1962'),
        ('Georges Pompidou', '乔治·蓬皮杜', 1962, 1968, '14 April 1962 – 10 July 1968 (four governments)'),
        ('Maurice Couve de Murville', '莫里斯·顾夫·德姆维尔', 1968, 1969, '10 July 1968 – 20 June 1969'),
        ('Jacques Chaban-Delmas', '雅克·沙邦-戴尔马', 1969, 1972, '20 June 1969 – 5 July 1972'),
        ('Pierre Messmer', '皮埃尔·梅斯梅尔', 1972, 1974, '5 July 1972 – 27 May 1974'),
        ('Jacques Chirac', '雅克·希拉克', 1974, 1976, '27 May 1974 – 25 August 1976 (first time)'),
        ('Raymond Barre', '雷蒙·巴尔', 1976, 1981, '25 August 1976 – 21 May 1981'),
        ('Pierre Mauroy', '皮埃尔·莫鲁瓦', 1981, 1984, '21 May 1981 – 17 July 1984'),
        ('Laurent Fabius', '洛朗·法比尤斯', 1984, 1986, '17 July 1984 – 20 March 1986'),
        ('Michel Rocard', '米歇尔·罗卡尔', 1988, 1991, '10 May 1988 – 15 May 1991'),
        ('Édith Cresson', '埃迪特·克勒松', 1991, 1992, '15 May 1991 – 2 April 1992'),
        ('Pierre Bérégovoy', '皮埃尔·贝雷戈瓦', 1992, 1993, '2 April 1992 – 29 March 1993'),
        ('Alain Juppé', '阿兰·朱佩', 1995, 1997, '17 May 1995 – 2 June 1997'),
        ('Jean-Pierre Raffarin', '让-皮埃尔·拉法兰', 2002, 2005, '6 May 2002 – 31 May 2005'),
        ('Dominique de Villepin', '多米尼克·德维尔潘', 2005, 2007, '31 May 2005 – 17 May 2007'),
        ('François Fillon', '弗朗索瓦·菲永', 2007, 2012, '17 May 2007 – 15 May 2012'),
        ('Jean-Marc Ayrault', '让-马克·埃罗', 2012, 2014, '15 May 2012 – 31 March 2014'),
        ('Manuel Valls', '曼努埃尔·瓦尔斯', 2014, 2016, '31 March 2014 – 6 December 2016'),
        ('Bernard Cazeneuve', '贝尔纳·卡泽纳夫', 2016, 2017, '6 December 2016 – 15 May 2017'),
        ('Édouard Philippe', '爱德华·菲利普', 2017, 2020, '15 May 2017 – 3 July 2020'),
        ('Jean Castex', '让·卡斯泰', 2020, 2022, '3 July 2020 – 16 May 2022'),
        ('Élisabeth Borne', '伊丽莎白·博尔内', 2022, 2024, '16 May 2022 – 9 January 2024'),
        ('Gabriel Attal', '加布里埃尔·阿塔尔', 2024, 2024, '9 January – 5 September 2024'),
        ('Michel Barnier', '米歇尔·巴尼耶', 2024, 2024, '5 September – 13 December 2024'),
        ('François Bayrou', '弗朗索瓦·贝鲁', 2024, 2025, '13 December 2024 – 9 September 2025 (WorldStatesmen: 10 September)'),
        ('Sébastien Lecornu', '塞巴斯蒂安·勒科尔尼', 2025, '', 'from 9 September 2025 (WorldStatesmen: 10 September); resigned 6 October and '
         'reappointed 10 October 2025 (one row; in office in December 2026)')]:
    zd = (dates.replace(' – ', '至').replace('first time', '第一次').replace('four governments', '四届政府'))
    add_pm(FRA, en, zh, s, e, FR_SRC, CT, f'enwiki "List of prime ministers of France"; WorldStatesmen "France": {dates}',
           f'英文维基“法国总理列表”；WorldStatesmen“法国”：{zd}')
gov_note(FRA, SEMI, 1958,
         'Semi-presidential republic under the constitution of 1958 (president elected by universal suffrage from 1965). Premier-presidential under '
         'the dismissal test: by art. 8 the president ends the prime minister\'s functions only on the government\'s resignation, and the government '
         'answers to the National Assembly (art. 49–50); A.3: president + head of government. The practice reading of v1.45 (president only under '
         'a presidential majority; S249 D2 a) is withdrawn (C3, S368 D1 a)',
         '依1958年宪法之半总统共和制（1965年起总统由普选产生）。依罢免标准为总理—总统制：依第8条，总统仅于政府辞职时终止总理职务，政府对国民议会负责（第49—50条）；'
         'A.3：总统与政府首脑。v1.45之实践读法（总统拥有多数时仅录总统；S249 D2 a）撤回（C3，S368 D1 a）', FR_SRC, replace=True)
sp = next(x for x in d.spans(FRA) if x['span_no'] == '1')
old_en = ('semi-presidential: president only while the president has a majority (A.3, president-parliamentary), the prime minister also during '
          'the cohabitations of 1986–1988, 1993–1995 and 1997–2002 (S249 D2 a).')
old_zh = '半总统制：总统拥有多数时仅录总统（A.3，总统—议会制），1986—1988年、1993—1995年与1997—2002年之左右共治期间并录总理（S249 D2 a）。'
assert old_en in sp['note_en'] and old_zh in sp['note_zh']
span_note(FRA, sp['note_en'].replace(old_en, 'semi-presidential, premier-presidential under the dismissal test (art. 8): president and prime '
                                     'minister listed throughout (C3, S368 D1 a; the cohabitation reading of S249 D2 a withdrawn).'),
          sp['note_zh'].replace(old_zh, '半总统制，依罢免标准（第8条）为总理—总统制：总统与总理全程并录（C3，S368 D1 a；S249 D2 a之共治读法撤回）。'), FR_SRC)

# ------------------------------------------------------------------ Mongolia 1990–2020 (S368 D1 a): premier-presidential, 15 rows
MNG = 'P01329'
MN_SRC = X2(W, MNW, WSMN, 'worldstatesmen')
add_pm(MNG, 'Sharavyn Gungaadorj', '沙拉布·贡嘎道尔吉', 1990, 1990, MN_SRC, PB,
       'Chairman of the Council of Ministers, 21 March – 11 September 1990 (WorldStatesmen); in office when the amendments of May 1990 created '
       'the presidency; also listed under the Mongolian People\'s Republic (P01092)',
       '部长会议主席，1990年3月21日至9月11日（WorldStatesmen）；1990年5月修宪设总统时在任；亦列于蒙古人民共和国（P01092）',
       title='title.chairman_of_the_council_of_ministers')
for en, zh, s, e, dates in [
        ('Dashiin Byambasüren', '达希·宾巴苏伦', 1990, 1992, '11 September 1990 – 21 July 1992'),
        ('Puntsagiin Jasrai', '彭查格·扎斯莱', 1992, 1996, '21 July 1992 – 19 July 1996'),
        ('Mendsaikhany Enkhsaikhan', '门德赛汗·恩赫赛汗', 1996, 1998, '19 July 1996 – 23 April 1998'),
        ('Tsakhiagiin Elbegdorj', '查希亚·额勒贝格道尔吉', 1998, 1998, '23 April – 9 December 1998 (first time)'),
        ('Janlavyn Narantsatsralt', '姜拉布·纳兰查茨拉勒特', 1998, 1999, '9 December 1998 – 22 July 1999'),
        ('Rinchinnyamyn Amarjargal', '林钦尼亚木·阿玛尔扎尔嘎勒', 1999, 2000, '30 July 1999 – 26 July 2000 (Nyam-Osoryn Tuyaa acting for eight days before him)'),
        ('Nambaryn Enkhbayar', '那木巴尔·恩赫巴亚尔', 2000, 2004, '26 July 2000 – 13 August 2004'),
        ('Tsakhiagiin Elbegdorj', '查希亚·额勒贝格道尔吉', 2004, 2006, '20 August 2004 – 25 January 2006 (second time)'),
        ('Miyeegombyn Enkhbold', '米耶贡布·恩赫包勒德', 2006, 2007, '25 January 2006 – 22 November 2007'),
        ('Sanjiin Bayar', '桑吉·巴亚尔', 2007, 2009, '22 November 2007 – 28 October 2009'),
        ('Sükhbaataryn Batbold', '苏赫巴托尔·巴特包勒德', 2009, 2012, '29 October 2009 – 9 August 2012'),
        ('Norovyn Altankhuyag', '诺罗布·阿勒坦呼亚格', 2012, 2014, '9 August 2012 – 5 November 2014'),
        ('Chimediin Saikhanbileg', '其米德·赛汗比勒格', 2014, 2016, '21 November 2014 – 7 July 2016 (Dendeviin Terbishdagva acting for 16 days before him)'),
        ('Jargaltulgyn Erdenebat', '扎尔格勒图勒嘎·额尔登巴特', 2016, 2017, '7 July 2016 – 4 October 2017')]:
    zd = (dates.replace(' – ', '至').replace('first time', '第一次').replace('second time', '第二次')
          .replace('Nyam-Osoryn Tuyaa acting for eight days before him', '此前尼亚木奥索尔·图雅代理八日')
          .replace('Dendeviin Terbishdagva acting for 16 days before him', '此前登德布·特尔比什达格瓦代理十六日'))
    add_pm(MNG, en, zh, s, e, MN_SRC, PB, f'enwiki "Prime Minister of Mongolia"; WorldStatesmen "Mongolia": {dates}',
           f'英文维基“蒙古国总理”；WorldStatesmen“蒙古”：{zd}')
gov_note(MNG, SEMI, 1990, ' Premier-presidential under the dismissal test: the State Great Khural appoints the prime minister on the president\'s '
         'proposal and the president cannot dismiss him (1992 constitution; constitutionnet: "premier-presidential"); A.3: president + head of '
         'government (C3, S368 D1 a).',
         '依罢免标准为总理—总统制：国家大呼拉尔依总统提名任命总理，总统不能罢免之（1992年宪法；constitutionnet：“总理—总统制”）；A.3：总统与政府首脑（C3，S368 D1 a）。',
         MN_SRC)

# ------------------------------------------------------------------ Finland 1919–2000: kept premier-presidential, clause confirmed
gov_note('P01069', SEMI, 1919, PPEN.replace('(the president cannot dismiss', '(§36 of the Form of Government of 1919: the ministers must '
                                            'enjoy the confidence of Parliament; Shugart & Carey; the president cannot dismiss', 1),
         '依罢免标准为总理—总统制（1919年《政府组织法》第36条：阁员须获议会信任；舒加特与凯里；总统不能罢免总理；A.3：总统与政府首脑；C3，S368 D1 a）。',
         SEMIX)

# ------------------------------------------------------------------ Weimar 1919–1933 (S368 D2 a; S369 D11 a): 14 chancellors removed
GER = 'P01073'
for rid in ('R030400', 'R030401', 'R030402', 'R030403', 'R030404', 'R030405', 'R030406', 'R030407', 'R030408', 'R030409', 'R030410',
            'R030411', 'R030412', 'R030413'):
    drop(rid, 'S368 D2 a: president-parliamentary (Weimar art. 53: the president appoints and dismisses the chancellor): president only (A.3)')
gov_note(GER, SEMI, 1918, PREN.replace('(the president can dismiss the prime minister;', '(art. 53: the president appointed and dismissed the '
                                       'chancellor, who also needed the Reichstag\'s confidence (art. 54); the chancellors of 1919–1933, from '
                                       'Scheidemann\'s ministry before the constitution, are not listed;', 1),
         '依罢免标准为总统—议会制（第53条：总统任免总理，总理亦须获国会信任（第54条）；1919—1933年诸总理，自宪法前之谢德曼内阁起，不予列录；A.3：仅录总统；C3，S368 D1 a）。',
         SEMIW)

# ------------------------------------------------------------------ Croatia 1991–2000 (S368 D2 a): 5 prime ministers removed
for rid in ('R023019', 'R023020', 'R023022', 'R023023', 'R023024'):
    drop(rid, 'S368 D2 a: president-parliamentary (constitution of 1990: the president appointed and dismissed the prime minister): president only')
gov_note('P01313', SEMI, 1991, PREN.replace('(the president can dismiss the prime minister;', '(constitution of 1990: the president appointed '
                                            'and dismissed the prime minister, until the amendments of November 2000; Manolić to Mateša not listed;', 1),
         '依罢免标准为总统—议会制（1990年宪法：总统任免总理，至2000年11月修宪；马诺利奇至马泰沙不予列录；A.3：仅录总统；C3，S368 D1 a）。', SEMIW)

# ------------------------------------------------------------------ Portugal 1976–1982 / 1982– (S368 D2 a): 6 removed, phase cut 1982
POR = 'P01059'
for rid in ('R032935', 'R032936', 'R032937', 'R032938', 'R032939', 'R032940'):
    drop(rid, 'S368 D2 a: president-parliamentary to the revision of 1982 (the original text let the president dismiss the government): president only')
note_ruler('R032941', 'Listed whole: in office (from 9 January 1981) when the revision of 1982 made the subtype premier-presidential (S369 D3 a).',
           '整行列录：1982年修宪使亚型变为总理—总统制时在任（1981年1月9日起；S369 D3 a）。')
gov_note(POR, SEMI, 1976, PREN.replace('(the president can dismiss the prime minister;', '(the original text of 1976: the government answered to '
                                       'the president and the Assembly and could be dismissed by the president; Soares to Freitas do Amaral not listed;', 1),
         '依罢免标准为总统—议会制（1976年原文：政府对总统与议会负责，总统可罢免之；苏亚雷斯至弗雷塔斯·杜阿马拉尔不予列录；A.3：仅录总统；C3，S368 D1 a）。',
         SEMIW, end=1982)
d.add_attribute(POR, GOV, SEMI, source=X2(W, SEMIW, 'enwiki_portugal_b22'), start=1982, end='', certainty=CT,
                note_en='The constitution as revised in 1982 (in force 30 October 1982): the Council of the Revolution abolished and the president\'s '
                        'power to dismiss the government restricted to safeguarding the regular functioning of institutions.' + PPEN,
                note_zh='1982年修订之宪法（1982年10月30日生效）：废除革命委员会，总统罢免政府之权限于保障机构正常运作。' + PPZH)
ph = phase_dicts(POR)
new = []
for p in ph:
    if p['phase_id'] == 'P01059-09':
        new += [P(1976, 1982, 'The constitution of 1976 and the Council of the Revolution', '1976年宪法与革命委员会',
                  'Short phase: a mandatory boundary (Ph2 a: the semi-presidential subtype changed in 1982). From the constitution of 1976 (Ph2 a): '
                  'Eanes\'s presidency, Soares\'s governments and the presidential cabinets of Nobre da Costa, Mota Pinto and Pintasilgo, the IMF '
                  'programme of 1978, Sá Carneiro\'s death (1980), until the revision of 1982.',
                  '短阶段：强制分界（Ph2 a：1982年半总统制亚型变更）。自1976年宪法（Ph2 a）起：埃亚内斯任总统，苏亚雷斯政府与诺布雷·达科斯塔、莫塔·平托、平塔西尔戈之总统内阁，'
                  '1978年国际货币基金组织计划，萨·卡内罗遇难（1980年），至1982年修宪止。'),
                P(1982, 1986, 'The revised constitution', '修订后之宪法',
                  'Short phase: a mandatory boundary (Ph2 a). From the revision of 1982, which abolished the Council of the Revolution and restricted '
                  'the president\'s power to dismiss the government: Balsemão and Soares\'s central bloc, the IMF programme of 1983, until accession '
                  'to the European Communities (1986).',
                  '短阶段：强制分界（Ph2 a）。自1982年修宪（废除革命委员会，限制总统罢免政府之权）起：巴尔塞芒与苏亚雷斯之中央集团政府，1983年国际货币基金组织计划，'
                  '至加入欧洲共同体（1986年）止。')]
    else:
        new.append(keepP(p))
POR_G = grades_of('P01059-09')
ids = d.rephase(POR, new, source=X2(W, SEMIW, 'enwiki_portugal_b22'), reason='C3 (S369): the subtype change of 1982 (S368 D2 a)')
assert 'P01059-09' not in ids

# ------------------------------------------------------------------ Armenia 1991–2005 / 2005–2018 (S368 D2 a): 9 removed, phase cut 2005
ARM = 'P01310'
for rid in ('R029327', 'R029328', 'R029329', 'R029330', 'R029331', 'R029332', 'R029333', 'R029334', 'R029335'):
    drop(rid, 'S368 D2 a: president-parliamentary to the amendments of 2005 (the president appointed and dismissed the prime minister): president only')
note_ruler('R029336', 'Listed whole: in office when the amendments of November 2005 made the subtype premier-presidential (S369 D3 a).',
           '整行列录：2005年11月修宪使亚型变为总理—总统制时在任（S369 D3 a）。')
gov_note(ARM, SEMI, 1991, PREN.replace('(the president can dismiss the prime minister;', '(the constitution of 1995 and the interim order before '
                                       'it: the president appointed and dismissed the prime minister; Manukyan to Aram Sargsyan not listed;', 1),
         '依罢免标准为总统—议会制（1995年宪法及此前之过渡体制：总统任免总理；马努基扬至阿拉姆·萨尔基相不予列录；A.3：仅录总统；C3，S368 D1 a）。', SEMIW, end=2005)
d.add_attribute(ARM, GOV, SEMI, source=X2(W, SEMIW), start=2005, end=2018, certainty=PB,
                note_en='The constitution as amended by the referendum of 27 November 2005: the president appoints the prime minister on the '
                        'distribution of seats in the National Assembly, and the government answers to it.' + PPEN,
                note_zh='依2005年11月27日公投修订之宪法：总统依国民议会席次分布任命总理，政府对议会负责。' + PPZH)
ph = phase_dicts(ARM)
new = []
for p in ph:
    if p['phase_id'] == 'P01310-04':
        new += [P(1998, 2005, 'Kocharyan\'s presidency', '科恰良之总统任期',
                  'Short phase: a mandatory boundary (Ph2 a: the semi-presidential subtype changed in 2005). From Kocharyan\'s accession (1998): the '
                  'parliament shooting (27 October 1999), double-digit growth, until the constitutional referendum of November 2005.',
                  '短阶段：强制分界（Ph2 a：2005年半总统制亚型变更）。自科恰良继任（1998年）起：议会枪击案（1999年10月27日），两位数增长，至2005年11月修宪公投止。'),
                P(2005, 2008, 'Kocharyan\'s second term after the amendments', '修宪后之科恰良第二任期',
                  'Short phase: a mandatory boundary (Ph2 a). From the amendments of November 2005, which tied the prime minister to the National '
                  'Assembly: Margaryan\'s and Serzh Sargsyan\'s governments, the building boom, until the end of Kocharyan\'s second term (April 2008).',
                  '短阶段：强制分界（Ph2 a）。自2005年11月修宪（总理系于国民议会）起：马尔加良与谢尔日·萨尔基相政府，建筑业繁荣，至科恰良第二任期结束（2008年4月）止。')]
    else:
        new.append(keepP(p))
ids = d.rephase(ARM, new, source=X2(W, SEMIW), reason='C3 (S369): the subtype change of 2005 (S368 D2 a)')

# ------------------------------------------------------------------ Georgia (S368 D2 a, D3 a; S369 D4 a)
GEO = 'P01306'
for rid in ('R022941', 'R022943', 'R022945', 'R022946', 'R022948', 'R022949', 'R022950'):
    drop(rid, 'S368 D2 a: president-parliamentary 2004–2013 (the president could dismiss the government): president only')
for rid in ('R022928', 'R022930'):
    drop(rid, 'S368 D3 a: presidential republic 1991–1992 (A.3: president only)')
for rid in ('R022934', 'R022936', 'R022937', 'R022938', 'R022940'):
    drop(rid, 'S368 D3 a: presidential republic 1995–2004 with a State Minister (A.3: president only)')
gov_note(GEO, PRES, 1991, ' A.3: president only; the chairmen of the Council of Ministers of 1991 (Sigua, Gugushvili) are not listed (C3, S368 D3 a).',
         'A.3：仅录总统；1991年部长会议主席（西古阿、古古什维利）不予列录（C3，S368 D3 a）。', W)
gov_note(GEO, PRES, 1995, ' A.3: president only; the State Ministers (Lekishvili to Zhvania) are not listed (C3, S368 D3 a).',
         'A.3：仅录总统；国务部长（列基什维利至日瓦尼亚）不予列录（C3，S368 D3 a）。', W)
gov_note(GEO, SEMI, 2004, PREN.replace('(the president can dismiss the prime minister;', '(the amendments of 6 February 2004 gave the president '
                                       'the right to dismiss the cabinet; the prime ministers Zhvania to Ivanishvili are not listed;', 1),
         '依罢免标准为总统—议会制（2004年2月6日修宪授总统罢免内阁之权；日瓦尼亚至伊万尼什维利诸总理不予列录；A.3：仅录总统；C3，S368 D1 a）。',
         X2(SEMIW, SEMIX), end=2013)
d.add_attribute(GEO, GOV, SEMI, source=X2(W, SEMIW, SEMIX), start=2013, end=2018, certainty=PB,
                note_en='The amendments of March 2013 took away the president\'s right to dismiss the government without parliament\'s consent, and the '
                        'amendments of 2010 came fully into force after the presidential election of October 2013.' + PPEN,
                note_zh='2013年3月修宪取消总统未经议会同意罢免政府之权，2010年修正案于2013年10月总统选举后全面生效。' + PPZH)
ph = phase_dicts(GEO)
new = []
for p in ph:
    if p['phase_id'] == 'P01306-02':
        new.append(P(2004, 2013, 'Saakashvili\'s reforms', '萨卡什维利之改革',
                     'From Saakashvili\'s inauguration (25 January 2004) and the amended constitution: the Adjara crisis, the police and '
                     'anti-corruption reforms, the war with Russia (August 2008), Georgian Dream\'s victory in the election of October 2012 and the '
                     'cohabitation with Ivanishvili\'s government, until the amendments of March 2013 (a change of semi-presidential subtype, Ph2 a; '
                     'S369 D4 a).',
                     '自萨卡什维利就职（2004年1月25日）与修宪起：阿扎尔危机，警察与反腐改革，对俄战争（2008年8月），格鲁吉亚梦想党赢得2012年10月选举及与伊万尼什维利政府之共治，'
                     '至2013年3月修宪（半总统制亚型变更，Ph2 a；S369 D4 a）止。'))
    elif p['phase_id'] == 'P01306-06':
        new.append(P(2013, 2018, 'Georgian Dream\'s first years', '格鲁吉亚梦想党执政初期',
                     'Short phase: a mandatory boundary (Ph2 a). From the amendments of March 2013 that ended the president\'s power to dismiss the '
                     'government: Margvelashvili\'s presidency (November 2013), the EU association agreement (2014), until the parliamentary system '
                     'took effect (16 December 2018).',
                     '短阶段：强制分界（Ph2 a）。自2013年3月修宪（终止总统罢免政府之权）起：马尔格韦拉什维利任总统（2013年11月），欧盟联系国协定（2014年），至议会制生效（2018年12月16日）止。'))
    else:
        new.append(keepP(p))
ids = d.rephase(GEO, new, source=X2(W, SEMIW, SEMIX), reason='C3 (S369) D4 a: the boundary at the subtype change of 2013')
assert 'P01306-02' in ids and 'P01306-06' in ids

# ------------------------------------------------------------------ Taiwan (S368 §1 to read; S369 D1 a)
TWN = 'P01139'
TW_SRC = X2(W, SEMIW, WSTW, 'worldstatesmen')
r = attr(TWN, SEMI, 1987)
d.set_attribute(TWN, GOV, SEMI, '', '1987', source=TW_SRC, reason='C3 (S369) D1 a', value_id=PARL, end='1997', certainty=PB,
                note_en='Democratic republic from the lifting of martial law (1987) under the constitution of 1947 and the Additional Articles (1991): '
                        'the president elected by the National Assembly until the first direct election (March 1996), the premier appointed with the '
                        'Legislative Yuan\'s consent and answerable to it, until the amendments of July 1997 (C3, S369 D1 a: parliamentary in form; '
                        'the president\'s weight came from the chairmanship of the Kuomintang). A.3: head of state + head of government.',
                note_zh='自解除戒严（1987年）起依1947年宪法与《宪法增修条文》（1991年）之民主共和国：总统由国民大会选出至首次直选（1996年3月），行政院长经立法院同意任命并对其负责，'
                        '至1997年7月修宪（C3，S369 D1 a：形式上为议会制；总统之分量出自国民党主席之职）。A.3：国家元首与政府首脑。')
d.add_attribute(TWN, GOV, SEMI, source=TW_SRC, start=1997, end='', certainty=CT,
                note_en='The Additional Articles as amended in July 1997: the directly elected president appoints the premier without the Legislative '
                        'Yuan\'s consent and may replace him; the Yuan can only pass a vote of no confidence.' + PREN,
                note_zh='1997年7月修订之《宪法增修条文》：直选总统任命行政院长无须立法院同意并可更换之；立法院仅能提出不信任案。' + PRZH)
for en, zh, s, e, dates in [('Lee Huan', '李焕', 1989, 1990, '1 June 1989 – 1 June 1990'),
                            ('Hau Pei-tsun', '郝柏村', 1990, 1993, '1 June 1990 – 27 February 1993'),
                            ('Lien Chan', '连战', 1993, 1997, '27 February 1993 – 1 September 1997')]:
    d.add_ruler(TWN, role='head_of_government', title_id='title.president_of_the_executive_yuan', name_en=en, name_zh=zh, start=s, end=e,
                source=TW_SRC, start_precision='exact', end_precision='exact', certainty=CT,
                note_en=f'enwiki "Premier of the Republic of China"; WorldStatesmen "Taiwan": {dates}',
                note_zh=f'英文维基“中华民国行政院院长”；WorldStatesmen“台湾”：{dates.replace(" – ", "至")}',
                reason='C3 (S369) D1 a: parliamentary 1987–1997 (A.3)')
note_ruler('R024627', 'Listed to 1989: from 1987 under the parliamentary order (S369 D1 a).', '列至1989年：1987年起属议会制（S369 D1 a）。')
ph = phase_dicts(TWN)
new = []
for p in ph:
    if p['phase_id'] == 'P01139-03':
        new += [P(1987, 1997, 'Democratisation under Lee Teng-hui', '李登辉时期之民主化',
                  'From the lifting of martial law (1987): Lee Teng-hui\'s presidency (1988), the Additional Articles of the Constitution (1991), the '
                  'full Legislative Yuan election (1992), national health insurance (1995) and the first direct presidential election (1996), until '
                  'the amendments of July 1997 (a change of government type, Ph2 a).',
                  '自解除戒严（1987年）起：李登辉任总统（1988年），《宪法增修条文》（1991年），立法院全面改选（1992年），全民健康保险（1995年），首次总统直选（1996年），'
                  '至1997年7月修宪（政体变更，Ph2 a）止。'),
                P(1997, 2000, 'Lee Teng-hui\'s last years', '李登辉执政末期',
                  'Short phase: a mandatory boundary (Ph2 a: a change of government type). From the amendments of July 1997, which let the president '
                  'appoint the premier without the Legislative Yuan: Siew\'s government, the Asian financial crisis, the freezing of the Taiwan '
                  'Provincial Government (1998), the Jiji earthquake (1999), until the first transfer of power (2000).',
                  '短阶段：强制分界（Ph2 a：政体变更）。自1997年7月修宪（总统任命行政院长无须立法院同意）起：萧万长内阁，亚洲金融危机，台湾省政府精简（1998年），'
                  '集集地震（1999年），至首次政党轮替（2000年）止。')]
    else:
        new.append(keepP(p))
ids = d.rephase(TWN, new, source=TW_SRC, reason='C3 (S369) D1 a: the change of government type of 1997')
assert ids[[i for i, p in enumerate(new) if p['start'] == '1987'][0]] == 'P01139-03'

# ------------------------------------------------------------------ Sri Lanka (S368 §1 to read; S369 D2 a)
LKA = 'P01240'
LK_SRC = X2(W, SEMIW, SEMIX, WSLK)
gov_note(LKA, SEMI, 1978, PREN.replace('(the president can dismiss the prime minister;', '(art. 47 of the constitution of 1978: the president '
                                       'could remove the prime minister;', 1),
         '依罢免标准为总统—议会制（1978年宪法第47条：总统可免除总理；A.3：仅录总统；C3，S368 D1 a）。', LK_SRC, end=2015)
d.add_attribute(LKA, GOV, SEMI, source=LK_SRC, start=2015, end=2020, certainty=PB,
                note_en='The 19th Amendment (in force May 2015): under art. 46(2) the prime minister leaves office only by resignation, loss of his '
                        'seat or a vote of no confidence, and the president may remove ministers only on his advice; President Sirisena\'s attempt to '
                        'dismiss Wickremesinghe (October–December 2018) was held unconstitutional.' + PPEN,
                note_zh='第十九修正案（2015年5月生效）：依第46(2)条，总理仅因辞职、失去议席或不信任案去职，总统仅能依总理建议免除阁员；西里塞纳总统罢免维克勒马辛哈之举'
                        '（2018年10—12月）被判违宪。' + PPZH)
d.add_attribute(LKA, GOV, SEMI, source=LK_SRC, start=2020, end='', certainty=PB,
                note_en='The 20th Amendment (October 2020) restored the president\'s power to remove the prime minister; whether the 21st Amendment '
                        '(in force 31 October 2022) withdrew it again is unsettled in the sources read (S369 D2 a: kept as stored, to re-check in C10).' + PREN,
                note_zh='第二十修正案（2020年10月）恢复总统免除总理之权；第二十一修正案（2022年10月31日生效）是否再度取消，所读资料未有定论（S369 D2 a：维持现录，C10复核）。' + PRZH)
for en, zh, s, e, dates, nzh in [
        ('Ranil Wickremesinghe', '拉尼尔·维克勒马辛哈', 2015, 2019, '9 January 2015 – 21 November 2019 (WorldStatesmen: third and fourth times); '
         'President Sirisena named Mahinda Rajapaksa in his place on 26 October 2018, but the appointment was suspended by the Court of Appeal '
         '(3 December) and Wickremesinghe was reinstated on 16 December 2018: one row (the dismissal was outside the president\'s power under '
         'art. 46(2))', '2015年1月9日至2019年11月21日（WorldStatesmen：第三、第四次）；西里塞纳总统于2018年10月26日改任马欣达·拉贾帕克萨，然此任命为上诉法院中止（12月3日），'
         '维克勒马辛哈于2018年12月16日复职：一行（依第46(2)条，罢免超出总统权限）'),
        ('Mahinda Rajapaksa', '马欣达·拉贾帕克萨', 2019, 2020, '21 November 2019, listed to the 20th Amendment (October 2020), after which the '
         'type lists the president only; in office to 12 May 2022', '2019年11月21日起，列至第二十修正案（2020年10月），此后政体仅录总统；在任至2022年5月12日')]:
    d.add_ruler(LKA, role='head_of_government', title_id='title.prime_minister', name_en=en, name_zh=zh, start=s, end=e, source=LK_SRC,
                start_precision='exact', end_precision='exact', certainty=PB,
                note_en=f'enwiki "Prime Minister of Sri Lanka", "2018 Sri Lankan constitutional crisis"; WorldStatesmen "Sri Lanka": {dates}',
                note_zh=f'英文维基“斯里兰卡总理”“2018年斯里兰卡宪政危机”；WorldStatesmen“斯里兰卡”：{nzh}',
                reason='C3 (S369) D2 a: premier-presidential 2015–2020')
ph = phase_dicts(LKA)
new = []
for p in ph:
    if p['phase_id'] == 'P01240-03':
        new += [P(2009, 2015, 'Postwar Sri Lanka under Mahinda Rajapaksa', '马欣达·拉贾帕克萨治下之战后斯里兰卡',
                  'Short phase: a mandatory boundary (Ph2 a: the semi-presidential subtype changed in 2015). From the end of the civil war (2009): '
                  'reconstruction, Chinese-financed ports and highways, the 18th Amendment (2010), until the 19th Amendment (2015).',
                  '短阶段：强制分界（Ph2 a：2015年半总统制亚型变更）。自内战结束（2009年）起：重建，中国融资之港口与公路，第十八修正案（2010年），至第十九修正案（2015年）止。'),
                P(2015, 2020, 'The 19th Amendment', '第十九修正案时期',
                  'Short phase: a mandatory boundary (Ph2 a). From the 19th Amendment (2015), which ended the president\'s power to remove the prime '
                  'minister: Sirisena and Wickremesinghe, the constitutional crisis of 2018, the Easter bombings (2019), until the 20th Amendment '
                  '(October 2020).',
                  '短阶段：强制分界（Ph2 a）。自第十九修正案（2015年，终止总统免除总理之权）起：西里塞纳与维克勒马辛哈，2018年宪政危机，复活节爆炸（2019年），至第二十修正案（2020年10月）止。'),
                P(2020, '', 'After the 20th Amendment', '第二十修正案以后',
                  'Short phase: a mandatory boundary (Ph2 a). From the 20th Amendment (October 2020), which restored the executive presidency\'s powers: the sovereign default and the protests of '
                  '2022 (Aragalaya), Wickremesinghe\'s presidency, the 21st Amendment (2022), Dissanayake\'s election (2024), to the present.',
                  '短阶段：强制分界（Ph2 a）。自第二十修正案（2020年10月，恢复行政总统之权力）起：2022年主权违约与抗议（Aragalaya），维克勒马辛哈任总统，第二十一修正案（2022年），迪萨纳亚克当选（2024年），至今。')]
    else:
        new.append(keepP(p))
LK_GRADES = grades_of('P01240-03')
LK_MEAS = dict(next(x for x in d.t['measures'] if x['scope_id'] == 'P01240-03'))
ids = d.rephase(LKA, new, source=LK_SRC, reason='C3 (S369) D2 a: the subtype changes of 2015 and 2020')
LK_IDS = [ids[i] for i, p in enumerate(new) if p['start'] in ('2009', '2015', '2020')]

# ------------------------------------------------------------------ the other semi-presidential rows: subtype named (S368 D1 a)
ROM_EN = (' Premier-presidential under the dismissal test (the president cannot dismiss the prime minister: Constitutional Court, 2004; A.3: '
          'president + head of government; C3, S368 D1 a).')
ROM_ZH = '依罢免标准为总理—总统制（总统不能罢免总理：宪法法院，2004年；A.3：总统与政府首脑；C3，S368 D1 a）。'
AFG_EN = (' Kept as entered with president and prime minister (C3, S368 D1 a): no constitution was in force, and the prime minister of the '
          'Accords answered to the leadership council, not to the president.')
AFG_ZH = '维持原录之总统与总理（C3，S368 D1 a）：无现行宪法，协议所设总理对领导委员会而非总统负责。'
for pid, start, en, zh in [('P00927', 1990, PPEN, PPZH), ('P00927', 1994, PPEN, PPZH), ('P00927', 2006, PPEN, PPZH),
                           ('P01262', 1976, PREN, PRZH), ('P01285', 1983, PPEN, PPZH), ('P01296', 1991, ROM_EN, ROM_ZH),
                           ('P01327', 1992, AFG_EN, AFG_ZH), ('P01646', 1899, PREN, PRZH)]:
    gov_note(pid, SEMI, start, en, zh, W)

# ------------------------------------------------------------------ presidential republics with prime ministers (S368 D3 a)
D3 = {
    'P01303': (1994, 'R022894 R022895 R022896 R022897 R022898 R022899 R022900 R022902 R022903 R022904', 'R022905',
               'the prime ministers al-Attar to Bin Dagher are not listed; Saeed (2018–2024) is listed whole, as he stayed in office under the '
               'Presidential Leadership Council from April 2022 (S369 D3 a)',
               '阿塔尔至本·达格尔诸总理不予列录；赛义德（2018—2024年）整行列录，因其于2022年4月起在总统领导委员会下留任（S369 D3 a）'),
    'P01304': (1994, 'R029356 R029357 R029358 R029359 R029360 R029361 R029362 R029363 R029364', '',
               'the prime ministers and state ministers Petrosyan to Nersisyan are not listed', '彼得罗相至涅尔西相诸总理与国务部长不予列录'),
    'P01311': (1991, 'R029341 R029342 R029343 R029344 R029345', '', 'the prime ministers Hasanov to Panah Huseyn are not listed',
               '哈萨诺夫至帕纳赫·侯赛因诸总理不予列录'),
    'P01321': (1996, 'R029369 R029370 R029371 R029372 R029373 R029374 R029375 R029376 R029377 R029378 R029379 R029380 R029381 R029382 R029383 '
               'R029384 R029385 R029386', '', 'the chairmen of the government Hubulov to Tadtayev are not listed', '胡布洛夫至塔德塔耶夫诸政府主席不予列录'),
    'P01330': (1994, 'R029387 R029388 R029389 R029390 R029391 R029392 R029393 R029394 R029395 R029396 R029397 R029398 R029399 R029400 R029401 '
               'R029402 R029403 R029404 R029405', '', 'the prime ministers Gagulia to Delba are not listed', '加古利亚至德尔巴诸总理不予列录'),
}
for pid, (start, rids, keep, en, zh) in D3.items():
    for rid in rids.split():
        drop(rid, 'S368 D3 a: presidential republic (A.3: president only)')
    if keep:
        note_ruler(keep, 'Listed whole: in office under the Presidential Leadership Council from April 2022 (S369 D3 a).',
                   '整行列录：2022年4月起在总统领导委员会下留任（S369 D3 a）。')
    gov_note(pid, PRES, start, f' A.3: president only; {en} (C3, S368 D3 a).', f'A.3：仅录总统；{zh}（C3，S368 D3 a）。', W)


# =================================================================== D4–D5 (S368): hereditary governors
# ------------------------------------------------------------------ the Zirids from 972 (S368 D4 a)
ZIR, FAT, HAM, ABB = 'P00477', 'P00385', 'P00455', 'P00313'
ZR_SRC = X2(W, 'enwiki_zirid_hammadid_g12b6', 'bosworth_nid_zirids', ZRW)
sp = next(x for x in d.spans(ZIR) if x['span_no'] == '1')
zen = ('S3-G12-B6 (S290); C3 (S369, S368 D4 a): The Zirid emirate of Ifriqiya. The Sanhaja house of Ziri ibn Manad held Ifriqiya and the '
       'central Maghreb from Buluggin\'s investiture by the Fatimid al-Mu\'izz (972), when the caliph moved to Cairo: the succession stayed in the '
       'house and Cairo confirmed it (al-Mansur 984, Badis 996, al-Mu\'izz 1016), and the emirs raised their own armies and revenue and made their '
       'own wars against the Zenata, the Kutama and the Hammadids, paying tribute and keeping the Fatimid khutba and coinage. Under the own-'
       'succession test of the standards (v1.68, I1 case note on hereditary governors) the house is a polity from 972: the caliph neither chose '
       'among candidates nor moved or deposed holders, and the revenue stayed in Ifriqiya (the viceroyalty record X1207 and the administration '
       'A0649 of S290 are retired). Hammad\'s line broke away in the west (1015). Al-Mu\'izz ibn Badis broke with the Fatimids and recognised the '
       'Abbasids (1048–49; between 1041 and 1051 in the sources); the Banu Hilal defeated the Zirids at Haydaran (1052) and the court left '
       'Kairouan for Mahdia (1057), the interior passing to the Arabs and to local houses; Tamim and his successors held the coast with a fleet, '
       'and Yahya and Ali recognised the Fatimids again (1111). Ends when George of Antioch took Mahdia and al-Hasan fled to the Almohads (June '
       '1148). Evidence tier A (I4 v1.24): contemporary records from the 970s (Fatimid chancery and the Kairouan scholars).')
zzh = ('S3-G12-B6（S290）；C3（S369，S368 D4 a）：伊夫里基亚之齐里埃米尔国。桑哈贾部齐里·伊本·马纳德家族自布鲁金受法蒂玛哈里发穆伊兹册封（972年，哈里发迁都开罗之际）起据有伊夫里基亚与中马格里布：'
       '继承由家族自定、开罗确认（曼苏尔984年、巴迪斯996年、穆伊兹1016年），诸埃米尔自募军队、自有财政，自与泽纳塔、库塔马及哈马德家族交战，纳贡并保留法蒂玛之呼图白与钱币。'
       '依标准之自主继承检验（v1.68，I1世袭总督案例说明），本家族自972年起为政权：哈里发既未于候选人中择立，亦未迁调或废黜在任者，财政留于伊夫里基亚（S290之总督记录X1207与行政区A0649撤销）。'
       '哈马德一系于西部分立（1015年）。穆伊兹·伊本·巴迪斯与法蒂玛决裂、承认阿拔斯（1048—49年；诸史料作1041至1051年间）；希拉勒部于海达兰击败齐里军（1052年），'
       '宫廷弃凯鲁万迁马赫迪耶（1057年），内陆归于阿拉伯人与地方家族；塔米姆及其继承者以舰队据守沿海，叶海亚与阿里复承认法蒂玛（1111年）。以安条克的乔治攻取马赫迪耶、'
       '哈桑投奔穆瓦希德（1148年6月）终。证据等级A（I4 v1.24）：970年代起有同时代记载（法蒂玛文书与凯鲁万学者）。')
span_note(ZIR, zen, zzh, ZR_SRC, start='972', start_precision='exact', certainty=PB)
d.set_phase('P00477-04', source=ZR_SRC, start='1048', reason='C3 (S369): restored after the span start moved (new phases inserted before)')
ph = phase_dicts(ZIR)
new = [P(972, 1016, 'Buluggin to Badis', '布鲁金至巴迪斯',
         'From Buluggin\'s investiture as the Fatimid viceroy of Ifriqiya and the Maghreb (972): his campaigns to Fez, Sijilmasa and the Atlantic '
         '(973–984), the suppression of the Kutama (988), the wars with the Zenata and with Zawi ibn Ziri, Hammad\'s revolt and the separation of '
         'the Hammadids (1014–1015), until Badis\'s death at the siege of the Qal\'a (1016).',
         '自布鲁金受封为法蒂玛之伊夫里基亚与马格里布总督（972年）起：其远征非斯、西吉勒马萨至大西洋（973—984年），镇压库塔马（988年），与泽纳塔及扎维·伊本·齐里交战，'
         '哈马德起事与哈马德王朝分立（1014—1015年），至巴迪斯死于围攻卡拉城（1016年）止。'),
       P(1016, 1048, 'Al-Mu\'izz under the Fatimids', '法蒂玛宗主下之穆伊兹',
         'From al-Mu\'izz ibn Badis\'s accession as a child under his aunt\'s regency (1016): the anti-Shi\'a riots of 1016, the peace with the '
         'Hammadids, Kairouan\'s height as a centre of Maliki learning, trade and crafts, until the break with the Fatimids (c. 1048).',
         '自穆伊兹·伊本·巴迪斯幼年于其姑摄政下继位（1016年）起：1016年反什叶派骚乱，与哈马德家族议和，凯鲁万作为马利基学术、商贸与手工业中心之鼎盛，至与法蒂玛决裂（约1048年）止。')]
new += [keepP(p) for p in ph if p['phase_id'] in ('P00477-04', 'P00477-05', 'P00477-03')]
ids = d.rephase(ZIR, new, source=ZR_SRC, reason='C3 (S369), S368 D4 a: the Zirids from 972')
Z1, Z2 = ids[0], ids[1]
assert ids[2:] == ['P00477-04', 'P00477-05', 'P00477-03'], ids
d.set_ruler('R007955', source=ZR_SRC, start='1016', start_precision='exact', certainty=CT,
            note_en='enwiki: 1016–1062; Bosworth: 1016. Under his aunt Sayyida\'s regency as a child; broke with the Fatimids c. 1048',
            note_zh='英文维基：1016—1062年；博斯沃思：1016年。幼年由其姑赛义达摄政；约1048年与法蒂玛决裂',
            reason='C3 (S369), S368 D4 a: the Zirids from 972; the row runs from his accession')
for en, zh, s, e, ns, nz in [
        ('Buluggin ibn Ziri', '布鲁金·伊本·齐里', 972, 984, 'enwiki "Buluggin ibn Ziri": invested emir of the Maghreb on 2 October 972, viceroy of '
         'Ifriqiya when the Fatimids left for Cairo; died 25 May 984; Bosworth: 972', '英文维基“布鲁金·伊本·齐里”：972年10月2日受封马格里布埃米尔，法蒂玛迁开罗后为伊夫里基亚总督；984年5月25日卒；博斯沃思：972年'),
        ('Al-Mansur ibn Buluggin', '曼苏尔·伊本·布鲁金', 984, 996, 'enwiki "Al-Mansur ibn Buluggin": 984–995 (died 26 March 996); Bosworth: 984',
         '英文维基“曼苏尔·伊本·布鲁金”：984—995年（996年3月26日卒）；博斯沃思：984年'),
        ('Badis ibn al-Mansur', '巴迪斯·伊本·曼苏尔', 996, 1016, 'enwiki "Badis ibn al-Mansur": succeeded 8 April 996, died 10 May 1016 at the siege '
         'of the Qal\'a of the Banu Hammad; Bosworth: 996', '英文维基“巴迪斯·伊本·曼苏尔”：996年4月8日继位，1016年5月10日死于围攻哈马德家族之卡拉城；博斯沃思：996年')]:
    d.add_ruler(ZIR, role='monarch', title_id='title.emir', name_en=en, name_zh=zh, start=s, end=e, source=ZR_SRC, start_precision='exact',
                end_precision='exact', certainty=CT, note_en=ns, note_zh=nz, reason='C3 (S369), S368 D4 a: the Zirids from 972')
# attributes: the 1048 rows start at 972 where they held before the break; religion and government type split
for attr_, val, role in (('ethnic_group', 'eth.berber', 'ruling'), ('language', 'lang.berber', 'major'), ('language', 'lang.classical_arabic', 'official')):
    attr_start(ZIR, attr_, val, role, 1048, 972, ZR_SRC, start_precision='exact')
attr_start(ZIR, 'capital', 'place.sabra_al_mansuriyya', 'seat', 1048, 972, ZR_SRC, start_precision='exact',
                note_en='Sabra al-Mansuriyya by Kairouan, the Fatimid palace city, from 972', note_zh='凯鲁万旁之萨卜拉·曼苏里亚，法蒂玛宫城，972年起')
d.add_attribute(ZIR, 'religion', 'rel.ismaili_islam', 'official', source=ZR_SRC, start=972, end=1048, start_precision='exact', end_precision='circa',
                certainty=PB, note_en='Ismaili Shia Islam of the Fatimid caliphs, in the khutba until the break', note_zh='法蒂玛哈里发之伊斯玛仪派什叶伊斯兰教，决裂前用于呼图白')
d.add_attribute(ZIR, 'religion', 'rel.sunni_islam', 'predominant', source=ZR_SRC, start=972, end=1048, start_precision='exact', end_precision='circa',
                certainty=CT, note_en='Maliki Sunnism of Kairouan and most of the population', note_zh='凯鲁万与多数居民之马利基派逊尼伊斯兰教')
d.add_attribute(ZIR, GOV, 'gov.mon', source=ZR_SRC, start=972, end=1048, start_precision='exact', end_precision='circa', certainty=PB,
                note_en='Hereditary emirate of the Zirids under Fatimid suzerainty (tribute, khutba and coinage in the caliph\'s name)',
                note_zh='法蒂玛宗主下之齐里世袭埃米尔国（纳贡，呼图白与钱币奉哈里发之名）')
# relations
d.delete_relation(ZIR, FAT, 'split_from', '1048', reason='C3 (S369): the Zirids from 972', source=ZR_SRC)
d.add_relation(ZIR, FAT, 'split_from', start=972, certainty=PB, source=ZR_SRC,
               note_en='Buluggin invested viceroy as the caliph left for Egypt; a hereditary emirate from then (S368 D4 a)',
               note_zh='哈里发迁埃及时布鲁金受封为总督；自此为世袭埃米尔国（S368 D4 a）')
d.add_relation(ZIR, FAT, 'vassal_of', start=972, end=1048, certainty=CT, source=ZR_SRC,
               note_en='Tribute, the caliph\'s name in the khutba and on the coins (I1: nominal suzerainty)', note_zh='纳贡，呼图白与钱币奉哈里发之名（I1：名义宗主权）')
d.delete_relation(HAM, FAT, 'split_from', '1015', reason='C3 (S369): Hammad broke from the Zirid emirate, now a polity from 972', source=ZR_SRC)
d.add_relation(HAM, ZIR, 'split_from', start=1015, certainty=PB, source=ZR_SRC,
               note_en='Hammad rebelled against his great-nephew Badis and recognised the Abbasids (1014–1015)',
               note_zh='哈马德反叛其侄孙巴迪斯并承认阿拔斯（1014—1015年）')
d.delete_exclusion('X1207', reason='C3 (S369), S368 D4 a: the Zirid viceroyalty passes the own-succession test; the Zirids (P00477) start in 972',
                   source=ZR_SRC)
A = next(x for x in d.t['administrations'] if x['admin_id'] == 'A0649')
d.t['administrations'].remove(A)
d.t['retired_ids'].append({'id': 'A0649', 'replaced_by': ZIR, 'reason_en': 'C3 (S369), S368 D4 a: Ifriqiya under the Zirids 972–1048 is now the '
                           'Zirid polity (P00477)', 'reason_zh': 'C3（S369），S368 D4 a：972—1048年齐里治下之伊夫里基亚今为齐里政权（P00477）', 'session': 'S369'})
d._touch('administrations', 'retired_ids')
d._note('delete_row', 'A0649', f'administrations {A} (C3, S368 D4 a: now the Zirid polity P00477 from 972)', ZR_SRC)
# measures and ratings of the two new phases; the existing phases re-rated (Duration changes)
d.set_measure(Z1, source=ZR_SRC, area_kkm2='400', area_year='1000', area_method='estimate', area_source=ZR_SRC, area_certainty=DP,
              population_m='2.5', population_year='1000', population_method='estimate',
              population_source=X2(W, 'egypt_ifriqiya_population_note_g12b6'), population_certainty=DP,
              note_en='Area: about 400 thousand km² (Ifriqiya with Tripolitania, about 200, and the central Maghreb to Tahert, later Hammadid, about '
                      '200; the conquests in the far Maghreb under Buluggin were not held). Population: about 2.5 million (no census; Ifriqiya about '
                      '1.5 million as in the 1048 phase, the central Maghreb about one million; rough estimate).',
              note_zh='面积：约400千平方公里（伊夫里基亚连同的黎波里塔尼亚约200，至提亚雷特之中马格里布（后归哈马德）约200；布鲁金于远马格里布之征服未能保有）。人口：约250万'
                      '（无户口；伊夫里基亚约150万如1048年阶段，中马格里布约100万；粗估）。')
d.set_measure(Z2, source=ZR_SRC, area_kkm2='220', area_year='1030', area_method='estimate', area_source=ZR_SRC, area_certainty=DP,
              population_m='1.6', population_year='1030', population_method='estimate',
              population_source=X2(W, 'egypt_ifriqiya_population_note_g12b6'), population_certainty=DP,
              note_en='Area: about 220 thousand km² (Ifriqiya with Tripolitania after the Hammadid west broke away; Tripoli under the Banu Khazrun '
                      'from the 1020s). Population: about 1.6 million (no census; rough estimate).',
              note_zh='面积：约220千平方公里（哈马德西部分立后之伊夫里基亚连同的黎波里塔尼亚；1020年代起的黎波里归哈兹伦家族）。人口：约160万（无户口；粗估）。')
G = lambda g, en, zh: {'_g': g, 'en': en, 'zh': zh}
def rate_new(scope, gr, note_en='', note_zh=''):
    f = {}
    for dim, (g, en, zh) in gr.items():
        f[dim] = g; f[dim + '_why_en'] = en; f[dim + '_why_zh'] = zh
    d.set_rating(scope, source=W, rated_on=DATE, note_en=note_en, note_zh=note_zh, **f)
MED = ('Medieval Islamic farming, irrigation and building of the period.', '当时中世纪伊斯兰之农耕、灌溉与营建。')
rate_new(Z1, {'econ': ('B', 'Kairouan and Sabra al-Mansuriyya, trans-Saharan gold and the olive coast.', '凯鲁万与萨卜拉·曼苏里亚，跨撒哈拉之黄金与橄榄海岸。'),
              'mil': ('B', 'Buluggin\'s campaigns to the Atlantic; the Kutama crushed.', '布鲁金远征至大西洋；镇压库塔马。'),
              'cult': ('B', 'Kairouan\'s Maliki scholars and the Great Mosque.', '凯鲁万之马利基学者与大清真寺。'),
              'tech': ('C',) + MED,
              'gov': ('C', 'A hereditary viceroyalty with Fatimid advisers; the Hammadid split.', '有法蒂玛顾问之世袭总督辖区；哈马德分立。'),
              'soc': ('C', 'Ordinary for the region and era.', '同时代本区域一般水平。')})
rate_new(Z2, {'econ': ('B', 'Kairouan at its height: crafts, trade and the gold route.', '凯鲁万之鼎盛：手工业、商贸与黄金之路。'),
              'mil': ('C', 'Held its own against the Hammadids and the Zenata.', '与哈马德家族及泽纳塔相持。'),
              'cult': ('B', 'Kairouan\'s Maliki learning and poets (Ibn Rashiq, Ibn Sharaf).', '凯鲁万之马利基学术与诗人（伊本·拉希格、伊本·谢拉夫）。'),
              'tech': ('C',) + MED,
              'gov': ('C', 'A regency, then a stable emirate.', '先摄政，后为稳定之埃米尔国。'),
              'soc': ('C', 'Ordinary for the region and era.', '同时代本区域一般水平。')})

# ------------------------------------------------------------------ Debdou (S368 D4 a; S369 D5 a): added
DB_SRC = X2(W, DBW, DBX)
MAR, WAT, SAA = 'P00587', 'P00740', 'P00766'
d.add_term('places', source=DB_SRC, id='place.debdou', en='Debdou', zh='代布杜', modern_en='Debdou', modern_zh='代布杜', country='MAR')
d.request_wikidata('places', 'place.debdou', 'Debdou')
DEB = d.add_polity(
    fields={'name_en': 'Principality of Debdou', 'name_zh': '代布杜公国', 'region_id': 'reg.north_africa', 'present_day_codes': 'MAR',
            'founder_en': 'Musa ibn Hammu', 'founder_zh': '穆萨·伊本·哈穆', 'evidence_tier': 'B', 'wikidata': 'Q16671030',
            'enwiki': 'Principality of Debdou'},
    spans=[{'start': 1430, 'end': 1563, 'start_precision': 'circa', 'end_precision': 'exact', 'certainty': PB, 'source': DB_SRC,
            'note_en': 'C3 (S369), S368 D4 a and S369 D5 a; S291 D9 a, S284 C060. The Beni Ourtajjin (Wartajin), a Zenata house kin to the '
                       'Marinids and Wattasids, held Debdou in eastern Morocco as a march against Tlemcen; Musa ibn Hammu governed it from about '
                       '1430 and the office passed within the house (Ahmad ibn Musa 1460, Muhammad ibn Ahmad 1485, Muhammad II 1515, Ammar 1550). '
                       'Muhammad ibn Ahmad, besieged by the Wattasid sultan Muhammad al-Shaykh, was confirmed as viceroy (c. 1485), and the house '
                       'made its own wars (an independent principality reaching towards Taza under the weak Wattasids, El Briga; it helped the '
                       'Ottomans take Fez in 1554 and went over to the Saadians in 1558). Under the own-succession test (v1.68, I1 case note on '
                       'hereditary governors) it is a polity from about 1430: the sultans confirmed the house\'s heirs and never placed an outsider, '
                       'and Debdou\'s revenue stayed with the house (tribute to the Saadians from about 1550 does not decide). Ends 1563, when the '
                       'Saadian Abdallah al-Ghalib overthrew the house and made Debdou a pashalik. Evidence tier B (I4 v1.24): the house is known from '
                       'Leo Africanus (c. 1515) and later Moroccan chronicles; the list of emirs rests on Nehlil (1911) and Cour (1920).',
            'note_zh': 'C3（S369），S368 D4 a与S369 D5 a；S291 D9 a，S284 C060。与马林、瓦塔斯同族之泽纳塔部瓦尔塔津家族（贝尼·乌尔塔津）据摩洛哥东部之代布杜，为对特莱姆森之边区；'
                       '穆萨·伊本·哈穆约自1430年治之，其职于家族内相传（艾哈迈德·伊本·穆萨1460年、穆罕默德·伊本·艾哈迈德1485年、穆罕默德二世1515年、阿马尔1550年）。'
                       '穆罕默德·伊本·艾哈迈德为瓦塔斯苏丹穆罕默德·谢赫所围后受确认为总督（约1485年），家族自行征战（瓦塔斯衰弱时为一度延伸至塔扎附近之独立公国，埃尔·布里加；'
                       '1554年助奥斯曼取非斯，1558年转投萨阿德）。依自主继承检验（v1.68，I1世袭总督案例说明），约自1430年起为政权：苏丹确认家族之继承人而从未委派外人，'
                       '代布杜之财政归于家族（约1550年起向萨阿德纳贡不改其性质）。1563年终，萨阿德之阿卜杜拉·加利卜推翻该家族，以代布杜为帕夏辖区。证据等级B（I4 v1.24）：'
                       '家族见于利奥·阿非利加努斯（约1515年）与其后之摩洛哥编年史；埃米尔世系依内赫利勒（1911年）与库尔（1920年）。'}],
    phases=[{'start': 1430, 'end': 1485, 'name_en': 'The Marinid march', 'name_zh': '马林王朝之边区',
             'note_en': 'From Musa ibn Hammu\'s governorship (c. 1430): the march against the Zayyanids of Tlemcen, the fall of the Marinids (1465) '
                        'and the Wattasid sultanate at Fez (1472), until Muhammad ibn Ahmad\'s accession and confirmation as viceroy (c. 1485).',
             'note_zh': '自穆萨·伊本·哈穆任总督（约1430年）起：对特莱姆森齐亚尼德王朝之边区，马林王朝覆亡（1465年）与瓦塔斯苏丹国定都非斯（1472年），至穆罕默德·伊本·艾哈迈德继位并受确认为总督（约1485年）止。'},
            {'start': 1485, 'end': 1563, 'name_en': 'The autonomous viceroyalty', 'name_zh': '自治总督辖区',
             'note_en': 'From Muhammad ibn Ahmad\'s confirmation as viceroy after the Wattasid siege (c. 1485): the principality at its widest towards '
                        'Taza, the Saadian tribute (c. 1550), Ammar\'s part in the Ottoman capture of Fez (1554) and his defection to the Saadians at '
                        'Wadi al-Laban (1558), until Abdallah al-Ghalib\'s annexation (1563).',
             'note_zh': '自瓦塔斯围攻后穆罕默德·伊本·艾哈迈德受确认为总督（约1485年）起：公国向塔扎方向扩至最大，向萨阿德纳贡（约1550年），阿马尔参与奥斯曼攻取非斯（1554年），'
                        '于瓦迪·拉班之战倒向萨阿德（1558年），至阿卜杜拉·加利卜兼并（1563年）止。'}],
    ratings={}, source=DB_SRC, reason_en='C3 (S369), S368 D4 a, S369 D5 a: passes the own-succession test (X1220 retired)')
for attr_, val, role, prim, nen, nzh, cert in [
        ('ethnic_group', 'eth.berber', 'ruling', T, 'The Beni Ourtajjin, a Zenata house kin to the Marinids', '与马林同族之泽纳塔部贝尼·乌尔塔津家族', CT),
        ('language', 'lang.berber', 'major', F, 'Berber, the language of the tribes of the Gada', '柏柏尔语，加达山区诸部之语言', PB),
        ('language', 'lang.classical_arabic', 'official', T, 'Arabic, the language of the court and of writing', '阿拉伯语，宫廷与书写之语言', CT),
        ('religion', 'rel.sunni_islam', 'official', T, 'Maliki Sunni Islam', '马利基派逊尼伊斯兰教', CT),
        ('religion', 'rel.judaism', 'major', F, 'The Jews of Debdou, many from Seville after 1391', '代布杜之犹太人，多于1391年后来自塞维利亚', PB),
        ('capital', 'place.debdou', 'seat', T, 'Debdou and its kasbah', '代布杜及其城堡', CT),
        (GOV, 'gov.mon', '', T, 'Hereditary emirs (viceroys) under Marinid, Wattasid and Saadian suzerainty', '马林、瓦塔斯与萨阿德宗主下之世袭埃米尔（总督）', PB)]:
    d.add_attribute(DEB, attr_, val, role, source=DB_SRC, start=1430, end=1563, start_precision='circa', is_primary=prim, certainty=cert,
                    note_en=nen, note_zh=nzh)
for en, zh, s, e, sp_, note_en, note_zh in [
        ('Musa ibn Hammu', '穆萨·伊本·哈穆', 1430, 1460, 'circa', 'enwiki "Principality of Debdou": 1430–1460, appointed governor of Debdou',
         '英文维基“代布杜公国”：1430—1460年，受任代布杜总督'),
        ('Ahmad ibn Musa', '艾哈迈德·伊本·穆萨', 1460, 1485, 'circa', 'enwiki "Principality of Debdou": 1460–1485', '英文维基“代布杜公国”：1460—1485年'),
        ('Muhammad ibn Ahmad', '穆罕默德·伊本·艾哈迈德', 1485, 1515, 'circa', 'enwiki "Principality of Debdou": 1485–1515, appointed viceroy '
         'after the Wattasid siege', '英文维基“代布杜公国”：1485—1515年，瓦塔斯围攻后受任总督'),
        ('Muhammad II', '穆罕默德二世', 1515, 1550, 'circa', 'enwiki "Principality of Debdou": 1515–1550; became tributary to the Saadians',
         '英文维基“代布杜公国”：1515—1550年；向萨阿德纳贡'),
        ('Ammar', '阿马尔', 1550, 1563, 'circa', 'enwiki "Principality of Debdou": 1550–1563 ("Moulay Ammar"); overthrown by Abdallah al-Ghalib',
         '英文维基“代布杜公国”：1550—1563年（“穆莱·阿马尔”）；为阿卜杜拉·加利卜所推翻')]:
    d.add_ruler(DEB, role='monarch', title_id='title.emir', name_en=en, name_zh=zh, start=s, end=e, source=X2(W, DBW), start_precision=sp_,
                end_precision='circa', certainty=PB, note_en=note_en, note_zh=note_zh, reason='C3 (S369) D5 a: Debdou added')
for to, rt, s, e, nen, nzh in [(MAR, 'vassal_of', 1430, 1465, 'The Marinid sultan\'s name in the khutba; the march against Tlemcen',
                                 '呼图白奉马林苏丹之名；对特莱姆森之边区'),
                                (WAT, 'vassal_of', 1472, 1549, 'Viceroys confirmed by the Wattasid sultans (Muhammad ibn Ahmad c. 1485)',
                                 '由瓦塔斯苏丹确认之总督（穆罕默德·伊本·艾哈迈德，约1485年）'),
                                (SAA, 'vassal_of', 1550, 1563, 'Tributary to the Saadians', '向萨阿德纳贡'),
                                (SAA, 'merged_into', 1563, '', 'Abdallah al-Ghalib overthrew the house and made Debdou a pashalik',
                                 '阿卜杜拉·加利卜推翻该家族，以代布杜为帕夏辖区')]:
    d.add_relation(DEB, to, rt, start=s, end=e, certainty=PB, source=DB_SRC, note_en=nen, note_zh=nzh)
for scope, a, p in ((DEB + '-01', 10, 0.05), (DEB + '-02', 12, 0.06)):
    d.set_measure(scope, source=DB_SRC, area_kkm2=str(a), area_year='1460' if scope.endswith('01') else '1515', area_method='estimate',
                  area_source=DB_SRC, area_certainty=DP, population_m=str(p), population_year='1460' if scope.endswith('01') else '1515',
                  population_method='estimate', population_source=DB_SRC, population_certainty=DP,
                  note_en=f'Area: about {a} thousand km² (Debdou, the Gada and the middle Moulouya; reaching towards Taza at its widest, El Briga; '
                          f'no Cliopatria layer). Population: about {int(p * 1000)} thousand (no count survives; order of magnitude; V29: checked).',
                  note_zh=f'面积：约{a}千平方公里（代布杜、加达山区与穆卢耶河中游；最盛时延伸至塔扎附近，埃尔·布里加；无Cliopatria图层）。人口：约{int(p * 1000)}千（无统计存世；数量级；V29：已核）。')
DBG = {'econ': ('C', 'A market town on the Moulouya routes with Jewish crafts and trade.', '穆卢耶商路上之市镇，有犹太手工业与商贸。'),
       'mil': ('C', 'Held the march against Tlemcen; a part in the wars of 1554–1558.', '守对特莱姆森之边区；参与1554—1558年诸战。'),
       'cult': ('C', 'A local Jewish and Muslim centre.', '地方性之犹太与穆斯林中心。'),
       'tech': ('C', 'Maghrebi farming, irrigation and building of the period.', '当时马格里布之农耕、灌溉与营建。'),
       'gov': ('C', 'A hereditary viceroyalty with one house throughout.', '一家族始终世袭之总督辖区。'),
       'soc': ('C', 'Ordinary for the region and era.', '同时代本区域一般水平。')}
rate_new(DEB + '-01', DBG)
rate_new(DEB + '-02', DBG)
d.delete_rating(DEB, reason='C3 (S369): every phase graded (v1.35 §9)', source=DB_SRC)
d.delete_exclusion('X1220', reason=f'C3 (S369), S368 D4 a, S369 D5 a: Debdou passes the own-succession test and is added ({DEB})', source=DB_SRC)

# ------------------------------------------------------------------ the other hereditary-governor records re-worded to the test
for xid, en, zh, src in [
        ('X1221', 'Re-tested under the own-succession test (C3, S369 D6 a): fails on the second mark: Ali ibn Rashid led the mujahideen of the north '
         'as the representative of the Wattasid sultan, and his son Ibrahim served as the Wattasid vizier at Fez while the house held Chefchaouen; '
         'no list of the lords with dates is in the sources read. Kept i1 with the Wattasids (P00740).',
         '依自主继承检验复检（C3，S369 D6 a）：不合第二标志：阿里·伊本·拉希德以瓦塔斯苏丹代表身份统领北方圣战者，其子易卜拉欣于家族据舍夫沙万期间任瓦塔斯于非斯之维齐尔；'
         '所读资料无附年代之领主世系。维持i1，属瓦塔斯王朝（P00740）。', X2(W, DBW, CHX)),
        ('X1213', 'Re-tested under the own-succession test (C3, S368 D4 a): fails on the second mark: al-Mansur deposed Ziri ibn Atiyya (997–998) '
         'and confirmed his son only later; the emirate counts from 1010 (P02244).',
         '依自主继承检验复检（C3，S368 D4 a）：不合第二标志：曼苏尔废齐里·伊本·阿蒂亚（997—998年），其后方确认其子；埃米尔国自1010年起计（P02244）。', W),
        ('X0700', 'Re-tested under the own-succession test (C3, S368 D4 a): fails: the Dulafids served the caliphs as commanders and governors '
         'elsewhere (the second mark).', '依自主继承检验复检（C3，S368 D4 a）：不合：杜拉夫家族于他处为哈里发任将领与总督（第二标志）。', W),
        ('X0698', 'Re-tested under the own-succession test (C3, S368 D4 a): fails: the Buyid amirs appointed the Mukramids (the first mark).',
         '依自主继承检验复检（C3，S368 D4 a）：不合：穆克拉姆家族由布韦希埃米尔任命（第一标志）。', W)]:
    x = d.exclusion(xid)
    d.set_exclusion(xid, source=X2(x['source'], src), reason='C3 (S369): own-succession test',
                    reason_en=x['reason_en'].rstrip() + ' ' + en, reason_zh=x['reason_zh'].rstrip() + zh)

# ------------------------------------------------------------------ the Tahirids removed (S368 D5 a)
TAH = 'P00331'
d.delete_relation('P00246', TAH, 'merged_into', '839', reason='C3 (S369): the Tahirids removed; Tabaristan passed to the Abbasid realm', source=W)
d.add_relation('P00246', ABB, 'merged_into', start=839, certainty=PB, source=X2(W, 'iranica_taherids'),
               note_en='Mazyar captured by Abdallah ibn Tahir\'s forces for the caliph; Tabaristan joined to the Tahirid governorship of Khurasan',
               note_zh='马兹亚尔为阿卜杜拉·本·塔希尔之军为哈里发擒获；塔巴里斯坦并入塔希尔家之呼罗珊总督辖区')
d.remove_polity(TAH, source=X2(W, 'iranica_taherids'),
                reason_en='C3 (S369), S368 D5 a: the Tahirid governors of Khurasan (821–873) fail the own-succession test of the hereditary-'
                          'governor case note (I1, v1.68) on its second mark: Abdallah ibn Tahir served al-Ma\'mun as governor of Syria and Egypt '
                          '(825–828) before Khurasan, the house held the shurta of Baghdad for the caliphs, and Khurasan\'s revenue was remitted to '
                          'Baghdad (Iranica "Taherids"). Recorded with the Abbasid Caliphate (P00313) as its province; the I1 example becomes the '
                          'Aghlabids (P00325).',
                reason_zh='C3（S369），S368 D5 a：呼罗珊之塔希尔家总督（821—873年）不合世袭总督案例说明（I1，v1.68）之自主继承检验第二标志：阿卜杜拉·本·塔希尔赴呼罗珊前曾为马蒙'
                          '任叙利亚与埃及总督（825—828年），家族为哈里发掌巴格达之舒尔塔，呼罗珊之岁入解送巴格达（《伊朗百科》“塔希尔王朝”）。作为阿拔斯王朝（P00313）之行省记录；'
                          'I1之例改为阿格拉布王朝（P00325）。')


# =================================================================== D6 (S368): insurgent and proclaimed governments
def clip_end(pid, old, new, src, ruler_notes=None):
    """Move every attribute and flag row of pid ending in `old` to `new`."""
    for a in list(d.attributes(pid)):
        if a['end'] == str(old):
            d.set_attribute(pid, a['attribute'], a['value_id'], a['role'], a['start'], source=X2(a['source'], src), end=str(new),
                            reason=f'C3 (S369): the polity ends {new}')
    for f in [x for x in d.t['flags'] if x['polity_id'] == pid and x['end'] == str(old)]:
        d.set_flag(pid, f['start'], source=X2(f['source'], src), end=str(new), reason=f'C3 (S369): the polity ends {new}')
    for rid, (en, zh) in (ruler_notes or {}).items():
        r = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
        d.set_ruler(rid, source=X2(r['source'], src), end=str(new), note_en=(r['note_en'].rstrip() + ' ' + en).strip(),
                    note_zh=r['note_zh'].rstrip() + zh, reason=f'C3 (S369): the polity ends {new}')


# ------------------------------------------------------------------ First Philippine Republic ends 1899 (S369 D7 a)
PHI = 'P01646'
PH_SRC = X2(W, I3W, 'britannica_aguinaldo')
sp = next(x for x in d.spans(PHI) if x['span_no'] == '1')
cut_en = sp['note_en'].index('Ends in 1901')
cut_zh = sp['note_zh'].index('止于1901年')
tail_en = sp['note_en'][sp['note_en'].index('Evidence tier'):]
tail_zh = sp['note_zh'][sp['note_zh'].index('证据等级'):]
pen = (sp['note_en'][:cut_en] + 'Ends in 1899 (C3, S369 D7 a, under the v1.57 I3 note on proclaimed governments; S144 D2 a had 1901): after the '
       'American victory in the conventional war Aguinaldo decided at Bayambang (13 November 1899) to disband the army into guerrilla commands '
       'under regional generals, and the government became itinerant; from then it held guerrilla zones that changed hands with the campaigns, '
       'not a territory with a boundary. Nominal end: 1901 (Aguinaldo captured at Palanan on 23 March 1901; he took the oath of allegiance on 1 '
       'April and called on Filipinos to accept American sovereignty on 19 April; Miguel Malvar, considered by some his successor, surrendered on '
       '16 April 1902). ' + tail_en)
pzh = (sp['note_zh'][:cut_zh] + '止于1899年（C3，S369 D7 a，依v1.57关于宣告政府之I3案例说明；S144 D2 a原作1901年）：常规战争为美军所胜后，阿奎纳多于巴扬邦决定'
       '（1899年11月13日）将军队解散为由地方将领统率之游击指挥部，政府流动无定；自此所据者为随战事易手之游击区，而非有边界之领土。名义终止：1901年（阿奎纳多1901年3月23日于巴拉南被俘，'
       '4月1日宣誓效忠，4月19日号召菲律宾人接受美国主权；或被视为其继任者之米格尔·马尔瓦尔于1902年4月16日投降）。' + tail_zh)
span_note(PHI, pen, pzh, PH_SRC, end='1899', end_precision='exact')
clip_end(PHI, 1901, 1899, PH_SRC, {'R025819': ('Listed to the dispersal of the army (13 November 1899); nominally president until his capture '
                                               '(23 March 1901) (S369 D7 a).', '列至军队解散（1899年11月13日）；名义上任总统至被俘（1901年3月23日）（S369 D7 a）。')})
d.set_phase('P01646-02', source=PH_SRC, reason='C3 (S369) D7 a',
            note_en='Short phase: a mandatory boundary (a change of government type). From the Malolos Constitution and Aguinaldo\'s election as '
                    'president (23 January 1899): the Philippine–American War from February 1899, the government\'s retreat from Malolos to Tarlac, '
                    'until the dispersal of the army into guerrilla commands (13 November 1899).',
            note_zh='短阶段：强制分界（政体变更）。自马洛洛斯宪法与阿奎纳多当选总统（1899年1月23日）起：1899年2月起之美菲战争，政府自马洛洛斯退至打拉，至军队分散为游击指挥部（1899年11月13日）止。')
d.set_measure('P01646-02', source=PH_SRC, reason='C3 (S369) D7 a',
              note_en='Area: estimate; the territory held in early 1899, before the American advance, to November 1899. Population: estimate over the '
                      'same territory (census of 1903: 7.6 million in the whole archipelago).',
              note_zh='面积：估计值；1899年初美军推进前所据之领土，至1899年11月。人口：同一领土之估计（1903年普查：全群岛760万）。')

# ------------------------------------------------------------------ Kenesary's khanate ends 1846 (S369 D8 a)
KEN = 'P01369'
KE_SRC = X2(W, I3W, I3X)
sp = next(x for x in d.spans(KEN) if x['span_no'] == '1')
old_en = ('Ends 1847: driven south to Semirechye, he attacked the Kyrgyz and was defeated and killed by Ormon Khan near Tokmok (April 1847).')
old_zh = '1847年止：被逐至七河后攻吉尔吉斯，于托克马克附近为奥尔蒙汗所败杀（1847年4月）。'
assert old_en in sp['note_en'] and old_zh in sp['note_zh']
span_note(KEN, sp['note_en'].replace(old_en, 'Ends 1846 (C3, S369 D8 a, under the v1.57 I3 note): Russian troops and the loyal sultans drove him '
                                     'out of the lands of the Junior and Middle Zhuz (1846), after the blockade on Lake Balkhash he crossed the Ili, and '
                                     'from then he led a war band in the Senior Zhuz foothills against Kokand and the Kyrgyz, holding no territory '
                                     'with a boundary. Nominal end: 1847 (defeated and killed by Ormon Khan\'s Kyrgyz near Tokmok, April 1847).'),
          sp['note_zh'].replace(old_zh, '1846年止（C3，S369 D8 a，依v1.57 I3案例说明）：俄军与归附之苏丹将其逐出小玉兹与中玉兹之地（1846年），巴尔喀什湖封锁后渡伊犁河，'
                                '此后率武装于大玉兹山麓攻浩罕与吉尔吉斯，不据有边界之领土。名义终止：1847年（1847年4月于托克马克附近为奥尔蒙汗之吉尔吉斯人所败杀）。'),
          KE_SRC, end='1846')
clip_end(KEN, 1847, 1846, KE_SRC, {'R014518': ('Listed to 1846 (driven out of the Middle Zhuz); killed in April 1847 (S369 D8 a).',
                                               '列至1846年（被逐出中玉兹）；1847年4月被杀（S369 D8 a）。')})
d.set_phase('P01369-01', source=KE_SRC, reason='C3 (S369) D8 a',
            note_en='From Kenesary\'s proclamation (1841): the council and taxes of the khanate, the attacks on the Russian forts and on Kokand\'s Syr '
                    'Darya posts, the Russian expeditions from Orenburg and Omsk, until he was driven out of the Middle Zhuz lands (1846).',
            note_zh='自克涅萨雷称汗（1841年）起：汗国之议事会与赋税，攻俄国诸堡与浩罕锡尔河诸据点，俄国自奥伦堡与鄂木斯克出兵，至其被逐出中玉兹之地（1846年）止。')
d.unlink_event('E02650', KEN, reason='C3 (S369) D8 a: the battle of 1847 falls after the polity\'s end (V33); named in the span note', source=KE_SRC)

# ------------------------------------------------------------------ Glyndŵr (S369 D9 a) and the Gagauz Republic (S369 D10 a): notes
for pid, anchor_en, anchor_zh, add_en, add_zh, src in [
        ('P02077', 'Not a restoration of the principality', '非1283年亲王国之复辟',
         'Under the v1.57 I3 note (C3, S369 D9 a): from 1401 to 1408 the English held only besieged castles and walled boroughs (Caernarfon, '
         'Beaumaris, Pembroke and others), enclaves the rising surrounded, while Owain\'s officers, courts and chancellor ran the country: a frontier, '
         'not dual power. ', '依v1.57 I3案例说明（C3，S369 D9 a）：1401至1408年英格兰人仅据受围之城堡与有城墙之市镇（卡那封、博马里斯、彭布罗克等），为起义所包围之飞地，'
         '而欧文之官员、法庭与大法官治理全境：此为边界，非双重政权。', X2(W, I3W, 'britannica_glyn_dwr')),
        ('P02027', 'D3 a: it governed', 'D3 a：其以自有',
         'Under the v1.57 I3 note (C3, S369 D10 a): the proclamation of 19 August 1990 set up a union republic separate from the Moldavian SSR, a '
         'state of its own within the Soviet federation, so the proclaimed-state limb is met, unlike the autonomies that claimed to stay inside '
         'another state (the Azerbaijan People\'s Government X0762, the Three Districts X0181, Rojava X0619, Alash X0555). ',
         '依v1.57 I3案例说明（C3，S369 D10 a）：1990年8月19日之宣告成立脱离摩尔达维亚苏维埃社会主义共和国之加盟共和国，即苏联联邦内之自有国家，故合“宣告国家”之条件，'
         '异于自称仍属他国之自治政权（阿塞拜疆人民政府X0762、三区X0181、罗贾瓦X0619、阿拉什X0555）。', X2(W, I3W))]:
    sp = next(x for x in d.spans(pid) if x['span_no'] == '1')
    assert anchor_en in sp['note_en'] and anchor_zh in sp['note_zh'], pid
    span_note(pid, sp['note_en'].replace(anchor_en, add_en + anchor_en, 1), sp['note_zh'].replace(anchor_zh, add_zh + anchor_zh, 1), src)

# ------------------------------------------------------------------ the records of the kind entered before S243 cite the note (D6 a)
WHY = {'territory': ('it held no territory with a boundary for about a year (guerrilla zones, a roving force or dual power)',
                     '其未据有边界之领土约一年（游击区、流动武装或双重政权）'),
       'no_state': ('it proclaimed no state', '其未宣告国家'),
       'duration': ('it lasted under a year', '其存续不足一年')}
rows = list(csv.DictReader(open(os.path.join('..', 'notes', 'review', 'S368-C2-insurgent-recheck.csv'), encoding='utf-8')))
n_rec = 0
for r in rows:
    if r['scope'] != 'before S243' or not r['id'].startswith('X'):
        continue
    parts = [p for p in ('territory', 'no_state', 'duration') if p in r['class'].split('+')]
    en = '; and '.join(WHY[p][0] for p in parts)
    zh = '；且'.join(WHY[p][1] for p in parts)
    x = d.exclusion(r['id'])
    if 'v1.57' in x['reason_en']:
        continue
    d.set_exclusion(r['id'], source=x['source'] or W, reason='C3 (S369), S368 D6 a',
                    reason_en=x['reason_en'].rstrip().rstrip('.') + f'. Re-checked under the v1.57 I3 note at the Stage 3 close (C3, S369): fails, as {en}.',
                    reason_zh=x['reason_zh'].rstrip().rstrip('。') + f'。第三阶段收尾依v1.57 I3案例说明复检（C3，S369）：不合，因{zh}。')
    n_rec += 1
print(f'  v1.57 sentence added to {n_rec} records')

# =================================================================== measures and ratings of the new modern phases
def phase_at(pid, start):
    return next(p['phase_id'] for p in d.phases(pid) if p['start'] == str(start))


# Portugal
p1, p2 = phase_at(POR, 1976), phase_at(POR, 1982)
POR_SRC = X2(W, 'enwiki_portugal_b22')
d.set_measure(p1, source=POR_SRC, area_kkm2='92.23', area_year='1980', area_method='published', area_source=POR_SRC, area_certainty=CT,
              population_m='9.82', population_year='1980', population_method='published', population_source=POR_SRC, population_certainty=CT,
              note_en='Area: about 92.23 thousand km² (enwiki "Portugal": 92,230 km², with the Azores and Madeira). Population: about 9.82 million '
                      '(enwiki series: 9.82 million (1980)).',
              note_zh='面积：约92.23千平方公里（英文维基“葡萄牙”：92,230平方公里，含亚速尔与马德拉）。人口：约982万（英文维基序列：1980年982万）。')
d.set_measure(p2, source=POR_SRC, area_kkm2='92.23', area_year='1985', area_method='published', area_source=POR_SRC, area_certainty=CT,
              population_m='10.03', population_year='1985', population_method='published', population_source=POR_SRC, population_certainty=CT,
              note_en='Area: about 92.23 thousand km² (as the 1976 phase). Population: about 10.03 million (enwiki "Demographics of Portugal", '
                      'vital statistics: 10,030,621 in 1985).',
              note_zh='面积：约92.23千平方公里（同1976年阶段）。人口：约1003万（英文维基“葡萄牙人口”，人口动态统计：1985年10,030,621）。')
# Armenia, Taiwan, Georgia (kept IDs keep their rows); the new phases
a2 = phase_at(ARM, 2005)
measure_like(a2, phase_at(ARM, 1998), area_year='2006', population_m='3.139', population_year='2006', population_method='published',
             note_en='Area: 29,743 km² (enwiki "Armenia"). Population: 3,139 thousand in 2006 (enwiki "Demographics of Armenia", vital '
                     'statistics).',
             note_zh='面积：29,743平方公里（英文维基“亚美尼亚”）。人口：2006年313.9万（英文维基“亚美尼亚人口”，人口动态统计）。')
t1, t2 = phase_at(TWN, 1987), phase_at(TWN, 1997)
measure_like(t2, t1, area_year='2000')
d.set_measure(t1, source=W, population_m='21.36', population_year='1995', population_method='published', population_certainty=CT,
              population_source=X2(W, 'nbs_census2000'),
              note_en='Area: 36,197 km² (Ministry of the Interior; Taiwan, Penghu, Kinmen, Matsu and outlying islands); Cliopatria draws 81,057 km² for '
                      '1950–2023, more than twice the official figure, and is not used. Population: 21.36 million at the end of 1995 (household '
                      'registration).',
              note_zh='面积：36,197平方公里（内政部；台湾、澎湖、金门、马祖及离岛）；Cliopatria 1950—2023年绘81,057平方公里，逾官方数字两倍，不采用。人口：1995年底2136万（户籍登记）。',
              reason='C3 (S369): the phase now ends 1997')
# Sri Lanka: three new phases from the old 2009– phase
for sid, py, pm, pmeth, pn_en, pn_zh in zip(LK_IDS, ('2012', '2018', '2024'), ('20.36', '21.67', '21.78'), ('census', 'estimate', 'census'),
                                             ('20.36 million (census of 2012)', '21.67 million (mid-year estimate 2018, Department of Census and Statistics)',
                                              '21.78 million (2024 census, enwiki "Sri Lanka")'),
                                             ('2036万（2012年普查）', '2167万（2018年年中估计，统计局）', '2178万（2024年普查，英文维基“斯里兰卡”）')):
    d.set_measure(sid, source=W, area_kkm2=LK_MEAS['area_kkm2'], area_year=py, area_method=LK_MEAS['area_method'],
                  area_source=LK_MEAS['area_source'], area_certainty=LK_MEAS['area_certainty'], population_m=pm, population_year=py,
                  population_method=pmeth, population_source=W, population_certainty=PB,
                  note_en=f'Area: 65.61 thousand km² (CIA World Factbook), one figure for every phase (D15). Population: {pn_en}.',
                  note_zh=f'面积：65.61千平方公里（CIA《世界概况》），各阶段取同一数值（D15）。人口：{pn_zh}。')
LK_WHY = [{'econ_why_en': 'Postwar growth of 6–8% a year on debt-financed ports and highways.', 'econ_why_zh': '战后以举债兴建港口与公路，年增长6—8%。',
           'gov_why_en': 'Executive power concentrated by the 18th Amendment (2010); a peaceful defeat at the polls (2015).',
           'gov_why_zh': '第十八修正案（2010年）集中行政权；于选举中和平落败（2015年）。'},
          {'econ_why_en': 'Slower growth and rising debt; the Easter bombings hit tourism (2019).', 'econ_why_zh': '增长放缓、债务上升；复活节爆炸重创旅游业（2019年）。',
           'gov_why_en': 'Peaceful transfers of power by election (2015, 2019); the crisis of 2018 settled by the courts.',
           'gov_why_zh': '经选举和平交接权力（2015、2019年）；2018年危机由法院解决。'},
          {'gov_why_en': 'Peaceful transfers of power by election (2019, 2024) after the protests of 2022.',
           'gov_why_zh': '2022年抗议后经选举和平交接权力（2019、2024年）。'}]
for sid, why in zip(LK_IDS, LK_WHY):
    d.set_rating(sid, source=W, rubric_version=LK_GRADES[1]['rubric_version'] or '2.1', prompt_version=LK_GRADES[1]['prompt_version'] or 'rating-v1',
                 method=LK_GRADES[1]['method'] or 'ai_assisted', rated_on=DATE, **{**LK_GRADES[0], **why})
POR_WHY = [{'econ_why_en': 'The IMF programme of 1978 and slow growth.', 'econ_why_zh': '1978年国际货币基金组织计划与缓慢增长。',
            'gov_why_en': 'Democracy consolidated under the military tutelage of the Council of the Revolution.', 'gov_why_zh': '于革命委员会之军方监护下巩固之民主。',
            'soc_why_en': 'The national health service (1979).', 'soc_why_zh': '国民医疗服务（1979年）。'},
           {'econ_why_en': 'The IMF programme of 1983, then recovery before accession.', 'econ_why_zh': '1983年国际货币基金组织计划，入盟前复苏。',
            'gov_why_en': 'Civilian democracy once the Council of the Revolution was abolished (1982).', 'gov_why_zh': '革命委员会废除（1982年）后之文官民主。',
            'soc_why_en': 'The national health service (from 1979).', 'soc_why_zh': '国民医疗服务（1979年起）。'}]
for sid, why in zip((p1, p2), POR_WHY):
    d.set_rating(sid, source=W, rubric_version=POR_G[1]['rubric_version'] or '2.1', prompt_version=POR_G[1]['prompt_version'] or 'rating-v1',
                 method=POR_G[1]['method'] or 'ai_assisted', rated_on=DATE, **{**POR_G[0], **why})
for kept, new_ in ((phase_at(ARM, 1998), a2), (t1, t2)):
    rerate(new_, kept, fresh=True)
from edit_ops import grade, DUR_T
for pid in (ARM, TWN, GEO, POR, LKA, ZIR, PHI, KEN):
    for p in d.phases(pid):
        r = next((x for x in d.t['ratings'] if x['scope_id'] == p['phase_id']), None)
        if r and r['dur'] != grade(d._age_at(pid, d._end(p['end'])), DUR_T):
            rerate(p['phase_id'])


# ------------------------------------------------------------------ follow-ups found by the validator
for x in d.t['retired_ids']:
    if x['id'] == 'X1207':
        x['reason_zh'] = 'C3（S369），S368 D4 a：齐里总督辖区合自主继承检验；齐里王朝（P00477）自972年起'
    if x['id'] == 'X1220':
        x['reason_zh'] = f'C3（S369），S368 D4 a，S369 D5 a：代布杜合自主继承检验，增列（{DEB}）'
d._touch('retired_ids')
for n in d.t['polity_names']:
    if n['polity_id'] == PHI and n['end'] == '1901':
        n['end'] = '1899'
        d._touch('polity_names')
        d._note('set_name', PHI, f'{n["name_en"]}: end 1901 -> 1899 (C3, S369 D7 a)', PH_SRC)
for eid, pid, why in (('E03665', GEO, 'the phase now starts at the amendments of 2013 (S369 D4 a)'),
                      ('E06145', ZIR, 'the polity now starts in 972; the break of 1048 opens the phase P00477-04, a derived change of '
                                      'government type')):
    ep = next(x for x in d.t['event_polities'] if x['event_id'] == eid and x['polity_id'] == pid)
    old = ep['marks']
    ep['marks'] = 'phase' if eid == 'E06145' else ''
    d._touch('event_polities')
    d._note('set_event_link', eid, f'{pid}: marks {old or "∅"} -> {ep["marks"] or "∅"} ({why})', W)
for tid in ('title.reich_minister_president', 'title.state_minister'):
    if not any(r['title_id'] == tid for r in d.t['rulers']):
        d.delete_term('titles', tid, reason='C3 (S369): no longer used after S368 D2–D3 a', source=W)

d.set_term('government_types', 'gov.rep.semi_presidential', source=X2(W, SEMIX), reason='C3 (S369), S368 D1 a: the dismissal test (v1.68)',
           definition_en='A directly elected president with a fixed term beside a prime minister and cabinet responsible to parliament (v1.45). '
                         'Subtypes by the constitution\'s dismissal test (v1.68): president-parliamentary (the president can dismiss the prime '
                         'minister: president only) and premier-presidential (he cannot: president + head of government)',
           definition_zh='直选、任期固定之总统与对议会负责之总理及内阁并立（v1.45）。亚型依宪法之罢免条款（v1.68）：总统—议会制（总统可罢免总理：仅列总统）'
                         '与总理—总统制（总统不能罢免总理：列总统与政府首脑）')
d.set_term('government_types', 'gov.rep.presidential', source=W, reason='C3 (S369), S368 D3 a',
           definition_en='President is both head of state and head of government; a prime minister or state minister under this type is not listed (v1.68)',
           definition_zh='总统兼任国家元首和政府首脑；此政体下之总理或国务部长不予列录（v1.68）')

d.save()
