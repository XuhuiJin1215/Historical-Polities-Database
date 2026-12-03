"""S225 — S3-G07-B7: the Baltic states, 1918–1940 and 1990– (East Europe, seventh batch).
Legacy polities checked, re-phased and sourced: the interwar republics of Estonia (P01076), Latvia (P01077) and Lithuania (P01078) and the restored
republics of Lithuania (P01300), Estonia (P01314) and Latvia (P01316).
No adds. Test (S217 C112): the Latvian Socialist Soviet Republic of Stučka (D1).
PROPOSED 2026-11-19 (S225). Report notes/sessions/2026-11-19-S225-G07-B7.md. Template: changes/S223_G07_B6.py.

W11 (revised S199): this script carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 Latvian Socialist Soviet Republic (C112): 'a' recorded i2_t3 (its government was set up in Moscow on Stalin's proposal at the Russian bureau of the
     Latvian party, its army was Red Army units and it was recognised by Lenin's decree within five days) | 'b' a polity 1918–1920 (local Latvian leaders
     behind a patron's army, the S128 R5 reading; held Riga five months and Latgale to January 1920).
  D2 Starts of the restored republics: 'a' as stored (Lithuania 1990: its Supreme Council declared the state re-established on 11 March 1990 and governed
     (S51); Estonia and Latvia 1991: in 1990 they declared only a transition, and declared full independence on 20 and 21 August 1991) | 'b' all three from
     1991 (none held its borders or forces before the August coup; Lithuania suspended its act for 100 days in June 1990).
  D3 Government type of the authoritarian regimes of 1926/1934–1940: 'a' gov.personalist for all three (Smetona, Päts and Ulmanis ruled by decree over a
     dissolved or tamed parliament; their movements served the leader) | 'b' gov.party for Lithuania (the Nationalist Union the only party left after 1936),
     gov.personalist for Estonia and Latvia.

Run from the repo root:  python changes/S225_G07_B7.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S225')
DATE = '2026-11-19'
W = 'enwiki'
R_ = 'ruwiki'
EE = 'reg.east_europe'
CLIO = 'cliopatria'
EST1, LVA1, LIT1, LIT2, EST2, LVA2 = 'P01076', 'P01077', 'P01078', 'P01300', 'P01314', 'P01316'
LEG = [EST1, LVA1, LIT1, LIT2, EST2, LVA2]
RSF, USSR, POL, GRE, FR3, GEREMP = 'P01068', 'P01087', 'P01075', 'P01073', 'P01033', 'P01035'
TAG = ('S3-G07-B7 (S225): ', 'S3-G07-B7（S225）：')
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

(BRIT_BS, CS_EST, CS_LVA, CS_LIT, ARCH_EST, E1418_CES, E1418_ULM, MHT_WI, LRV_GOV, LRS_SC, INTERP_MOR, TAAG_90, RIIGI_MADISE, SAEIMA_KUL,
 LRV_XXI, VALIM_EST, MHT_STU) = (
    'brit_baltic_states_independence', 'countrystudies_estonia', 'countrystudies_latvia', 'countrystudies_lithuania', 'archontology_estonia_state_elders',
    'enc1914_cesis', 'enc1914_ulmanis', 'militaryheritage_wars_independence', 'lrv_governments_1918_1940', 'lrs_supreme_council_1990', 'interpretermag_blockade_1990',
    'taagepera_baltic_elections_1990', 'riigikogu_madise_2026', 'saeima_kulbergs_2026', 'lrv_xxi_government_2026', 'valimised_president_2026', 'militaryheritage_stucka')
for args in [
        (BRIT_BS, 'Encyclopaedia Britannica, "Baltic states: Independent statehood" (read through a search extract)', 'https://www.britannica.com/place/Baltic-states/Independent-statehood', DATE,
         'Search extract: all three countries developed authoritarian systems; in Lithuania an army coup of 16–17 December 1926 installed a nationalist regime headed by '
         'Smetona; on 12 March 1934 Päts declared a state of emergency, dissolved the Vaps and ruled by decree after parliament was dissolved, legalising the regime by '
         'referendum in 1936; the communist parties were outlawed in Latvia and Lithuania throughout and in Estonia after the abortive coup of 1 December 1924.'),
        (CS_EST, 'Library of Congress Country Studies, "Estonia" (1995; read through a search extract)', 'https://countrystudies.us/estonia/5.htm', DATE,
         'Search extract: on 20 August 1991 at 11 p.m. the Supreme Council passed a final resolution declaring full independence and convened a constitutional assembly; '
         'on 5 October 1992 the Riigikogu, which replaced the transitional Supreme Council, declared its legal continuity with the prewar republic and the end of the transition.'),
        (CS_LVA, 'Library of Congress Country Studies, "Latvia" (1995; read through a search extract)', 'https://countrystudies.us/latvia/20.htm', DATE,
         'Search extract: on 4 May 1990 the Supreme Council adopted a declaration renewing the independence of the Republic of Latvia with a de facto transition period '
         'to end with elections to a restored Saeima; on 21 August 1991, in an emergency session after the Moscow coup, it declared full independence, ending the transition.'),
        (CS_LIT, 'Library of Congress Country Studies, "Lithuania: The Move Toward Independence, 1987–91" (1995; read through a search extract)', 'https://countrystudies.us/lithuania/4.htm', DATE,
         'Search extract: Moscow did not accept the legality of the independence vote and in April 1990 imposed an economic blockade lasting three months, until the '
         'Supreme Council agreed to a moratorium.'),
        (ARCH_EST, 'Archontology.org, "Estonia: State Elders: 1920–1937" and "Estonia: polity" (read through search extracts)', 'https://archontology.org/nations/estonia/00_1920_37_s.php', DATE,
         'Search extracts: Päts State Elder 21 October 1933 – 24 January 1934 and acting State Elder (riigivanema ülesannetes) 24 January 1934 – 3 September 1937; the name '
         'Republic of Estonia from 8 May 1990 and the state independence reaffirmed by the Supreme Council on 20 August 1991.'),
        (E1418_CES, '1914-1918-online. International Encyclopedia of the First World War, "Cēsis, Battle of" (read through search extracts)', 'https://encyclopedia.1914-1918-online.net/article/cesis_battle_of', DATE,
         'Search extracts: on 16 April 1919 the Germans overthrew Ulmanis\' government in Liepāja and set up the puppet government of Andrievs Niedra; Ulmanis\' government '
         'found refuge aboard a ship under the British Navy; after Cēsis Niedra\'s government left Riga on 26 June 1919 and ceased all activities.'),
        (E1418_ULM, '1914-1918-online. International Encyclopedia of the First World War, "Ulmanis, Kārlis" (read through a search extract)', 'https://encyclopedia.1914-1918-online.net/article/ulmanis-karlis/', DATE,
         'Search extract: after the coup of 16 April 1919 three governments claimed authority in Latvia: Ulmanis\', backed by the Allies; Niedra\'s, unofficially backed by '
         'Goltz; and Stučka\'s Soviet Latvia; Ulmanis\' second government returned to Riga on 8 July 1919.'),
        (MHT_WI, 'Military Heritage Tourism (militaryheritagetourism.info), "1918–1920 Wars of Independence — timeline" and "Government of Andrievs Niedra" (read through search extracts)',
         'https://militaryheritagetourism.info/history/timeline/WI', DATE,
         'Search extracts: the Latvian red riflemen units were part of the Red Army, which crossed the border on 22 November 1918; Bolshevik supporters in Moscow proclaimed '
         'the Soviet republic under Stučka; Niedra\'s cabinet existed from 10 May to 26 June 1919 beside Ulmanis\' and Stučka\'s governments.'),
        (MHT_STU, 'Military Heritage Tourism (militaryheritagetourism.info), "Pēteris Stučka" (read through a search extract)', 'https://militaryheritagetourism.info/en/military/topics/view/73', DATE,
         'Search extract: the Soviet government of Latvia was formed in Russia on 4 December 1918 and issued its manifesto on 17 December; Stučka arrived in Valka from '
         'Pskov on 21 December while the Red Army, including the Latvian rifle regiments, advanced on Riga.'),
        (LRV_GOV, 'Government of the Republic of Lithuania (lrv.lt), "Previous governments: the period 1918–1940"; Visuotinė lietuvių enciklopedija, "Lietuvos ministrai pirmininkai 1918–1940" (read through search extracts)',
         'https://lrv.lt/en/about-government/previous-governments/the-period-1918-1940/', DATE,
         'Search extracts: the governments of Voldemaras to Merkys, including Tūbelis (23 September 1929 – 24 March 1938), Mironas, Černius (28 March – 21 November 1939) '
         'and Merkys; the governments of Prunskienė (1990–1991) and Šimėnas (1991).'),
        (LRS_SC, 'Seimas of the Republic of Lithuania (lrs.lt), "Supreme Council – Reconstituent Seimas 1990–1992" (read through a search extract)',
         'https://www.lrs.lt/seimu_istorija/w3_viewer.ViewTheme-p_int_tv_id=281&p_kalb_id=2&p_org=0.htm', DATE,
         'Search extract: elected on 24 February 1990 (Sąjūdis 96 of 141 seats); Vytautas Landsbergis Chairman of the Supreme Council (Reconstituent Seimas) and head of '
         'state, 11 March 1990 – 25 November 1992.'),
        (INTERP_MOR, 'The Interpreter, "25 Years Ago, Gorbachev\'s Economic Blockade Failed to Keep Lithuania in the USSR" (2015; read through a search extract)',
         'https://www.interpretermag.com/25-years-ago-gorbachevs-economic-blockade-failed-to-keep-lithuania-in-the-ussr/', DATE,
         'Search extract: on 29 June 1990 the Supreme Council declared a 100-day moratorium on the declaration of 11 March and called for negotiations with Moscow; the talks '
         'led to nothing and on 28 December the Council reinstated the declaration.'),
        (TAAG_90, 'R. Taagepera, "The Baltic States", Electoral Studies 9:4 (1990), 303–311 (read through a search extract)', 'https://escholarship.org/content/qt6s22w6sr/qt6s22w6sr.pdf', DATE,
         'Search extract: once elected, the Lithuanian Supreme Council replaced the Lithuanian SSR with the pre-occupation title Republic of Lithuania (11 March 1990), and '
         'Estonia (30 March) and Latvia (4 May) followed, using a more cautious wording about transition from illegal Soviet occupation to full independence.'),
        (RIIGI_MADISE, 'Riigikogu press release, "Ülle Madise was elected the President of the Republic" (2 September 2026; read through a search extract)',
         'https://www.riigikogu.ee/en/pressiteated/ulle-madise-was-elected-the-president-of-the-republic/', DATE,
         'Search extract: the Riigikogu elected Ülle Madise President of the Republic at its extraordinary session with 71 votes; she took office on 12 October 2026 (OSW, 4 September 2026).'),
        (VALIM_EST, 'Estonian National Electoral Committee (valimised.ee), "Election of the President of the Republic" (2026; read through a search extract)', 'https://www.valimised.ee/en', DATE,
         'Search extract: in the first round on 2 September 2026 the Riigikogu elected Ülle Madise (71 votes; 68 needed); she was nominated by 75 members.'),
        (SAEIMA_KUL, 'Saeima press release, "Saeima approves the Cabinet formed by Andris Kulbergs" (28 May 2026; read through a search extract)',
         'https://saeima.lv/en/news/saeima-news/35891-saeima-approves-the-cabinet-formed-by-andris-kulbergs', DATE,
         'Search extract: on 28 May 2026 the Saeima gave a vote of confidence (66 to 25) to the cabinet of Andris Kulbergs (United List), Latvia\'s 43rd cabinet.'),
        (LRV_XXI, 'Government of the Republic of Lithuania (lrv.lt), "XXIst Government" (14 July 2026; read through a search extract)', 'https://lrv.lt/en/about-government/xxist-government/', DATE,
         'Search extract: the XXIst Government of the Republic of Lithuania, led by Prime Minister Mindaugas Sinkevičius, took office on 14 July 2026, when the XXth '
         'Government of Inga Ruginienė concluded its work.')]:
    d.add_source(*args)


def P(s, e, en, zh, nen, nzh):
    if e != '' and abs(int(e) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=(TAG[0] + en).strip(), note_zh=(TAG[1] + zh).strip(),
               drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEG:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. vocabulary (coordinates and QIDs from the enwiki API, 2026-11-19)
d.set_term('places', 'place.tallinn', lat='59.437', lon='24.745', wikidata='Q1770', source=W, reason='coordinates and QID from the English Wikipedia API (S225)')
d.set_term('places', 'place.kaunas', lat='54.897', lon='23.886', wikidata='Q4115712', source=W, reason='coordinates and QID from the English Wikipedia API (S225)')
for tid, en, zh, nen, nzh in [
        ('title.chairman_of_the_council_of_lithuania', 'Chairman of the Council of Lithuania', '立陶宛理事会主席',
         'Head of the Taryba, which proclaimed independence (1918) and acted as the state\'s head until the presidency (April 1919)', '立陶宛理事会（塔里巴）之首，该会宣布独立（1918年），至设总统（1919年4月）前为国家元首'),
        ('title.chairman_of_the_peoples_council', 'Chairman of the People\'s Council', '人民议会主席',
         'Head of the Tautas padome, Latvia\'s provisional parliament that proclaimed the republic (1918–1920)', '拉脱维亚临时议会人民议会（宣告共和国者）之首（1918—1920年）'),
        ('title.chairman_of_the_constituent_assembly', 'Chairman of the Constituent Assembly', '立宪会议主席',
         'Presiding officer of an elected constituent assembly who acted as head of state until a president was elected (Latvia, Lithuania 1920–1922)',
         '民选立宪会议之议长，在选出总统前代行国家元首职务（拉脱维亚、立陶宛，1920—1922年）'),
        ('title.prime_minister_in_duties_of_the_state_elder', 'Prime Minister in duties of the State Elder', '代行国务长官职务之总理',
         'Päts\'s style in Estonia from the constitution of January 1934, whose State Elder election he postponed, until the office of President-Regent (1937)',
         '佩茨自1934年1月宪法起之称号，其推迟了国务长官选举，至设摄政总统（1937年）'),
        ('title.president_regent', 'President-Regent', '摄政总统',
         'Riigihoidja: the Estonian head of state and government from 3 September 1937 to 24 April 1938, before the constitution of 1938', '国家守护者：1937年9月3日至1938年4月24日爱沙尼亚之国家元首兼政府首脑，1938年宪法之前')]:
    d.add_term('titles', id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender='n', source=W)

# ------------------------------------------------------------------ 1. polities, spans and phases
d.set_polity(EST1, enwiki='History of Estonia (1920–1939)', wikidata='Q2174038', present_day_codes='EST;RUS', source=W + ';' + R_)
d.set_polity(LVA1, wikidata='Q2369784', present_day_codes='LVA;RUS', source=R_)
d.set_polity(LIT1, wikidata='Q8272919', founder_en='Antanas Smetona', founder_zh='安塔纳斯·斯梅托纳', source=W + ';' + R_)
d.set_polity(LIT2, enwiki='Lithuania', wikidata='Q37', source=W)
d.set_polity(EST2, enwiki='Estonia', wikidata='Q191', source=W)
d.set_polity(LVA2, enwiki='Latvia', wikidata='Q211', source=W)

# --- Estonia, 1918–1940
E1_EN = ('The Salvation Committee proclaimed the independent Republic of Estonia on 24 February 1918, a day before German troops occupied the country; the '
         'Provisional Government of Konstantin Päts took power on 11 November 1918 as the Germans withdrew, and won the War of Independence against Soviet Russia and '
         'the Landeswehr (Treaty of Tartu, 2 February 1920). The constitution of 1920 (in force 21 December 1920) made the State Elder head of state and government. '
         'Päts\'s emergency rule of 12 March 1934 began the Era of Silence; the constitution of 1938 created a presidency. A republic continues through such coups (v1.9). '
         'Ends 1940: Soviet occupation (16–17 June) and annexation (6 August 1940). The diplomatic service and the government-in-exile of 1940–1991 held no territory '
         '(§3.3a). Present-day codes include Russia for Petseri and the land east of the Narva, transferred by the Soviet Union in 1944–1945. ' + T_A[0] + '1918 (the '
         'Manifesto to the Peoples of Estonia).')
E1_ZH = ('救国委员会于1918年2月24日宣告独立之爱沙尼亚共和国，次日德军占领全境；1918年11月11日德军撤离之际康斯坦丁·佩茨之临时政府掌权，于独立战争中击败苏维埃俄国与'
         '波罗的海防卫军（塔尔图条约，1920年2月2日）。1920年宪法（1920年12月21日施行）以国务长官为国家元首兼政府首脑。佩茨1934年3月12日之紧急统治开启“沉默时代”；1938年宪法设总统。'
         '共和国经此类政变而延续（v1.9）。1940年终：苏联占领（6月16—17日）与吞并（1940年8月6日）。1940—1991年之外交机构与流亡政府未控制领土（§3.3a）。现代国家代码含俄罗斯，'
         '因佩切里与纳尔瓦河以东之地于1944—1945年为苏联划出。' + T_A[1] + '1918年（《告爱沙尼亚各族人民宣言》）。')
SPN(EST1, 1, W + ';' + BRIT_BS, E1_EN, E1_ZH, start=1918, end=1940, start_precision='exact', end_precision='exact')
rp(EST1, [P(1918, 1920, 'War of Independence', '独立战争',
            'From the Provisional Government\'s takeover (November 1918): the War of Independence, the Constituent Assembly (1919), the land reform and the Treaty of Tartu, until the constitution came into force (December 1920).',
            '自临时政府掌权（1918年11月）起：独立战争，立宪会议（1919年），土地改革与塔尔图条约，至宪法施行（1920年12月）止。'),
          P(1920, 1934, 'Parliamentary republic', '议会共和国',
            'From the constitution of 1920: State Elders responsible to the Riigikogu, the cultural autonomy law (1925), the Great Depression and the Vaps referendum (1933), until Päts\'s coup (March 1934).',
            '自1920年宪法起：对国家议会负责之国务长官，文化自治法（1925年），大萧条与退伍军人联盟之公投（1933年），至佩茨政变（1934年3月）止。'),
          P(1934, 1940, 'Era of Silence', '沉默时代',
            'From Päts\'s emergency rule (12 March 1934): rule by decree, the Patriotic League, the constitution of 1938 and the bases treaty with the Soviet Union (1939), until the Soviet occupation (June 1940).',
            '自佩茨之紧急统治（1934年3月12日）起：以法令治国，祖国联盟，1938年宪法与对苏基地条约（1939年），至苏联占领（1940年6月）止。')],
   src=W + ';' + BRIT_BS)

# --- Latvia, 1918–1940
L1_EN = ('The People\'s Council proclaimed the Republic of Latvia in Riga on 18 November 1918 with Kārlis Ulmanis\' Provisional Government. The War of Independence '
         'followed against Soviet Russia and Stučka\'s Soviet Latvia (D1: recorded), the German Landeswehr coup of April 1919 and Bermondt\'s army, until the peace treaty '
         'with Soviet Russia (11 August 1920). The Constitutional Assembly (from 1 May 1920) adopted the Satversme (1922). Ulmanis\' coup of 15 May 1934 is a phase (v1.9). '
         'Ends 1940: Soviet occupation (17 June) and annexation (5 August 1940). Present-day codes include Russia for the Abrene district, transferred by the Soviet Union '
         'in 1944. ' + T_A[0] + '1918 (the proclamation of 18 November).')
L1_ZH = ('人民议会于1918年11月18日在里加宣告拉脱维亚共和国，由卡尔利斯·乌尔马尼斯之临时政府执政。继之以独立战争，对手为苏维埃俄国与斯图奇卡之苏维埃拉脱维亚（D1：入记录），'
         '1919年4月德国防卫军政变与贝尔蒙特之军，至与苏维埃俄国之和约（1920年8月11日）止。立宪会议（1920年5月1日起）通过宪法（1922年）。乌尔马尼斯1934年5月15日之政变为阶段（v1.9）。'
         '1940年终：苏联占领（6月17日）与吞并（1940年8月5日）。现代国家代码含俄罗斯，因阿布雷内县于1944年为苏联划出。' + T_A[1] + '1918年（11月18日之宣告）。')
SPN(LVA1, 1, W + ';' + BRIT_BS, L1_EN, L1_ZH, start=1918, end=1940, start_precision='exact', end_precision='exact')
rp(LVA1, [P(1918, 1920, 'War of Independence', '独立战争',
            'From the proclamation (November 1918): the Soviet invasion, the government\'s refuge at Liepāja and on the Saratov, the Niedra coup, Cēsis and Bermondt, until the Constitutional Assembly (May 1920).',
            '自宣告（1918年11月）起：苏维埃入侵，政府避于利耶帕亚与“萨拉托夫”号，涅德拉政变，采西斯之战与贝尔蒙特，至立宪会议（1920年5月）止。'),
          P(1920, 1934, 'Parliamentary republic', '议会共和国',
            'From the Constitutional Assembly (1920): the peace with Soviet Russia, the land reform, the Satversme (1922) and short coalition cabinets, until Ulmanis\' coup (May 1934).',
            '自立宪会议（1920年）起：与苏维埃俄国媾和，土地改革，宪法（1922年）与短命之联合内阁，至乌尔马尼斯政变（1934年5月）止。'),
          P(1934, 1940, 'Ulmanis regime', '乌尔马尼斯政权',
            'From Ulmanis\' coup (15 May 1934): parties and the Saeima suspended, Ulmanis president from 1936, the bases treaty with the Soviet Union (1939), until the Soviet occupation (June 1940).',
            '自乌尔马尼斯政变（1934年5月15日）起：政党与议会停止活动，1936年起乌尔马尼斯兼任总统，对苏基地条约（1939年），至苏联占领（1940年6月）止。')],
   src=W + ';' + BRIT_BS)

# --- Lithuania, 1918–1940
T1_EN = ('The Council of Lithuania proclaimed independence in Vilnius on 16 February 1918 under German occupation (Ober Ost); its election of Mindaugas II as king '
         '(July 1918) was revoked in November (X0796), and the first government of Augustinas Voldemaras took office on 11 November 1918. The Wars of Independence against '
         'the Bolsheviks, the Bermontians and Poland followed; Vilnius was lost to Poland (Żeligowski, October 1920) and Kaunas was the temporary capital to 1939. The '
         'Constituent Seimas (from 15 May 1920) adopted the constitution of 1922; the Klaipėda Region was annexed in 1923 and lost to Germany in 1939. Smetona\'s coup of '
         'December 1926 is a phase (v1.9). Ends 1940: Soviet occupation (15 June) and annexation (3 August 1940). ' + T_A[0] + '1918 (the Act of Independence of 16 February).')
T1_ZH = ('立陶宛理事会于1918年2月16日在德国占领（东方总司令部辖区）下于维尔纽斯宣布独立；其1918年7月推选明道加斯二世为国王之举于11月撤销（X0796），奥古斯丁纳斯·沃尔德马拉斯之'
         '首届政府于1918年11月11日就职。继之以对布尔什维克、贝尔蒙特军与波兰之独立战争；维尔纽斯失于波兰（热利戈夫斯基，1920年10月），至1939年以考纳斯为临时首都。立宪议会'
         '（1920年5月15日起）通过1922年宪法；1923年吞并克莱佩达地区，1939年失于德国。斯梅托纳1926年12月之政变为阶段（v1.9）。1940年终：苏联占领（6月15日）与吞并（1940年8月3日）。'
         + T_A[1] + '1918年（2月16日之《独立法令》）。')
SPN(LIT1, 1, W + ';' + BRIT_BS, T1_EN, T1_ZH, start=1918, end=1940, start_precision='exact', end_precision='exact')
rp(LIT1, [P(1918, 1920, 'Wars of Independence', '独立战争',
            'From the first government (November 1918): the provisional constitutions, Smetona\'s presidency (1919) and the wars with the Bolsheviks, the Bermontians and Poland, until the Constituent Seimas (May 1920).',
            '自首届政府（1918年11月）起：临时宪法，斯梅托纳任总统（1919年），与布尔什维克、贝尔蒙特军及波兰之战，至立宪议会（1920年5月）止。'),
          P(1920, 1926, 'Parliamentary republic', '议会共和国',
            'From the Constituent Seimas (1920): the peace with Soviet Russia, the loss of Vilnius, the constitution of 1922, the litas and the Klaipėda Revolt (1923), until the coup of December 1926.',
            '自立宪议会（1920年）起：与苏维埃俄国媾和，失维尔纽斯，1922年宪法，立特货币与克莱佩达起事（1923年），至1926年12月政变止。'),
          P(1926, 1940, 'Smetona regime', '斯梅托纳政权',
            'From the coup of 17 December 1926: Smetona\'s presidency, the constitutions of 1928 and 1938, the Polish and German ultimatums and the return of Vilnius (1939), until the Soviet occupation (June 1940).',
            '自1926年12月17日政变起：斯梅托纳总统任期，1928与1938年宪法，波兰与德国之最后通牒及维尔纽斯之归还（1939年），至苏联占领（1940年6月）止。')],
   src=W + ';' + BRIT_BS)

# --- Lithuania, 1990–
T2_EN = ('The Supreme Council elected in February 1990 adopted the Act of the Re-Establishment of the State of Lithuania on 11 March 1990, renamed the republic and '
         'elected Vytautas Landsbergis its chairman and head of state; it governed through the Soviet blockade (April–July 1990), a 100-day moratorium on the act '
         '(29 June 1990, revoked in December) and the January Events of 1991. Counted from 1990 (D2 a): a declaration by a body that already governs starts the polity '
         '(S51); recognised by the Soviet Union on 6 September 1991. The constitution of 1992 created a semi-presidential republic; NATO and the European Union from 2004. '
         'Separate from the First Republic, with which it holds itself continuous: the interruption of 50 years exceeds §3.3 criterion 5. ' + T_A[0] + '1990 (the Act of 11 March).')
T2_ZH = ('1990年2月选出之最高委员会于1990年3月11日通过《重建立陶宛国家法令》，更改国名并选维陶塔斯·兰茨贝吉斯为主席兼国家元首；历经苏联封锁（1990年4—7月）、对该法令之百日暂停'
         '（1990年6月29日，12月撤销）与1991年一月事件仍施治理。自1990年起算（D2 a）：已施治理之机构所作宣告即为政权之始（S51）；1991年9月6日获苏联承认。1992年宪法建立半总统制共和国；'
         '2004年起为北约与欧盟成员。虽自认与第一共和国一脉相承，然中断50年，超出§3.3第5项，故为另一政权。' + T_A[1] + '1990年（3月11日之法令）。')
SPN(LIT2, 1, W + ';' + LRS_SC + ';' + INTERP_MOR, T2_EN, T2_ZH)
rp(LIT2, [P(1990, 1992, 'Supreme Council', '最高委员会',
            'From the Act of 11 March 1990: the Supreme Council (Reconstituent Seimas) under Landsbergis, the blockade, the January Events and recognition (1991), until the constitution of October 1992.',
            '自1990年3月11日法令起：兰茨贝吉斯领导之最高委员会（重建议会），封锁，一月事件与获承认（1991年），至1992年10月宪法止。'),
          P(1992, 2004, 'Constitution of 1992 to accession', '1992年宪法至入盟',
            'From the constitution of 1992: directly elected presidents, the Russian withdrawal (1993), privatisation and the litas, until NATO and European Union membership (2004).',
            '自1992年宪法起：直选总统，俄军撤离（1993年），私有化与立特货币，至加入北约与欧盟（2004年）止。'),
          P(2004, '', 'NATO and European Union member', '北约与欧盟成员',
            'From the accession to NATO and the European Union (2004): the crisis of 2009, the euro (2015) and the defence build-up after Russia\'s invasion of Ukraine (2022).',
            '自加入北约与欧盟（2004年）起：2009年危机，欧元（2015年）与俄罗斯入侵乌克兰（2022年）后之国防扩充。')],
   src=W)

# --- Estonia, 1991–
E2_EN = ('The Supreme Council, elected in March 1990, declared a transition to the restoration of the Republic of Estonia (30 March 1990) and restored the name (8 May '
         '1990); during the Moscow coup it declared full independence on 20 August 1991 and convened a constitutional assembly; recognised by the Soviet Union on 6 '
         'September 1991. The constitution of 1992 created a parliamentary republic with a president elected by the Riigikogu; NATO and the European Union from 2004. '
         'Estonia holds itself legally continuous with the interwar republic, but the interruption of 51 years exceeds §3.3 criterion 5 (25 years), so it is a separate '
         'polity linked by restoration_of. Counted from 1991 (D2 a). ' + T_A[0] + '1991 (the resolution of 20 August).')
E2_ZH = ('1990年3月选出之最高委员会宣布向恢复爱沙尼亚共和国过渡（1990年3月30日）并恢复国名（1990年5月8日）；莫斯科政变期间于1991年8月20日宣布完全独立并召集立宪会议；1991年9月6日'
         '获苏联承认。1992年宪法建立议会共和制，总统由国家议会选举；2004年起为北约与欧盟成员。爱沙尼亚自认与两次大战间之共和国法律上一脉相承，然中断51年，超出§3.3第5项（25年），'
         '故为另一政权，以restoration_of相连。自1991年起算（D2 a）。' + T_A[1] + '1991年（8月20日之决议）。')
SPN(EST2, 1, W + ';' + CS_EST + ';' + TAAG_90, E2_EN, E2_ZH)
rp(EST2, [P(1991, 2004, 'Restoration and transition', '恢复与转型',
            'From the restoration of independence (August 1991): the constitution of 1992, the kroon, the Russian withdrawal (1994) and the market reforms, until NATO and European Union membership (2004).',
            '自恢复独立（1991年8月）起：1992年宪法，克朗货币，俄军撤离（1994年）与市场改革，至加入北约与欧盟（2004年）止。'),
          P(2004, '', 'NATO and European Union member', '北约与欧盟成员',
            'From the accession to NATO and the European Union (2004): the Bronze Night (2007), the euro (2011), the digital state and the defence build-up after 2022.',
            '自加入北约与欧盟（2004年）起：青铜之夜（2007年），欧元（2011年），数字国家与2022年后之国防扩充。')],
   src=W)

# --- Latvia, 1991–
L2_EN = ('The Supreme Council, elected in March 1990, adopted the declaration on the renewal of the independence of the Republic of Latvia on 4 May 1990 with a '
         'transitional period; during the Moscow coup it declared full independence on 21 August 1991; recognised by the Soviet Union on 6 September 1991. The '
         'constitution of 1922 (Satversme) was restored in full with the election of the fifth Saeima (1993); NATO and the European Union from 2004. Separate from '
         'the First Republic despite legal continuity: the interruption of 51 years exceeds §3.3 criterion 5. Counted from 1991 (D2 a). ' + T_A[0] + '1991 (the '
         'constitutional law of 21 August).')
L2_ZH = ('1990年3月选出之最高委员会于1990年5月4日通过恢复拉脱维亚共和国独立之宣言，设过渡期；莫斯科政变期间于1991年8月21日宣布完全独立；1991年9月6日获苏联承认。1922年宪法随第五届议会'
         '选出（1993年）而全面恢复；2004年起为北约与欧盟成员。虽法律上一脉相承，然中断51年，超出§3.3第5项，故与第一共和国分立。自1991年起算（D2 a）。' + T_A[1] + '1991年（8月21日之宪法性法律）。')
SPN(LVA2, 1, W + ';' + CS_LVA + ';' + TAAG_90, L2_EN, L2_ZH)
rp(LVA2, [P(1991, 2004, 'Restoration and transition', '恢复与转型',
            'From the restoration of independence (August 1991): the Satversme restored (1993), the lats, the Russian withdrawal (1994) and the citizenship debates, until NATO and European Union membership (2004).',
            '自恢复独立（1991年8月）起：恢复宪法（1993年），拉特货币，俄军撤离（1994年）与公民身份之争，至加入北约与欧盟（2004年）止。'),
          P(2004, '', 'NATO and European Union member', '北约与欧盟成员',
            'From the accession to NATO and the European Union (2004): the crisis of 2008–2010, the euro (2014) and the defence build-up after Russia\'s invasion of Ukraine (2022).',
            '自加入北约与欧盟（2004年）起：2008—2010年危机，欧元（2014年）与俄罗斯入侵乌克兰（2022年）后之国防扩充。')],
   src=W)

# ------------------------------------------------------------------ 2b. names
NAMES = [(EST1, 'official', 'Eesti Vabariik', '爱沙尼亚共和国', '', '', W, 'The state\'s name in Estonian', '国家之爱沙尼亚语名称'),
         (LVA1, 'official', 'Latvijas Republika', '拉脱维亚共和国', '', '', W, 'The state\'s name in Latvian', '国家之拉脱维亚语名称'),
         (LIT1, 'official', 'Lietuvos Respublika', '立陶宛共和国', '', '', W, 'The state\'s name in Lithuanian; "Lietuvos valstybė" in the Act of 16 February 1918', '国家之立陶宛语名称；1918年2月16日法令作“立陶宛国家”'),
         (LIT1, 'historiographic', 'interwar Lithuania', '两次大战间之立陶宛', '', '', W, 'Usual English name; the legacy row had no Chinese', '英文常用称呼')]
for pid, typ, en, zh, s, e, src, nen, nzh in NAMES:
    if typ == 'historiographic' and any(r['polity_id'] == pid and r['name_type'] == 'historiographic' for r in d.t['polity_names']):
        continue
    d.add_name(pid, typ, en, zh, start=s, end=e, source=src, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED, DROP = set(), set()
LEG_RIDS = {r['ruler_id'] for pid in LEG for r in d.rulers(pid)}
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role='head_of_government', *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', alt_en='', alt_zh='',
      src=W, lst=('enwiki', '英文维基'), acting='false'):
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=ep if e != '' else '',
             is_acting=acting, alt_name_en=alt_en, alt_name_zh=alt_zh if alt_en else '',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
PM, PRES, SE, CSC = 'title.prime_minister', 'title.president', 'title.state_elder', 'title.chairman_of_the_supreme_council'
HS = 'head_of_state'

# --- Estonia, 1918–1940 (enwiki "List of heads of government of Estonia", "State Elder of Estonia", "President of Estonia"; archontology.org)
LE1 = ('enwiki "List of heads of government of Estonia", "State Elder of Estonia"', '英文维基“爱沙尼亚政府首脑列表”“爱沙尼亚国务长官”')
SE1 = W + ';' + ARCH_EST
SE_X = ' (the State Elder was head of state and of the government)'
SE_XZ = '（国务长官兼国家元首与政府首脑）'
R(EST1, 'R019907', 'Konstantin Päts', '康斯坦丁·帕茨', 1918, 1919, PM, src=W, lst=LE1, x_en='chairman of the Council of Ministers of the Provisional Government from 24 February 1918 (in office from 11 November 1918 after the German occupation), prime minister to 9 May 1919', x_zh='自1918年2月24日为临时政府部长会议主席（德国占领结束后于1918年11月11日实际就职），任总理至1919年5月9日')
R(EST1, 'R019908', 'Otto Strandman', '奥托·斯特兰德曼', 1919, 1919, PM, src=W, lst=LE1, x_en='9 May – 18 November 1919, the first government of the Constituent Assembly', x_zh='1919年5月9日—11月18日，立宪会议首届政府')
R(EST1, 'R019909', 'Jaan Tõnisson', '扬·托尼松', 1919, 1920, PM, src=W, lst=LE1, x_en='18 November 1919 – 28 July 1920', x_zh='1919年11月18日—1920年7月28日')
R(EST1, 'R019910', 'Ado Birk', '阿多·比尔克', 1920, 1920, PM, src=W, lst=LE1, x_en='28–30 July 1920 (three days; a full appointment, not acting)', x_zh='1920年7月28—30日（三日；正式任命，非代理）')
R(EST1, 'R019911', 'Jaan Tõnisson', '扬·托尼松', 1920, 1920, PM, src=W, lst=LE1, x_en='second term, 30 July – 26 October 1920', x_zh='第二任，1920年7月30日—10月26日')
R(EST1, 'R019912', 'Ants Piip', '安茨·皮普', 1920, 1920, PM, src=W, lst=LE1, x_en='26 October – 20 December 1920, then the first State Elder', x_zh='1920年10月26日—12月20日，后为首任国务长官')
for rid, en, zh, s, e, xe, xz in [
        ('R019913', 'Ants Piip', '安茨·皮普', 1920, 1921, '20 December 1920 – 25 January 1921', '1920年12月20日—1921年1月25日'),
        ('R019914', 'Konstantin Päts', '康斯坦丁·帕茨', 1921, 1922, '25 January 1921 – 21 November 1922', '1921年1月25日—1922年11月21日'),
        ('R019915', 'Juhan Kukk', '尤汉·库克', 1922, 1923, '21 November 1922 – 2 August 1923', '1922年11月21日—1923年8月2日'),
        ('R019916', 'Konstantin Päts', '康斯坦丁·帕茨', 1923, 1924, '2 August 1923 – 26 March 1924', '1923年8月2日—1924年3月26日'),
        ('R019917', 'Friedrich Karl Akel', '弗里德里希·卡尔·阿克尔', 1924, 1924, '26 March – 16 December 1924', '1924年3月26日—12月16日'),
        ('R019918', 'Jüri Jaakson', '于里·亚克松', 1924, 1925, '16 December 1924 – 15 December 1925', '1924年12月16日—1925年12月15日'),
        ('R019919', 'Jaan Teemant', '扬·特曼特', 1925, 1927, '15 December 1925 – 9 December 1927 (three cabinets)', '1925年12月15日—1927年12月9日（三届内阁）'),
        ('R019920', 'Jaan Tõnisson', '扬·托尼松', 1927, 1928, '9 December 1927 – 4 December 1928', '1927年12月9日—1928年12月4日'),
        ('R019921', 'August Rei', '奥古斯特·雷伊', 1928, 1929, '4 December 1928 – 9 July 1929', '1928年12月4日—1929年7月9日'),
        ('R019922', 'Otto Strandman', '奥托·斯特兰德曼', 1929, 1931, '9 July 1929 – 12 February 1931', '1929年7月9日—1931年2月12日'),
        ('R019923', 'Konstantin Päts', '康斯坦丁·帕茨', 1931, 1932, '12 February 1931 – 19 February 1932', '1931年2月12日—1932年2月19日'),
        ('R019924', 'Jaan Teemant', '扬·特曼特', 1932, 1932, '19 February – 19 July 1932', '1932年2月19日—7月19日'),
        ('R019925', 'Karl August Einbund', '卡尔·奥古斯特·艾因本德', 1932, 1932, '19 July – 1 November 1932 (later Kaarel Eenpalu)', '1932年7月19日—11月1日（后名卡雷尔·恩帕卢）'),
        ('R019926', 'Konstantin Päts', '康斯坦丁·帕茨', 1932, 1933, '1 November 1932 – 18 May 1933', '1932年11月1日—1933年5月18日'),
        ('R019927', 'Jaan Tõnisson', '扬·托尼松', 1933, 1933, '18 May – 21 October 1933', '1933年5月18日—10月21日'),
        ('R019928', 'Konstantin Päts', '康斯坦丁·帕茨', 1933, 1934, '21 October 1933 – 24 January 1934, when the constitution of 1934 came into force', '1933年10月21日—1934年1月24日，1934年宪法施行')]:
    R(EST1, rid, en, zh, s, e, SE, role=HS, src=SE1, lst=LE1, x_en=xe + SE_X, x_zh=xz + SE_XZ)
R(EST1, None, 'Konstantin Päts', '康斯坦丁·帕茨', 1934, 1937, 'title.prime_minister_in_duties_of_the_state_elder', role=HS, src=SE1, lst=LE1,
  x_en='24 January 1934 – 3 September 1937: the constitution of 1934 separated a State Elder and a prime minister, but Päts postponed the State Elder election after his emergency rule of 12 March 1934 and held both offices; Kaarel Eenpalu acted as prime minister from 1935',
  x_zh='1934年1月24日—1937年9月3日：1934年宪法分设国务长官与总理，然佩茨于1934年3月12日紧急统治后推迟国务长官选举，兼掌二职；1935年起卡雷尔·恩帕卢代理总理')
R(EST1, None, 'Konstantin Päts', '康斯坦丁·帕茨', 1937, 1938, 'title.president_regent', role=HS, src=SE1, lst=LE1,
  x_en='Riigihoidja, 3 September 1937 – 24 April 1938, until his election as president under the constitution of 1938', x_zh='国家守护者，1937年9月3日—1938年4月24日，至依1938年宪法当选总统')
R(EST1, 'R019929', 'Kaarel Eenpalu', '卡雷尔·恩帕卢', 1938, 1939, PM, src=W, lst=LE1, x_en='acting from 24 April 1938, prime minister 9 May 1938 – 12 October 1939', x_zh='1938年4月24日起代理，1938年5月9日—1939年10月12日任总理')
R(EST1, 'R019930', 'Konstantin Päts', '康斯坦丁·帕茨', 1938, 1940, PRES, role=HS, src=W, lst=('enwiki "President of Estonia"', '英文维基“爱沙尼亚总统”'),
  x_en='24 April 1938 – 23 July 1940; under Soviet occupation from June 1940, deported on 30 July 1940', x_zh='1938年4月24日—1940年7月23日；1940年6月起处苏联占领下，1940年7月30日被流放')
R(EST1, 'R019931', 'Jüri Uluots', '于里·乌卢奥茨', 1939, 1940, PM, src=W, lst=LE1, x_en='12 October 1939 – 21 June 1940, when the Soviet envoy Zhdanov installed the Vares government', x_zh='1939年10月12日—1940年6月21日，苏联特使日丹诺夫扶植瓦雷斯政府')

# --- Latvia, 1918–1940 (enwiki "Prime Minister of Latvia", "President of Latvia"; WorldStatesmen; 1914-1918-online)
LL1 = ('enwiki "Prime Minister of Latvia", "President of Latvia"', '英文维基“拉脱维亚总理”“拉脱维亚总统”')
LS1 = W + ';worldstatesmen_latvia'
R(LVA1, 'R019933', 'Jānis Čakste', '雅尼斯·恰克斯特', 1918, 1920, 'title.chairman_of_the_peoples_council', role=HS, src=LS1, lst=LL1, x_en='chairman of the People\'s Council from 17 December 1918, the acting head of state, until the Constitutional Assembly (1 May 1920)', x_zh='1918年12月17日起任人民议会主席，代行国家元首，至立宪会议（1920年5月1日）')
R(LVA1, None, 'Jānis Čakste', '雅尼斯·恰克斯特', 1920, 1922, 'title.chairman_of_the_constituent_assembly', role=HS, src=LS1, lst=LL1, x_en='chairman of the Constitutional Assembly and head of state, 1 May 1920 – 14 November 1922', x_zh='立宪会议主席兼国家元首，1920年5月1日—1922年11月14日')
R(LVA1, None, 'Jānis Čakste', '雅尼斯·恰克斯特', 1922, 1927, PRES, role=HS, src=LS1, lst=LL1, x_en='elected by the first Saeima, 14 November 1922; re-elected 1925; died in office 14 March 1927 (Pauls Kalniņš acted for 25 days)', x_zh='1922年11月14日由第一届议会选出；1925年连任；1927年3月14日卒于任上（保尔斯·卡尔宁什代理25日）')
R(LVA1, 'R019942', 'Gustavs Zemgals', '古斯塔夫斯·泽姆加尔斯', 1927, 1930, PRES, role=HS, src=LS1, lst=LL1, x_en='8 April 1927 – 11 April 1930', x_zh='1927年4月8日—1930年4月11日')
R(LVA1, 'R019945', 'Alberts Kviesis', '阿尔贝茨·克维西斯', 1930, 1936, PRES, role=HS, src=LS1, lst=LL1, x_en='11 April 1930 – 10 April 1936; re-elected 1933, kept in office after Ulmanis\' coup', x_zh='1930年4月11日—1936年4月10日；1933年连任，乌尔马尼斯政变后留任')
R(LVA1, 'R019950', 'Kārlis Ulmanis', '卡尔利斯·乌尔马尼斯', 1936, 1940, PRES, role=HS, src=LS1, lst=LL1, x_en='assumed the presidency on 11 April 1936 while remaining prime minister; resigned 21 July 1940 under Soviet occupation', x_zh='1936年4月11日兼任总统并留任总理；1940年7月21日于苏联占领下辞职')
for rid, en, zh, s, e, xe, xz in [
        ('R019932', 'Kārlis Ulmanis', '卡尔利斯·乌尔马尼斯', 1918, 1921, '18 November 1918 – 18 June 1921: three provisional cabinets and the first of the Constitutional Assembly', '1918年11月18日—1921年6月18日：三届临时内阁与立宪会议首届内阁'),
        ('R019934', 'Zigfrīds Anna Meierovics', '齐格弗里德斯·安纳·迈罗维奇', 1921, 1923, '19 June 1921 – 26 January 1923 (two cabinets)', '1921年6月19日—1923年1月26日（两届内阁）'),
        ('R019935', 'Jānis Pauļuks', '雅尼斯·保卢克斯', 1923, 1923, '27 January – 27 June 1923', '1923年1月27日—6月27日'),
        ('R019936', 'Zigfrīds Anna Meierovics', '齐格弗里德斯·安纳·迈罗维奇', 1923, 1924, '28 June 1923 – 26 January 1924', '1923年6月28日—1924年1月26日'),
        ('R019937', 'Voldemārs Zāmuēls', '沃尔德马尔斯·扎姆埃尔斯', 1924, 1924, '27 January – 18 December 1924', '1924年1月27日—12月18日'),
        ('R019938', 'Hugo Celmiņš', '胡戈·切尔明什', 1924, 1925, '19 December 1924 – 23 December 1925', '1924年12月19日—1925年12月23日'),
        ('R019939', 'Kārlis Ulmanis', '卡尔利斯·乌尔马尼斯', 1925, 1926, '24 December 1925 – 6 May 1926', '1925年12月24日—1926年5月6日'),
        ('R019940', 'Arturs Alberings', '阿图尔斯·阿尔贝林斯', 1926, 1926, '7 May – 18 December 1926', '1926年5月7日—12月18日'),
        ('R019941', 'Marģers Skujenieks', '马格尔斯·斯库耶尼克斯', 1926, 1928, '19 December 1926 – 23 January 1928', '1926年12月19日—1928年1月23日'),
        ('R019943', 'Pēteris Juraševskis', '彼得里斯·尤拉舍夫斯基斯', 1928, 1928, '24 January – 30 November 1928', '1928年1月24日—11月30日'),
        ('R019944', 'Hugo Celmiņš', '胡戈·切尔明什', 1928, 1931, '1 December 1928 – 26 March 1931', '1928年12月1日—1931年3月26日'),
        ('R019946', 'Kārlis Ulmanis', '卡尔利斯·乌尔马尼斯', 1931, 1931, '27 March – 5 December 1931', '1931年3月27日—12月5日'),
        ('R019947', 'Marģers Skujenieks', '马格尔斯·斯库耶尼克斯', 1931, 1933, '6 December 1931 – 23 March 1933', '1931年12月6日—1933年3月23日'),
        ('R019948', 'Ādolfs Bļodnieks', '阿道尔夫斯·布洛德尼克斯', 1933, 1934, '24 March 1933 – 16 March 1934', '1933年3月24日—1934年3月16日'),
        ('R019949', 'Kārlis Ulmanis', '卡尔利斯·乌尔马尼斯', 1934, 1940, 'from 17 March 1934; after his coup of 15 May 1934 a non-party cabinet ruling by decree, until 19 June 1940', '1934年3月17日起；1934年5月15日政变后为以法令施政之无党派内阁，至1940年6月19日')]:
    R(LVA1, rid, en, zh, s, e, PM, src=W, lst=LL1, x_en=xe, x_zh=xz)
R(LVA1, None, 'Andrievs Niedra', '安德里耶夫斯·涅德拉', 1919, 1919, PM, role='rival_claimant', cert='disputed', src=W + ';' + E1418_CES + ';' + MHT_WI,
  lst=('enwiki "Andrievs Niedra", "Latvian Provisional Government"; 1914-1918-online', '英文维基“安德里耶夫斯·涅德拉”“拉脱维亚临时政府”；1914-1918-online'),
  x_en='head of the government installed after the German Landeswehr coup in Liepāja (16 April 1919; Oskars Borkovskis to 10 May), 10 May – 26 June 1919, in Riga from 22 May; the Allies kept recognising Ulmanis\' government on the Saratov',
  x_zh='德国防卫军于利耶帕亚政变（1919年4月16日；至5月10日为奥斯卡尔斯·博尔科夫斯基斯）后所立政府之首，1919年5月10日—6月26日，5月22日起驻里加；协约国仍承认“萨拉托夫”号上之乌尔马尼斯政府')

# --- Lithuania, 1918–1940 (enwiki "Prime Minister of Lithuania", "President of Lithuania"; lrv.lt; vle.lt)
LT1 = ('enwiki "Prime Minister of Lithuania", "President of Lithuania"', '英文维基“立陶宛总理”“立陶宛总统”')
TS1 = W + ';' + LRV_GOV
R(LIT1, None, 'Antanas Smetona', '安塔纳斯·斯梅托纳', 1918, 1919, 'title.chairman_of_the_council_of_lithuania', role=HS, src=W, lst=('enwiki "Council of Lithuania", "Antanas Smetona"', '英文维基“立陶宛理事会”“安塔纳斯·斯梅托纳”'),
  x_en='chairman of the Council of Lithuania (from September 1917), the state\'s head after the first government took office (11 November 1918), until his election as president (4 April 1919)',
  x_zh='立陶宛理事会主席（1917年9月起），首届政府就职（1918年11月11日）后为国家之首，至当选总统（1919年4月4日）')
R(LIT1, 'R019955', 'Antanas Smetona', '安塔纳斯·斯梅托纳', 1919, 1920, PRES, role=HS, src=TS1, lst=LT1, x_en='4 April 1919 – 19 June 1920, elected by the Council', x_zh='1919年4月4日—1920年6月19日，由理事会选出')
R(LIT1, 'R019958', 'Aleksandras Stulginskis', '亚历山大拉斯·斯图尔金斯基斯', 1920, 1922, 'title.chairman_of_the_constituent_assembly', role=HS, src=TS1, lst=LT1,
  x_en='chairman of the Constituent Seimas and acting president, 19 June 1920 – 21 December 1922', x_zh='立宪议会主席兼代总统，1920年6月19日—1922年12月21日')
R(LIT1, None, 'Aleksandras Stulginskis', '亚历山大拉斯·斯图尔金斯基斯', 1922, 1926, PRES, role=HS, src=TS1, lst=LT1, x_en='elected 21 December 1922, re-elected 1923; to 7 June 1926', x_zh='1922年12月21日当选，1923年连任；至1926年6月7日')
R(LIT1, 'R019963', 'Kazys Grinius', '卡济斯·格里尼乌斯', 1926, 1926, PRES, role=HS, src=TS1, lst=LT1, x_en='7 June – 17 December 1926, forced to resign by the coup; Staugaitis and Stulginskis acted for a day', x_zh='1926年6月7日—12月17日，因政变被迫辞职；施陶盖蒂斯与斯图尔金斯基斯代理一日')
R(LIT1, 'R019966', 'Antanas Smetona', '安塔纳斯·斯梅托纳', 1926, 1940, PRES, role=HS, src=TS1 + ';' + BRIT_BS, lst=LT1,
  x_en='elected by the Seimas on 19 December 1926 after the army coup; left Lithuania on 15 June 1940 as the Red Army entered (Merkys\' acting presidency and Paleckis\' are not recognised)',
  x_zh='1926年12月19日军方政变后由议会选出；1940年6月15日红军入境时离国（梅尔基斯之代总统与帕列茨基斯之职均不获承认）')
for rid, en, zh, s, e, xe, xz in [
        ('R019951', 'Augustinas Voldemaras', '奥古斯丁纳斯·沃尔德马拉斯', 1918, 1918, '11 November – 26 December 1918', '1918年11月11日—12月26日'),
        ('R019952', 'Mykolas Sleževičius', '米科拉斯·斯列热维丘斯', 1918, 1919, '26 December 1918 – 5 March 1919', '1918年12月26日—1919年3月5日'),
        ('R019953', 'Pranas Dovydaitis', '普拉纳斯·多维达伊蒂斯', 1919, 1919, '13 March – 12 April 1919', '1919年3月13日—4月12日'),
        ('R019954', 'Mykolas Sleževičius', '米科拉斯·斯列热维丘斯', 1919, 1919, '12 April – 2 October 1919', '1919年4月12日—10月2日'),
        ('R019956', 'Ernestas Galvanauskas', '埃内斯塔斯·加尔瓦纳乌斯卡斯', 1919, 1920, '7 October 1919 – 15 June 1920', '1919年10月7日—1920年6月15日'),
        ('R019957', 'Kazys Grinius', '卡济斯·格里尼乌斯', 1920, 1922, '19 June 1920 – 18 January 1922', '1920年6月19日—1922年1月18日'),
        ('R019959', 'Ernestas Galvanauskas', '埃内斯塔斯·加尔瓦纳乌斯卡斯', 1922, 1924, '2 February 1922 – 17 June 1924 (three governments)', '1922年2月2日—1924年6月17日（三届政府）'),
        ('R019960', 'Antanas Tumėnas', '安塔纳斯·图梅纳斯', 1924, 1925, '18 June 1924 – 27 January 1925', '1924年6月18日—1925年1月27日'),
        ('R019961', 'Vytautas Petrulis', '维陶塔斯·彼特鲁利斯', 1925, 1925, '4 February – 19 September 1925', '1925年2月4日—9月19日'),
        ('R019962', 'Leonas Bistras', '莱奥纳斯·比斯特拉斯', 1925, 1926, '25 September 1925 – 31 May 1926', '1925年9月25日—1926年5月31日'),
        ('R019964', 'Mykolas Sleževičius', '米科拉斯·斯列热维丘斯', 1926, 1926, '15 June – 17 December 1926, overthrown by the coup', '1926年6月15日—12月17日，为政变所推翻'),
        ('R019965', 'Augustinas Voldemaras', '奥古斯丁纳斯·沃尔德马拉斯', 1926, 1929, '17 December 1926 – 19 September 1929, dismissed by Smetona', '1926年12月17日—1929年9月19日，为斯梅托纳所罢免')]:
    R(LIT1, rid, en, zh, s, e, PM, src=TS1, lst=LT1, x_en=xe, x_zh=xz)
for en, zh, s, e, xe, xz in [
        ('Juozas Tūbelis', '尤奥扎斯·图贝利斯', 1929, 1938, '23 September 1929 – 24 March 1938 (three governments), Smetona\'s brother-in-law', '1929年9月23日—1938年3月24日（三届政府），斯梅托纳之妻舅'),
        ('Vladas Mironas', '弗拉达斯·米罗纳斯', 1938, 1939, '24 March 1938 – 28 March 1939, after the Polish ultimatum', '1938年3月24日—1939年3月28日，波兰最后通牒之后'),
        ('Jonas Černius', '约纳斯·切尔纽斯', 1939, 1939, '28 March – 21 November 1939, after the loss of Klaipėda', '1939年3月28日—11月21日，失克莱佩达之后'),
        ('Antanas Merkys', '安塔纳斯·梅尔基斯', 1939, 1940, '21 November 1939 – 15 June 1940 (acting president for two days after Smetona left; not recognised)', '1939年11月21日—1940年6月15日（斯梅托纳离国后代总统两日；不获承认）')]:
    R(LIT1, None, en, zh, s, e, PM, src=TS1, lst=LT1, x_en=xe, x_zh=xz)

# --- Lithuania, 1990– (enwiki "Prime Minister of Lithuania", "President of Lithuania"; lrs.lt; lrv.lt)
LT2 = LT1
TS2 = W + ';' + LRV_GOV
R(LIT2, 'R022852', 'Vytautas Landsbergis', '维陶塔斯·兰茨贝吉斯', 1990, 1992, CSC, role=HS, src=W + ';' + LRS_SC, lst=LT2, x_en='Chairman of the Supreme Council (Reconstituent Seimas) and head of state, 11 March 1990 – 25 November 1992', x_zh='最高委员会（重建议会）主席兼国家元首，1990年3月11日—1992年11月25日')
for rid, en, zh, s, e, xe, xz, act in [
        ('R022856', 'Algirdas Brazauskas', '阿尔吉尔达斯·布拉扎乌斯卡斯', 1992, 1998, 'acting as speaker of the Seimas from 25 November 1992, elected president 14 February 1993, in office 25 February 1993 – 25 February 1998', '1992年11月25日起以议会议长代行，1993年2月14日当选总统，1993年2月25日—1998年2月25日在任', 'false'),
        ('R022860', 'Valdas Adamkus', '瓦尔达斯·阿达姆库斯', 1998, 2003, '26 February 1998 – 26 February 2003', '1998年2月26日—2003年2月26日', 'false'),
        ('R022865', 'Rolandas Paksas', '罗兰达斯·帕克萨斯', 2003, 2004, '26 February 2003 – 6 April 2004, removed by impeachment', '2003年2月26日—2004年4月6日，遭弹劾免职', 'false'),
        ('R022866', 'Artūras Paulauskas', '阿图拉斯·保拉乌斯卡斯', 2004, 2004, 'acting as speaker of the Seimas, 6 April – 12 July 2004', '以议会议长代行，2004年4月6日—7月12日', 'true'),
        ('R022867', 'Valdas Adamkus', '瓦尔达斯·阿达姆库斯', 2004, 2009, '12 July 2004 – 12 July 2009', '2004年7月12日—2009年7月12日', 'false'),
        ('R022871', 'Dalia Grybauskaitė', '达利娅·格里包斯凯特', 2009, 2019, '12 July 2009 – 12 July 2019, re-elected 2014', '2009年7月12日—2019年7月12日，2014年连任', 'false'),
        ('R022874', 'Gitanas Nausėda', '吉塔纳斯·瑙塞达', 2019, '', 'from 12 July 2019, re-elected 2024', '2019年7月12日起，2024年连任', 'false')]:
    R(LIT2, rid, en, zh, s, e, PRES, role=HS, src=W, lst=LT2, x_en=xe, x_zh=xz, acting=act)
for rid, en, zh, s, e, xe, xz, act, src in [
        ('R022851', 'Kazimiera Prunskienė', '卡齐梅拉·普鲁斯凯内', 1990, 1991, 'chairwoman of the Council of Ministers, 17 March 1990 – 10 January 1991; Albertas Šimėnas followed for three days (10–13 January 1991)', '部长会议主席，1990年3月17日—1991年1月10日；阿尔贝塔斯·希梅纳斯继任三日（1991年1月10—13日）', 'false', TS2),
        ('R022853', 'Gediminas Vagnorius', '盖迪米纳斯·瓦格诺里乌斯', 1991, 1992, '13 January 1991 – 21 July 1992', '1991年1月13日—1992年7月21日', 'false', TS2),
        ('R022854', 'Aleksandras Abišala', '亚历山大拉斯·阿比沙拉', 1992, 1992, '21 July – 17 December 1992', '1992年7月21日—12月17日', 'false', W),
        ('R022855', 'Bronislovas Lubys', '布罗尼斯洛瓦斯·卢比斯', 1992, 1993, '17 December 1992 – 31 March 1993', '1992年12月17日—1993年3月31日', 'false', W),
        ('R022857', 'Adolfas Šleževičius', '阿道尔法斯·什列热维丘斯', 1993, 1996, '31 March 1993 – 19 March 1996', '1993年3月31日—1996年3月19日', 'false', W),
        ('R022858', 'Laurynas Stankevičius', '劳里纳斯·斯坦凯维丘斯', 1996, 1996, '19 March – 10 December 1996', '1996年3月19日—12月10日', 'false', W),
        ('R022859', 'Gediminas Vagnorius', '盖迪米纳斯·瓦格诺里乌斯', 1996, 1999, '10 December 1996 – 4 May 1999', '1996年12月10日—1999年5月4日', 'false', W),
        ('R022861', 'Rolandas Paksas', '罗兰达斯·帕克萨斯', 1999, 1999, '10 June – 27 October 1999; Irena Degutienė then acted for 15 days', '1999年6月10日—10月27日；其后伊雷娜·德古蒂埃内代理15日', 'false', W),
        ('R022862', 'Andrius Kubilius', '安德里乌斯·库比利乌斯', 1999, 2000, '11 November 1999 – 9 November 2000', '1999年11月11日—2000年11月9日', 'false', W),
        ('R022863', 'Rolandas Paksas', '罗兰达斯·帕克萨斯', 2000, 2001, '9 November 2000 – 20 June 2001; Eugenijus Gentvilas then acted for 22 days', '2000年11月9日—2001年6月20日；其后欧盖尼尤斯·根特维拉斯代理22日', 'false', W),
        ('R022864', 'Algirdas Brazauskas', '阿尔吉尔达斯·布拉扎乌斯卡斯', 2001, 2006, '12 July 2001 – 1 June 2006', '2001年7月12日—2006年6月1日', 'false', W),
        ('R022868', 'Zigmantas Balčytis', '吉格曼塔斯·巴尔奇蒂斯', 2006, 2006, 'acting, 1 June – 18 July 2006', '代理，2006年6月1日—7月18日', 'true', W),
        ('R022869', 'Gediminas Kirkilas', '盖迪米纳斯·基尔基拉斯', 2006, 2008, '18 July 2006 – 9 December 2008', '2006年7月18日—2008年12月9日', 'false', W),
        ('R022870', 'Andrius Kubilius', '安德里乌斯·库比利乌斯', 2008, 2012, '9 December 2008 – 13 December 2012', '2008年12月9日—2012年12月13日', 'false', W),
        ('R022872', 'Algirdas Butkevičius', '阿尔吉尔达斯·布特克维丘斯', 2012, 2016, '13 December 2012 – 13 December 2016', '2012年12月13日—2016年12月13日', 'false', W),
        ('R022873', 'Saulius Skvernelis', '绍利乌斯·斯克韦尔内利斯', 2016, 2020, '13 December 2016 – 11 December 2020', '2016年12月13日—2020年12月11日', 'false', W),
        ('R022875', 'Ingrida Šimonytė', '英格里达·希莫尼特', 2020, 2024, '11 December 2020 – 12 December 2024', '2020年12月11日—2024年12月12日', 'false', W),
        ('R022876', 'Gintautas Paluckas', '金陶塔斯·帕卢卡斯', 2024, 2025, '12 December 2024 – 4 August 2025, resigned', '2024年12月12日—2025年8月4日，辞职', 'false', W),
        ('R022877', 'Rimantas Šadžius', '里曼塔斯·沙久斯', 2025, 2025, 'acting, 4 August – 25 September 2025', '代理，2025年8月4日—9月25日', 'true', W),
        ('R022878', 'Inga Ruginienė', '英加·鲁吉内内', 2025, 2026, '25 September 2025 – 14 July 2026 (caretaker from 23 June 2026)', '2025年9月25日—2026年7月14日（2026年6月23日起看守）', 'false', W + ';' + LRV_XXI),
        ('R024184', 'Mindaugas Sinkevičius', '明道加斯·辛克维丘斯', 2026, '', 'from 14 July 2026, leader of the Social Democratic Party', '2026年7月14日起，社会民主党领袖', 'false', W + ';' + LRV_XXI)]:
    R(LIT2, rid, en, zh, s, e, PM, src=src, lst=LT2, x_en=xe, x_zh=xz, acting=act)
R(LIT2, None, 'Irena Degutienė', '伊雷娜·德古蒂埃内', 1999, 1999, PM, src=W, lst=LT2, acting='true', x_en='acting after Vagnorius\' resignation, 4 May – 10 June 1999', x_zh='瓦格诺里乌斯辞职后代理，1999年5月4日—6月10日')

# --- Estonia, 1991– (enwiki "List of heads of government of Estonia", "President of Estonia"; Riigikogu)
LE2 = ('enwiki "List of heads of government of Estonia", "President of Estonia"', '英文维基“爱沙尼亚政府首脑列表”“爱沙尼亚总统”')
R(EST2, 'R023036', 'Arnold Rüütel', '阿诺德·吕特尔', 1991, 1992, CSC, role=HS, src=W + ';' + CS_EST, lst=LE2, x_en='Chairman of the Supreme Council (from 1990), head of state until Meri took office (6 October 1992)', x_zh='最高委员会主席（1990年起），至梅里就职（1992年10月6日）为国家元首')
for rid, en, zh, s, e, xe, xz, src in [
        ('R023040', 'Lennart Meri', '伦纳特·梅里', 1992, 2001, '6 October 1992 – 8 October 2001', '1992年10月6日—2001年10月8日', W),
        ('R023045', 'Arnold Rüütel', '阿诺德·吕特尔', 2001, 2006, '8 October 2001 – 9 October 2006', '2001年10月8日—2006年10月9日', W),
        ('R023049', 'Toomas Hendrik Ilves', '托马斯·亨德里克·伊尔韦斯', 2006, 2016, '9 October 2006 – 10 October 2016', '2006年10月9日—2016年10月10日', W),
        ('R023051', 'Kersti Kaljulaid', '科尔斯蒂·卡尔尤莱德', 2016, 2021, '10 October 2016 – 11 October 2021', '2016年10月10日—2021年10月11日', W),
        ('R023054', 'Alar Karis', '阿拉尔·卡里斯', 2021, 2026, '11 October 2021 – 12 October 2026; did not seek a second term', '2021年10月11日—2026年10月12日；未谋连任', W + ';' + RIIGI_MADISE),
        ('R024182', 'Ülle Madise', '于勒·马迪塞', 2026, '', 'from 12 October 2026, elected by the Riigikogu on 2 September 2026 (71 votes); Chancellor of Justice 2015–2026', '2026年10月12日起，2026年9月2日由国家议会选出（71票）；2015—2026年任司法总监', W + ';' + RIIGI_MADISE + ';' + VALIM_EST)]:
    R(EST2, rid, en, zh, s, e, PRES, role=HS, src=src, lst=LE2, x_en=xe, x_zh=xz)
for rid, en, zh, s, e, xe, xz in [
        ('R023037', 'Edgar Savisaar', '埃德加·萨维萨尔', 1991, 1992, 'prime minister of the interim government from 3 April 1990 to 29 January 1992', '1990年4月3日至1992年1月29日任过渡政府总理'),
        ('R023038', 'Tiit Vähi', '蒂特·韦希', 1992, 1992, 'interim government, 29 January – 21 October 1992', '过渡政府，1992年1月29日—10月21日'),
        ('R023039', 'Mart Laar', '马特·拉尔', 1992, 1994, '21 October 1992 – 8 November 1994', '1992年10月21日—1994年11月8日'),
        ('R023041', 'Andres Tarand', '安德烈斯·塔兰德', 1994, 1995, '8 November 1994 – 17 April 1995', '1994年11月8日—1995年4月17日'),
        ('R023042', 'Tiit Vähi', '蒂特·韦希', 1995, 1997, '17 April 1995 – 17 March 1997', '1995年4月17日—1997年3月17日'),
        ('R023043', 'Mart Siimann', '马特·西曼', 1997, 1999, '17 March 1997 – 25 March 1999', '1997年3月17日—1999年3月25日'),
        ('R023044', 'Mart Laar', '马特·拉尔', 1999, 2002, '25 March 1999 – 28 January 2002', '1999年3月25日—2002年1月28日'),
        ('R023046', 'Siim Kallas', '西姆·卡拉斯', 2002, 2003, '28 January 2002 – 10 April 2003', '2002年1月28日—2003年4月10日'),
        ('R023047', 'Juhan Parts', '尤汉·帕茨', 2003, 2005, '10 April 2003 – 12 April 2005', '2003年4月10日—2005年4月12日'),
        ('R023048', 'Andrus Ansip', '安德鲁斯·安西普', 2005, 2014, '12 April 2005 – 26 March 2014', '2005年4月12日—2014年3月26日'),
        ('R023050', 'Taavi Rõivas', '塔维·罗伊瓦斯', 2014, 2016, '26 March 2014 – 23 November 2016', '2014年3月26日—2016年11月23日'),
        ('R023052', 'Jüri Ratas', '于里·拉塔斯', 2016, 2021, '23 November 2016 – 26 January 2021', '2016年11月23日—2021年1月26日'),
        ('R023053', 'Kaja Kallas', '卡娅·卡拉斯', 2021, 2024, '26 January 2021 – 22 July 2024', '2021年1月26日—2024年7月22日'),
        ('R023055', 'Kristen Michal', '克里斯滕·米哈尔', 2024, '', 'from 22 July 2024', '2024年7月22日起')]:
    R(EST2, rid, en, zh, s, e, PM, src=W, lst=LE2, x_en=xe, x_zh=xz)

# --- Latvia, 1991– (enwiki "Prime Minister of Latvia", "President of Latvia"; Saeima)
LL2 = LL1
R(LVA2, 'R023058', 'Anatolijs Gorbunovs', '阿纳托利斯·戈尔布诺夫斯', 1991, 1993, CSC, role=HS, src=W + ';' + CS_LVA, lst=LL2, x_en='Chairman of the Supreme Council (from 1990), then speaker of the fifth Saeima acting as head of state, until 8 July 1993', x_zh='最高委员会主席（1990年起），后以第五届议会议长代行国家元首，至1993年7月8日')
for rid, en, zh, s, e, xe, xz in [
        ('R023061', 'Guntis Ulmanis', '贡季斯·乌尔马尼斯', 1993, 1999, '8 July 1993 – 8 July 1999, re-elected 1996', '1993年7月8日—1999年7月8日，1996年连任'),
        ('R023067', 'Vaira Vīķe-Freiberga', '拜拉·维凯-弗赖贝尔加', 1999, 2007, '8 July 1999 – 8 July 2007, re-elected 2003', '1999年7月8日—2007年7月8日，2003年连任'),
        ('R023073', 'Valdis Zatlers', '瓦尔迪斯·扎特莱尔斯', 2007, 2011, '8 July 2007 – 8 July 2011', '2007年7月8日—2011年7月8日'),
        ('R023075', 'Andris Bērziņš', '安德里斯·贝尔津什', 2011, 2015, '8 July 2011 – 8 July 2015', '2011年7月8日—2015年7月8日'),
        ('R023077', 'Raimonds Vējonis', '赖蒙兹·韦约尼斯', 2015, 2019, '8 July 2015 – 8 July 2019', '2015年7月8日—2019年7月8日'),
        ('R023079', 'Egils Levits', '埃吉尔斯·莱维茨', 2019, 2023, '8 July 2019 – 8 July 2023', '2019年7月8日—2023年7月8日'),
        ('R023081', 'Edgars Rinkēvičs', '埃德加尔斯·林克维奇斯', 2023, '', 'from 8 July 2023', '2023年7月8日起')]:
    R(LVA2, rid, en, zh, s, e, PRES, role=HS, src=W, lst=LL2, x_en=xe, x_zh=xz)
for rid, en, zh, s, e, xe, xz, src in [
        ('R023059', 'Ivars Godmanis', '伊瓦尔斯·戈德马尼斯', 1991, 1993, 'chairman of the Council of Ministers from 7 May 1990 to 3 August 1993', '1990年5月7日至1993年8月3日任部长会议主席', W),
        ('R023060', 'Valdis Birkavs', '瓦尔迪斯·比尔卡夫斯', 1993, 1994, '3 August 1993 – 15 September 1994', '1993年8月3日—1994年9月15日', W),
        ('R023062', 'Māris Gailis', '马里斯·盖利斯', 1994, 1995, '15 September 1994 – 21 December 1995', '1994年9月15日—1995年12月21日', W),
        ('R023063', 'Andris Šķēle', '安德里斯·什克莱', 1995, 1997, '21 December 1995 – 7 August 1997', '1995年12月21日—1997年8月7日', W),
        ('R023064', 'Guntars Krasts', '贡塔尔斯·克拉斯茨', 1997, 1998, '7 August 1997 – 26 November 1998', '1997年8月7日—1998年11月26日', W),
        ('R023065', 'Vilis Krištopans', '维利斯·克里什托潘斯', 1998, 1999, '26 November 1998 – 16 July 1999', '1998年11月26日—1999年7月16日', W),
        ('R023066', 'Andris Šķēle', '安德里斯·什克莱', 1999, 2000, '16 July 1999 – 5 May 2000', '1999年7月16日—2000年5月5日', W),
        ('R023068', 'Andris Bērziņš', '安德里斯·贝尔津什', 2000, 2002, '5 May 2000 – 7 November 2002 (born 1951; not the president of 2011–2015)', '2000年5月5日—2002年11月7日（1951年生；非2011—2015年之总统）', W),
        ('R023069', 'Einars Repše', '埃纳尔斯·列普舍', 2002, 2004, '7 November 2002 – 9 March 2004', '2002年11月7日—2004年3月9日', W),
        ('R023070', 'Indulis Emsis', '因杜利斯·埃姆西斯', 2004, 2004, '9 March – 2 December 2004', '2004年3月9日—12月2日', W),
        ('R023071', 'Aigars Kalvītis', '艾加尔斯·卡尔维蒂斯', 2004, 2007, '2 December 2004 – 20 December 2007', '2004年12月2日—2007年12月20日', W),
        ('R023072', 'Ivars Godmanis', '伊瓦尔斯·戈德马尼斯', 2007, 2009, '20 December 2007 – 12 March 2009', '2007年12月20日—2009年3月12日', W),
        ('R023074', 'Valdis Dombrovskis', '瓦尔迪斯·东布罗夫斯基斯', 2009, 2014, '12 March 2009 – 22 January 2014', '2009年3月12日—2014年1月22日', W),
        ('R023076', 'Laimdota Straujuma', '莱姆多塔·斯特劳尤马', 2014, 2016, '22 January 2014 – 11 February 2016', '2014年1月22日—2016年2月11日', W),
        ('R023078', 'Māris Kučinskis', '马里斯·库钦斯基斯', 2016, 2019, '11 February 2016 – 23 January 2019', '2016年2月11日—2019年1月23日', W),
        ('R023080', 'Krišjānis Kariņš', '克里什亚尼斯·卡林什', 2019, 2023, '23 January 2019 – 15 September 2023', '2019年1月23日—2023年9月15日', W),
        ('R023082', 'Evika Siliņa', '埃维卡·西利尼亚', 2023, 2026, '15 September 2023 – 28 May 2026; resigned 14 May 2026 after the drone incidents', '2023年9月15日—2026年5月28日；2026年5月14日因无人机事件辞职', W + ';' + SAEIMA_KUL),
        ('R024183', 'Andris Kulbergs', '安德里斯·库尔贝格斯', 2026, '', 'from 28 May 2026 (United List), confirmed by the Saeima 66 to 25', '2026年5月28日起（联合名单党），议会以66比25票通过', W + ';' + SAEIMA_KUL)]:
    R(LVA2, rid, en, zh, s, e, PM, src=src, lst=LL2, x_en=xe, x_zh=xz)

LEFT = LEG_RIDS - USED - DROP
assert not LEFT, sorted(LEFT)

# ------------------------------------------------------------------ 4. attributes (§7): legacy undated rows replaced by dated rows over each whole polity
for pid in LEG:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
T, F = 'true', 'false'
def att(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=e, is_primary=primary, source=src, **kw)
def spans_of(pid):
    return [(int(s['start']), int(s['end']) if s['end'] else None) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def A(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo = max(a, s or a)
        hi = (min(b, e) if e else b) if b is not None else (e or None)
        if hi is None or lo <= hi:
            att(pid, attr, val, role, lo, '' if hi is None else hi, primary if first else F, nen, nzh, cert, src)
            first = False
AUTH = 'gov.personalist'   # D3 a
# Estonia I
A(EST1, 'government_type', 'gov.provisional', '', 0, 1920, T, 'The Provisional Government and, from April 1919, the Constituent Assembly\'s governments, until the constitution came into force (21 December 1920)', '临时政府及1919年4月起立宪会议之政府，至宪法施行（1920年12月21日）', src=W)
A(EST1, 'government_type', 'gov.rep.parliamentary', '', 1920, 1934, F, 'An assembly-based republic: the State Elder, head of state and government, depended on the Riigikogu\'s confidence', '议会主导之共和国：国务长官兼国家元首与政府首脑，倚赖国家议会之信任', src=W + ';' + ARCH_EST)
A(EST1, 'government_type', AUTH, '', 1934, 0, F, 'Päts ruled by decree under martial law with parliament dissolved and parties replaced by the Patriotic League; the constitution of 1938 kept him as president (D3 a)', '佩茨于戒严下以法令统治，议会解散，政党由祖国联盟取代；1938年宪法仍以其为总统（D3 a）', src=W + ';' + BRIT_BS)
A(EST1, 'language', 'lang.estonian', 'official', 0, 0, T, 'Estonian; the minorities had cultural autonomy (1925)', '爱沙尼亚语；少数民族享文化自治（1925年）', src=W)
A(EST1, 'ethnic_group', 'eth.estonian', 'ruling', 0, 0, T, 'Estonians, 88 per cent in 1934; Russians 8 per cent', '爱沙尼亚人，1934年占88%；俄罗斯人占8%', src=W)
A(EST1, 'religion', 'rel.protestantism', 'majority', 0, 0, T, 'Lutheran, 78 per cent in 1934; no state church after 1925', '路德宗，1934年占78%；1925年后无国教', src=W)
A(EST1, 'religion', 'rel.eastern_orthodoxy', 'minor', 0, 0, F, 'Orthodox, 19 per cent in 1934 (the autonomous Estonian Apostolic Orthodox Church)', '东正教，1934年占19%（爱沙尼亚使徒东正教会自治）', src=W)
A(EST1, 'capital', 'place.tallinn', 'seat', 0, 0, T, 'Tallinn', '塔林', src=W)
# Latvia I
A(LVA1, 'government_type', 'gov.provisional', '', 0, 1920, T, 'The People\'s Council and Ulmanis\' Provisional Government, until the Constitutional Assembly (May 1920)', '人民议会与乌尔马尼斯临时政府，至立宪会议（1920年5月）', src=W)
A(LVA1, 'government_type', 'gov.rep.parliamentary', '', 1920, 1934, F, 'The Constitutional Assembly, then the Saeima under the Satversme (1922) with a president it elected', '立宪会议，后为宪法（1922年）下之议会及其所选总统', src=W)
A(LVA1, 'government_type', AUTH, '', 1934, 0, F, 'Ulmanis ruled by decree with the Saeima and parties suspended; he took the presidency in 1936 (D3 a)', '乌尔马尼斯以法令统治，议会与政党停止活动；1936年兼任总统（D3 a）', src=W + ';' + BRIT_BS)
A(LVA1, 'language', 'lang.latvian', 'official', 0, 0, T, 'Latvian', '拉脱维亚语', src=W)
A(LVA1, 'ethnic_group', 'eth.latvian', 'ruling', 0, 0, T, 'Latvians, 76 per cent in 1935', '拉脱维亚人，1935年占76%', src=W)
A(LVA1, 'religion', 'rel.protestantism', 'majority', 0, 0, T, 'Lutheran, 55 per cent in 1935', '路德宗，1935年占55%', src=W)
A(LVA1, 'religion', 'rel.catholicism', 'major', 0, 0, F, 'Catholic, 24 per cent in 1935, mainly in Latgale', '天主教，1935年占24%，主要在拉特加莱', src=W)
A(LVA1, 'capital', 'place.riga', 'seat', 0, 0, T, 'Riga; the government sat at Liepāja and on the Saratov from January to July 1919', '里加；1919年1—7月政府驻利耶帕亚与“萨拉托夫”号', src=W)
# Lithuania I
A(LIT1, 'government_type', 'gov.provisional', '', 0, 1920, T, 'The Council of Lithuania with its provisional constitutions (November 1918, April 1919), until the Constituent Seimas (May 1920)', '立陶宛理事会及其临时宪法（1918年11月、1919年4月），至立宪议会（1920年5月）', src=W)
A(LIT1, 'government_type', 'gov.rep.parliamentary', '', 1920, 1926, F, 'The Constituent Seimas and the Seimas, which elected the president (constitution of 1922)', '立宪议会与议会，由其选举总统（1922年宪法）', src=W)
A(LIT1, 'government_type', AUTH, '', 1926, 0, F, 'Smetona\'s rule after the army coup: no Seimas 1927–1936, the constitutions of 1928 and 1938 concentrating power in the president; the Nationalist Union the only party left after 1936 (D3 a)', '军方政变后斯梅托纳之统治：1927—1936年无议会，1928与1938年宪法集权于总统；1936年后民族主义联盟为唯一政党（D3 a）', src=W + ';' + BRIT_BS)
A(LIT1, 'language', 'lang.lithuanian', 'official', 0, 0, T, 'Lithuanian', '立陶宛语', src=W)
A(LIT1, 'ethnic_group', 'eth.lithuanian', 'ruling', 0, 0, T, 'Lithuanians, 84 per cent in 1923', '立陶宛人，1923年占84%', src=W)
A(LIT1, 'religion', 'rel.catholicism', 'predominant', 0, 0, T, 'Catholic, 85 per cent in 1923; concordat of 1927', '天主教，1923年占85%；1927年政教协定', src=W)
A(LIT1, 'capital', 'place.kaunas', 'seat', 1919, 0, T, 'Kaunas, the temporary capital from January 1919; Vilnius, the constitutional capital, was returned in October 1939 but the government stayed in Kaunas', '考纳斯，1919年1月起为临时首都；宪法首都维尔纽斯于1939年10月归还，然政府仍驻考纳斯', src=W)
A(LIT1, 'capital', 'place.vilnius', 'seat', 0, 1919, F, 'Vilnius, until the government left before the Red Army (2 January 1919)', '维尔纽斯，至政府于红军到来前撤离（1919年1月2日）', src=W)
# Lithuania II
A(LIT2, 'government_type', 'gov.rep.parliamentary', '', 0, 1992, T, 'The Supreme Council under the Provisional Basic Law, its chairman head of state', '临时基本法下之最高委员会，其主席为国家元首', src=W + ';' + LRS_SC)
A(LIT2, 'government_type', 'gov.rep.semi_presidential', '', 1992, 0, F, 'Premier-presidential: a directly elected president with a government responsible to the Seimas (constitution of 1992)', '总理—总统制：直选总统，政府对议会负责（1992年宪法）', src=W)
A(LIT2, 'language', 'lang.lithuanian', 'official', 0, 0, T, 'Lithuanian', '立陶宛语', src=W)
A(LIT2, 'ethnic_group', 'eth.lithuanian', 'ruling', 0, 0, T, 'Lithuanians, 85 per cent in 2021; Poles 6.5, Russians 5 per cent', '立陶宛人，2021年占85%；波兰人6.5%，俄罗斯人5%', src=W)
A(LIT2, 'religion', 'rel.catholicism', 'majority', 0, 0, T, 'Catholic, 74 per cent in 2021', '天主教，2021年占74%', src=W)
A(LIT2, 'capital', 'place.vilnius', 'seat', 0, 0, T, 'Vilnius', '维尔纽斯', src=W)
# Estonia II
A(EST2, 'government_type', 'gov.rep.parliamentary', '', 0, 0, T, 'The transitional Supreme Council to 1992, then the Riigikogu with a president it elects (constitution of 1992)', '1992年前为过渡最高委员会，后为国家议会及其所选总统（1992年宪法）', src=W)
A(EST2, 'language', 'lang.estonian', 'official', 0, 0, T, 'Estonian', '爱沙尼亚语', src=W)
A(EST2, 'language', 'lang.russian', 'major', 0, 0, F, 'Russian, the first language of about 29 per cent (2021)', '俄语，约29%之第一语言（2021年）', src=W)
A(EST2, 'ethnic_group', 'eth.estonian', 'ruling', 0, 0, T, 'Estonians, 69 per cent in 2021 (62 per cent in 1989)', '爱沙尼亚人，2021年占69%（1989年62%）', src=W)
A(EST2, 'ethnic_group', 'eth.russian', 'major', 0, 0, F, 'Russians, 22 per cent in 2021 (30 per cent in 1989)', '俄罗斯人，2021年占22%（1989年30%）', src=W)
A(EST2, 'religion', 'rel.eastern_orthodoxy', 'minor', 0, 0, T, 'Orthodox, 16 per cent in 2021; most of the population has no religion', '东正教，2021年占16%；多数人口无宗教', src=W)
A(EST2, 'religion', 'rel.protestantism', 'small', 0, 0, F, 'Lutheran, 8 per cent in 2021', '路德宗，2021年占8%', src=W)
A(EST2, 'capital', 'place.tallinn', 'seat', 0, 0, T, 'Tallinn', '塔林', src=W)
# Latvia II
A(LVA2, 'government_type', 'gov.rep.parliamentary', '', 0, 0, T, 'The Supreme Council to 1993, then the Saeima and a president it elects (Satversme restored)', '1993年前为最高委员会，后为议会及其所选总统（恢复宪法）', src=W)
A(LVA2, 'language', 'lang.latvian', 'official', 0, 0, T, 'Latvian', '拉脱维亚语', src=W)
A(LVA2, 'language', 'lang.russian', 'major', 0, 0, F, 'Russian, the first language of about 36 per cent (2011)', '俄语，约36%之第一语言（2011年）', src=W)
A(LVA2, 'ethnic_group', 'eth.latvian', 'ruling', 0, 0, T, 'Latvians, 63 per cent in 2021 (52 per cent in 1989)', '拉脱维亚人，2021年占63%（1989年52%）', src=W)
A(LVA2, 'ethnic_group', 'eth.russian', 'major', 0, 0, F, 'Russians, 24 per cent in 2021 (34 per cent in 1989)', '俄罗斯人，2021年占24%（1989年34%）', src=W)
A(LVA2, 'religion', 'rel.protestantism', 'major', 0, 0, T, 'Lutheran, about a quarter', '路德宗，约四分之一', src=W)
A(LVA2, 'religion', 'rel.catholicism', 'major', 0, 0, F, 'Catholic, about a fifth, mainly in Latgale', '天主教，约五分之一，主要在拉特加莱', src=W)
A(LVA2, 'religion', 'rel.eastern_orthodoxy', 'minor', 0, 0, F, 'Orthodox, about a fifth, mostly Russians', '东正教，约五分之一，多为俄罗斯人', src=W)
A(LVA2, 'capital', 'place.riga', 'seat', 0, 0, T, 'Riga', '里加', src=W)

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), d._end(x['end'])) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), d._end(p['end'])))]
def M(a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh):
    return (a, ay, am, asrc, ac, p, py, pm, psrc, pc, en, zh)
def G(a, ay, name, yrs, p, py, pm, pc, pen, pzh, aen='', azh=''):
    zy = yrs.replace('–', '—')
    return M(a, ay, 'gis', CLIO, 'probable', p, py, pm, W, pc, f'Area: Cliopatria polygon "{name}" {yrs}, {a:g} thousand km² (with inland waters).' + (' ' + aen if aen else '') + ' ' + pen,
             f'面积：Cliopatria“{name}”{zy}年多边形，{a:g}千平方公里（含内陆水域）。' + azh + pzh)
CEN = lambda yr, v, en_extra='', zh_extra='': (f'Population: census of {yr}, {v} million{en_extra}.', f'人口：{yr}年普查，{v}百万{zh_extra}。')
MEAS = {
    EST1: [G(48.4, 1919, 'Estonia', '1919', 1.06, 1919, 'estimate', 'disputed', 'Population: estimate (the census of 1922 counted 1.107 million).', '人口：估计（1922年普查1.107百万）。'),
           G(48.6, 1922, 'Estonia', '1920–1935', 1.107, 1922, 'census', 'probable', *CEN(1922, '1.107')),
           G(48.3, 1937, 'Estonia', '1936–1938', 1.126, 1934, 'census', 'probable', *CEN(1934, '1.126'))],
    LVA1: [G(67.8, 1920, 'Republic of Latvia', '1920–1935', 1.596, 1920, 'census', 'probable', *CEN(1920, '1.596'), 'The polygon starts in 1920.', '多边形始于1920年。'),
           G(67.8, 1930, 'Republic of Latvia', '1920–1935', 1.9, 1930, 'census', 'probable', *CEN(1930, '1.900')),
           G(68.2, 1937, 'Republic of Latvia', '1936–1938', 1.951, 1935, 'census', 'probable', *CEN(1935, '1.951'))],
    LIT1: [G(60.5, 1919, 'Kingdom of Lithuania', '1919', 1.95, 1919, 'estimate', 'disputed', 'Population: estimate (the census of 1923 counted 2.029 million without the Klaipėda Region).', '人口：估计（1923年普查不含克莱佩达地区2.029百万）。',
             'Cliopatria labels the interwar republic "Kingdom of Lithuania".', 'Cliopatria将两次大战间之共和国标为“立陶宛王国”。'),
           G(60.3, 1923, 'Kingdom of Lithuania', '1920–1923', 2.029, 1923, 'census', 'probable', *CEN(1923, '2.029', ', without the Klaipėda Region', '，不含克莱佩达地区'), 'Without the Klaipėda Region.', '不含克莱佩达地区。'),
           G(62.6, 1935, 'Kingdom of Lithuania', '1924–1935', 2.45, 1935, 'estimate', 'disputed', 'Population: estimate (about 2.4–2.5 million with Klaipėda in the mid-1930s).', '人口：估计（1930年代中期含克莱佩达约2.4—2.5百万）。', 'With the Klaipėda Region (1923–1939).', '含克莱佩达地区（1923—1939年）。')],
    LIT2: [G(65.3, 1990, 'Republic of Lithuania', '1990–1991', 3.7, 1990, 'estimate', 'probable', 'Population: estimate (the census of 1989 counted 3.675 million).', '人口：估计（1989年普查3.675百万）。'),
           G(65.2, 2001, 'Republic of Lithuania', '1992–2023', 3.484, 2001, 'census', 'probable', *CEN(2001, '3.484')),
           G(65.2, 2021, 'Republic of Lithuania', '1992–2023', 2.811, 2021, 'census', 'probable', *CEN(2021, '2.811'))],
    EST2: [G(48.6, 2000, 'Republic of Estonia', '1992–2023', 1.37, 2000, 'census', 'probable', *CEN(2000, '1.370'), 'The land area is 45.3 thousand km².', '陆地面积45.3千平方公里。'),
           G(48.6, 2021, 'Republic of Estonia', '1992–2023', 1.332, 2021, 'census', 'probable', *CEN(2021, '1.332'))],
    LVA2: [G(67.9, 2000, 'Republic of Latvia', '1992–2023', 2.377, 2000, 'census', 'probable', *CEN(2000, '2.377'), 'The land area is 64.6 thousand km².', '陆地面积64.6千平方公里。'),
           G(67.9, 2021, 'Republic of Latvia', '1992–2023', 1.893, 2021, 'census', 'probable', *CEN(2021, '1.893'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (v[3], v[8]) if x)))
for pid in LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 6. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('Estonian Declaration of Independence', '爱沙尼亚独立宣言', 'evt.independence', 1918, 1918, [(EST1, 'party', 'start')],
     'The Salvation Committee proclaimed the Republic of Estonia in Tallinn (24 February 1918), a day before the German occupation; the Provisional Government took power on 11 November 1918.', '救国委员会于塔林宣告爱沙尼亚共和国（1918年2月24日），次日德军占领；临时政府于1918年11月11日掌权。', {}),
    ('Proclamation of the Republic of Latvia', '拉脱维亚共和国宣告', 'evt.independence', 1918, 1918, [(LVA1, 'party', 'start')],
     'The People\'s Council proclaimed independent Latvia at the Riga theatre (18 November 1918) and installed Ulmanis\' Provisional Government.', '人民议会于里加剧院宣告拉脱维亚独立（1918年11月18日），成立乌尔马尼斯临时政府。', {}),
    ('Act of Independence of Lithuania', '立陶宛独立法令', 'evt.independence', 1918, 1918, [(LIT1, 'party', 'start')],
     'The Council of Lithuania proclaimed a democratic Lithuanian state with Vilnius as its capital (16 February 1918); its first government took office on 11 November 1918.', '立陶宛理事会宣告以维尔纽斯为首都之民主立陶宛国家（1918年2月16日）；首届政府于1918年11月11日就职。', {}),
    ('Estonian War of Independence', '爱沙尼亚独立战争', 'evt.war', 1918, 1920, [(EST1, 'party', ''), (RSF, 'party', ''), (LVA1, 'party', '')],
     'Estonia, with Finnish volunteers and the British navy, drove out the Red Army (1919), defeated the Landeswehr at Cēsis and made peace at Tartu (1920).', '爱沙尼亚在芬兰志愿兵与英国海军协助下逐出红军（1919年），于采西斯击败防卫军，于塔尔图媾和（1920年）。', {}),
    ('Latvian War of Independence', '拉脱维亚独立战争', 'evt.war', 1918, 1920, [(LVA1, 'party', ''), (RSF, 'party', ''), (EST1, 'party', '')],
     'The war against Soviet Russia and Stučka\'s Soviet Latvia, the German Freikorps and Landeswehr, and Bermondt\'s West Russian army, ended by the peace of August 1920.', '对苏维埃俄国与斯图奇卡之苏维埃拉脱维亚、德国自由军团与防卫军及贝尔蒙特西俄军之战，以1920年8月和约告终。', {}),
    ('Lithuanian Wars of Independence', '立陶宛独立战争', 'evt.war', 1918, 1920, [(LIT1, 'party', ''), (RSF, 'party', ''), (POL, 'party', '')],
     'Lithuania fought the Red Army (1919), the Bermontians (1919) and Poland (1919–1920), losing Vilnius to Poland.', '立陶宛与红军（1919年）、贝尔蒙特军（1919年）及波兰（1919—1920年）作战，维尔纽斯失于波兰。', {}),
    ('Battle of Cēsis', '采西斯之战', 'evt.battle', 1919, 1919, [(EST1, 'party', ''), (LVA1, 'party', '')],
     'The Estonian army and the North Latvian Brigade defeated the Landeswehr and the Iron Division (19–23 June 1919); Niedra\'s government left Riga and Ulmanis returned on 8 July.', '爱沙尼亚军与北拉脱维亚旅击败防卫军与钢铁师（1919年6月19—23日）；涅德拉政府撤出里加，乌尔马尼斯于7月8日返回。', dict(source='enwiki;' + E1418_CES)),
    ('Treaty of Tartu (Russian–Estonian)', '塔尔图条约（俄爱）', 'evt.treaty', 1920, 1920, [(EST1, 'party', ''), (RSF, 'party', '')],
     'Soviet Russia recognised Estonia\'s independence "for all time" and ceded Petseri and the land east of the Narva (2 February 1920).', '苏维埃俄国“永远”承认爱沙尼亚独立，并割让佩切里与纳尔瓦河以东之地（1920年2月2日）。', {}),
    ('Constituent Seimas of Lithuania', '立陶宛立宪议会', 'evt.congress', 1920, 1920, [(LIT1, 'party', 'phase')],
     'The elected Constituent Seimas met in Kaunas (15 May 1920), chose Stulginskis its chairman and acting president and adopted the constitution of 1922.', '民选立宪议会于考纳斯开会（1920年5月15日），选斯图尔金斯基斯为主席兼代总统，并通过1922年宪法。', {}),
    ('Constitutional Assembly of Latvia', '拉脱维亚立宪会议', 'evt.congress', 1920, 1920, [(LVA1, 'party', 'phase')],
     'The elected Constitutional Assembly met in Riga (1 May 1920), passed the land reform and adopted the Satversme (15 February 1922).', '民选立宪会议于里加开会（1920年5月1日），通过土地改革并制定宪法（1922年2月15日）。', {}),
    ('Soviet–Lithuanian Peace Treaty', '苏立和约', 'evt.treaty', 1920, 1920, [(LIT1, 'party', ''), (RSF, 'party', '')],
     'Soviet Russia recognised Lithuania with Vilnius (12 July 1920), but Poland held the city from October 1920.', '苏维埃俄国承认含维尔纽斯之立陶宛（1920年7月12日），然波兰自1920年10月据有该城。', {}),
    ('Latvian–Soviet Peace Treaty', '拉苏和约', 'evt.treaty', 1920, 1920, [(LVA1, 'party', ''), (RSF, 'party', '')],
     'Soviet Russia recognised Latvia\'s independence and renounced all claims (Riga, 11 August 1920).', '苏维埃俄国承认拉脱维亚独立并放弃一切主张（里加，1920年8月11日）。', {}),
    ('Żeligowski\'s Mutiny', '热利戈夫斯基兵变', 'evt.invasion', 1920, 1920, [(LIT1, 'affected', ''), (POL, 'party', '')],
     'A staged mutiny of Polish troops seized Vilnius (9 October 1920) and set up Central Lithuania (X0799), annexed by Poland in 1922.', '波兰军队策划之“兵变”夺取维尔纽斯（1920年10月9日），成立中立陶宛（X0799），1922年并入波兰。', {}),
    ('Constitution of Estonia (1920)', '爱沙尼亚宪法（1920年）', 'evt.constitution', 1920, 1920, [(EST1, 'party', 'phase')],
     'The Constituent Assembly\'s constitution (adopted 15 June, in force 21 December 1920) made the Riigikogu supreme and the State Elder head of state and government.', '立宪会议之宪法（6月15日通过，1920年12月21日施行）以国家议会为最高，国务长官兼国家元首与政府首脑。', {}),
    ('Klaipėda Revolt', '克莱佩达起事', 'evt.annexation', 1923, 1923, [(LIT1, 'party', '')],
     'Lithuanian volunteers seized the Klaipėda (Memel) Region from its French-led Allied administration (January 1923); the Klaipėda Convention (1924) confirmed it as an autonomous part of Lithuania.', '立陶宛志愿者自法国主导之协约国管理下夺取克莱佩达（梅梅尔）地区（1923年1月）；克莱佩达公约（1924年）确认其为立陶宛自治部分。', {}),
    ('1924 Estonian coup attempt', '1924年爱沙尼亚政变未遂', 'evt.coup', 1924, 1924, [(EST1, 'affected', '')],
     'Some 300 Comintern-backed communists tried to seize Tallinn (1 December 1924) and were defeated within hours.', '约300名受共产国际支持之共产党人企图夺取塔林（1924年12月1日），数小时内即被击败。', dict(source='enwiki;' + BRIT_BS)),
    ('1926 Lithuanian coup d\'état', '1926年立陶宛政变', 'evt.coup', 1926, 1926, [(LIT1, 'party', 'phase')],
     'Army officers overthrew the populist–social democratic government (17 December 1926); the Seimas elected Smetona president and Voldemaras became prime minister.', '军官推翻民粹—社会民主党政府（1926年12月17日）；议会选斯梅托纳为总统，沃尔德马拉斯任总理。', dict(source='enwiki;' + BRIT_BS)),
    ('1934 Estonian coup d\'état', '1934年爱沙尼亚政变', 'evt.coup', 1934, 1934, [(EST1, 'party', 'phase')],
     'Päts and Laidoner declared a state of emergency, banned the Vaps movement and arrested its leaders (12 March 1934), then dissolved parliament: the Era of Silence.', '佩茨与莱多纳宣布紧急状态，取缔退伍军人联盟并逮捕其领袖（1934年3月12日），后解散议会：沉默时代。', dict(source='enwiki;' + BRIT_BS)),
    ('1934 Latvian coup d\'état', '1934年拉脱维亚政变', 'evt.coup', 1934, 1934, [(LVA1, 'party', 'phase')],
     'Prime Minister Ulmanis, with the army and the Aizsargi, dissolved the Saeima and banned the parties (15 May 1934).', '乌尔马尼斯总理依靠军队与保卫者团解散议会、取缔政党（1934年5月15日）。', {}),
    ('Constitution of Estonia (1938)', '爱沙尼亚宪法（1938年）', 'evt.constitution', 1938, 1938, [(EST1, 'party', '')],
     'A bicameral parliament and a strong president replaced the State Elder (in force 1 January 1938); Päts was elected president on 24 April 1938.', '两院制议会与强势总统取代国务长官（1938年1月1日施行）；佩茨于1938年4月24日当选总统。', {}),
    ('1938 Polish ultimatum to Lithuania', '1938年波兰对立陶宛最后通牒', 'evt.treaty', 1938, 1938, [(LIT1, 'affected', ''), (POL, 'party', '')],
     'Poland forced Lithuania to establish diplomatic relations (17–19 March 1938), implicitly giving up its claim to Vilnius for the time.', '波兰迫使立陶宛建立外交关系（1938年3月17—19日），暗示暂时放弃对维尔纽斯之主张。', {}),
    ('1939 German ultimatum to Lithuania', '1939年德国对立陶宛最后通牒', 'evt.treaty', 1939, 1939, [(LIT1, 'party', ''), (GRE, 'party', '')],
     'Under a German ultimatum Lithuania ceded the Klaipėda Region (22 March 1939).', '在德国最后通牒下立陶宛割让克莱佩达地区（1939年3月22日）。', {}),
    ('Molotov–Ribbentrop Pact', '苏德互不侵犯条约', 'evt.treaty', 1939, 1939, [(USSR, 'party', ''), (GRE, 'party', ''), (EST1, 'affected', ''), (LVA1, 'affected', ''), (LIT1, 'affected', '')],
     'The non-aggression pact of 23 August 1939 and its secret protocols assigned Estonia and Latvia, and from September Lithuania, to the Soviet sphere.', '1939年8月23日之互不侵犯条约及其秘密议定书将爱沙尼亚与拉脱维亚，以及9月起之立陶宛划入苏联势力范围。', {}),
    ('Soviet mutual assistance pacts with the Baltic states', '苏联与波罗的海三国互助条约', 'evt.treaty', 1939, 1939, [(USSR, 'party', ''), (EST1, 'party', ''), (LVA1, 'party', ''), (LIT1, 'party', '')],
     'Under pressure Estonia (28 September), Latvia (5 October) and Lithuania (10 October 1939, receiving Vilnius) admitted Soviet garrisons.', '迫于压力，爱沙尼亚（9月28日）、拉脱维亚（10月5日）与立陶宛（1939年10月10日，获维尔纽斯）接纳苏联驻军。', {}),
    ('Soviet occupation of the Baltic states (1940)', '苏联占领波罗的海三国（1940年）', 'evt.annexation', 1940, 1940, [(EST1, 'affected', 'end'), (LVA1, 'affected', 'end'), (LIT1, 'affected', 'end'), (USSR, 'party', '')],
     'After ultimatums the Red Army occupied Lithuania (15 June) and Estonia and Latvia (17 June 1940); rigged elections produced assemblies that asked for admission, and the USSR annexed the three states (3–6 August 1940).', '经最后通牒，红军占领立陶宛（6月15日）及爱沙尼亚与拉脱维亚（1940年6月17日）；操纵选举所产生之议会请求加入，苏联吞并三国（1940年8月3—6日）。', dict(source='enwiki;' + BRIT_BS)),
    ('Act of the Re-Establishment of the State of Lithuania', '重建立陶宛国家法令', 'evt.independence', 1990, 1990, [(LIT2, 'party', 'start'), (USSR, 'affected', '')],
     'The Supreme Council declared the state re-established and the Soviet annexation void (11 March 1990), the first such act in the Soviet Union.', '最高委员会宣布重建国家、苏联吞并无效（1990年3月11日），为苏联境内首例。', dict(source='enwiki;' + LRS_SC)),
    ('Soviet economic blockade of Lithuania', '苏联对立陶宛经济封锁', 'evt.economic_crisis', 1990, 1990, [(LIT2, 'affected', ''), (USSR, 'party', '')],
     'Moscow cut fuel and raw materials (18 April – 2 July 1990) until the Supreme Council suspended its act for 100 days (29 June); the moratorium was revoked in December.', '莫斯科切断燃料与原料供应（1990年4月18日—7月2日），至最高委员会将法令暂停百日（6月29日）；暂停于12月撤销。', dict(source='enwiki;' + INTERP_MOR + ';' + CS_LIT)),
    ('January Events (Lithuania)', '一月事件（立陶宛）', 'evt.mass_atrocity', 1991, 1991, [(LIT2, 'affected', ''), (USSR, 'party', '')],
     'Soviet troops stormed the Vilnius television tower (13 January 1991), killing 14 civilians, but did not take the Supreme Council.', '苏军强攻维尔纽斯电视塔（1991年1月13日），杀死14名平民，然未攻取最高委员会。', {}),
    ('Estonian Restoration of Independence', '爱沙尼亚恢复独立', 'evt.independence', 1991, 1991, [(EST2, 'party', 'start'), (USSR, 'affected', '')],
     'During the Moscow coup the Supreme Council declared full independence (20 August 1991, 11.02 p.m.); the Soviet Union recognised it on 6 September.', '莫斯科政变期间最高委员会宣布完全独立（1991年8月20日23时02分）；苏联于9月6日承认。', dict(source='enwiki;' + CS_EST)),
    ('Latvian declaration of full independence', '拉脱维亚宣布完全独立', 'evt.independence', 1991, 1991, [(LVA2, 'party', 'start'), (USSR, 'affected', '')],
     'In an emergency session during the Moscow coup the Supreme Council ended the transition period and declared full independence (21 August 1991).', '莫斯科政变期间最高委员会紧急会议结束过渡期，宣布完全独立（1991年8月21日）。', dict(source='enwiki;' + CS_LVA)),
    ('Constitution of Lithuania (1992)', '立陶宛宪法（1992年）', 'evt.constitution', 1992, 1992, [(LIT2, 'party', 'phase')],
     'Approved by referendum (25 October 1992): a semi-presidential republic with a directly elected president and the Seimas.', '经全民公投通过（1992年10月25日）：直选总统与议会之半总统制共和国。', {}),
    ('Constitution of Estonia (1992)', '爱沙尼亚宪法（1992年）', 'evt.constitution', 1992, 1992, [(EST2, 'party', '')],
     'Approved by referendum (28 June 1992): the Riigikogu and a president elected by it; the first elections followed in September.', '经全民公投通过（1992年6月28日）：国家议会及其所选总统；9月举行首次选举。', {}),
    ('Withdrawal of Russian troops from the Baltic states', '俄军撤离波罗的海三国', 'evt.treaty', 1993, 1994, [(LIT2, 'party', ''), (EST2, 'party', ''), (LVA2, 'party', '')],
     'The last Russian troops left Lithuania (31 August 1993) and Estonia and Latvia (31 August 1994).', '最后一批俄军撤离立陶宛（1993年8月31日）及爱沙尼亚与拉脱维亚（1994年8月31日）。', {}),
    ('2004 enlargement of NATO', '2004年北约扩大', 'evt.treaty', 2004, 2004, [(EST2, 'party', ''), (LVA2, 'party', ''), (LIT2, 'party', '')],
     'Estonia, Latvia and Lithuania joined NATO with Bulgaria, Romania, Slovakia and Slovenia (29 March 2004).', '爱沙尼亚、拉脱维亚与立陶宛与保加利亚、罗马尼亚、斯洛伐克及斯洛文尼亚同时加入北约（2004年3月29日）。', {})]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)
for pid in (EST2, LVA2, LIT2):
    d.link_event('E03627', pid, 'party', 'phase', source=W)

# ------------------------------------------------------------------ 7. records (exclusions.csv)
d.add_exclusion(name_en='Latvian Socialist Soviet Republic (Stučka)', name_zh='拉脱维亚社会主义苏维埃共和国（斯图奇卡）', start=1918, end=1920, start_precision='exact', end_precision='exact',
                outcome='i2_t3', related_polity_id=RSF, region_id=EE, source='enwiki;ruwiki;' + MHT_WI + ';' + MHT_STU + ';' + E1418_ULM,
                reason_en='Tested (S217 C112; D1 a): the Soviet government of Latvia was created in Moscow on Stalin\'s proposal at an extraordinary meeting of the Latvian '
                          'party\'s Russian bureau (23 November 1918; formed 4 December), issued its manifesto there on 17 December, was recognised by Lenin\'s decree on 22 '
                          'December and entered Riga (3 January 1919) behind the Red Army, whose Latvian rifle regiments were Red Army units; its army was merged back into '
                          'the Red Army in June 1919. It held Riga to 22 May 1919 and part of Latgale until January 1920: a state formed by its patron (T3), as the Far '
                          'Eastern Republic (X0849). Under D1 b it is added for 1918–1920 (S225)',
                reason_zh='经检验（S217 C112；D1 a）：苏维埃拉脱维亚政府乃斯大林于拉脱维亚党俄国局特别会议上提议、于莫斯科所建（1918年11月23日；12月4日组成），12月17日于彼处发表宣言，'
                          '12月22日获列宁法令承认，并随红军进入里加（1919年1月3日），其拉脱维亚步兵团即红军部队；其军队于1919年6月复并入红军。据里加至1919年5月22日，据拉特加莱一部至1920年1月：'
                          '由扶植国所建之国家（T3），同远东共和国（X0849）。若取D1 b，则以1918—1920年增列（S225）')

# ------------------------------------------------------------------ 8. administrations (W10)
d.add_administration(name_en='German occupation of Lithuania, Courland, Livonia and Estonia (Ober Ost, 1915–1918)', name_zh='德国占领立陶宛、库尔兰、利沃尼亚与爱沙尼亚（东方总司令部辖区，1915—1918年）',
                     type='military_occupation', start=1915, end=1918, admin_polity_ids=GEREMP, present_day_codes='LTU;LVA;EST;BLR;POL', wikidata='Q570767', certainty='probable', source=W,
                     note_en='The German army\'s military state in Lithuania and Courland (from 1915), extended over Livonia and Estonia in February 1918, after the Russian Empire\'s end (1917) and until the German withdrawal (November 1918).',
                     note_zh='德军于立陶宛与库尔兰之军政国家（1915年起），1918年2月扩及利沃尼亚与爱沙尼亚，俄罗斯帝国终结（1917年）后延续至德军撤离（1918年11月）。')
d.add_administration(name_en='Klaipėda Region under Allied administration (1920–1923)', name_zh='协约国管理下之克莱佩达地区（1920—1923年）', type='international_administration', start=1920, end=1923,
                     admin_polity_ids=FR3, present_day_codes='LTU', wikidata='Q161334', certainty='probable', source=W,
                     note_en='Detached from Germany by the Treaty of Versailles (in force January 1920) and run by a French high commissioner for the Conference of Ambassadors, until the Klaipėda Revolt (January 1923).',
                     note_zh='依凡尔赛条约（1920年1月生效）自德国划出，由法国高级专员代表大使会议管理，至克莱佩达起事（1923年1月）。')
d.add_administration(name_en='Reichskommissariat Ostland (1941–1944)', name_zh='东方专员辖区（1941—1944年）', type='military_occupation', start=1941, end=1944, admin_polity_ids=GRE,
                     present_day_codes='LTU;LVA;EST;BLR', wikidata='Q156031', certainty='probable', source=W,
                     note_en='The German civil administration of the occupied Baltic states and western Belarus, from the invasion of the Soviet Union (1941) until the Red Army\'s return (1944); the Soviet annexation of 1940 was not recognised by most Western states.',
                     note_zh='德国对所占领之波罗的海三国与白俄罗斯西部之民政管理，自入侵苏联（1941年）至红军返回（1944年）；多数西方国家不承认苏联1940年之吞并。')

# ------------------------------------------------------------------ 9. relations
REL = [(LIT2, USSR, 'split_from', 1990, '', 'The Act of 11 March 1990 (D2 a).', '1990年3月11日之法令（D2 a）。', 'probable')]
# (the legacy relations of the six polities are kept: split_from Soviet Russia 1918, merged_into the USSR 1940, restoration_of, split_from the USSR 1990/1991)
existing = {(r['from_id'], r['to_id'], r['type']) for r in d.t['relations']}
for f_, t_, typ, s, e, en, zh, cert in REL:
    if (f_, t_, typ) not in existing:
        d.add_relation(f_, t_, typ, start=s, end=e, certainty=cert, source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 10. Cliopatria crosswalk (v0.21, checked 2026-11-19) and flags (§7c)
CW = lambda pid, name, rel, wd, en, zh: d.set_crosswalk(pid, name, relation=rel, wikidata=wd, note_en=en, note_zh=zh, source=CLIO)
CW(EST1, 'Estonia', 'same', 'Q191', 'Snapshots 1919–1939 (48.3 to 48.6 thousand km²); its Wikidata item is present-day Estonia', '快照1919—1939年（48.3至48.6千平方公里）；其维基数据条目为现代爱沙尼亚')
CW(LVA1, 'Republic of Latvia', 'same', 'Q211', 'Snapshots 1920–1939 (67.8 to 68.2 thousand km²); the same layer name returns from 1992 (P01316)', '快照1920—1939年（67.8至68.2千平方公里）；同名图层自1992年再现（P01316）')
CW(LIT1, 'Kingdom of Lithuania', 'same', 'Q1656775', 'Snapshots 1919–1939 (59.9 to 62.6 thousand km²) of the interwar republic under a mistaken label and the QID of the 1918 kingdom (X0796)', '快照1919—1939年（59.9至62.6千平方公里），为两次大战间之共和国，标签有误且用1918年王国之QID（X0796）')
CW(LIT2, 'Republic of Lithuania', 'same', 'Q37', 'Snapshots 1990–2024 (65.2 to 65.3 thousand km²)', '快照1990—2024年（65.2至65.3千平方公里）')
CW(EST2, 'Republic of Estonia', 'same', 'Q191', 'Snapshots 1992–2024 (48.6 thousand km²); none for 1991', '快照1992—2024年（48.6千平方公里）；无1991年')
CW(LVA2, 'Republic of Latvia', 'same', 'Q211', 'Snapshots 1992–2024 (67.9 thousand km²); none for 1991; the same layer name covers 1920–1939 (P01077)', '快照1992—2024年（67.9千平方公里）；无1991年；同名图层亦覆盖1920—1939年（P01077）')
FLAGS = [(EST1, 1918, 1940, 'Flag of Estonia.svg', 'Blue-black-white tricolour', '蓝黑白三色旗', 'official',
          'The nation\'s flag (rahvuslipp) of the student society, made the national flag by the government\'s decision of 21 November 1918 and confirmed by the Flag Act of 1922 (enwiki "Flag of Estonia").',
          '学生会之民族旗，经政府1918年11月21日决定定为国旗，1922年国旗法确认（英文维基“爱沙尼亚国旗”）。'),
         (LVA1, 1918, 1940, 'Flag of Latvia.svg', 'Carmine-white-carmine flag', '胭脂红白胭脂红旗', 'official',
          'Designed by Ansis Cīrulis (1917), flown by the government from 1918 and affirmed by the Constitutional Assembly\'s decree of 15 June 1921 (enwiki "Flag of Latvia").',
          '安西斯·齐鲁利斯设计（1917年），1918年起政府使用，1921年6月15日立宪会议法令确认（英文维基“拉脱维亚国旗”）。'),
         (LIT1, 1918, 1940, 'Flag of Lithuania (1918–1940).svg', 'Yellow-green-red tricolour', '黄绿红三色旗', 'official',
          'Adopted by the Council of Lithuania on 25 April 1918 and written into the constitutions of 1922, 1928 and 1938; the interwar shades were lighter (enwiki "Flag of Lithuania").',
          '立陶宛理事会1918年4月25日通过，载入1922、1928与1938年宪法；两次大战间之色调较浅（英文维基“立陶宛国旗”）。'),
         (LIT2, 1990, '', 'Flag of Lithuania.svg', 'Yellow-green-red tricolour', '黄绿红三色旗', 'official',
          'Restored by the Supreme Soviet\'s amendment of 18 November 1988 and the constitution of 1992; the law of 26 June 1991 governs it, and its ratio became 3:5 in 2004 (enwiki).',
          '1988年11月18日最高苏维埃修宪恢复，载入1992年宪法；依1991年6月26日之法律，2004年比例改为3:5（英文维基）。'),
         (EST2, 1991, '', 'Flag of Estonia.svg', 'Blue-black-white tricolour', '蓝黑白三色旗', 'official',
          'Redeclared the national flag on 7 August 1990; the shade of blue was defined on 7 July 1992 (enwiki "Flag of Estonia").', '1990年8月7日重新宣布为国旗；1992年7月7日确定蓝色色调（英文维基“爱沙尼亚国旗”）。'),
         (LVA2, 1991, '', 'Flag of Latvia.svg', 'Carmine-white-carmine flag', '胭脂红白胭脂红旗', 'official',
          'Restored as the national flag on 15 February 1990; the law on the national flag of 1994 governs it (enwiki "Flag of Latvia").', '1990年2月15日恢复为国旗；依1994年国旗法（英文维基“拉脱维亚国旗”）。')]
for pid, s, e, f, en, zh, evd, nen, nzh in FLAGS:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #6 Western Qin (typical small state), #20 Roman Empire
#     for the upper bound; for the 20th century the Republic of Türkiye, Cyprus, Israel, Georgia and Armenia (G06) and the RSFSR (S223).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
OC = g('C', 'Ordinary for its region and time.', '同时代本地区之一般水平。')
RT = {}
RT[EST1] = [CC(g('D', 'War, requisitions and a ruined economy.', '战争、征用与经济残破。'), g('B', 'Won the War of Independence against the Red Army and the Landeswehr.', '于独立战争中击败红军与防卫军。'), OC, TC,
               g('C', 'Provisional government built a state from nothing.', '临时政府白手建国。'), g('C', 'Land reform broke up the Baltic German estates (1919).', '土地改革拆分波罗的海德意志人庄园（1919年）。')),
            CC(g('C', 'Farm exports to Britain and Germany; the kroon (1928).', '对英德出口农产品；克朗货币（1928年）。'), g('D', 'Small army; no wars.', '小型军队；无战事。'), g('B', 'Tartu University in Estonian; national literature and song festivals.', '塔尔图大学以爱沙尼亚语授课；民族文学与歌唱节。'), TC,
               g('B', 'Parliamentary institutions; cultural autonomy for minorities (1925).', '议会制度；少数民族文化自治（1925年）。'), OC),
            CC(g('C', 'Recovery after the Depression; oil-shale industry.', '大萧条后复苏；油页岩工业。'), g('D', 'Neutral; accepted Soviet bases (1939).', '中立；接纳苏联基地（1939年）。'), g('B', 'Universal schooling and national culture flourished.', '普及教育，民族文化繁荣。'), TC,
               g('C', 'Authoritarian rule by decree; parties banned.', '以法令行威权统治；政党被禁。'), OC)]
RT[LVA1] = [CC(g('D', 'War and the loss of Riga\'s industry evacuated in 1915.', '战争；里加工业于1915年被撤走。'), g('B', 'Won the war against Soviet, German and Bermondt forces.', '战胜苏维埃、德国与贝尔蒙特军。'), OC, TC,
               g('C', 'Provisional government, at times in exile on a ship.', '临时政府，一度流亡船上。'), g('D', 'Famine, Red Terror and refugees.', '饥荒、红色恐怖与难民。')),
            CC(g('C', 'Farm exports and the lats (1922); Riga\'s trade revived.', '农产品出口与拉特货币（1922年）；里加贸易复兴。'), g('D', 'Small army; no wars.', '小型军队；无战事。'), g('B', 'University of Latvia; national opera, theatre and song festivals.', '拉脱维亚大学；民族歌剧、戏剧与歌唱节。'), TC,
               g('B', 'Parliamentary rule under the Satversme.', '宪法下之议会统治。'), g('C', 'Land reform gave estates to the landless.', '土地改革将庄园分予无地者。')),
            CC(g('B', 'Butter and timber exports; high living standards for the region.', '黄油与木材出口；生活水平居本地区前列。'), g('D', 'Neutral; accepted Soviet bases (1939).', '中立；接纳苏联基地（1939年）。'), OC, g('C', 'VEF factory built the Minox camera (1938).', 'VEF工厂制造米诺克斯相机（1938年）。'),
               g('C', 'Ulmanis ruled by decree; parties banned.', '乌尔马尼斯以法令统治；政党被禁。'), OC)]
RT[LIT1] = [CC(g('D', 'War devastation and German requisitions.', '战争破坏与德国征用。'), g('C', 'Held off the Bolsheviks and Bermontians; lost Vilnius.', '抵御布尔什维克与贝尔蒙特军；失维尔纽斯。'), OC, TC,
               g('C', 'Provisional constitutions; capital lost to the Red Army.', '临时宪法；首都失于红军。'), OC),
            CC(g('C', 'Land reform, the litas (1922) and farm exports.', '土地改革，立特货币（1922年）与农产品出口。'), g('C', 'Took Klaipėda (1923); no war with Poland.', '取克莱佩达（1923年）；未与波兰交战。'), g('B', 'University of Lithuania (1922); national schooling.', '立陶宛大学（1922年）；民族教育。'), TC,
               g('B', 'Parliamentary republic; constitution of 1922.', '议会共和国；1922年宪法。'), OC),
            CC(g('C', 'Cooperative dairy and meat exports; low debt.', '合作社乳肉出口；低债务。'), g('D', 'Yielded to Polish, German and Soviet ultimatums.', '屈服于波、德、苏之最后通牒。'), g('B', 'National culture and basketball titles (1937, 1939).', '民族文化与篮球冠军（1937、1939年）。'), TC,
               g('C', 'Smetona\'s authoritarian rule.', '斯梅托纳之威权统治。'), OC)]
RT[LIT2] = [CC(g('D', 'Soviet blockade and economic collapse.', '苏联封锁与经济崩溃。'), g('D', 'No army of its own; Soviet troops present.', '无自有军队；苏军驻留。'), OC, TC,
               g('B', 'The Supreme Council held firm and won recognition.', '最高委员会坚守并获承认。'), g('C', 'Soviet-era services continued.', '苏联时期之服务延续。')),
            CC(g('C', 'Hyperinflation tamed; privatisation and growth.', '遏制恶性通胀；私有化与增长。'), g('D', 'Small forces; Russian troops left (1993).', '小型部队；俄军撤离（1993年）。'), OC, TC,
               g('B', 'Democratic institutions consolidated.', '民主制度巩固。'), g('C', 'Ordinary services; emigration.', '一般服务；人口外流。')),
            CC(g('B', 'High-income EU economy; euro (2015).', '欧盟高收入经济；欧元（2015年）。'), g('D', 'Small army under NATO cover.', '北约保护下之小型军队。'), OC, g('C', 'Lasers and fintech of regional note.', '激光与金融科技具地区影响。'),
               g('A', 'Stable democracy, rule-bound succession and EU-standard administration.', '稳定民主、依规更替与欧盟标准之行政。'), g('A', 'Very high HDI; universal health care and schooling.', '极高人类发展指数；全民医疗与教育。'))]
RT[EST2] = [CC(g('C', 'Shock therapy, the kroon (1992) and fast reform.', '休克疗法，克朗货币（1992年）与快速改革。'), g('D', 'Small forces; Russian troops left (1994).', '小型部队；俄军撤离（1994年）。'), OC, TC,
               g('B', 'Democratic institutions built quickly.', '迅速建立民主制度。'), g('C', 'Ordinary services; social costs of reform.', '一般服务；改革之社会代价。')),
            CC(g('B', 'High-income EU economy; euro (2011).', '欧盟高收入经济；欧元（2011年）。'), g('D', 'Small army under NATO cover.', '北约保护下之小型军队。'), OC, g('B', 'Skype; e-government, e-residency and digital voting.', 'Skype；电子政府、电子居民与网络投票。'),
               g('A', 'Stable democracy; digital public services widely studied abroad.', '稳定民主；数字公共服务为外国广泛借鉴。'), g('A', 'Very high HDI; universal health insurance and schooling.', '极高人类发展指数；全民医保与教育。'))]
RT[LVA2] = [CC(g('C', 'Collapse, then recovery with the lats (1993).', '崩溃后以拉特货币（1993年）复苏。'), g('D', 'Small forces; Russian troops left (1994).', '小型部队；俄军撤离（1994年）。'), OC, TC,
               g('C', 'Democracy; citizenship disputes over Russian speakers.', '民主；关于俄语居民之公民身份争议。'), g('C', 'Ordinary services; emigration.', '一般服务；人口外流。')),
            CC(g('B', 'High-income EU economy despite the 2009 crash; euro (2014).', '虽有2009年崩溃仍为欧盟高收入经济；欧元（2014年）。'), g('D', 'Small army under NATO cover.', '北约保护下之小型军队。'), OC, TC,
               g('A', 'Stable democracy, rule-bound succession and EU-standard administration.', '稳定民主、依规更替与欧盟标准之行政。'), g('A', 'Very high HDI; universal health care and schooling.', '极高人类发展指数；全民医疗与教育。'))]
RSRC = {EST1: W + ';' + BRIT_BS, LVA1: W + ';' + BRIT_BS, LIT1: W + ';' + BRIT_BS, LIT2: W, EST2: W, LVA2: W}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in LEG:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
import nominal_labels
for pid in LEG:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
