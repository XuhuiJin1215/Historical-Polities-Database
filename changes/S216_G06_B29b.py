"""S216 — S3-G06-B29b: the Caucasus after 1991, with the G06 close (B29 split into B29a/B29b by Xuhui's choice, S215).
Legacy polities checked, re-phased and sourced: the Republic of Artsakh (P01304), Georgia (P01306), the Republic of Armenia (P01310), the Republic of
Azerbaijan (P01311), the Republic of South Ossetia (P01321) and the Republic of Abkhazia (P01330). Cliopatria crosswalk C271 ("Russian-occupied territories").
G06 close: the duplicate events merged (Gulf War, Iraqi invasion of Kuwait, Battle of the Eclipse); the two "Saudi conquest of al-Hasa" rows, which are
different events, renamed with their years; the portolan flags of the Kingdom of Georgia and Mingrelia recorded (D3 a).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S216-G06-B29b.md. Template: changes/S215_G06_B29a.py.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 South Ossetia (P01321) after the treaty of 2026: 'a' ends 23 June 2026, when Gagloyev passed into Putin's administration and Marat Kambolov, a Russian
     federal official installed as prime minister a week earlier under the treaty of May 2026, became acting president (T3/V1: an outsider installed by the
     patron); the north is then an administration row (client state, 2026–). Abkhazia and Artsakh kept to their ends (their voters and leaders acted
     against their patrons) | 'b' South Ossetia kept to the present (Kambolov was appointed by its parliament and elected with 85%).
  D2 Starts of the de facto states at a proclaimed independent state (the S215 D1 reading of the Turkish Federated State): 'a' Artsakh from the
     declaration of independence of 6 January 1992 (nominal start 1991), South Ossetia from the declaration of 21 December 1991 (nominal start 1990),
     Abkhazia from the constitution of 26 November 1994 (nominal start 1992) | 'b' the legacy starts (Artsakh 1991 from the proclamation of 2 September 1991
     within the USSR; Abkhazia 1992 from the 1925 constitution of a treaty republic with Georgia).
  D3 The flag candidates carried to the G06 close: 'a' record the Kingdom of Georgia's and Mingrelia's portolan flags as `depicted` (as Trebizond, S200);
     the Safavid and Ganja candidates not recorded | 'b' record none.

Run from the repo root:  python changes/S216_G06_B29b.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S216')
ART, GEO, ARM, AZE, SOS, ABK = 'P01304', 'P01306', 'P01310', 'P01311', 'P01321', 'P01330'
LEGA = [ART, GEO, ARM, AZE, SOS, ABK]
DATE = '2026-11-18'
W = 'enwiki'
WR = 'enwiki;ruwiki'
WA = 'reg.west_asia'
RUS, USSR, UK, USA, KUW, IRQ, SAU = 'P01335', 'P01087', 'P00859', 'P00895', 'P00888', 'P01155', 'P01050'
TAG = ('S3-G06-B29b (S216): ', 'S3-G06-B29b（S216）：')
CLIO = 'cliopatria'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

UCA, RFA, RRC, RSO, CKS, EUG, JAM, APP = ('uca_dadm_karabakh', 'rferl_artsakh_dissolution_2023', 'rrc_abkhazia_constitution_1994', 'reuters_south_ossetia_2026',
                                          'caucasian_knot_south_ossetia_2026', 'eurasianet_georgia_party_ban_2026', 'jamnews_armenia_election_2026', 'ap_armenia_azerbaijan_2025')
for args in [
        (UCA, 'University of Central Arkansas, Dynamic Analysis of Dispute Management project, "46. Azerbaijan/Nagorno-Karabakh (1991–present)" (read through a search extract)',
         'https://uca.edu/politicalscience/dadm-project/europerussiacentral-asia-region/azerbaijannagorno-karabakh-1991-present', DATE,
         'Search extract: referendum of 10 December 1991; Artur Mkrtchyan chosen after the elections of 28 December 1991; direct presidential rule from Baku on 2 January 1992; '
         'Nagorno-Karabakh formally declared its independence from Azerbaijan on 6 January 1992; Azerbaijani offensive from 31 January 1992; ceasefire 12 May 1994.'),
        (RFA, 'RFE/RL, "Karabakh separatist leader says dissolution decree void" (22 December 2023), with Interfax and OC Media (28 September 2023) on the decree (read through search extracts)',
         'https://www.rferl.org/a/armenia-azerbaijan-separatists-decree/32743775.html', DATE,
         'Search extracts: Shahramanyan\'s decree of 28 September 2023 dissolved all state institutions by 1 January 2024, "and the Republic of Nagorno-Karabakh (Artsakh) ceases to exist"; '
         'after a one-day offensive the separatists agreed to disarm; on 22 December 2023, in Yerevan, Shahramanyan called the decree void.'),
        (RRC, 'Constitution of the Republic of Abkhazia of 26 November 1994, art. 1, and the Statement of the Parliament of Georgia of 1 December 1994 (Regional Research Centre, rrc.ge; read through search extracts)',
         'https://rrc.ge/law/konstA_1994_11_26_e.htm', DATE,
         'Search extracts: "The Republic of Abkhazia (Apsny) shall be a sovereign democratic state based on law"; the Georgian parliament declared null and void the "decision on independence" '
         'of 26 November 1994, the new constitution and the election of the president. The Act of State Independence followed the referendum of 3 October 1999 (12 October 1999).'),
        (RSO, 'Reuters (L. Papachristou), "Russia-backed South Ossetia elects leader close to Moscow" (19 September 2026), with Meduza/Interfax (20 September 2026) (read through search extracts)',
         'https://whbl.com/2026/09/19/russia-backed-south-ossetia-elects-leader-close-to-moscow/', DATE,
         'Search extracts: a former Russian federal official, Marat Kambolov of North Ossetia, was elected president of South Ossetia; he had been appointed prime minister in June after '
         'Alan Gagloyev stepped down to become an adviser to Putin; a treaty signed in May allows Russian citizens to hold government posts; 85.12% with 99% counted.'),
        (CKS, 'Caucasian Knot, "The President of South Ossetia resigned to pursue a career in Moscow" (23 June 2026) and "Two candidates have been nominated" (19 July 2026); '
         'Jamestown Foundation, "South Ossetia and Russia make further steps toward annexation" (2026) (read through search extracts)',
         'https://www.caucasianknot.org/articles/76363', DATE,
         'Search extracts: on 9 May Putin and Gagloyev signed the agreement on deepening allied cooperation; Gagloyev named Kambolov state adviser on 27 May, shortly after his arrival from Russia, '
         'and prime minister on 16 June, which made him acting president when Gagloyev resigned on 23 June; Gagloyev said his task was to "reunite with North Ossetia, reunite with Great Russia".'),
        (EUG, 'Eurasianet, "Georgian Dream making move to ban main opposition parties" (29 October 2026), with Georgia Today (12 November 2026) and JAMnews (2026) (read through search extracts)',
         'https://eurasianet.org/georgian-dream-making-move-to-ban-main-opposition-parties', DATE,
         'Search extracts: hearings began at the Constitutional Court on 21 October 2026 on a suit by 88 Georgian Dream MPs to ban five opposition parties; the court must rule by 24 June 2027; '
         'critics call it a move to formalise one-party rule.'),
        (JAM, 'JAMnews, "Final election results in Armenia: Pashinyan\'s party wins majority" (14 June 2026), with Interfax (15 June 2026) (read through search extracts)',
         'https://jam-news.net/final-election-results-in-armenia-pashinyans-party-wins-majority/', DATE,
         'Search extracts: at the elections of 7 June 2026 Civil Contract won 726,819 votes (49.75%) and a majority; the Strong Armenia alliance and the Armenia alliance also entered parliament.'),
        (APP, 'Associated Press (M. L. Price), "Leaders of Armenia and Azerbaijan shake hands as they join Trump, sign agreement at peace summit" (8 August 2025), with Armenpress and Tasnim/Anadolu '
         '(8 August 2026) (read through search extracts)', 'https://abc11.com/post/trump-will-meet-friday-leaders-armenia-azerbaijan-sign-us-brokered-peace-deal/17470605/', DATE,
         'Search extracts: Aliyev and Pashinyan signed a joint declaration at the White House on 8 August 2025 and their foreign ministers initialled the peace agreement; a year later it still '
         'awaited signature and ratification (Pashinyan, 8 August 2026).')]:
    d.add_source(*args)

def P(s, e, en, zh, nen, nzh):
    if abs(int(e or 2026) - int(s)) < 10 and not nen.startswith(('Short phase', 'Long phase')):
        nen, nzh = 'Short phase: ' + nen, '短阶段：' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}
def SPN(pid, n, src, en, zh, tag=True, **kw):
    d.set_span(pid, n, certainty=kw.pop('certainty', 'probable'), source=src, note_en=((TAG[0] if tag else '') + en).strip(), note_zh=((TAG[1] if tag else '') + zh).strip(), drop_phases=True, **kw)
PH = {}
def rp(pid, phases, src=W):
    PH[pid] = d.rephase(pid, phases, source=src)

for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 0. rulers outside the new spans (D2 a, D1 a): deleted before the spans move
d.delete_ruler('R023159', reason='Chairman of the Supreme Soviet of South Ossetia 10 October 1990 – 4 May 1991, before the declaration of independence of 21 December 1991 (D2 a); '
               'the proclamation of 1990 is the nominal start', source=W)
d.delete_ruler('R023214', reason='Ardzinba as chairman of the Supreme Council 23 July 1992 – 26 November 1994, before the constitution of 26 November 1994 (D2 a); his presidency '
               'from that day is R023215', source=W + ';' + RRC)

# ------------------------------------------------------------------ 1. Georgia (P01306)
GE = ('Georgia, independent by the Act of Restoration of Independence of 9 April 1991 (after the referendum of 31 March), restoring the Democratic Republic of Georgia of 1918 '
      '(P01072); more than 25 years after 1921, so a new polity (§3.3). Gamsakhurdia was overthrown in the Tbilisi war (December 1991 – 6 January 1992); the Military Council and '
      'then the State Council under Shevardnadze ruled until the constitution of 1995. The wars of 1991–1993 left South Ossetia and Abkhazia outside the government\'s control '
      '(P01321, P01330; their land is not counted in Georgia\'s measures, §7b), and Adjara under Abashidze was autonomous in practice until 2004. The Rose Revolution (2003), the '
      'war with Russia (2008), the first transfer of power by election (2012) and the parliamentary system (2018) are phases. Since the disputed election of 2024 Georgian Dream '
      'has governed against mass protests, and its suit to ban five opposition parties was before the Constitutional Court in November 2026 (Eurasianet). ' + T_A[0] + '1991 (the Act of Restoration).')
GEz = ('格鲁吉亚，依1991年4月9日《恢复独立法》（3月31日公投后）独立，恢复1918年格鲁吉亚民主共和国（P01072）；距1921年逾25年，故为新政体（§3.3）。加姆萨胡尔季亚于第比利斯之战（1991年12月—1992年1月6日）中被推翻；'
       '军事委员会及其后谢瓦尔德纳泽之国务委员会执政至1995年宪法。1991—1993年诸战使南奥塞梯与阿布哈兹脱离政府控制（P01321、P01330；其地不计入格鲁吉亚之测度，§7b），阿扎尔在阿巴希泽治下实际自治至2004年。'
       '玫瑰革命（2003年）、对俄战争（2008年）、首次经选举交权（2012年）与议会制（2018年）为各阶段。2024年有争议之选举后，格鲁吉亚梦想党在大规模抗议中执政，其取缔五个反对党之诉讼2026年11月仍在宪法法院审理中（Eurasianet）。'
       + T_A[1] + '1991年（《恢复独立法》）。')
SPN(GEO, 1, 'enwiki;' + EUG, GE, GEz, start=1991, end='', start_precision='exact', end_precision='')
d.set_polity(GEO, enwiki='Georgia (country)', wikidata='Q230', source=W)
rp(GEO, [P(1991, 1992, 'Gamsakhurdia\'s republic', '加姆萨胡尔季亚之共和国',
           'From the Act of Restoration (9 April 1991): Gamsakhurdia\'s election as president (26 May 1991), the war in South Ossetia, the split of the National Guard, until his overthrow (6 January 1992).',
           '自《恢复独立法》（1991年4月9日）起：加姆萨胡尔季亚当选总统（1991年5月26日），南奥塞梯战争，国民近卫军分裂，至其被推翻（1992年1月6日）止。'),
         P(1992, 1995, 'The Military and State Councils', '军事委员会与国务委员会',
           'From the coup of January 1992: the Military Council of Ioseliani and Kitovani, Shevardnadze\'s State Council (March 1992), the war in Abkhazia and the fall of Sukhumi (September 1993), the Zviadist rising, CIS membership, until the constitution of 1995.',
           '自1992年1月政变起：约谢利阿尼与基托瓦尼之军事委员会，谢瓦尔德纳泽之国务委员会（1992年3月），阿布哈兹战争与苏呼米失陷（1993年9月），兹维亚德派起事，加入独联体，至1995年宪法止。'),
         P(1995, 2004, 'Shevardnadze\'s presidency', '谢瓦尔德纳泽之总统任期',
           'From the constitution of 24 August 1995 and Shevardnadze\'s election (November 1995): the Baku–Tbilisi–Ceyhan pipeline agreed, corruption and power cuts, the rigged election of 2003, until the Rose Revolution and Saakashvili\'s inauguration (January 2004).',
           '自1995年8月24日宪法与谢瓦尔德纳泽当选（1995年11月）起：巴库—第比利斯—杰伊汉管道议定，腐败与停电，2003年舞弊选举，至玫瑰革命与萨卡什维利就职（2004年1月）止。'),
         P(2004, 2012, 'Saakashvili\'s reforms', '萨卡什维利之改革',
           'From Saakashvili\'s inauguration (25 January 2004) and the amended constitution: the Adjara crisis, the police and anti-corruption reforms, the war with Russia (August 2008), until Georgian Dream\'s victory in the election of October 2012.',
           '自萨卡什维利就职（2004年1月25日）与修宪起：阿扎尔危机，警察与反腐改革，对俄战争（2008年8月），至格鲁吉亚梦想党赢得2012年10月选举止。'),
         P(2012, 2018, 'Georgian Dream\'s first years', '格鲁吉亚梦想党执政初期',
           'From the election of October 2012, the first transfer of power by vote: Ivanishvili\'s government, the constitution of 2013 with a weaker president, the EU association agreement (2014), until the parliamentary system took effect (16 December 2018).',
           '自2012年10月选举，首次经投票交权起：伊万尼什维利政府，2013年削弱总统之宪法，欧盟联系国协定（2014年），至议会制生效（2018年12月16日）止。'),
         P(2018, '', 'The parliamentary republic', '议会共和国',
           'From the constitution of 2017 in force (16 December 2018): Zourabichvili\'s presidency, EU candidate status (2023) and the foreign-agents law, the disputed election of October 2024 and the protests, Kavelashvili\'s election by the electoral college, the suit to ban the opposition (2026), to the present.',
           '自2017年宪法生效（2018年12月16日）起：祖拉比什维利任总统，欧盟候选国地位（2023年）与外国代理人法，2024年10月有争议之选举与抗议，选举团选出卡韦拉什维利，取缔反对派之诉讼（2026年），至今。')], src='enwiki;' + EUG)

# ------------------------------------------------------------------ 2. Republic of Armenia (P01310)
AR = ('The Republic of Armenia, independent after the referendum of 21 September 1991 (the declaration of sovereignty of 23 August 1990 renamed the Armenian SSR); the Second Republic '
      '(§3.3 criterion 4, after the First Republic of 1918–1920, P01071). It fought the First Nagorno-Karabakh War beside the Karabakh Armenians (Artsakh, P01304, which it never '
      'recognised), endured the Turkish and Azerbaijani blockade, and kept a semi-presidential system with a strong president until the parliamentary constitution of 2015 took effect '
      '(9 April 2018). The Velvet Revolution brought Pashinyan to power (May 2018); the defeat of 2020 and the fall of Artsakh (2023) were followed by the Washington declaration with Azerbaijan '
      '(8 August 2025; AP) and Civil Contract\'s re-election (7 June 2026; JAMnews). ' + T_A[0] + '1991 (the referendum and the acts of the Supreme Council).')
ARz = ('亚美尼亚共和国，1991年9月21日公投后独立（1990年8月23日主权宣言更名亚美尼亚苏维埃社会主义共和国）；第二共和国（§3.3第4项，继1918—1920年第一共和国，P01071）。与卡拉巴赫亚美尼亚人（阿尔察赫，P01304，亚美尼亚从未承认之）并肩进行第一次纳卡战争，'
       '承受土耳其与阿塞拜疆之封锁，维持强势总统之半总统制，至2015年议会制宪法生效（2018年4月9日）。天鹅绒革命使帕希尼扬掌权（2018年5月）；2020年战败与阿尔察赫覆亡（2023年）后，与阿塞拜疆签署华盛顿宣言（2025年8月8日；美联社），'
       '公民契约党连任（2026年6月7日；JAMnews）。' + T_A[1] + '1991年（公投与最高苏维埃文书）。')
SPN(ARM, 1, 'enwiki;' + JAM, AR, ARz, start=1991, end='', start_precision='exact', end_precision='')
d.set_polity(ARM, enwiki='Armenia', wikidata='Q399', source=W)
rp(ARM, [P(1991, 1998, 'Ter-Petrosyan and the war', '捷尔-彼得罗相与战争',
           'From independence (21 September 1991): Ter-Petrosyan\'s presidency, the war over Karabakh and the ceasefire of 1994, the blockade and the energy crisis, the constitution of 1995, until his resignation (3 February 1998).',
           '自独立（1991年9月21日）起：捷尔-彼得罗相任总统，卡拉巴赫战争与1994年停火，封锁与能源危机，1995年宪法，至其辞职（1998年2月3日）止。'),
         P(1998, 2008, 'Kocharyan\'s presidency', '科恰良之总统任期',
           'From Kocharyan\'s accession (1998): the parliament shooting (27 October 1999), double-digit growth, until the end of his second term (April 2008).',
           '自科恰良继任（1998年）起：议会枪击案（1999年10月27日），两位数增长，至其第二任期结束（2008年4月）止。'),
         P(2008, 2018, 'Serzh Sargsyan\'s presidency', '谢尔日·萨尔基相之总统任期',
           'From Sargsyan\'s inauguration (9 April 2008) after the protests of March 2008: the Zurich protocols with Turkey (2009), the Eurasian Economic Union (2015), the four-day war (2016), the constitution of 2015, until his presidency ended (9 April 2018).',
           '自萨尔基相就职（2008年4月9日，继2008年3月抗议之后）起：与土耳其之苏黎世议定书（2009年），欧亚经济联盟（2015年），四日战争（2016年），2015年宪法，至其总统任期结束（2018年4月9日）止。'),
         P(2018, 2020, 'The Velvet Revolution', '天鹅绒革命',
           'From the parliamentary system (9 April 2018): Sargsyan\'s week as prime minister, the protests and Pashinyan\'s election (8 May 2018), the landslide of December 2018, until the war of September 2020.',
           '自议会制（2018年4月9日）起：萨尔基相任总理一周，抗议与帕希尼扬当选（2018年5月8日），2018年12月压倒性胜选，至2020年9月战争止。'),
         P(2020, '', 'After the war of 2020', '2020年战争之后',
           'From the Second Nagorno-Karabakh War (27 September – 10 November 2020): the snap election of 2021, the Azerbaijani incursions, the fall of Artsakh and the refugees (2023), the turn from Russia, the Washington declaration (2025), Civil Contract\'s re-election (June 2026), to the present.',
           '自第二次纳卡战争（2020年9月27日—11月10日）起：2021年提前选举，阿塞拜疆越境，阿尔察赫覆亡与难民（2023年），疏远俄罗斯，华盛顿宣言（2025年），公民契约党连任（2026年6月），至今。')], src='enwiki;' + JAM)

# ------------------------------------------------------------------ 3. Republic of Azerbaijan (P01311)
AZ = ('The Republic of Azerbaijan, independent by the Constitutional Act on State Independence of 18 October 1991 (declaration of 30 August 1991), restoring the Azerbaijan Democratic '
      'Republic of 1918 (P01070); more than 25 years after 1920, so a new polity (§3.3). It lost Nagorno-Karabakh and seven surrounding districts in the war of 1992–1994 (Artsakh, P01304; '
      'that land is not counted in its measures until 2020–2023, §7b). Heydar Aliyev came to power in the crisis of June 1993 and was succeeded by his son Ilham (2003); the oil of the '
      'Contract of the Century (1994) and the Baku–Tbilisi–Ceyhan pipeline (2006) paid for the army that retook the districts (2020) and Karabakh (September 2023). The peace agreement with '
      'Armenia was initialled at Washington on 8 August 2025 (AP). ' + T_A[0] + '1991 (the Constitutional Act).')
AZz = ('阿塞拜疆共和国，依1991年10月18日《国家独立宪法法》（8月30日宣言）独立，恢复1918年阿塞拜疆民主共和国（P01070）；距1920年逾25年，故为新政体（§3.3）。于1992—1994年战争中失去纳戈尔诺-卡拉巴赫及周边七区（阿尔察赫，P01304；'
       '该地2020—2023年前不计入其测度，§7b）。盖达尔·阿利耶夫于1993年6月危机中掌权，其子伊利哈姆继之（2003年）；“世纪合同”（1994年）之石油与巴库—第比利斯—杰伊汉管道（2006年）供养之军队收复诸区（2020年）与卡拉巴赫（2023年9月）。'
       '与亚美尼亚之和平协议于2025年8月8日在华盛顿草签（美联社）。' + T_A[1] + '1991年（《国家独立宪法法》）。')
SPN(AZE, 1, 'enwiki;' + APP, AZ, AZz, start=1991, end='', start_precision='exact', end_precision='')
d.set_polity(AZE, enwiki='Azerbaijan', wikidata='Q227', source=W)
rp(AZE, [P(1991, 1993, 'War and coups', '战争与政变',
           'From the Constitutional Act (18 October 1991): Mutallibov\'s fall after Khojaly (March 1992), the Popular Front\'s seizure of power and Elchibey\'s election (June 1992), the defeats in Karabakh, until Surat Huseynov\'s rising and Heydar Aliyev\'s accession (June 1993).',
           '自《国家独立宪法法》（1991年10月18日）起：霍贾利事件后穆塔利博夫下台（1992年3月），人民阵线夺权与埃利奇别伊当选（1992年6月），卡拉巴赫之败，至苏雷特·胡赛诺夫起事与盖达尔·阿利耶夫上台（1993年6月）止。'),
         P(1993, 2003, 'Heydar Aliyev', '盖达尔·阿利耶夫',
           'From Aliyev\'s accession (June 1993): the ceasefire of May 1994, the Contract of the Century (September 1994), the coup attempts of 1994–1995, the constitution of 1995, until his son\'s election (October 2003).',
           '自阿利耶夫上台（1993年6月）起：1994年5月停火，“世纪合同”（1994年9月），1994—1995年政变未遂，1995年宪法，至其子当选（2003年10月）止。'),
         P(2003, 2020, 'Ilham Aliyev and the oil boom', '伊利哈姆·阿利耶夫与石油繁荣',
           'From Ilham Aliyev\'s inauguration (31 October 2003): the Baku–Tbilisi–Ceyhan pipeline, the oil fund and the rearmament, the end of term limits (2009), the four-day war (2016), until the war of September 2020.',
           '自伊利哈姆·阿利耶夫就职（2003年10月31日）起：巴库—第比利斯—杰伊汉管道，石油基金与重新武装，取消任期限制（2009年），四日战争（2016年），至2020年9月战争止。'),
         P(2020, '', 'The reconquest and the peace', '收复与和平',
           'From the Second Nagorno-Karabakh War (2020): the districts retaken, the blockade of the Lachin corridor (2022–2023), the offensive of September 2023 and the end of Artsakh, COP29 at Baku (2024), the Washington declaration (2025), to the present.',
           '自第二次纳卡战争（2020年）起：收复诸区，封锁拉钦走廊（2022—2023年），2023年9月攻势与阿尔察赫之终结，巴库第29届联合国气候大会（2024年），华盛顿宣言（2025年），至今。')], src='enwiki;' + APP)

# ------------------------------------------------------------------ 4. Republic of Artsakh (P01304; D2 a: from 6 January 1992)
AT = ('The Nagorno-Karabakh Republic (Republic of Artsakh from the constitution of 2017, both names official), whose Supreme Council, elected on 28 December 1991, declared independence on '
      '6 January 1992 after the referendum of 10 December 1991 (UCA DADM). Nominal start: 1991 (the proclamation of 2 September 1991 by the councils of the NKAO and Shahumyan, as a republic '
      'within the USSR). D2 a: counted from the declaration of an independent state, as the Turkish Republic of Northern Cyprus (S215 D1). With Armenia\'s army it won the war of 1992–1994 '
      'and held the former NKAO and most of seven surrounding districts; Armenia never recognised it. It passes I2 under R8 a: its own constitution, elected presidents and assembly, army '
      'and budget; Armenian troops and money were an alliance it accepted. After the defeat of 2020 it held about 3,170 km² under Russian peacekeepers; the Azerbaijani blockade (December 2022) '
      'and offensive (19–20 September 2023) ended it: the army disarmed, almost the whole population fled to Armenia by 1 October, and the president decreed the dissolution of all state '
      'institutions (28 September 2023; RFE/RL). Nominal end: 2024 (the decree took effect on 1 January 2024; the leaders in Yerevan called it void in December 2023). '
      + T_A[0] + '1992 (the declaration of independence).')
ATz = ('纳戈尔诺-卡拉巴赫共和国（2017年宪法起称阿尔察赫共和国，二名皆为正式名称），其1991年12月28日选出之最高委员会于1991年12月10日公投后，在1992年1月6日宣布独立（UCA DADM）。'
       '名义起始：1991年（1991年9月2日纳卡自治州与沙胡米扬区议会宣布成立，作为苏联内之共和国）。D2 a：自宣布独立国家之日起计，同北塞浦路斯土耳其共和国（S215 D1）。在亚美尼亚军队支援下赢得1992—1994年战争，据有原纳卡自治州及周边七区大部；亚美尼亚从未承认之。'
       '依R8 a通过I2：有自身宪法、民选总统与议会、军队与预算；亚美尼亚之军队与资金为其接受之同盟。2020年战败后在俄罗斯维和部队下据有约3,170平方公里；阿塞拜疆之封锁（2022年12月）与攻势（2023年9月19—20日）终结之：'
       '军队解除武装，至10月1日几乎全部人口逃往亚美尼亚，总统下令解散一切国家机构（2023年9月28日；自由欧洲电台）。名义终止：2024年（该令于2024年1月1日生效；在埃里温之领导人于2023年12月称其无效）。'
       + T_A[1] + '1992年（独立宣言）。')
SPN(ART, 1, 'enwiki;' + UCA + ';' + RFA, AT, ATz, start=1992, end=2023, start_precision='exact', end_precision='exact')
d.set_polity(ART, enwiki='Republic of Artsakh', wikidata='Q244165', source=W)
rp(ART, [P(1992, 1994, 'The war of independence', '独立战争',
           'From the declaration of independence (6 January 1992): Mkrtchyan\'s death, the State Defence Committee under Kocharyan (August 1992), the capture of Shusha and the Lachin corridor (May 1992), the districts taken in 1993, until the Bishkek ceasefire (May 1994) and Kocharyan\'s election as president (December 1994).',
           '自独立宣言（1992年1月6日）起：姆克尔特强之死，科恰良领导之国防委员会（1992年8月），攻取舒沙与拉钦走廊（1992年5月），1993年夺取诸区，至比什凯克停火（1994年5月）与科恰良当选总统（1994年12月）止。'),
         P(1994, 2020, 'The unrecognised republic', '未获承认之共和国',
           'From Kocharyan\'s presidency (December 1994): Ghukasyan and Sahakyan, the constitutions of 2006 and 2017, the Minsk Group talks, the four-day war (2016), until the war of September 2020.',
           '自科恰良任总统（1994年12月）起：古卡相与萨哈基扬，2006年与2017年宪法，明斯克小组谈判，四日战争（2016年），至2020年9月战争止。'),
         P(2020, 2023, 'After the defeat', '战败之后',
           'From the Second Nagorno-Karabakh War (2020): the rump under Russian peacekeepers, the blockade of the Lachin corridor (December 2022), Vardanyan\'s government, until the Azerbaijani offensive, the exodus and the dissolution decree (September 2023).',
           '自第二次纳卡战争（2020年）起：俄罗斯维和部队下之残余领土，拉钦走廊被封锁（2022年12月），瓦尔达尼扬政府，至阿塞拜疆攻势、出逃与解散令（2023年9月）止。')], src='enwiki;' + UCA + ';' + RFA)

# ------------------------------------------------------------------ 5. Republic of South Ossetia (P01321; D2 a start 21 December 1991; D1 a end 23 June 2026)
SO = ('The Republic of South Ossetia, whose Supreme Council declared independence on 21 December 1991 (referendum of 19 January 1992; Act of State Independence of 29 May 1992; ruwiki "History '
      'of South Ossetia"). Nominal start: 1990 (the South Ossetian Soviet Democratic Republic proclaimed within the USSR on 20 September 1990). D2 a: counted from the declaration of an independent '
      'state. The war with Georgia (1991–1992) ended in the Sochi agreement and a mixed peacekeeping force; Georgia kept Akhalgori and the Georgian villages until 2008. Russia recognised it '
      'after the war of August 2008, stationed a base and paid most of its budget, but its voters twice defeated Moscow\'s favourites (Dzhioyeva 2011, annulled; Gagloyev over Bibilov 2022). '
      'D1 a: it ends on 23 June 2026, when Gagloyev resigned to join Putin\'s administration and Marat Kambolov, a Russian federal official from North Ossetia who had arrived in May as adviser '
      'for the treaty on deepening allied interaction (signed 9 May, ratified by Russia 25 May 2026) and was made prime minister on 16 June, became acting president (Caucasian Knot); he was '
      'elected with 85% on 18 September 2026 (Reuters). An outsider installed by the patron fails I5 V1 and T3 (§2 I2); the republic continues in name under him (administration row, 2026–). '
      + T_A[0] + '1991 (the declaration of the Supreme Council).')
SOz = ('南奥塞梯共和国，其最高委员会于1991年12月21日宣布独立（1992年1月19日公投；1992年5月29日《国家独立法》；俄文维基“南奥塞梯历史”）。名义起始：1990年（1990年9月20日于苏联内宣布成立南奥塞梯苏维埃民主共和国）。D2 a：自宣布独立国家之日起计。'
       '对格鲁吉亚之战（1991—1992年）以索契协议与混合维和部队告终；格鲁吉亚保有阿哈尔戈里与格鲁吉亚族村庄至2008年。2008年8月战争后俄罗斯承认之，驻军设基地并负担其大部预算，然其选民两度击败莫斯科属意之人（2011年焦耶娃，选举被宣布无效；2022年加格洛耶夫胜比比洛夫）。'
       'D1 a：止于2026年6月23日：是日加格洛耶夫辞职入普京总统办公厅，马拉特·坎博洛夫——一名来自北奥塞梯之俄罗斯联邦官员，5月为《深化同盟协作条约》（5月9日签署，俄罗斯5月25日批准）任顾问而来，6月16日任总理——成为代总统（高加索结）；'
       '2026年9月18日以85%得票当选（路透社）。由庇护国扶立之外人不符I5 V1与T3（§2 I2）；共和国之名在其治下延续（管辖地行，2026年起）。' + T_A[1] + '1991年（最高委员会之宣言）。')
SPN(SOS, 1, WR + ';' + CKS + ';' + RSO, SO, SOz, start=1991, end=2026, start_precision='exact', end_precision='exact')
d.set_polity(SOS, enwiki='South Ossetia', wikidata='Q23427', source=W)
d.set_polity(SOS, founder_en='Torez Kulumbegov', source=W)
rp(SOS, [P(1991, 1996, 'War and the parliamentary republic', '战争与议会制共和国',
           'From the declaration of independence (21 December 1991): the siege of Tskhinvali, the Sochi agreement and the peacekeepers (July 1992), the State Nyhas of Kulumbegov and Chibirov, until the first presidential election (November 1996).',
           '自独立宣言（1991年12月21日）起：茨欣瓦利之围，索契协议与维和部队（1992年7月），库伦别戈夫与奇比罗夫之国家议会，至首次总统选举（1996年11月）止。'),
         P(1996, 2008, 'The frozen conflict', '冻结之冲突',
           'From Chibirov\'s election (1996): the Ergneti market and the Roki tunnel trade, Kokoity\'s election (2001), the clashes of 2004, Sanakoyev\'s rival administration (2006), until the war of August 2008.',
           '自奇比罗夫当选（1996年）起：埃尔格涅季市场与罗基隧道贸易，科科伊季当选（2001年），2004年冲突，萨纳科耶夫之对立行政当局（2006年），至2008年8月战争止。'),
         P(2008, 2026, 'Recognised by Russia', '获俄罗斯承认',
           'From the Russo-Georgian War and Russia\'s recognition (August 2008): the Russian base, the treaty of alliance and integration (2015), the annulled election of 2011, the name "State of Alania" (2017), Gagloyev\'s election (2022), until the treaty of 2026 and Kambolov\'s installation (June 2026).',
           '自俄格战争与俄罗斯承认（2008年8月）起：俄罗斯基地，同盟与一体化条约（2015年），2011年选举被宣布无效，“阿兰国”之名（2017年），加格洛耶夫当选（2022年），至2026年条约与坎博洛夫被扶立（2026年6月）止。')], src=WR + ';' + CKS)

# ------------------------------------------------------------------ 6. Republic of Abkhazia (P01330; D2 a from 26 November 1994)
AB = ('The Republic of Abkhazia (Apsny), proclaimed a sovereign democratic state by the constitution that the Supreme Council adopted on 26 November 1994, after the war of 1992–1993 had '
      'driven out the Georgian forces and most of the Georgian population (the Georgian parliament declared the "decision on independence" void, 1 December 1994; RRC); the Act of State Independence '
      'followed the referendum of 1999 (12 October 1999). Nominal start: 1992 (the Supreme Council restored the constitution of 1925 on 23 July 1992, under which Abkhazia was a treaty republic '
      'united with Georgia). D2 a: counted from the proclamation of an independent state. Recognised by Russia after the war of 2008 (when it took the upper Kodori valley, held by Georgia '
      'from 2006). It passes I2 under R8 a, as Northern Cyprus: its own constitution, contested elections and courts; Russian troops, subsidies and the rouble are an alliance it accepts, '
      'and its voters and protesters have overturned Moscow\'s favourites (Bagapsh over Khajimba, 2004–2005) and Moscow\'s demands (the investment agreement, which brought down Bzhania in '
      'November 2024). ' + T_A[0] + '1994 (the constitution).')
ABz = ('阿布哈兹共和国（阿普斯尼），1992—1993年战争驱逐格鲁吉亚军队与大部格鲁吉亚族居民后，最高委员会于1994年11月26日通过之宪法宣布其为主权民主国家（格鲁吉亚议会于1994年12月1日宣布该“独立决定”无效；RRC）；'
       '1999年公投后通过《国家独立法》（1999年10月12日）。名义起始：1992年（最高委员会于1992年7月23日恢复1925年宪法，依该宪法阿布哈兹为与格鲁吉亚依条约联合之共和国）。D2 a：自宣布独立国家之日起计。'
       '2008年战争后获俄罗斯承认（是时夺取格鲁吉亚自2006年据有之上科多里谷地）。依R8 a通过I2，同北塞浦路斯：有自身宪法、竞争性选举与法院；俄罗斯驻军、补贴与卢布为其接受之同盟，'
       '其选民与抗议者曾推翻莫斯科属意之人（2004—2005年巴加普什胜哈吉姆巴）与莫斯科之要求（投资协定，致布扎尼亚于2024年11月下台）。' + T_A[1] + '1994年（宪法）。')
SPN(ABK, 1, WR + ';' + RRC, AB, ABz, start=1994, end='', start_precision='exact', end_precision='')
d.set_polity(ABK, enwiki='Abkhazia', wikidata='Q31354462', source=W)
rp(ABK, [P(1994, 2008, 'Ardzinba\'s republic and the isolation', '阿尔津巴之共和国与孤立',
           'From the constitution of 26 November 1994: Ardzinba\'s presidency, the CIS sanctions (1996), the Gali fighting (1998), the Act of Independence (1999), Bagapsh\'s contested election (2004–2005), until the war of August 2008.',
           '自1994年11月26日宪法起：阿尔津巴任总统，独联体制裁（1996年），加利冲突（1998年），独立法（1999年），巴加普什有争议之当选（2004—2005年），至2008年8月战争止。'),
         P(2008, '', 'Recognised by Russia', '获俄罗斯承认',
           'From the war of 2008 and Russia\'s recognition: the treaty of alliance and strategic partnership (2014), the revolutions of 2014 and 2020, the protests against the Russian investment agreement and Bzhania\'s fall (November 2024), Gunba\'s election (2025), to the present.',
           '自2008年战争与俄罗斯承认起：同盟与战略伙伴条约（2014年），2014年与2020年革命，反对俄罗斯投资协定之抗议与布扎尼亚下台（2024年11月），贡巴当选（2025年），至今。')], src=WR)

# ------------------------------------------------------------------ 7. names
NAMES = [(GEO, 'official', 'Republic of Georgia', '格鲁吉亚共和国', '1991', '1995', 'The official name until the constitution of 24 August 1995 (enwiki)', '1995年8月24日宪法前之正式名称（英文维基）'),
         (GEO, 'official', 'Georgia', '格鲁吉亚', '1995', '', 'The official name from the constitution of 1995 (enwiki)', '1995年宪法起之正式名称（英文维基）'),
         (ARM, 'official', 'Republic of Armenia', '亚美尼亚共和国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (AZE, 'official', 'Republic of Azerbaijan', '阿塞拜疆共和国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (ART, 'official', 'Nagorno-Karabakh Republic', '纳戈尔诺-卡拉巴赫共和国', '', '', 'The official name from 1991, kept beside "Republic of Artsakh" by the constitution of 2017 (enwiki)', '1991年起之正式名称，2017年宪法与“阿尔察赫共和国”并用（英文维基）'),
         (ART, 'official', 'Republic of Artsakh', '阿尔察赫共和国', '2017', '2023', 'The first official name under the constitution of 20 February 2017 (enwiki)', '2017年2月20日宪法下之首要正式名称（英文维基）'),
         (SOS, 'official', 'Republic of South Ossetia', '南奥塞梯共和国', '', '', 'The official name (enwiki)', '正式名称（英文维基）'),
         (SOS, 'official', 'Republic of South Ossetia – the State of Alania', '南奥塞梯共和国—阿兰国', '2017', '2026', 'The name made equivalent by the referendum of 9 April 2017 (enwiki)', '2017年4月9日公投使之与原名等同（英文维基）'),
         (ABK, 'official', 'Republic of Abkhazia', '阿布哈兹共和国', '', '', 'The official name; "Apsny" is equivalent under the constitution (enwiki)', '正式名称；依宪法与“阿普斯尼”等同（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 8. RULERS
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and en is None:
        en, zh = row(rid)['name_en'], row(rid)['name_zh']
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=(ep if e != '' else ''),
             is_acting=acting, alt_name_en='', alt_name_zh='',
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
MZ = {'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12}
def zdate(x):
    p = x.split()
    if len(p) == 2:
        return f'{p[1]}年{MZ[p[0]]}月'
    if len(p) == 1:
        return f'{p[0]}年'
    return f'{p[2]}年{MZ[p[1]]}月{p[0]}日'
def dd(a, b=''):
    if b:
        return f'{a} – {b}', f'{zdate(a)}—{zdate(b)}'
    return f'from {a}', f'{zdate(a)}起'
def yr(x):
    return int(x.split()[-1])
HS, HG, PL, ER = 'head_of_state', 'head_of_government', 'party_leader', 'effective_ruler'
PM, PRES, SM = 'title.prime_minister', 'title.president', 'title.state_minister'
CSC, CSS, CSN, CP = 'title.chairman_of_the_supreme_council', 'title.chairman_of_the_supreme_soviet', 'title.chairman_of_the_state_nyhas', 'title.chairman_of_parliament'
N = None
def G(pid, lst, src, rows):
    """rows: (rid, en, zh, a, b, role, title, x_en, x_zh, acting); a/b are dates ('' = incumbent); en None = keep the legacy names"""
    for rid, en, zh, a, b, role, title, xe, xz, acting in rows:
        ne, nz = dd(a, b)
        if xe:
            ne, nz = ne + ' (' + xe + ')', nz + '（' + xz + '）'
        R(pid, rid, en, zh, yr(a), (yr(b) if b else ''), title, role, x_en=ne, x_zh=nz, src=src, lst=lst, acting=acting)
def nm(rid):
    return row(rid)['name_en'], row(rid)['name_zh']

# --- Georgia; acting tenures under a month left out (Omanidze 18–23 August 1991, Shevardnadze as acting prime minister 6–20 August 1993, Saakashvili 3–17 February 2005,
#     Baramidze 16–22 November 2007, Tskitishvili 18–22 February 2021)
LGE = ('enwiki "President of Georgia" and "Prime Minister of Georgia" (tables)', '英文维基“格鲁吉亚总统”与“格鲁吉亚总理”（表）')
SHEV = nm('R022932')
G(GEO, LGE, W, [
    ('R022929', N, N, '9 April 1991', '6 January 1992', HS, PRES, 'chairman of the Supreme Council from 14 November 1990; president from 14 April 1991 (elected 26 May); overthrown', '1990年11月14日起任最高委员会主席；1991年4月14日起任总统（5月26日当选）；被推翻', 'false'),
    (None, 'Jaba Ioseliani', '贾巴·约谢利阿尼', '6 January 1992', '10 March 1992', HS, 'title.chairman_of_the_military_council', 'co-chairman of the Military Council with Kitovani', '与基托瓦尼共任军事委员会主席', 'false'),
    (None, 'Tengiz Kitovani', '滕吉兹·基托瓦尼', '6 January 1992', '10 March 1992', HS, 'title.chairman_of_the_military_council', 'co-chairman of the Military Council with Ioseliani', '与约谢利阿尼共任军事委员会主席', 'false'),
    ('R022932', N, N, '10 March 1992', '6 November 1992', HS, 'title.chairman_of_the_state_council', 'Chairman of the State Council; Chairman of Parliament from 4 November', '国务委员会主席；11月4日起任议会主席', 'false'),
    (None, *SHEV, '6 November 1992', '26 November 1995', HS, 'title.head_of_state', 'Head of State elected by the parliament', '由议会选出之国家元首', 'false'),
    ('R022935', N, N, '26 November 1995', '23 November 2003', HS, PRES, 'resigned in the Rose Revolution', '于玫瑰革命中辞职', 'false'),
    ('R022939', N, N, '23 November 2003', '25 January 2004', HS, PRES, 'acting, as Chairman of Parliament', '以议会主席身份代理', 'true'),
    ('R022942', N, N, '25 January 2004', '25 November 2007', HS, PRES, 'resigned to stand again', '辞职以再参选', 'false'),
    ('R022944', N, N, '25 November 2007', '20 January 2008', HS, PRES, 'acting, as Chairman of Parliament', '以议会主席身份代理', 'true'),
    ('R022947', N, N, '20 January 2008', '17 November 2013', HS, PRES, '', '', 'false'),
    ('R022952', N, N, '17 November 2013', '16 December 2018', HS, PRES, '', '', 'false'),
    ('R022955', N, N, '16 December 2018', '29 December 2024', HS, PRES, 'the last directly elected president; she held her successor\'s election illegitimate', '末任直选总统；称继任者之选举不合法', 'false'),
    ('R022958', N, N, '29 December 2024', '', HS, PRES, 'elected by the electoral college (14 December 2024); his legitimacy disputed by the opposition', '由选举团选出（2024年12月14日）；其合法性受反对派质疑', 'false'),
    ('R022928', N, N, '9 April 1991', '18 August 1991', HG, PM, 'chairman of the government from 15 November 1990', '1990年11月15日起任政府主席', 'false'),
    ('R022930', N, N, '23 August 1991', '6 January 1992', HG, PM, '', '', 'false'),
    ('R022931', N, N, '6 January 1992', '6 August 1993', HG, PM, '', '', 'false'),
    ('R022933', N, N, '20 August 1993', '5 October 1995', HG, PM, '', '', 'false'),
    ('R022934', N, N, '8 December 1995', '26 July 1998', HG, SM, 'State Minister under the presidential constitution of 1995', '1995年总统制宪法下之国务部长', 'false'),
    ('R022936', N, N, '31 July 1998', '11 May 2000', HG, SM, '', '', 'false'),
    ('R022937', N, N, '11 May 2000', '21 December 2001', HG, SM, '', '', 'false'),
    ('R022938', N, N, '21 December 2001', '25 November 2003', HG, SM, '', '', 'false'),
    ('R022940', N, N, '27 November 2003', '17 February 2004', HG, SM, '', '', 'false'),
    ('R022941', N, N, '17 February 2004', '3 February 2005', HG, PM, 'the office restored by the amendments of 2004; d. in office', '2004年修宪恢复该职；卒于任上', 'false'),
    ('R022943', 'Zurab Noghaideli', '祖拉布·诺盖代利', '17 February 2005', '16 November 2007', HG, PM, '', '', 'false'),
    ('R022945', N, N, '22 November 2007', '1 November 2008', HG, PM, '', '', 'false'),
    ('R022946', N, N, '1 November 2008', '6 February 2009', HG, PM, '', '', 'false'),
    ('R022948', N, N, '6 February 2009', '4 July 2012', HG, PM, '', '', 'false'),
    ('R022949', N, N, '4 July 2012', '25 October 2012', HG, PM, '', '', 'false'),
    ('R022950', N, N, '25 October 2012', '20 November 2013', HG, PM, 'founder of Georgian Dream', '格鲁吉亚梦想党创始人', 'false'),
    ('R022951', N, N, '20 November 2013', '30 December 2015', HG, PM, '', '', 'false'),
    ('R022953', N, N, '30 December 2015', '13 June 2018', HG, PM, '', '', 'false'),
    ('R022954', N, N, '20 June 2018', '2 September 2019', HG, PM, '', '', 'false'),
    ('R022956', N, N, '8 September 2019', '18 February 2021', HG, PM, '', '', 'false'),
    ('R022957', N, N, '22 February 2021', '29 January 2024', HG, PM, '', '', 'false'),
    ('R022959', N, N, '8 February 2024', '', HG, PM, '', '', 'false')])

# --- Armenia; Serzh Sargsyan's six days as prime minister (17–23 April 2018) and Karapetyan's acting fortnight (23 April – 8 May 2018) left out
LAM = ('enwiki "President of Armenia" and "Prime Minister of Armenia" (tables)', '英文维基“亚美尼亚总统”与“亚美尼亚总理”（表）')
LTP, KOCH, SSAR, ASAR = nm('R023002'), nm('R023003'), nm('R023004'), nm('R023005')
G(ARM, LAM, W, [
    (None, *LTP, '21 September 1991', '11 November 1991', HS, CSC, 'chairman of the Supreme Council from 4 August 1990, head of state until his inauguration as president', '1990年8月4日起任最高委员会主席，至就任总统前为国家元首', 'false'),
    ('R023002', N, N, '11 November 1991', '3 February 1998', HS, PRES, 'elected 16 October 1991, re-elected 1996; resigned', '1991年10月16日当选，1996年连任；辞职', 'false'),
    ('R023003', N, N, '3 February 1998', '9 April 2008', HS, PRES, 'acting until his election (inaugurated 9 April 1998)', '当选前代理（1998年4月9日就职）', 'false'),
    ('R023004', N, N, '9 April 2008', '9 April 2018', HS, PRES, '', '', 'false'),
    ('R023005', N, N, '9 April 2018', '1 February 2022', HS, PRES, 'elected by parliament; a ceremonial office under the constitution of 2015; resigned', '由议会选出；2015年宪法下之礼仪性职位；辞职', 'false'),
    ('R023007', N, N, '1 February 2022', '13 March 2022', HS, PRES, 'acting, as President of the National Assembly', '以国民议会议长身份代理', 'true'),
    ('R023008', N, N, '13 March 2022', '', HS, PRES, '', '', 'false'),
    (None, 'Vazgen Manukyan', '瓦兹根·马努基扬', '21 September 1991', '22 November 1991', HG, PM, 'chairman of the Council of Ministers from 13 August 1990', '1990年8月13日起任部长会议主席', 'false'),
    (None, 'Gagik Harutyunyan', '加吉克·哈鲁秋尼扬', '22 November 1991', '30 July 1992', HG, PM, '', '', 'false'),
    (None, 'Khosrov Harutyunyan', '霍斯罗夫·哈鲁秋尼扬', '30 July 1992', '2 February 1993', HG, PM, '', '', 'false'),
    (None, 'Hrant Bagratyan', '赫兰特·巴格拉强', '2 February 1993', '4 November 1996', HG, PM, '', '', 'false'),
    (None, *ASAR, '4 November 1996', '20 March 1997', HG, PM, '', '', 'false'),
    (None, *KOCH, '20 March 1997', '10 April 1998', HG, PM, '', '', 'false'),
    (None, 'Armen Darbinyan', '阿尔缅·达尔比尼扬', '10 April 1998', '11 June 1999', HG, PM, '', '', 'false'),
    (None, 'Vazgen Sargsyan', '瓦兹根·萨尔基相', '11 June 1999', '27 October 1999', HG, PM, 'killed in the parliament shooting', '于议会枪击案中遇害', 'false'),
    (None, 'Aram Sargsyan', '阿拉姆·萨尔基相', '3 November 1999', '2 May 2000', HG, PM, '', '', 'false'),
    (None, 'Andranik Margaryan', '安德拉尼克·马尔加良', '2 May 2000', '25 March 2007', HG, PM, 'd. in office', '卒于任上', 'false'),
    (None, *SSAR, '25 March 2007', '7 April 2008', HG, PM, 'acting until 4 April 2007', '至2007年4月4日为代理', 'false'),
    (None, 'Tigran Sargsyan', '季格兰·萨尔基相', '9 April 2008', '13 April 2014', HG, PM, '', '', 'false'),
    (None, 'Hovik Abrahamyan', '霍维克·阿布拉哈米扬', '13 April 2014', '8 September 2016', HG, PM, '', '', 'false'),
    (None, 'Karen Karapetyan', '卡连·卡拉佩强', '13 September 2016', '17 April 2018', HG, PM, '', '', 'false'),
    ('R023006', N, N, '8 May 2018', '', HG, PM, 'the chief executive under the parliamentary constitution; re-elected 2018, 2021 and 7 June 2026 (JAMnews)', '议会制宪法下之最高行政首长；2018年、2021年与2026年6月7日连任（JAMnews）', 'false')])

# --- Azerbaijan; Mutallibov's four-day return (14–18 May 1992) left out
LAZ = ('enwiki "President of Azerbaijan" and "Prime Minister of Azerbaijan" (tables)', '英文维基“阿塞拜疆总统”与“阿塞拜疆总理”（表）')
HAL, IAL = nm('R023013'), nm('R023014')
G(AZE, LAZ, W, [
    ('R023009', N, N, '18 October 1991', '6 March 1992', HS, PRES, 'president from 18 May 1990; resigned after Khojaly; his four-day return (14–18 May 1992) is left out', '1990年5月18日起任总统；霍贾利事件后辞职；其四日复位（1992年5月14—18日）不列', 'false'),
    ('R023010', N, N, '6 March 1992', '14 May 1992', HS, PRES, 'acting, as Chairman of the Supreme Council', '以最高委员会主席身份代理', 'true'),
    ('R023011', N, N, '18 May 1992', '17 June 1992', HS, PRES, 'acting, as Chairman of the National Council', '以国民委员会主席身份代理', 'true'),
    ('R023012', N, N, '17 June 1992', '24 June 1993', HS, PRES, 'fled to Nakhchivan during Surat Huseynov\'s rising', '苏雷特·胡赛诺夫起事时逃往纳希切万', 'false'),
    ('R023013', N, N, '24 June 1993', '31 October 2003', HS, PRES, 'chairman of the Supreme Council from 15 June 1993, acting president from 24 June, elected 3 October 1993', '1993年6月15日起任最高委员会主席，6月24日起代理总统，1993年10月3日当选', 'false'),
    ('R023014', N, N, '31 October 2003', '', HS, PRES, 'son of Heydar Aliyev; term limits removed by the referendum of 2009', '盖达尔·阿利耶夫之子；2009年公投取消任期限制', 'false'),
    (None, 'Hasan Hasanov', '哈桑·哈萨诺夫', '18 October 1991', '4 April 1992', HG, PM, 'prime minister from 5 February 1991', '1991年2月5日起任总理', 'false'),
    (None, 'Firuz Mustafayev', '菲鲁兹·穆斯塔法耶夫', '4 April 1992', '16 May 1992', HG, PM, 'acting', '代理', 'true'),
    (None, 'Rahim Huseynov', '拉希姆·胡赛诺夫', '16 May 1992', '30 January 1993', HG, PM, '', '', 'false'),
    (None, 'Ali Masimli', '阿里·马西姆利', '5 February 1993', '28 April 1993', HG, PM, 'acting', '代理', 'true'),
    (None, 'Panah Huseyn', '帕纳赫·胡赛因', '28 April 1993', '30 June 1993', HG, PM, '', '', 'false'),
    (None, 'Surat Huseynov', '苏雷特·胡赛诺夫', '30 June 1993', '7 October 1994', HG, PM, 'leader of the rising of June 1993; dismissed after his coup attempt', '1993年6月起事之领袖；政变未遂后被免职', 'false'),
    (None, 'Fuad Guliyev', '富阿德·古利耶夫', '7 October 1994', '20 July 1996', HG, PM, 'acting until 2 May 1995', '至1995年5月2日为代理', 'false'),
    (None, 'Artur Rasizade', '阿图尔·拉西扎德', '20 July 1996', '4 August 2003', HG, PM, 'acting until 26 November 1996', '至1996年11月26日为代理', 'false'),
    (None, *IAL, '4 August 2003', '31 October 2003', HG, PM, 'appointed by his ailing father before the presidential election', '于总统选举前由病重之父任命', 'false'),
    (None, 'Artur Rasizade', '阿图尔·拉西扎德', '4 November 2003', '21 April 2018', HG, PM, 'acting from 6 August 2003 for Ilham Aliyev', '2003年8月6日起为伊利哈姆·阿利耶夫代理', 'false'),
    (None, 'Novruz Mammadov', '诺夫鲁兹·马梅多夫', '21 April 2018', '8 October 2019', HG, PM, '', '', 'false'),
    (None, 'Ali Asadov', '阿里·阿萨多夫', '8 October 2019', '', HG, PM, '', '', 'false')])

# --- Artsakh; Ishkhanyan (acting president 1–10 September 2023) and the state ministers of September 2023 (Shahramanyan 31 August – 10 September, Artur Harutyunyan
#     from 18 September) left out (under a month); the leaders in exile after 1 October 2023 are not rulers of the polity
LAT = ('enwiki "President of Artsakh", "Prime Minister of Artsakh" and "State Minister of Artsakh" (tables)', '英文维基“阿尔察赫总统”“阿尔察赫总理”与“阿尔察赫国务部长”（表）')
KOC2, LPE, AHA = nm('R022911'), nm('R022913'), nm('R022916')
G(ART, LAT, W + ';' + UCA, [
    (None, 'Artur Mkrtchyan', '阿尔图尔·姆克尔特强', '7 January 1992', '14 April 1992', HS, CSC, 'chairman of the Supreme Council; d. of a gunshot wound', '最高委员会主席；死于枪伤', 'false'),
    (None, 'Georgi Petrosian', '格奥尔吉·彼得罗相', '15 April 1992', '14 June 1993', HS, CSC, 'acting chairman', '代理主席', 'true'),
    (None, 'Karen Baburyan', '卡连·巴布良', '14 June 1993', '29 December 1994', HS, CSC, 'acting chairman', '代理主席', 'true'),
    ('R022912', N, N, '29 December 1994', '20 March 1997', HS, PRES, 'elected by the Supreme Council, then by popular vote (1996); became prime minister of Armenia', '由最高委员会选出，后经普选（1996年）；转任亚美尼亚总理', 'false'),
    ('R022913', N, N, '20 March 1997', '8 September 1997', HS, PRES, 'acting', '代理', 'true'),
    ('R022914', N, N, '8 September 1997', '7 September 2007', HS, PRES, '', '', 'false'),
    ('R022915', N, N, '7 September 2007', '21 May 2020', HS, PRES, '', '', 'false'),
    ('R022916', N, N, '21 May 2020', '1 September 2023', HS, PRES, 'resigned during the blockade', '于封锁期间辞职', 'false'),
    ('R022917', N, N, '10 September 2023', '1 October 2023', HS, PRES, 'elected by the National Assembly; signed the dissolution decree (28 September 2023); in exile in Yerevan from October 2023 (RFE/RL)', '由国民议会选出；签署解散令（2023年9月28日）；2023年10月起流亡埃里温（自由欧洲电台）', 'false'),
    ('R022910', N, N, '8 January 1992', 'August 1992', HG, PM, '', '', 'false'),
    ('R022911', N, N, 'August 1992', '29 December 1994', HG, PM, 'chairman of the State Defence Committee, the wartime authority, and head of the government', '国防委员会（战时权力机关）主席兼政府首脑', 'false'),
    (None, *LPE, '29 December 1994', 'June 1998', HG, PM, '', '', 'false'),
    (None, 'Zhirayr Poghosyan', '日拉伊尔·波戈相', 'June 1998', '24 June 1999', HG, PM, '', '', 'false'),
    (None, 'Anushavan Danielyan', '阿努沙万·达尼耶良', '30 June 1999', '12 September 2007', HG, PM, '', '', 'false'),
    (None, *AHA, '14 September 2007', '25 September 2017', HG, PM, 'the office became that of State Minister under the constitution of 2017', '2017年宪法下该职改为国务部长', 'false'),
    (None, *AHA, '25 September 2017', '6 June 2018', HG, SM, '', '', 'false'),
    (None, 'Grigory Martirosyan', '格里戈里·马尔季罗相', '6 June 2018', '1 June 2021', HG, SM, '', '', 'false'),
    (None, 'Artak Beglaryan', '阿尔塔克·别格良', '3 June 2021', '3 November 2022', HG, SM, '', '', 'false'),
    (None, 'Ruben Vardanyan', '鲁本·瓦尔达尼扬', '4 November 2022', '23 February 2023', HG, SM, 'a Russian-Armenian businessman; arrested by Azerbaijan in September 2023', '俄籍亚美尼亚裔商人；2023年9月为阿塞拜疆逮捕', 'false'),
    (None, 'Gurgen Nersisyan', '古尔根·涅尔西相', '24 February 2023', '31 August 2023', HG, SM, '', '', 'false')])

# --- South Ossetia (D1 a: to 23 June 2026); prime ministers after ruwiki where its dates are finer; acting tenures under a month left out (Tibilov 6–14 June 2001,
#     Dzhioyev 8–16 June 2026); Kambolov's week as prime minister (16–23 June 2026) falls in the patron's installation (D1 a)
LSO = ('enwiki "President of South Ossetia" and "Prime Minister of South Ossetia"; ruwiki "Председатель Правительства Южной Осетии" (tables)', '英文维基“南奥塞梯总统”与“南奥塞梯总理”；俄文维基“南奥塞梯政府主席”（表）')
KOK = nm('R023164'); GKH = ('Gerasim Khugayev', '格拉西姆·胡加耶夫'); BRO = nm('R023165')
G(SOS, LSO, WR, [
    ('R023160', N, N, '21 December 1991', '9 September 1992', HS, CSS, 'chairman of the Supreme Soviet from 4 May 1991', '1991年5月4日起任最高苏维埃主席', 'false'),
    ('R023161', N, N, '9 September 1992', '17 September 1993', HS, CSN, '', '', 'false'),
    ('R023162', N, N, '17 September 1993', '27 November 1996', HS, CSN, 'chairman of the State Nyhas, from 1994 of the Supreme Soviet', '国家议会主席，1994年起为最高苏维埃主席', 'false'),
    ('R023163', N, N, '27 November 1996', '18 December 2001', HS, PRES, '', '', 'false'),
    ('R023164', N, N, '18 December 2001', '10 December 2011', HS, PRES, 'resigned after the annulled election of 2011', '2011年选举被宣布无效后辞职', 'false'),
    ('R023165', N, N, '11 December 2011', '19 April 2012', HS, PRES, 'acting, as prime minister; a Russian citizen from Chelyabinsk', '以总理身份代理；来自车里雅宾斯克之俄罗斯公民', 'true'),
    ('R023166', N, N, '19 April 2012', '21 April 2017', HS, PRES, '', '', 'false'),
    ('R023167', N, N, '21 April 2017', '24 May 2022', HS, PRES, '', '', 'false'),
    ('R023168', N, N, '24 May 2022', '23 June 2026', HS, PRES, 'defeated Bibilov, United Russia\'s candidate (2022); resigned to become an adviser to Putin (Caucasian Knot)', '击败统一俄罗斯党支持之比比洛夫（2022年）；辞职出任普京顾问（高加索结）', 'false'),
    (None, 'Oleg Teziyev', '奥列格·捷济耶夫', '21 December 1991', 'September 1993', HG, PM, 'chairman of the government from 28 November 1991', '1991年11月28日起任政府主席', 'false'),
    (None, *GKH, 'October 1993', 'May 1994', HG, PM, '', '', 'false'),
    (None, 'Feliks Zasseev', '费利克斯·扎谢耶夫', 'May 1994', '1995', HG, PM, '', '', 'false'),
    (None, 'Vladislav Gabarayev', '弗拉季斯拉夫·加巴拉耶夫', '1995', '25 September 1996', HG, PM, '', '', 'false'),
    (None, 'Valeriy Hubulov', '瓦列里·胡布洛夫', '25 September 1996', '2 December 1996', HG, PM, 'acting', '代理', 'true'),
    (None, 'Aleksandr Shavlokhov', '亚历山大·沙夫洛霍夫', '2 December 1996', 'August 1998', HG, PM, '', '', 'false'),
    (None, 'Merab Chigoyev', '梅拉布·奇戈耶夫', 'August 1998', '6 June 2001', HG, PM, '', '', 'false'),
    (None, 'Dmitry Sanakoyev', '德米特里·萨纳科耶夫', '14 June 2001', '19 December 2001', HG, PM, 'later head of the pro-Georgian provisional administration (2007)', '后任亲格鲁吉亚临时行政当局首脑（2007年）', 'false'),
    (None, *GKH, '19 December 2001', '13 August 2003', HG, PM, '', '', 'false'),
    (None, *KOK, '14 August 2003', '17 September 2003', HG, PM, 'acting, as president (ruwiki)', '以总统身份代理（俄文维基）', 'true'),
    (None, 'Igor Sanakoyev', '伊戈尔·萨纳科耶夫', '17 September 2003', 'May 2005', HG, PM, '', '', 'false'),
    (None, 'Zurab Kokoyev', '祖拉布·科科耶夫', 'May 2005', '5 July 2005', HG, PM, 'acting', '代理', 'true'),
    (None, 'Yury Morozov', '尤里·莫罗佐夫', '5 July 2005', '18 August 2008', HG, PM, '', '', 'false'),
    (None, 'Boris Chochiyev', '鲍里斯·乔奇耶夫', '18 August 2008', '22 October 2008', HG, PM, 'acting', '代理', 'true'),
    (None, 'Aslanbek Bulatsev', '阿斯兰别克·布拉采夫', '22 October 2008', '3 August 2009', HG, PM, '', '', 'false'),
    (None, *BRO, '5 August 2009', '26 April 2012', HG, PM, '', '', 'false'),
    (None, 'Rostislav Khugayev', '罗斯季斯拉夫·胡加耶夫', '26 April 2012', '20 January 2014', HG, PM, '', '', 'false'),
    (None, 'Domenty Kulumbegov', '多缅季·库伦别戈夫', '20 January 2014', '16 May 2017', HG, PM, '', '', 'false'),
    (None, 'Erik Pukhayev', '埃里克·普哈耶夫', '16 May 2017', '29 August 2020', HG, PM, '', '', 'false'),
    (None, 'Gennady Bekoyev', '根纳季·别科耶夫', '29 August 2020', '20 June 2022', HG, PM, '', '', 'false'),
    (None, 'Konstantin Dzhussoev', '康斯坦丁·朱索耶夫', '20 June 2022', '21 January 2026', HG, PM, 'dismissed over the misuse of Russian aid', '因挪用俄罗斯援助被免职', 'false'),
    (None, 'Dzambolat Tadtayev', '詹博拉特·塔德塔耶夫', '21 January 2026', '8 June 2026', HG, PM, 'resigned at Gagloyev\'s request to make way for Kambolov', '应加格洛耶夫要求辞职，为坎博洛夫让路', 'false')])

# --- Abkhazia (from 26 November 1994, D2 a); acting prime ministers under a month left out (Adzynba 2015 and 2016, Arshba 2018); Sokrat Jinjolia, prime minister
#     until about January 1995, is not dated precisely in the lists read
LAB = ('enwiki "President of Abkhazia" and "Prime Minister of Abkhazia"; ruwiki "Премьер-министр Республики Абхазия" (tables)', '英文维基“阿布哈兹总统”与“阿布哈兹总理”；俄文维基“阿布哈兹共和国总理”（表）')
BAG, ANK, KHA, BGA, GUN = nm('R023216'), nm('R023217'), nm('R023219'), nm('R023218'), nm('R023222')
GAG, DEL = ('Gennadi Gagulia', '根纳季·加古利亚'), ('Vladimir Delba', '弗拉基米尔·杰尔巴')
G(ABK, LAB, WR, [
    ('R023215', N, N, '26 November 1994', '12 February 2005', HS, PRES, 'elected by the Supreme Council under the new constitution, by popular vote in 1999', '依新宪法由最高委员会选出，1999年经普选', 'false'),
    ('R023216', N, N, '12 February 2005', '29 May 2011', HS, PRES, 'won the election of 2004 against Moscow\'s candidate Khajimba; d. in office', '于2004年选举中击败莫斯科支持之哈吉姆巴；卒于任上', 'false'),
    ('R023217', N, N, '29 May 2011', '1 June 2014', HS, PRES, 'acting until his election (26 September 2011); resigned in the revolution of 2014', '当选前代理（2011年9月26日当选）；于2014年革命中辞职', 'false'),
    ('R023218', N, N, '1 June 2014', '25 September 2014', HS, PRES, 'acting, as speaker', '以议长身份代理', 'true'),
    ('R023219', N, N, '25 September 2014', '12 January 2020', HS, PRES, 'resigned after the protests of January 2020', '2020年1月抗议后辞职', 'false'),
    ('R023220', N, N, '13 January 2020', '23 April 2020', HS, PRES, 'acting, as prime minister', '以总理身份代理', 'true'),
    ('R023221', N, N, '23 April 2020', '19 November 2024', HS, PRES, 'resigned after the protests against the Russian investment agreement', '因反对俄罗斯投资协定之抗议辞职', 'false'),
    ('R023222', N, N, '19 November 2024', '', HS, PRES, 'acting until his election (inaugurated 2 April 2025)', '当选前代理（2025年4月2日就职）', 'false'),
    (None, *GAG, 'January 1995', '29 April 1997', HG, PM, '', '', 'false'),
    (None, *BAG, '29 April 1997', '20 December 1999', HG, PM, '', '', 'false'),
    (None, 'Viacheslav Tsugba', '维亚切斯拉夫·楚格巴', '20 December 1999', '30 May 2001', HG, PM, '', '', 'false'),
    (None, 'Anri Jergenia', '安里·杰尔格尼亚', '7 June 2001', '29 November 2002', HG, PM, '', '', 'false'),
    (None, *GAG, '29 November 2002', '22 April 2003', HG, PM, 'to 8 April (enwiki) or 22 April 2003 (ruwiki)', '至2003年4月8日（英文维基）或4月22日（俄文维基）', 'false'),
    (None, *KHA, '22 April 2003', '6 October 2004', HG, PM, '', '', 'false'),
    (None, 'Nodar Khashba', '诺达尔·哈什巴', '6 October 2004', '14 February 2005', HG, PM, '', '', 'false'),
    (None, *ANK, '14 February 2005', '13 February 2010', HG, PM, '', '', 'false'),
    (None, 'Sergei Shamba', '谢尔盖·尚巴', '13 February 2010', '27 September 2011', HG, PM, '', '', 'false'),
    (None, 'Leonid Lakerbaia', '列昂尼德·拉克尔巴亚', '27 September 2011', '2 June 2014', HG, PM, '', '', 'false'),
    (None, *DEL, '2 June 2014', '29 September 2014', HG, PM, 'acting', '代理', 'true'),
    (None, 'Beslan Butba', '别斯兰·布特巴', '29 September 2014', '17 March 2015', HG, PM, '', '', 'false'),
    (None, 'Artur Mikvabia', '阿尔图尔·米克瓦比亚', '20 March 2015', '26 July 2016', HG, PM, '', '', 'false'),
    (None, 'Beslan Bartsits', '别斯兰·巴尔齐茨', '5 August 2016', '25 April 2018', HG, PM, '', '', 'false'),
    (None, *GAG, '25 April 2018', '8 September 2018', HG, PM, 'd. in office', '卒于任上', 'false'),
    (None, *BGA, '18 September 2018', '23 April 2020', HG, PM, '', '', 'false'),
    (None, *ANK, '23 April 2020', '19 November 2024', HG, PM, '', '', 'false'),
    (None, *BGA, '19 November 2024', '3 April 2025', HG, PM, 'acting; to 3 April 2025 (ruwiki; enwiki has 3 March)', '代理；至2025年4月3日（俄文维基；英文维基作3月3日）', 'true'),
    (None, *DEL, '3 April 2025', '', HG, PM, '', '', 'false')])
for pid in LEGA:
    left = [r['ruler_id'] for r in d.t['rulers'] if r['polity_id'] == pid and r['ruler_id'] not in USED and r['ruler_id'] < 'R029323']
    assert not left, (pid, left)

# ------------------------------------------------------------------ 9. attributes (§7)
for pid in LEGA:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid]:
        d.delete_attribute(pid, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
def spans_of(pid):
    return [(int(s['start']), int(s['end'] or 2026)) for s in sorted(d.spans(pid), key=lambda x: int(x['start']))]
def att(pid, attr, val, role, s, e, primary='true', nen='', nzh='', cert='probable', src=W, sp='exact', ep='exact'):
    open_end = (e == 2026 and not d.spans(pid)[-1]['end'])
    kw = {k: v for k, v in dict(certainty=cert, note_en=nen, note_zh=nzh, start_precision=sp, end_precision=('' if open_end else ep)).items() if v}
    d.add_attribute(pid, attr, val, role, start=s, end=('' if open_end else e), is_primary=primary, source=src, **kw)
def att_rng(pid, attr, val, role, s, e, primary, nen='', nzh='', cert='probable', src=W):
    first = True
    for a, b in spans_of(pid):
        lo, hi = max(a, s), min(b, e)
        if lo <= hi:
            att(pid, attr, val, role, lo, hi, primary if first else 'false', nen, nzh, cert, src)
            first = False
def whole(pid):
    sp = spans_of(pid); return sp[0][0], sp[-1][1]
PERS, PROV, PRESR, SEMI, PARL = 'gov.personalist', 'gov.provisional', 'gov.rep.presidential', 'gov.rep.semi_presidential', 'gov.rep.parliamentary'
def S(pid, govs, caps, rel, lang, eth, ideo=()):
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        att_rng(pid, 'capital', c[0], c[5] if len(c) > 5 else 'seat', c[1] or s_, c[2] or e_, 'true' if i == 0 else 'false', c[3], c[4])
    for attr, rows in (('religion', rel), ('language', lang), ('ethnic_group', eth), ('ideology', ideo)):
        for i, r in enumerate(rows):
            v, role, en, zh = r[:4]
            att_rng(pid, attr, v, role, s_, e_, 'true' if i == 0 else 'false', en, zh)
for pl, lat, lon, q in [('place.tskhinvali', '42.225', '43.97', 'Q79863'), ('place.stepanakert', '39.8153', '46.7519', 'Q129352')]:
    t_ = next(x for x in d.t['vocab/places'] if x['id'] == pl)
    if not t_['lat']:
        d.set_term('places', pl, lat=f'{float(lat):g}', lon=f'{float(lon):g}', wikidata=q, source=W, reason='coordinates and QID from the enwiki API (S216)')
S(GEO, [(PRESR, 'Presidential republic under the amended constitution of 1921 restored in 1991: Gamsakhurdia elected by popular vote (May 1991)', '依1991年恢复并修订之1921年宪法之总统共和制：加姆萨胡尔季亚经普选当选（1991年5月）', 0, 1992),
        (PROV, 'Provisional rule: the Military Council (January–March 1992), then the State Council and Shevardnadze as Head of State elected by the parliament of October 1992', '临时统治：军事委员会（1992年1—3月），继以国务委员会与1992年10月议会选出之国家元首谢瓦尔德纳泽', 1992, 1995),
        (PRESR, 'Presidential republic under the constitution of 1995, with a State Minister', '依1995年宪法之总统共和制，设国务部长', 1995, 2004),
        (SEMI, 'Semi-presidential republic: the prime minister restored by the amendments of February 2004 (a strong president to 2013, a weaker one under the amendments in force from 2013)', '半总统共和制：2004年2月修宪恢复总理（2013年前总统强势，2013年起生效之修正案削弱总统）', 2004, 2018),
        (PARL, 'Parliamentary republic under the constitution of 2017 (in force 16 December 2018); the president elected indirectly; Georgian Dream has governed since 2012, its founder Ivanishvili the dominant figure', '依2017年宪法（2018年12月16日生效）之议会共和制；总统间接选举；格鲁吉亚梦想党自2012年执政，其创始人伊万尼什维利为主导人物', 2018, 0)],
  [('place.tbilisi', 0, 0, 'Tbilisi', '第比利斯')],
  [('rel.eastern_orthodoxy', 'predominant', 'The Georgian Orthodox Church, with a special status by the constitutional agreement of 2002; about 83% at the census of 2014', '格鲁吉亚东正教会，依2002年宪法协议享特殊地位；2014年普查约占83%')],
  [('lang.georgian', 'official', 'Georgian, the state language (constitution, art. 2; Abkhaz also in Abkhazia)', '格鲁吉亚语，国语（宪法第2条；阿布哈兹亦用阿布哈兹语）')],
  [('eth.georgian', 'ruling', 'Georgians', '格鲁吉亚人')])
S(ARM, [(SEMI, 'Semi-presidential republic with a strong president (the constitution of 1995 and its interim predecessor)', '总统强势之半总统共和制（1995年宪法及此前之过渡体制）', 0, 2018),
        (PARL, 'Parliamentary republic under the constitution of 2015 (in force 9 April 2018): the prime minister heads the executive', '依2015年宪法（2018年4月9日生效）之议会共和制：总理领导行政', 2018, 0)],
  [('place.yerevan', 0, 0, 'Yerevan', '埃里温')],
  [('rel.oriental_orthodoxy', 'predominant', 'The Armenian Apostolic Church, whose "exclusive mission" as the national church the constitution recognises; about 93% at the census of 2011', '亚美尼亚使徒教会，宪法承认其为民族教会之“特殊使命”；2011年普查约占93%')],
  [('lang.armenian', 'official', 'Armenian, the state language (constitution, art. 20)', '亚美尼亚语，国语（宪法第20条）')],
  [('eth.armenian', 'ruling', 'Armenians', '亚美尼亚人')])
S(AZE, [(PRESR, 'Presidential republic: Mutallibov, the acting presidents and Elchibey\'s Popular Front government', '总统共和制：穆塔利博夫、代理总统与埃利奇别伊之人民阵线政府', 0, 1993),
        (PERS, 'Personal rule of Heydar and from 2003 Ilham Aliyev through the presidency, the security services and the New Azerbaijan Party; elections not free (constitution of 1995, term limits removed 2009)', '盖达尔及2003年起伊利哈姆·阿利耶夫经总统职位、安全部门与新阿塞拜疆党之个人统治；选举不自由（1995年宪法，2009年取消任期限制）', 1993, 0)],
  [('place.baku', 0, 0, 'Baku', '巴库')],
  [('rel.shia_islam', 'majority', 'Twelver Shia Islam, the religion of most of the population (about two-thirds; the rest mostly Sunni)', '十二伊玛目什叶派，多数居民之宗教（约三分之二；其余多为逊尼派）')],
  [('lang.azerbaijani', 'official', 'Azerbaijani, the state language (constitution, art. 21)', '阿塞拜疆语，国语（宪法第21条）')],
  [('eth.azerbaijani', 'ruling', 'Azerbaijanis', '阿塞拜疆人')],
  [('ideo.secularism', 'official', 'A secular state; religion separate from the state (constitution, arts 7 and 18)', '世俗国家；宗教与国家分离（宪法第7、18条）')])
S(ART, [(PROV, 'Wartime rule: the Supreme Council with the State Defence Committee under Kocharyan (from August 1992) holding executive power', '战时统治：最高委员会与科恰良领导之国防委员会（1992年8月起）掌行政权', 0, 1994),
        (PRESR, 'Presidential republic from Kocharyan\'s election (December 1994); the constitutions of 2006 and 2017 (the latter abolished the post of prime minister)', '自科恰良当选（1994年12月）起之总统共和制；2006年与2017年宪法（后者废除总理一职）', 1994, 0)],
  [('place.stepanakert', 0, 0, 'Stepanakert', '斯捷潘纳克特')],
  [('rel.oriental_orthodoxy', 'predominant', 'The Armenian Apostolic Church', '亚美尼亚使徒教会')],
  [('lang.armenian', 'official', 'Armenian, the state language', '亚美尼亚语，国语')],
  [('eth.armenian', 'ruling', 'Karabakh Armenians (over 99% at the census of 2015)', '卡拉巴赫亚美尼亚人（2015年普查逾99%）')])
S(SOS, [(PARL, 'Parliamentary republic: the chairman of the Supreme Soviet, from 1992 of the State Nyhas, as head of state', '议会共和制：最高苏维埃主席，1992年起国家议会主席，为国家元首', 0, 1996),
        (PRESR, 'Presidential republic from the election of 1996 (constitution of 2001)', '自1996年选举起之总统共和制（2001年宪法）', 1996, 0)],
  [('place.tskhinvali', 0, 0, 'Tskhinvali', '茨欣瓦利')],
  [('rel.eastern_orthodoxy', 'majority', 'Orthodox Christianity, beside the Ossetian traditional religion', '东正教，与奥塞梯传统宗教并存')],
  [('lang.ossetian', 'official', 'Ossetian, a state language with Russian (constitution)', '奥塞梯语，与俄语并为国语（宪法）'), ('lang.russian', 'official', 'Russian, a state language with Ossetian (constitution)', '俄语，与奥塞梯语并为国语（宪法）')],
  [('eth.ossetian', 'ruling', 'Ossetians (89.9% at the census of 2015)', '奥塞梯人（2015年普查占89.9%）')])
S(ABK, [(PRESR, 'Presidential republic under the constitution of 1994, with a vice-president and a prime minister', '依1994年宪法之总统共和制，设副总统与总理', 0, 0)],
  [('place.sukhumi', 0, 0, 'Sukhumi', '苏呼米')],
  [('rel.eastern_orthodoxy', 'majority', 'Orthodox Christianity, beside Sunni Islam and the Abkhaz traditional religion', '东正教，与逊尼派伊斯兰教及阿布哈兹传统宗教并存')],
  [('lang.abkhaz', 'official', 'Abkhaz, the state language (constitution, art. 6)', '阿布哈兹语，国语（宪法第6条）'), ('lang.russian', 'official', 'Russian, recognised with Abkhaz as a language of state institutions (constitution, art. 6)', '俄语，与阿布哈兹语同为国家机构用语（宪法第6条）')],
  [('eth.abkhazian', 'ruling', 'Abkhaz (about half the population at the census of 2011)', '阿布哈兹人（2011年普查约占一半）')])

# ------------------------------------------------------------------ 10. measures (§7b): one row per graded phase
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: (int(p['start']), int(p['end'] or 2026)))]
def M(a, p):
    return (a[0], a[1], a[2], a[3], a[4], p[0], p[1], p[2], p[3], p[4], (a[5] + ' ' + p[5]).strip(), a[6] + p[6])
def PA(a, ay, src, en, zh, cert='probable', meth='published'):
    return (a, ay, meth, src, cert, f'Area: {en}', f'面积：{zh}')
def PP(p, py, src, en, zh, cert='probable', meth='published'):
    return (p, py, meth, src, cert, f'Population: {en}', f'人口：{zh}')
def EP(p, py, src, en, zh):
    return (p, py, 'estimate', src, 'disputed', f'Population: estimate (order of magnitude): {en}', f'人口：估计（数量级）：{zh}')
DG, DA, DZ = 'Demographics of Georgia (country)', 'Demographics of Armenia', 'Demographics of Azerbaijan'
GA1 = ('69,700 km² (enwiki "Georgia (country)"), the whole country in 1991; Cliopatria "Georgia" draws 68.9 thousand km² for 1992–2024.', '69,700平方公里（英文维基“格鲁吉亚”），1991年之全国；Cliopatria“Georgia”1992—2024年绘为6.89万平方公里。')
GA2 = ('the government-controlled area: 69,700 km² less Abkhazia (8,665) and South Ossetia (3,885; enwiki): about 57,150 km² (the upper Kodori valley and Akhalgori, held by Georgia in parts of 1993–2008, are not added). Cliopatria counts the whole country (68.9 thousand km²).',
       '政府控制区：69,700平方公里减阿布哈兹（8,665）与南奥塞梯（3,885；英文维基）：约57,150平方公里（格鲁吉亚于1993—2008年间部分时期据有之上科多里谷地与阿哈尔戈里不计入）。Cliopatria计全国（6.89万平方公里）。')
def GPOP(p, py, xe='', xz=''):
    return PP(p, py, W, f'Geostat mid-year estimate {py}, {p * 1000:,.0f} thousand (enwiki "{DG}"; from 1994 without Abkhazia and South Ossetia){xe}.', f'格鲁吉亚统计局{py}年年中估计{p * 1000:,.0f}千人（英文维基“格鲁吉亚人口”；1994年起不含阿布哈兹与南奥塞梯）{xz}。')
AMA = ('29,743 km² (enwiki "Armenia"); Cliopatria "Republic of Armenia" draws 33.4 thousand km² to 1995 and 41.4 from 1996, Artsakh included.', '29,743平方公里（英文维基“亚美尼亚”）；Cliopatria“Republic of Armenia”1995年前绘为3.34万平方公里，1996年起含阿尔察赫为4.14万。')
def APOP(p, py, xe='', xz=''):
    return PP(p, py, W, f'official estimate {py}, {p * 1000:,.0f} thousand (enwiki "{DA}"){xe}.', f'{py}年官方估计{p * 1000:,.0f}千人（英文维基“亚美尼亚人口”）{xz}。')
ZA1 = ('86,600 km² (enwiki "Azerbaijan"), the whole country before the war; Cliopatria "Republic of Azerbaijan" draws 78.5 thousand km² for 1992–1995.', '86,600平方公里（英文维基“阿塞拜疆”），战前之全国；Cliopatria“Republic of Azerbaijan”1992—1995年绘为7.85万平方公里。')
ZA2 = ('derived: 86,600 km² less about 11,500 km² held by Artsakh (the former NKAO and most of seven districts): about 75,100 km²; Cliopatria draws 70.5 thousand km² for 1996–2024.', '推算：86,600平方公里减阿尔察赫所据约11,500平方公里（原纳卡自治州与周边七区大部）：约75,100平方公里；Cliopatria 1996—2024年绘为7.05万平方公里。')
ZA3 = ('86,600 km² (enwiki "Azerbaijan"), the whole country after September 2023 (83,400 km² in 2020–2023, while Artsakh held about 3,170 km²); Cliopatria keeps 70.5 thousand km² to 2024 (date_check).', '86,600平方公里（英文维基“阿塞拜疆”），2023年9月后之全国（2020—2023年阿尔察赫据约3,170平方公里时为83,400）；Cliopatria至2024年仍作7.05万平方公里（date_check）。')
def ZPOP(p, py, xe='', xz=''):
    return PP(p, py, W, f'official estimate {py}, {p * 1000:,.0f} thousand (enwiki "{DZ}"; the whole country, the Armenian-held areas included before 2023){xe}.', f'{py}年官方估计{p * 1000:,.0f}千人（英文维基“阿塞拜疆人口”；全国，2023年前含亚美尼亚人控制区）{xz}。')
MEAS = {
    GEO: [M(PA(69.7, 1991, W + ';' + CLIO, GA1[0], GA1[1]), GPOP(5.453, 1991, ', the whole country', '，全国')),
          M(PA(57.15, 1994, W + ';' + CLIO, GA2[0], GA2[1], meth='derived'), GPOP(4.923, 1994)),
          M(PA(57.15, 2000, W + ';' + CLIO, GA2[0], GA2[1], meth='derived'), GPOP(3.991, 2002, '; the census of 2002 counted 4.37 million before the revision', '；2002年普查修订前为437万')),
          M(PA(57.15, 2008, W + ';' + CLIO, GA2[0], GA2[1], meth='derived'), GPOP(3.8, 2010)),
          M(PA(57.15, 2015, W + ';' + CLIO, GA2[0], GA2[1], meth='derived'), GPOP(3.729, 2016)),
          M(PA(57.15, 2024, W + ';' + CLIO, GA2[0], GA2[1], meth='derived'), PP(3.657, 2024, W, 'census of 2024, 3,657,000 (enwiki "Georgia (country)"; without Abkhazia and South Ossetia).', '2024年人口普查，3,657,000（英文维基“格鲁吉亚”；不含阿布哈兹与南奥塞梯）。', meth='census'))],
    ARM: [M(PA(29.743, 1995, W + ';' + CLIO, AMA[0], AMA[1]), APOP(3.255, 1995)),
          M(PA(29.743, 2001, W + ';' + CLIO, AMA[0], AMA[1]), APOP(3.214, 2001, '; the census of 2001 counted 3.21 million', '；2001年普查321万')),
          M(PA(29.743, 2011, W + ';' + CLIO, AMA[0], AMA[1]), APOP(3.056, 2011)),
          M(PA(29.743, 2019, W + ';' + CLIO, AMA[0], AMA[1]), APOP(2.965, 2019)),
          M(PA(29.743, 2024, W + ';' + CLIO, AMA[0], AMA[1]), APOP(3.076, 2024, ', with the refugees from Artsakh (2023)', '，含阿尔察赫难民（2023年）'))],
    AZE: [M(PA(86.6, 1991, W + ';' + CLIO, ZA1[0], ZA1[1]), ZPOP(7.271, 1991)),
          M(PA(75.1, 1995, W + ';' + CLIO, ZA2[0], ZA2[1], meth='derived'), ZPOP(8.074, 2000)),
          M(PA(75.1, 2010, W + ';' + CLIO, ZA2[0], ZA2[1], meth='derived'), ZPOP(8.998, 2010)),
          M(PA(86.6, 2024, W + ';' + CLIO, ZA3[0], ZA3[1]), ZPOP(10.203, 2024))],
    ART: [M(PA(4.4, 1992, W, 'order of magnitude: about the 4,400 km² of the former NKAO (enwiki "Nagorno-Karabakh"), less Shahumyan and northern Martakert lost in June 1992, plus the Lachin corridor (May 1992).',
               '数量级：约为原纳卡自治州之4,400平方公里（英文维基“纳戈尔诺-卡拉巴赫”），减1992年6月失去之沙胡米扬与马尔塔克特北部，加拉钦走廊（1992年5月）。', cert='disputed', meth='estimate'),
            PP(0.146, 1992, W, 'derived: the 145,593 Armenians of the NKAO at the census of 1989 (enwiki "Demographics of Artsakh"), the Azerbaijani population having left by 1992.', '推算：1989年普查纳卡自治州之145,593名亚美尼亚人（英文维基“阿尔察赫人口”），阿塞拜疆族居民至1992年已离开。', cert='disputed', meth='derived')),
          M(PA(11.5, 2005, W + ';' + CLIO, 'estimate: about 11,500 km², the former NKAO (less parts of Martakert and Martuni) with all or most of seven surrounding districts; Cliopatria counts it in Armenia\'s 41.4 thousand km².',
               '估计：约11,500平方公里，即原纳卡自治州（减马尔塔克特与马尔图尼部分）连同周边七区全部或大部；Cliopatria将其计入亚美尼亚之4.14万平方公里。', cert='disputed', meth='estimate'),
            PP(0.138, 2005, W, 'census of 2005, 137,737 (enwiki "Demographics of Artsakh"); the census of 2015 counted 145,053.', '2005年人口普查，137,737（英文维基“阿尔察赫人口”）；2015年普查145,053。', meth='census')),
          M(PA(3.17, 2021, W, '3,170 km² after the war of 2020 (enwiki "Republic of Artsakh").', '2020年战争后3,170平方公里（英文维基“阿尔察赫共和国”）。'),
            EP(0.12, 2022, W, 'about 120,000 during the blockade (enwiki "Blockade of Nagorno-Karabakh"); some 100,600 refugees reached Armenia in September 2023.', '封锁期间约12万（英文维基“纳戈尔诺-卡拉巴赫封锁”）；2023年9月约10.06万名难民抵达亚美尼亚。'))],
    SOS: [M(PA(3.885, 1993, W + ';' + CLIO, 'upper bound: the 3,885 km² of the former autonomous oblast (enwiki "South Ossetia"); Akhalgori and the Georgian villages stayed under Georgia until 2008. Cliopatria has no layer before 2008 apart from Georgia.',
               '上限：原自治州3,885平方公里（英文维基“南奥塞梯”）；阿哈尔戈里与格鲁吉亚族村庄至2008年仍归格鲁吉亚。Cliopatria于2008年前除格鲁吉亚外无此图层。', cert='disputed', meth='estimate'),
            EP(0.07, 1993, W, 'the Ossetians of the oblast numbered about 65,000 at the census of 1989 (of 98,500 people); most Georgians fled in 1991–1992.', '1989年普查该州奥塞梯人约6.5万（总人口9.85万）；多数格鲁吉亚人于1991—1992年逃离。')),
          M(PA(3.885, 2002, W + ';' + CLIO, 'upper bound: the 3,885 km² of the former autonomous oblast (enwiki "South Ossetia"), Akhalgori and the Georgian villages (under Georgia until 2008) included.',
               '上限：原自治州3,885平方公里（英文维基“南奥塞梯”），含至2008年仍归格鲁吉亚之阿哈尔戈里与格鲁吉亚族村庄。', cert='disputed', meth='estimate'),
            EP(0.065, 2002, W, 'unknown; South Ossetia gave about 70,000 and Georgian estimates were lower (enwiki "Demographics of South Ossetia").', '不详；南奥塞梯方面约7万，格鲁吉亚之估计较低（英文维基“南奥塞梯人口”）。')),
          M(PA(3.9, 2015, W + ';' + CLIO, 'about 3,900 km² (enwiki "South Ossetia"); Cliopatria\'s "Russian-occupied territories" (7.0 thousand km²) covers it with part of Abkhazia.', '约3,900平方公里（英文维基“南奥塞梯”）；Cliopatria“Russian-occupied territories”（7,000平方公里）含之及阿布哈兹之一部。'),
            PP(0.0535, 2015, W, 'census of 2015, 53,532 (enwiki "South Ossetia").', '2015年人口普查，53,532（英文维基“南奥塞梯”）。', meth='census'))],
    ABK: [M(PA(8.665, 2003, W + ';' + CLIO, '8,665 km² (enwiki "Abkhazia"), the upper Kodori valley (held by Georgia 1993–2008) included.', '8,665平方公里（英文维基“阿布哈兹”），含上科多里谷地（1993—2008年归格鲁吉亚）。'),
            PP(0.214, 2003, W, 'census of 2003, 214,016 (enwiki "Demographics of Abkhazia"); 525,061 at the census of 1989, before the war.', '2003年人口普查，214,016（英文维基“阿布哈兹人口”）；战前1989年普查525,061。', meth='census')),
          M(PA(8.665, 2011, W + ';' + CLIO, '8,665 km² (enwiki "Abkhazia"); Cliopatria\'s "Russian-occupied territories" draws 7.0 thousand km² with South Ossetia.', '8,665平方公里（英文维基“阿布哈兹”）；Cliopatria“Russian-occupied territories”连同南奥塞梯绘为7,000平方公里。'),
            PP(0.241, 2011, W, 'census of 2011, 240,705, contested by Georgia (enwiki "Demographics of Abkhazia"); 244,000 estimated for 2025.', '2011年人口普查，240,705，格鲁吉亚有异议（英文维基“阿布哈兹人口”）；2025年估计24.4万。', meth='census'))]}
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (';'.join([v[3], v[8]])).split(';') if x)))
for pid in LEGA:
    rows = ph_rows(pid)
    assert len(rows) == len(MEAS[pid]), (pid, rows, len(MEAS[pid]))
    for (sid, s, e), v in zip(rows, MEAS[pid]):
        assert s <= int(v[1]) <= e and s <= int(v[6]) <= e, (sid, s, e, v[1], v[6])
        put_measure(sid, v)

# ------------------------------------------------------------------ 11. events (§4a)
def ev(en, zh, typ, s, e, links, nen, nzh, src=W, **kw):
    kw.setdefault('certainty', 'probable')
    kw.setdefault('start_precision', ''); kw.setdefault('end_precision', '')
    return d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=[l for l in links if l[0]], **kw)
EVS = [
    ('1991–1992 Georgian coup d\'état', '1991—1992年格鲁吉亚政变', 'evt.coup', 1991, 1992, [(GEO, 'party', 'phase')],
     'The National Guard of Kitovani and the Mkhedrioni of Ioseliani besieged Gamsakhurdia in the parliament building (22 December 1991 – 6 January 1992) and set up the Military Council.', '基托瓦尼之国民近卫军与约谢利阿尼之“骑士团”围困议会大楼中之加姆萨胡尔季亚（1991年12月22日—1992年1月6日），设立军事委员会。', dict(wikidata='Q60820213')),
    ('South Ossetia war (1991–1992)', '南奥塞梯战争（1991—1992年）', 'evt.war', 1991, 1992, [(GEO, 'party', ''), (SOS, 'party', 'start')],
     'Georgian forces fought the Ossetian militias around Tskhinvali from January 1991; the Sochi agreement (24 June 1992) brought a ceasefire and a mixed peacekeeping force.', '自1991年1月起格鲁吉亚军队与奥塞梯民兵于茨欣瓦利周围交战；索契协议（1992年6月24日）带来停火与混合维和部队。', dict(wikidata='Q1143379')),
    ('War in Abkhazia (1992–1993)', '阿布哈兹战争（1992—1993年）', 'evt.war', 1992, 1993, [(GEO, 'party', '')],
     'Georgian troops entered Abkhazia (14 August 1992); Abkhaz forces with North Caucasian volunteers and Russian help took Sukhumi (27 September 1993), and most Georgians were driven out.', '格鲁吉亚军队进入阿布哈兹（1992年8月14日）；阿布哈兹武装在北高加索志愿者与俄方协助下攻取苏呼米（1993年9月27日），多数格鲁吉亚人被逐。', dict(wikidata='Q1209169')),
    ('First Nagorno-Karabakh War', '第一次纳戈尔诺-卡拉巴赫战争', 'evt.war', 1988, 1994, [(ART, 'party', 'start'), (ARM, 'party', ''), (AZE, 'party', '')],
     'The war over Nagorno-Karabakh, open war from 1992; the Armenian side took the region and seven surrounding districts; about 30,000 died and over a million were displaced.', '纳戈尔诺-卡拉巴赫之战，1992年起全面开战；亚美尼亚方夺取该地区及周边七区；约3万人死亡，逾百万人流离。', dict(wikidata='Q381375')),
    ('Khojaly massacre', '霍贾利大屠杀', 'evt.mass_atrocity', 1992, 1992, [(ART, 'party', ''), (AZE, 'affected', '')],
     'Armenian forces killed hundreds of Azerbaijani civilians fleeing Khojaly (25–26 February 1992); Mutallibov resigned on 6 March.', '亚美尼亚武装杀害自霍贾利逃离之数百名阿塞拜疆平民（1992年2月25—26日）；穆塔利博夫于3月6日辞职。', dict(wikidata='Q218446')),
    ('1993 Azerbaijani coup d\'état', '1993年阿塞拜疆政变', 'evt.coup', 1993, 1993, [(AZE, 'party', 'phase')],
     'Colonel Surat Huseynov\'s troops marched from Ganja on Baku (June 1993); Elchibey fled and Heydar Aliyev took power.', '苏雷特·胡赛诺夫上校之部队自占贾进军巴库（1993年6月）；埃利奇别伊出逃，盖达尔·阿利耶夫掌权。', dict(wikidata='Q20744392')),
    ('Bishkek Protocol', '比什凯克议定书', 'evt.treaty', 1994, 1994, [(ART, 'party', 'phase'), (ARM, 'party', ''), (AZE, 'party', ''), (RUS, 'party', '')],
     'The ceasefire agreed at Bishkek under Russian mediation took effect on 12 May 1994 and froze the front for 26 years.', '在俄罗斯斡旋下于比什凯克议定之停火于1994年5月12日生效，前线冻结26年。', dict(wikidata='Q928079')),
    ('Armenian parliament shooting', '亚美尼亚议会枪击案', 'evt.assassination', 1999, 1999, [(ARM, 'affected', '')],
     'Gunmen killed Prime Minister Vazgen Sargsyan, Speaker Karen Demirchyan and six others in the National Assembly (27 October 1999).', '枪手于国民议会中杀害总理瓦兹根·萨尔基相、议长卡连·杰米尔强等八人（1999年10月27日）。', dict(wikidata='Q1975720', place_id='place.yerevan')),
    ('Rose Revolution', '玫瑰革命', 'evt.revolution', 2003, 2004, [(GEO, 'party', 'phase')],
     'Protests against the rigged election of November 2003 forced Shevardnadze to resign (23 November 2003); Saakashvili was elected president in January 2004.', '抗议2003年11月舞弊选举，迫使谢瓦尔德纳泽辞职（2003年11月23日）；萨卡什维利于2004年1月当选总统。', dict(wikidata='Q219470')),
    ('2004 Adjara crisis', '2004年阿扎尔危机', 'evt.revolt', 2004, 2004, [(GEO, 'party', '')],
     'Under pressure from Tbilisi and street protests, Aslan Abashidze left Adjara for Moscow (5–6 May 2004) and the autonomous republic returned under central control.', '在第比利斯施压与街头抗议下，阿斯兰·阿巴希泽离开阿扎尔前往莫斯科（2004年5月5—6日），该自治共和国重归中央控制。', dict(wikidata='Q2898202')),
    ('2012 Georgian parliamentary election', '2012年格鲁吉亚议会选举', 'evt.election', 2012, 2012, [(GEO, 'party', 'phase')],
     'Ivanishvili\'s Georgian Dream coalition defeated Saakashvili\'s United National Movement (1 October 2012), the first transfer of power by election in Georgia.', '伊万尼什维利之格鲁吉亚梦想联盟击败萨卡什维利之统一民族运动（2012年10月1日），格鲁吉亚首次经选举交权。', dict(wikidata='Q1849150')),
    ('2008 Armenian presidential election protests', '2008年亚美尼亚总统选举抗议', 'evt.revolt', 2008, 2008, [(ARM, 'party', 'phase')],
     'Protests by Ter-Petrosyan\'s supporters against the election result were crushed on 1 March 2008, with ten dead.', '捷尔-彼得罗相支持者抗议选举结果，于2008年3月1日被镇压，十人死亡。', dict(wikidata='Q264410')),
    ('Russo-Georgian War', '俄格战争', 'evt.war', 2008, 2008, [(GEO, 'party', ''), (RUS, 'party', ''), (SOS, 'party', 'phase'), (ABK, 'party', 'phase')],
     'After Georgia\'s attack on Tskhinvali (7–8 August 2008) Russia invaded; in five days Georgia lost Akhalgori and the Kodori valley, and Russia recognised South Ossetia and Abkhazia (26 August).', '格鲁吉亚进攻茨欣瓦利（2008年8月7—8日）后俄罗斯入侵；五日内格鲁吉亚失去阿哈尔戈里与科多里谷地，俄罗斯承认南奥塞梯与阿布哈兹（8月26日）。', dict(wikidata='Q620735')),
    ('Abkhazian Revolution', '阿布哈兹革命', 'evt.revolution', 2014, 2014, [(ABK, 'party', '')],
     'Opposition protesters seized the presidential administration in Sukhumi (27 May 2014); Ankvab resigned and Khajimba won the election of August.', '反对派抗议者占领苏呼米总统府（2014年5月27日）；安克瓦布辞职，哈吉姆巴赢得8月选举。', dict(wikidata='Q16976566')),
    ('2016 Nagorno-Karabakh conflict', '2016年纳戈尔诺-卡拉巴赫冲突', 'evt.war', 2016, 2016, [(ART, 'party', ''), (AZE, 'party', ''), (ARM, 'party', '')],
     'The four-day war (1–5 April 2016): Azerbaijan took a few heights before a Russian-brokered ceasefire.', '四日战争（2016年4月1—5日）：阿塞拜疆夺取数处高地，后经俄罗斯斡旋停火。', dict(wikidata='Q23688698')),
    ('2018 Armenian Revolution', '2018年亚美尼亚革命', 'evt.revolution', 2018, 2018, [(ARM, 'party', 'phase')],
     'Mass protests led by Pashinyan forced Serzh Sargsyan to resign as prime minister (23 April 2018); Pashinyan was elected on 8 May.', '帕希尼扬领导之大规模抗议迫使谢尔日·萨尔基相辞去总理（2018年4月23日）；帕希尼扬于5月8日当选。', dict(wikidata='Q51846024')),
    ('Second Nagorno-Karabakh War', '第二次纳戈尔诺-卡拉巴赫战争', 'evt.war', 2020, 2020, [(ART, 'party', 'phase'), (ARM, 'party', 'phase'), (AZE, 'party', 'phase')],
     'Azerbaijan, with Turkish drones and support, retook the southern districts and Shusha in 44 days (27 September – 10 November 2020); Russian peacekeepers guarded the rump of Artsakh.', '阿塞拜疆在土耳其无人机与支援下，44日内收复南部诸区与舒沙（2020年9月27日—11月10日）；俄罗斯维和部队守卫阿尔察赫残余领土。', dict(wikidata='Q99659280')),
    ('Blockade of Nagorno-Karabakh', '纳戈尔诺-卡拉巴赫封锁', 'evt.siege', 2022, 2023, [(ART, 'affected', ''), (AZE, 'party', '')],
     'Azerbaijani "eco-activists" and then a checkpoint closed the Lachin corridor (12 December 2022 – September 2023), cutting food, fuel and medicine.', '阿塞拜疆“环保人士”继以检查站封闭拉钦走廊（2022年12月12日—2023年9月），断绝粮食、燃料与药品。', dict(wikidata='Q115687718')),
    ('2023 Azerbaijani offensive in Nagorno-Karabakh', '2023年阿塞拜疆纳戈尔诺-卡拉巴赫攻势', 'evt.invasion', 2023, 2023, [(ART, 'affected', 'end'), (AZE, 'party', '')],
     'A one-day offensive (19–20 September 2023) forced the Artsakh army to disarm; almost the whole Armenian population fled to Armenia and the republic decreed its dissolution.', '一日攻势（2023年9月19—20日）迫使阿尔察赫军队解除武装；几乎全部亚美尼亚人口逃往亚美尼亚，共和国下令解散。', dict(wikidata='Q122700456', source=W + ';' + RFA)),
    ('2024 Abkhazian protests', '2024年阿布哈兹抗议', 'evt.revolt', 2024, 2024, [(ABK, 'party', '')],
     'Protesters stormed the parliament (15 November 2024) against the Russian investment agreement, which was withdrawn; Bzhania resigned (19 November).', '抗议者冲入议会（2024年11月15日）反对俄罗斯投资协定，协定被撤回；布扎尼亚辞职（11月19日）。', dict(wikidata='Q131195437')),
    ('2024 Georgian parliamentary election', '2024年格鲁吉亚议会选举', 'evt.election', 2024, 2024, [(GEO, 'party', '')],
     'Georgian Dream was declared the winner (26 October 2024) amid reports of intimidation and fraud; the opposition and President Zourabichvili rejected the result, and protests followed.', '格鲁吉亚梦想党被宣布胜选（2024年10月26日），伴有恐吓与舞弊之报道；反对派与祖拉比什维利总统拒绝承认，继以抗议。', dict(wikidata='Q102350982')),
    ('2024–2026 Georgian protests', '2024—2026年格鲁吉亚抗议', 'evt.revolt', 2024, '', [(GEO, 'affected', '')],
     'Daily protests from 28 November 2024, when the government suspended EU accession talks, met with arrests and new laws against the opposition and the media.', '自2024年11月28日政府中止入欧谈判起之每日抗议，遭逮捕与针对反对派与媒体之新法压制。', dict(wikidata='Q131144158', source=W + ';' + EUG)),
    ('Armenia–Azerbaijan peace agreement', '亚美尼亚—阿塞拜疆和平协议', 'evt.treaty', 2025, 2025, [(ARM, 'party', ''), (AZE, 'party', ''), (USA, 'party', '')],
     'Aliyev and Pashinyan signed a joint declaration at the White House and their foreign ministers initialled the peace agreement (8 August 2025); it awaited signature and ratification in 2026.', '阿利耶夫与帕希尼扬于白宫签署联合宣言，两国外长草签和平协议（2025年8月8日）；2026年仍待正式签署与批准。', dict(wikidata='Q133821305', source=W + ';' + APP)),
    ('2026 South Ossetian presidential election', '2026年南奥塞梯总统选举', 'evt.election', 2026, 2026, [(RUS, 'party', '')],
     'Marat Kambolov, a former Russian federal official installed as prime minister and acting president in June, won the snap election of 18 September 2026 with about 85%; his only serious rival was kept off the ballot.', '6月被扶立为总理与代总统之前俄罗斯联邦官员马拉特·坎博洛夫，以约85%赢得2026年9月18日提前选举；其唯一有力对手被拒于选票之外。', dict(wikidata='Q140469479', source=W + ';' + RSO))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 12. records
REC = [('Talysh-Mughan Autonomous Republic', '塔雷什—穆甘自治共和国', 1993, 1993, 'non_polity', AZE, W,
        'Proclaimed at Lankaran by Colonel Alikram Hummatov during Surat Huseynov\'s rising (21 June 1993) as an autonomous republic within Azerbaijan, not an independent state; it collapsed in August 1993 (enwiki). No state proclaimed (R8 a; S151 R6).',
        '苏雷特·胡赛诺夫起事期间由阿利克拉姆·胡姆马托夫上校于连科兰宣布（1993年6月21日），为阿塞拜疆境内之自治共和国，非独立国家；1993年8月瓦解（英文维基）。未宣布国家（R8 a；S151 R6）。'),
       ('Adjara under Aslan Abashidze', '阿斯兰·阿巴希泽治下之阿扎尔', 1991, 2004, 'non_polity', GEO, W,
        'Abashidze, chairman of the Supreme Council of the Autonomous Republic of Adjara from 1991, kept Tbilisi\'s forces and the civil war out and ruled it as his own domain until the crisis of May 2004 (enwiki), but never claimed statehood: an autonomous region of Georgia (R8 a; S151 R6).',
        '阿巴希泽自1991年任阿扎尔自治共和国最高委员会主席，阻第比利斯之军队与内战于境外，视之如私领，至2004年5月危机止（英文维基），然从未自称国家：格鲁吉亚之自治地区（R8 a；S151 R6）。')]
for en, zh, s, e, oc, rel, src, ren, rzh in REC:
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=WA, outcome=oc, reason_en=ren, reason_zh=rzh, source=src, related_polity_id=rel,
                    start_precision='exact', end_precision='exact')

# ------------------------------------------------------------------ 13. administrations (W10): South Ossetia after the installation of 2026 (D1 a)
d.add_administration(name_en='South Ossetia under Kambolov', name_zh='坎博洛夫治下之南奥塞梯', type='client_state', start=2026, end='', admin_polity_ids=RUS, source=W + ';' + CKS + ';' + RSO,
                     start_precision='exact', end_precision='', present_day_codes='GEO', certainty='probable', native_polity_id=SOS, wikidata='',
                     note_en='The Republic of South Ossetia from 23 June 2026, when Marat Kambolov, a Russian federal official installed as prime minister under the treaty on deepening allied interaction, became acting president (elected 18 September 2026; Caucasian Knot, Reuters); a client of Russia (D1 a).',
                     note_zh='2026年6月23日起之南奥塞梯共和国：是日依《深化同盟协作条约》被扶立为总理之俄罗斯联邦官员马拉特·坎博洛夫成为代总统（2026年9月18日当选；高加索结、路透社）；俄罗斯之附庸（D1 a）。')

# ------------------------------------------------------------------ 14. relations (the three de facto states split from the states they broke away from)
for f_, t_, s_, en, zh in [(ART, AZE, 1992, 'Declared independence from Azerbaijan (6 January 1992).', '宣布脱离阿塞拜疆独立（1992年1月6日）。'),
                           (SOS, GEO, 1991, 'Declared independence from Georgia (21 December 1991).', '宣布脱离格鲁吉亚独立（1991年12月21日）。'),
                           (ABK, GEO, 1994, 'Proclaimed a sovereign state by the constitution of 26 November 1994, after the war of 1992–1993.', '1992—1993年战争后，依1994年11月26日宪法宣布为主权国家。')]:
    d.add_relation(f_, t_, 'split_from', start=s_, certainty='probable', source=W, note_en=en, note_zh=zh)

# ------------------------------------------------------------------ 15. flags (§7c strict); D3 a: the two portolan flags of the G06 close
FLG = [(GEO, 1991, 2004, 'Flag of Georgia (1990–2004).svg', 'official', 'Flag of Georgia (1990)', '格鲁吉亚国旗（1990年）',
        'Dark red with a black and white canton, the flag of the Democratic Republic of 1918 restored by the Supreme Council on 14 November 1990, until 14 January 2004 (enwiki "Flag of Georgia (country)").', '暗红底，左上角黑白二色，1990年11月14日最高委员会恢复之1918年民主共和国旗，至2004年1月14日（英文维基“格鲁吉亚国旗”）。'),
       (GEO, 2004, '', 'Flag of Georgia.svg', 'official', 'Flag of Georgia', '格鲁吉亚国旗',
        'The five-cross flag, used by the national movement and the Rose Revolution, adopted on 14 January 2004 (enwiki "Flag of Georgia (country)").', '五十字旗，为民族运动与玫瑰革命所用，2004年1月14日通过（英文维基“格鲁吉亚国旗”）。'),
       (ARM, 1991, '', 'Flag of Armenia.svg', 'official', 'Flag of Armenia', '亚美尼亚国旗',
        'Red, blue and orange, the flag of the First Republic, adopted by the Supreme Soviet on 24 August 1990 (enwiki "Flag of Armenia").', '红蓝橙三色，第一共和国之旗，1990年8月24日由最高苏维埃通过（英文维基“亚美尼亚国旗”）。'),
       (AZE, 1991, '', 'Flag of Azerbaijan.svg', 'official', 'Flag of Azerbaijan', '阿塞拜疆国旗',
        'Blue, red and green with a white crescent and eight-pointed star, the flag of the Democratic Republic, reinstated on 5 February 1991 (enwiki "Flag of Azerbaijan").', '蓝红绿三色饰白色新月与八角星，民主共和国之旗，1991年2月5日恢复（英文维基“阿塞拜疆国旗”）。'),
       (ART, 1992, 2023, 'Flag of Artsakh.svg', 'official', 'Flag of Artsakh', '阿尔察赫国旗',
        'The Armenian tricolour with a white stepped carpet pattern towards the fly, adopted on 2 June 1992 (enwiki "Flag of Artsakh").', '亚美尼亚三色旗于旗尾侧加白色阶梯地毯纹，1992年6月2日通过（英文维基“阿尔察赫国旗”）。'),
       (SOS, 1991, 2026, 'Flag of South Ossetia.svg', 'official', 'Flag of South Ossetia', '南奥塞梯国旗',
        'White, red and yellow, prescribed by the constitution of 26 November 1990 and confirmed on 30 March 1992 (enwiki "Flag of South Ossetia"); still in use after 2026.', '白红黄三色，1990年11月26日宪法规定，1992年3月30日确认（英文维基“南奥塞梯国旗”）；2026年后仍沿用。'),
       (ABK, 1994, '', 'Flag of the Republic of Abkhazia.svg', 'official', 'Flag of Abkhazia', '阿布哈兹国旗',
        'Green and white stripes with a white hand and seven stars on a red canton, by Valeri Gamgia, adopted on 23 July 1992 (enwiki "Flag of Abkhazia").', '绿白条纹，红色左上角饰白手与七星，瓦列里·加姆吉亚设计，1992年7月23日通过（英文维基“阿布哈兹国旗”）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision=('exact' if e != '' else ''),
               note_en=nen, note_zh=nzh)
d.add_flag('P00445', start=1339, end=1490, commons_file='Flag of Kingdom of Georgia.svg', evidence='depicted', source=W, name_en='Flag of Georgia on the portolan charts', name_zh='波特兰海图上之格鲁吉亚旗',
           certainty='disputed', start_precision='circa', end_precision='circa',
           note_en='White with a red cross (and four small crosses) marking Tiflis on the portolans of Angelino Dulcert (1339) and the Pizzigano brothers (1367) and later charts of the 14th–15th centuries (enwiki "Kingdom of Georgia", after heraldry.ge); whether the kings used it is unknown (D3 a; S207 §7).',
           note_zh='白底红十字（并四小十字），见于安杰利诺·杜尔切特（1339年）与皮齐加诺兄弟（1367年）之波特兰海图及14—15世纪其他海图之第比利斯处（英文维基“格鲁吉亚王国”，据heraldry.ge）；诸王是否使用不详（D3 a；S207 §7）。')
d.add_flag('P01969', start=1558, end=1600, commons_file='Flag of The Principality of Mingrelia (Portolan 1560).svg', evidence='depicted', source=W, name_en='Flag of Mingrelia on Diogo Homem\'s chart',
           name_zh='迪奥戈·奥梅姆海图上之明格列利亚旗', certainty='disputed', start_precision='circa', end_precision='circa',
           note_en='The flag shown for Mingrelia on Diogo Homem\'s portolan of the 1560s (enwiki "Principality of Mingrelia"); a single chart, years approximate (D3 a; S208 §7).',
           note_zh='迪奥戈·奥梅姆1560年代波特兰海图所示明格列利亚之旗（英文维基“明格列利亚公国”）；仅一图，年份约略（D3 a；S208 §7）。')

# ------------------------------------------------------------------ 16. Cliopatria crosswalk (v0.21, checked 2026-11-18; C271)
CW = [(GEO, 'Georgia', 'part', 'Q4962', 'Snapshots 1992–2024 (68.9 thousand km², Abkhazia and South Ossetia included) of a layer that also carries the medieval and 1918–1921 states', '亦含中世纪与1918—1921年国家之图层中1992—2024年之快照（6.89万平方公里，含阿布哈兹与南奥塞梯）'),
      (ARM, 'Republic of Armenia', 'same', 'Q399', 'Snapshots 1992–2024 (33.4 thousand km² to 1995; 41.4 from 1996 with Artsakh, which Cliopatria has no layer for)', '快照1992—2024年（1995年前3.34万平方公里；1996年起含阿尔察赫为4.14万，Cliopatria无阿尔察赫图层）'),
      (AZE, 'Republic of Azerbaijan', 'same', 'Q227', 'Snapshots 1992–2024 (78.5 thousand km² to 1995, 70.5 from 1996; date_check: the line of 1994 kept after the reconquests of 2020 and 2023)', '快照1992—2024年（1995年前7.85万平方公里，1996年起7.05万；date_check：2020年与2023年收复后仍沿用1994年之线）'),
      (ABK, 'Russian-occupied territories', 'part', 'Q106809413', 'C271: one polygon of 7.0 thousand km² (1992–2024, member of the Russian Federation) covering Abkhazia and South Ossetia in part; date_check: it starts in 1992', 'C271：一多边形7,000平方公里（1992—2024年，属俄罗斯联邦），部分覆盖阿布哈兹与南奥塞梯；date_check：始于1992年'),
      (SOS, 'Russian-occupied territories', 'part', 'Q106809413', 'C271: the same polygon (see Abkhazia); Cliopatria makes it a member of the Russian Federation', 'C271：同一多边形（见阿布哈兹）；Cliopatria将其归入俄罗斯联邦')]
for pid, nm_, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm_, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 17. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #24 USSR 1946–1964, #26 Republic of Ghana 1993– (typical
#     current state), #6 Western Qin (typical small state), #15 Seventh–Eighth Dynasty of Egypt (collapse); for the region Cyprus, Northern Cyprus and Yemen (S215), Jordan (S214), Lebanon (S213).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
CU = g('C', 'Ordinary output of press, schools and arts.', '报刊、学校与艺术之一般成就。')
RT = {}
RT[GEO] = [CC(g('D', 'Soviet collapse; output fell by half.', '苏联解体；产出减半。'), g('D', 'Militias fought each other and the Ossetians.', '民兵互斗并与奥塞梯人交战。'), CU, TC,
              g('D', 'An elected president overthrown by militias.', '民选总统为民兵推翻。'), g('C', 'Soviet-era schools and clinics still ran.', '苏联时期之学校与诊所仍运作。')),
           CC(g('D', 'Hyperinflation and war.', '恶性通胀与战争。'), g('D', 'Lost Abkhazia; warlords ruled the streets.', '失阿布哈兹；军阀横行。'), CU, TC,
              g('D', 'Councils at the mercy of militias.', '各委员会受制于民兵。'), g('D', 'Refugees, power cuts and hunger.', '难民、停电与饥饿。')),
           CC(g('C', 'Stabilised currency; the pipeline deals.', '货币稳定；管道协议。'), g('D', 'A weak army; lost wars unresolved.', '军力薄弱；败战未解。'), CU, TC,
              g('C', 'A stable but corrupt presidency.', '稳定而腐败之总统统治。'), g('C', 'Services decayed with chronic power cuts.', '长期停电下公共服务衰败。')),
           CC(g('C', 'Fast growth after liberal reforms.', '自由化改革后快速增长。'), g('D', 'Routed by Russia in five days (2008).', '五日内为俄罗斯击溃（2008年）。'), CU, TC,
              g('B', 'Police and anti-corruption reforms of note.', '显著之警察与反腐改革。'), g('C', 'Ordinary services; poverty remained high.', '一般公共服务；贫困仍重。')),
           CC(g('C', 'Growth on tourism and transit.', '依旅游与过境增长。'), g('D', 'No defence against Russian borderisation.', '无力抵御俄罗斯推移边界。'), CU, TC,
              g('B', 'The first peaceful transfer of power by election.', '首次经选举和平交权。'), g('C', 'Ordinary services; universal health cover (2013).', '一般公共服务；全民医保（2013年）。')),
           CC(g('C', 'Growth from transit and relocated Russians.', '过境与迁入俄罗斯人带动增长。'), g('D', 'A small army; no answer to occupation.', '小型军队；无以应对占领。'), CU, TC,
              g('C', 'Disputed election; moves to ban the opposition.', '争议选举；图谋取缔反对派。'), g('C', 'Ordinary services.', '一般公共服务。'))]
RT[ARM] = [CC(g('D', 'Blockade and the energy crisis.', '封锁与能源危机。'), g('B', 'Won the war over Karabakh against a larger foe.', '于卡拉巴赫之战胜较大之敌。'), CU, TC,
              g('C', 'A new state amid war and a disputed election (1996).', '战争与争议选举（1996年）中之新国家。'), g('C', 'Mass emigration; services held up.', '大规模移民；公共服务维持。')),
           CC(g('C', 'Double-digit growth from a low base.', '低基数上之两位数增长。'), g('C', 'Held the ceasefire line.', '守住停火线。'), CU, TC,
              g('C', 'The parliament shooting; managed elections.', '议会枪击案；操控之选举。'), g('C', 'Ordinary services.', '一般公共服务。')),
           CC(g('C', 'Crisis of 2009, then slow growth.', '2009年危机后缓慢增长。'), g('C', 'Held the line in the four-day war.', '四日战争中守住战线。'), CU, TC,
              g('C', 'Ruling party entrenched; protests crushed (2008).', '执政党盘踞；抗议遭镇压（2008年）。'), g('C', 'Ordinary services.', '一般公共服务。')),
           CC(g('C', 'Steady growth.', '稳定增长。'), g('C', 'An army on its pre-war footing.', '维持战前态势之军队。'), CU, TC,
              g('B', 'A peaceful revolution and free elections.', '和平革命与自由选举。'), g('C', 'Ordinary services.', '一般公共服务。')),
           CC(g('C', 'Growth from transit and relocated Russians.', '过境与迁入俄罗斯人带动增长。'), g('D', 'Lost the war of 2020; Azerbaijani incursions.', '败于2020年战争；阿塞拜疆越境。'), CU, TC,
              g('B', 'Free elections (2021, 2026) and a peace process.', '自由选举（2021年、2026年）与和平进程。'), g('C', 'Absorbed some 100,000 refugees (2023).', '接纳约10万难民（2023年）。'))]
RT[AZE] = [CC(g('D', 'Collapse and war.', '崩溃与战争。'), g('D', 'Lost Karabakh and the districts.', '失卡拉巴赫与诸区。'), CU, TC,
              g('D', 'Two presidents ousted in fifteen months.', '十五个月内两任总统被逐。'), g('D', 'Hundreds of thousands displaced.', '数十万人流离失所。')),
           CC(g('C', 'Oil contracts with Western firms (1994).', '与西方公司签订石油合同（1994年）。'), g('D', 'Held the ceasefire only.', '仅维持停火。'), CU, TC,
              g('C', 'Aliyev\'s personal rule restored order.', '阿利耶夫之个人统治恢复秩序。'), g('C', 'Displaced people in camps; services held up.', '难民营中之流离者；公共服务维持。')),
           CC(g('B', 'Oil boom; the economy tripled.', '石油繁荣；经济增至三倍。'), g('C', 'Rearmed with oil money.', '以石油收入重新武装。'), CU, TC,
              g('C', 'A family regime with capable ministries.', '家族政权，各部尚称干练。'), g('C', 'Housing for the displaced; ordinary services.', '为流离者建房；一般公共服务。')),
           CC(g('C', 'Oil and gas exports past their peak.', '油气出口已过高峰。'), g('B', 'Won the war of 2020 and retook Karabakh (2023).', '赢得2020年战争并收复卡拉巴赫（2023年）。'), CU, TC,
              g('C', 'Personal rule; critics jailed.', '个人统治；批评者入狱。'), g('C', 'Rebuilding the retaken districts.', '重建收复诸区。'))]
RT[ART] = [CC(g('D', 'War economy under siege.', '围困中之战时经济。'), g('B', 'Won the war with Armenian support.', '在亚美尼亚支援下赢得战争。'), CU, TC,
              g('C', 'A defence committee ran the war.', '国防委员会主持战争。'), g('D', 'Shelling, displacement and want.', '炮击、流离与匮乏。')),
           CC(g('D', 'Lived on Armenian and diaspora money.', '依赖亚美尼亚与侨民资金。'), g('C', 'Held the line for 26 years.', '守住战线26年。'), CU, TC,
              g('C', 'Elected institutions of an unrecognised state.', '未获承认国家之民选机构。'), g('C', 'Armenian-funded schools and clinics.', '亚美尼亚资助之学校与诊所。')),
           CC(g('D', 'Blockade from December 2022.', '2022年12月起遭封锁。'), g('D', 'Disarmed after a one-day offensive.', '一日攻势后被解除武装。'), CU, TC,
              g('D', 'Leaders changed under siege; the state dissolved.', '围困中领导更迭；国家解散。'), g('D', 'Hunger under blockade; the whole people fled.', '封锁下饥饿；全民出逃。'))]
RT[SOS] = [CC(g('D', 'War and blockade.', '战争与封锁。'), g('D', 'Held Tskhinvali with Russian help.', '在俄方协助下守住茨欣瓦利。'), CU, TC,
              g('D', 'A wartime council over a few villages.', '仅辖数村之战时议会。'), g('D', 'Refugees and ruin.', '难民与废墟。')),
           CC(g('D', 'Smuggling through the Roki tunnel.', '经罗基隧道走私。'), g('D', 'Militias and peacekeepers.', '民兵与维和部队。'), CU, TC,
              g('D', 'Clan rule under Russian protection.', '俄罗斯保护下之氏族统治。'), g('D', 'Poverty; few services.', '贫困；公共服务稀少。')),
           CC(g('D', 'Over 80% of the budget from Moscow.', '逾八成预算来自莫斯科。'), g('D', 'Defended by a Russian base.', '由俄罗斯基地保卫。'), CU, TC,
              g('D', 'Leaders and ministers from Moscow; aid embezzled.', '领导与部长来自莫斯科；援助遭挪用。'), g('C', 'Rebuilt with Russian money.', '以俄罗斯资金重建。'))]
RT[ABK] = [CC(g('D', 'Under CIS sanctions; ruined by war.', '受独联体制裁；为战争所毁。'), g('D', 'Held the ceasefire with Russian peacekeepers.', '在俄罗斯维和部队下维持停火。'), CU, TC,
              g('C', 'A strong presidency under Ardzinba.', '阿尔津巴治下之强势总统制。'), g('D', 'Depopulated; services collapsed.', '人口锐减；公共服务崩溃。')),
           CC(g('C', 'Tourism and Russian subsidies.', '旅游与俄罗斯补贴。'), g('D', 'Defended by a Russian base.', '由俄罗斯基地保卫。'), CU, TC,
              g('C', 'Contested elections and street revolutions.', '竞争性选举与街头革命。'), g('C', 'Russian-funded pensions and schools.', '俄罗斯资助之养老金与学校。'))]
RSRC = {GEO: 'enwiki;' + EUG, ARM: 'enwiki;' + JAM, AZE: 'enwiki;' + APP, ART: 'enwiki;' + UCA, SOS: WR + ';' + CKS, ABK: WR}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in LEGA:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in LEGA:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 18. G06 close: duplicate events (S215 §5; the close's check of the whole region)
def link_all(keep, drop):
    for r in [x for x in d.t['event_polities'] if x['event_id'] == drop]:
        cur = next((x for x in d.t['event_polities'] if x['event_id'] == keep and x['polity_id'] == r['polity_id']), None)
        marks = (cur['marks'] if cur and cur['marks'] else r['marks'])
        role = ('party' if 'party' in ((cur['role'] if cur else ''), r['role']) else r['role'])
        d.link_event(keep, r['polity_id'], role, marks, source=W)
link_all('E03495', 'E03602')
d.delete_event('E03602', reason_en='Duplicate of E03495 (Iraqi invasion of Kuwait, S212), added again in S214; its links moved to E03495 (G06 close, S216)',
               reason_zh='与E03495（伊拉克入侵科威特，S212）重复，S214再次添加；其关联移至E03495（G06收尾，S216）', source=W)
link_all('E03507', 'E03603')
d.set_event('E03507', note_en='A US-led coalition under UN mandate, based in Saudi Arabia, drove Iraq out of Kuwait (air war from 17 January 1991, ground war 24–28 February 1991).',
            note_zh='美国领导之联合国授权联军以沙特为基地将伊拉克逐出科威特（1991年1月17日起空战，2月24—28日地面战）。', source=W, reason='merged with E03603 (G06 close)')
d.delete_event('E03603', reason_en='Duplicate of E03507 (Gulf War, S212), added again in S214; its links moved to E03507 (G06 close, S216)',
               reason_zh='与E03507（海湾战争，S212）重复，S214再次添加；其关联移至E03507（G06收尾，S216）', source=W)
link_all('E02804', 'E02857')
d.link_event('E02804', 'P00031', 'party', 'phase', source=W)
d.set_event('E02804', note_en='A solar eclipse (28 May 585 BCE) during a battle on the Halys ended the five-year war between Lydia and Media; Nebuchadnezzar II and Syennesis of Cilicia mediated a peace sealed by marriage, with the Halys as the frontier.',
            note_zh='哈里斯河畔交战时之日食（前585年5月28日）结束吕底亚与米底五年之战；尼布甲尼撒二世与奇里乞亚之叙恩内西斯调停，以联姻缔和，以哈里斯河为界。', source='enwiki;livius_gyges', reason='merged with E02857 (G06 close)')
d.delete_event('E02857', reason_en='Duplicate of E02804 (Battle of the Eclipse, S188), added again in S190; its links and note merged into E02804 (G06 close, S216)',
               reason_zh='与E02804（日食之战，S188）重复，S190再次添加；其关联与注释并入E02804（G06收尾，S216）', source=W)
d.set_event('E03464', name_en='Saudi conquest of al-Hasa (1793–1796)', name_zh='沙特征服哈萨（1793—1796年）', source=W, reason='a different event from E03501 (1913) of the same name; years added (G06 close)')
d.set_event('E03501', name_en='Saudi conquest of al-Hasa (1913)', name_zh='沙特征服哈萨（1913年）', source=W, reason='a different event from E03464 (1793–1796) of the same name; year added (G06 close)')

# ------------------------------------------------------------------ 19. nominal years asserted (standards v1.44, V46)
for pid in LEGA:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in LEGA:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
