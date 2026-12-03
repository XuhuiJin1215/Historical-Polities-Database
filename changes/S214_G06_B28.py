"""S214 — S3-G06-B28: Jordan, Iraq and Iran after 1946.
Legacy polities checked, re-phased and sourced: the Hashemite Kingdom of Jordan (P01119), the Republic of Iraq 1958–2003 (P01155), the Republic of
Iraq from 2004 (P01349) and the Islamic Republic of Iran (P01275). Tested (S184 C258, C259, C272): the Azerbaijan People's Government, the Republic
of Mahabad and the Islamic Emirate of Kurdistan, all recorded (i3).
PROPOSED 2026-11-18. Report notes/sessions/2026-11-18-S214-G06-B28.md. Template: changes/S213_G06_B27.py.

W11 (revised S199): this script carries only the recommended (a) outcomes; a chosen b is written and validated at application.
Decisions (see the report):
  D1 The West Bank 1950–1967 (P01119): 'a' counted in Jordan's measures from the annexation of 24 April 1950 to the Six-Day War (administered as the
     kingdom's own, its people citizens with half the seats of parliament; recognised by few states but condemned by no UN resolution, so §7b D4 (b)
     does not apply), with the military administration of 1948–1950 as an administration row | 'b' counted to no polity (an annexation by force that
     most states did not recognise), with one administration row 1948–1967.
  D2 Start of the Republic of Iraq from 2004 (P01349): 'a' 28 June 2004, when the Coalition Provisional Authority dissolved and the Interim Government
     took "full responsibility and authority" (UNSC 1546); the multinational force stayed by the government's consent (not T2) | 'b' 20 May 2006, the
     first permanent government under the constitution of 2005.
  D3 The Azerbaijan People's Government (1945–1946) and the Republic of Mahabad (1946): 'a' both recorded i3 (each proclaimed autonomy within Iran, not
     a state; Mahabad lasted under eleven months; both stood behind the Soviet occupation) | 'b' both added as polities.

Run from the repo root:  python changes/S214_G06_B28.py   then  python scripts/validate.py
"""
import os, re, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S214')
JOR, IRQ1, IRQ2, IRN = 'P01119', 'P01155', 'P01349', 'P01275'
LEGA = [JOR, IRQ1, IRQ2, IRN]
DATE = '2026-11-18'
W = 'enwiki'
WA = 'reg.west_asia'
UK, USA, KWT, ISR, PSE, PAH, KIQ, ISL = ('P00859', 'P00895', 'P00888', 'P01133', 'P01293', 'P01094', 'P01100', 'P01998')
TAG = ('S3-G06-B28 (S214): ', 'S3-G06-B28（S214）：')
CLIO = 'cliopatria'
POP = 'popdata_web'
T_A = ('Evidence tier A (I4 v1.24): first contemporary record ', '证据等级A（I4 v1.24）：最早同时代记载为')

UCAJ, UCAI, NDU, UNSC, HRWK, PALQ, HRWA, ICG, IRAM, UNCEN, COSIT, JVLJ, USIP, ALJ26, REU26 = (
    'uca_dadm_jordan', 'uca_dadm_iraq', 'ndu_iraq_timeline', 'unscr_1546_iraq_2004', 'hrw_iraqi_kurdistan_1991', 'palquest_west_bank_1950',
    'hrw_ansar_al_islam_2003', 'icg_radical_islam_kurdistan_2003', 'iram_azerbaijan_peoples_government', 'un_iraq_census_1997', 'cosit_iraq_population',
    'jvl_rulers_of_jordan', 'usip_iran_primer_elite', 'aljazeera_iraq_zaidi_2026', 'reuters_iran_war_2026')
for args in [
        (UCAJ, 'University of Central Arkansas, Dynamic Analysis of Dispute Management project, "Jordan (1946–present)" (read through a search extract)',
         'https://uca.edu/politicalscience/dadm-project/middle-eastnorth-africapersian-gulf-region/jordan-1946-present', DATE,
         'Search extract: Transjordan formally achieved its independence from Britain on 22 March 1946, and the Kingdom of Transjordan was proclaimed on 25 May 1946.'),
        (NDU, 'National Defense University Press, Lessons Encountered (2015), Annex C "Iraq timeline" (read through search extracts)',
         'https://ndupress.ndu.edu/Media/News/Article/915981/annex-c-iraq-timeline', DATE,
         'Search extracts: 14 July 1958 Qasim topples the monarchy and establishes the Republic of Iraq; February 1963 Arif becomes the new head after Qasim is overthrown; '
         'July 1964 nationalisations; 28 June 2004 the CPA hands over its ruling power to the interim government headed by Prime Minister Ayad Allawi.'),
        (UNSC, 'United Nations Security Council Resolution 1546 (8 June 2004), as published in the PA-X Peace Agreements Database (University of Edinburgh) (read through search extracts)',
         'https://www.peaceagreements.org/wview/682/UN%20Security%20Council%20Resolution%201546', DATE,
         'Search extracts: the Council endorsed "the formation of a sovereign Interim Government of Iraq … which will assume full responsibility and authority by 30 June 2004", '
         'looked forward to "the end of the occupation", and provided for the dissolution of the Coalition Provisional Authority; PA-X codes it as ending the occupation.'),
        (HRWK, 'Human Rights Watch, "Caught in the Whirlwind: Torture and Denial of Due Process by the Kurdistan Security Forces" (July 2007), background chapter (read through a search extract); '
         'with Amnesty International, "Human Rights Abuses in Iraqi Kurdistan Since 1991" (1995, Refworld)', 'https://www.hrw.org/reports/2007/kurdistan0707/3.htm', DATE,
         'Search extracts: in October 1991 the governorates of Arbil, Duhok and Sulaimaniya and part of Kirkuk came under the de facto authority of Kurdish opposition forces, and the '
         'government imposed an internal frontline and an economic blockade; Amnesty dates the withdrawal of government forces to 23 October 1991.'),
        (PALQ, 'Institute for Palestine Studies, PalQuest, chronology entry on the annexation of the West Bank (1950), with the Economic Cooperation Foundation (ecf.org.il) issue note '
         '"Jordanian Annexation of the West Bank (1950)" (read through search extracts)', 'https://palquest.org/en/overallchronology?nid=6586', DATE,
         'Search extracts: in April 1950 Jordan formally annexed the districts of Jenin, Nablus, Tulkarm, Ramallah, East Jerusalem and Hebron; in 1949 the West Bank had about 740,000 people '
         'and the East Bank 470,000; the parliamentary resolution of 24 April 1950 was recognised only by Britain, Iraq and Pakistan (ECF).'),
        (HRWA, 'Human Rights Watch, "Ansar al-Islam in Iraqi Kurdistan" (backgrounder, 5 February 2003) (read through search extracts)', 'https://www.hrw.org/legacy/backgrounder/mena/ansarbk020503.htm', DATE,
         'Search extracts: Ansar al-Islam came together in September 2001 (first as Jund al-Islam, Ansar from December 2001); its bases are in and around the villages of Biyara and Tawela '
         'north-east of Halabja, in the PUK\'s area, where it imposed its decrees.'),
        (ICG, 'International Crisis Group, "Radical Islam in Iraqi Kurdistan: The Mouse that Roared?", Iraq Briefing, 7 February 2003 (read through a search extract); with RFE/RL, 17 July 2002',
         'https://www.crisisgroup.org/sites/default/files/radical-islam-in-iraqi-kurdistan-the-mouse-that-roared.pdf', DATE,
         'Search extracts: a small group of radical Islamists "tucked away in a handful of villages in a remote pocket of Iraqi Kurdistan"; RFE/RL reported talk of some 36 villages under its control.'),
        (IRAM, 'Center for Iranian Studies in Ankara (İRAM), "Revising the Controversy: The Rise and Fall of the Azerbaijan People\'s Government" (read through a search extract)',
         'https://www.iramcenter.org/en/revising-the-controversy-the-rise-and-fall-of-the-azerbaijan-peoples-government-1565', DATE,
         'Search extract: on 12 December 1945 the Azerbaijan People\'s Government, led by Pishevari, "that sought autonomy for Iranian Azerbaijan, announced its autonomy".'),
        (UNCEN, 'United Nations press release on the review of Iraq\'s 1997 census (August 2003; read through a GlobalSecurity.org copy, search extract), with the Washington Institute (Fikra Forum, 2024)',
         'https://www.globalsecurity.org/wmd/library/news/iraq/2003/08/iraq-030808-unconf01.htm', DATE,
         'Search extracts: while the 1987 census included all 18 governorates, the 1997 census covered only 15; the three Kurdish autonomous governorates held some 12 per cent of the national '
         'population in 1987 (UN); the 1997 census excluded the Kurdistan Region (Washington Institute).'),
        (COSIT, 'Central Statistical Organization (Iraq), Annual Statistical Abstract 2023 and 2024–2025, chapter 2 "Population" (read through search extracts)',
         'https://cosit.gov.iq/documents/AAS2024/02.pdf', DATE,
         'Search extracts: 6.3 million in 1957, 12 million in 1977, 16.3 million in 1987, 22 million in 1997 by the census, 31.6 million in 2009 by numbering and listing; the general census of '
         '2024 results integrated into the abstract (46,118,793, as quoted in enwiki "Iraq").'),
        (JVLJ, 'Jewish Virtual Library, "Rulers of Jordan (1921–present)" (read through a search extract)', 'https://jewishvirtuallibrary.org/rulers-of-jordan-1921-present', DATE,
         'Search extract: prime ministers with dates, e.g. Tawfiq Abul-Huda 28 September 1938 – 15 October 1944 and (2nd time) 28 December 1947 – 12 April 1950.'),
        (USIP, 'United States Institute of Peace, The Iran Primer, M. Boroujerdi and K. Rahimkhani, "Iran\'s Political Elite" (read through search extracts)',
         'https://iranprimer.usip.org/resource/irans-political-elite', DATE,
         'Search extracts: Bazargan, Iran\'s first post-revolutionary prime minister (1979); Mohammad-Javad Bahonar served only 26 days as prime minister before a bomb claimed his life and that '
         'of President Raja\'i in 1981; Ahmadinejad finished his second term in August 2013.'),
        (ALJ26, 'Al Jazeera, "Iraq\'s parliament approves new Ali al-Zaidi government" (14 May 2026), and Ahram Online / AFP (27 April 2026) (read through search extracts)',
         'https://www.aljazeera.com/news/2026/5/14/iraqs-parliament-approves-new-ali-al-zaidi-government', DATE,
         'Search extracts: President Nizar Amedi, elected on 11 April 2026, named al-Zaidi prime minister-designate on 27 April; parliament granted confidence to his government and he was sworn in on 14 May 2026.'),
        (REU26, 'Reuters, "Iran says contacts over ending war continue after talks finish with no breakthrough" (2 November 2026, via Al-Monitor), with Reuters/AP reports of 8–9 March 2026 on the '
         'Assembly of Experts (Express Tribune, The New Arab) (read through search extracts)',
         'https://al-monitor.com/originals/2026/11/iran-says-contacts-over-ending-war-continue-after-talks-finish-no-breakthrough', DATE,
         'Search extracts: the war the US and Israel launched on 28 February 2026 led to Iran\'s closure of the Strait of Hormuz and the US blockade of Iranian ports; contacts to end the eight-month war '
         'continue; Ali Khamenei was killed in the strikes on Tehran and the Assembly of Experts chose Mojtaba Khamenei as the third Supreme Leader (8 March 2026).')]:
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
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='polity-level legacy row; every phase graded under rubric v2.1', source=W)
    if any(r['scope_id'] == pid for r in d.t['measures']):
        d.delete_measure(pid, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)

# ------------------------------------------------------------------ 1. Hashemite Kingdom of Jordan (P01119; D1 a: the West Bank 1950–1967 counted)
JSRC = 'enwiki;' + UCAJ
JO1 = ('The Hashemite Kingdom of Jordan. By the Treaty of London (22 March 1946) Britain recognised Transjordan as a sovereign independent state; the parliament ratified it and proclaimed '
       'Emir Abdullah king on 25 May 1946 (Independence Day), and the mandate ended when ratifications were exchanged on 17 June 1946 (UCA). Nominal start: 1921 (the Emirate of Transjordan, a '
       'British mandate, administration row). The British subsidy, the British-officered Arab Legion (Glubb Pasha to 1956) and the bases of the treaties of 1946 and 1948 were an alliance the '
       'kingdom accepted by treaty (§2 I2: limits, not T1 or T2); the treaty was ended on 13 March 1957. Renamed the Hashemite Kingdom of Jordan on 26 April 1949 (v1.7). The West Bank, held '
       'since the war of 1948 and annexed on 24 April 1950, was governed as part of the kingdom until the Six-Day War (D1 a: it counts in the measures 1950–1967; recognised only by Britain, '
       'Iraq and perhaps Pakistan, PalQuest); Jordan severed its ties to it on 31 July 1988. A constitutional monarchy under the constitution of 1952, in which the king appoints and '
       'dismisses governments; martial law ran from 1967 to 1989 and parliament was suspended 1974–1984. ' + T_A[0] + '1946 (the treaty, the parliament\'s acts).')
JO1z = ('约旦哈希姆王国。依《伦敦条约》（1946年3月22日），英国承认外约旦为主权独立国家；议会批准该约并于1946年5月25日（独立日）拥立埃米尔阿卜杜拉为国王，1946年6月17日交换批准书时委任统治终止（中阿肯色大学）。'
        '名义起始：1921年（外约旦酋长国，英国委任统治，见管辖地行）。英国之补贴、英国军官统率之阿拉伯军团（格拉布帕夏至1956年）及1946与1948年条约之基地，为王国依条约接受之同盟（§2 I2：限制，非T1或T2）；该条约于1957年3月13日终止。'
        '1949年4月26日更名约旦哈希姆王国（v1.7）。约旦河西岸自1948年战争起为其所据，1950年4月24日被吞并，至六日战争止作为王国之一部受治（D1 a：1950—1967年计入度量；仅英国、伊拉克或另有巴基斯坦承认，巴勒斯坦研究所）；'
        '约旦于1988年7月31日断绝与之联系。依1952年宪法之君主立宪制，国王任免政府；1967至1989年实行戒严，1974—1984年议会停开。' + T_A[1] + '1946年（条约与议会文书）。')
SPN(JOR, 1, JSRC, JO1, JO1z, start=1946, end='', start_precision='exact', end_precision='')
d.set_polity(JOR, enwiki='Jordan', wikidata='Q810', source=W)
rp(JOR, [P(1946, 1957, 'Independence and the two banks', '独立与两岸',
           'From independence (1946): the war of 1948, the annexation of the West Bank (1950), Abdullah I\'s assassination (1951), Talal\'s constitution (1952), Hussein\'s accession, the dismissal of Glubb (1956), until the end of the British treaty and the crisis of April 1957.',
           '自独立（1946年）起：1948年战争，吞并约旦河西岸（1950年），阿卜杜拉一世遇刺（1951年），塔拉勒之宪法（1952年），侯赛因继位，解职格拉布（1956年），至英约条约终止与1957年4月危机止。'),
         P(1957, 1967, 'Hussein\'s personal rule over both banks', '侯赛因对两岸之亲政',
           'From the crisis of April 1957: the king\'s personal rule with American aid, the Arab Federation with Iraq (1958), the plots and assassinations of the Nasserist years, until the loss of the West Bank in the Six-Day War (June 1967).',
           '自1957年4月危机起：国王在美国援助下亲政，与伊拉克之阿拉伯联邦（1958年），纳赛尔时代之密谋与暗杀，至六日战争失约旦河西岸（1967年6月）止。'),
         P(1967, 1989, 'Martial law after the Six-Day War', '六日战争后之戒严',
           'From the Six-Day War (1967): the refugees, the fedayeen and Black September (1970–1971), martial law, the oil-boom remittances, the suspension of parliament (1974–1984), the disengagement from the West Bank (1988), until the riots of April 1989.',
           '自六日战争（1967年）起：难民，游击队与“黑色九月”（1970—1971年），戒严，石油繁荣之侨汇，议会停开（1974—1984年），与约旦河西岸脱离关系（1988年），至1989年4月骚乱止。'),
         P(1989, 1999, 'Liberalisation and peace with Israel', '自由化与对以色列和约',
           'From the riots of 1989: the elections of 1989, the National Charter (1991), the end of martial law, the Gulf War\'s refugees, the peace treaty with Israel (1994), until Hussein\'s death (7 February 1999).',
           '自1989年骚乱起：1989年选举，《国民宪章》（1991年），解除戒严，海湾战争难民，对以色列和约（1994年），至侯赛因卒（1999年2月7日）止。'),
         P(1999, 2011, 'Abdullah II\'s first decade', '阿卜杜拉二世之首十年',
           'From Abdullah II\'s accession (1999): economic reform and the free-trade agreements, the Iraqi refugees, the Amman bombings (2005), until the protests of January 2011.',
           '自阿卜杜拉二世继位（1999年）起：经济改革与自由贸易协定，伊拉克难民，安曼爆炸案（2005年），至2011年1月抗议止。'),
         P(2011, '', 'From the Arab Spring', '自阿拉伯之春起',
           'From the protests of 2011: the constitutional amendments (2011), the Syrian refugees, the war against the Islamic State, the 2021 sedition affair, the Gaza war, to the present.',
           '自2011年抗议起：修宪（2011年），叙利亚难民，对伊斯兰国之战，2021年煽动案，加沙战争，至今。')], src=JSRC)

# ------------------------------------------------------------------ 1b. Republic of Iraq 1958–2003 (P01155)
ISRC1 = 'enwiki;' + NDU
IQ1 = ('The Iraqi Republic proclaimed by the Free Officers in the 14 July Revolution (1958), which killed King Faisal II and ended the Hashemite kingdom (R1, NDU). The interim constitution of '
       '27 July 1958 vested power in the Council of Ministers under Abd al-Karim Qasim, with a three-man Sovereignty Council as head of state. The Ba\'athist coup of February 1963, Abd '
       'al-Salam Arif\'s coup of November 1963, the Ba\'athist coup of 17 July 1968, Saddam Hussein\'s accession (1979) and the interim constitutions of 1958, 1964, 1968 and 1970 are phases of '
       'the same republic (v1.9). Kuwait, invaded and annexed in August 1990, never counted to Iraq (§7b D4 b; administration row). After the uprisings of 1991 the government withdrew from '
       'the Kurdish north (October 1991), which the Kurdistan Regional Government ruled until 2003 under the allied no-fly zone (HRW; outside Baghdad\'s measures after 1991). Ends with the '
       'US-led invasion and the fall of Baghdad (9 April 2003); the occupation (Coalition Provisional Authority, administration row) lasted until June 2004. ' + T_A[0] + '1958 (the '
       'revolutionary government\'s proclamations and the interim constitution).')
IQ1z = ('自由军官于七月十四日革命（1958年）中宣布成立之伊拉克共和国，革命杀国王费萨尔二世，终结哈希姆王国（R1，美国国防大学）。1958年7月27日临时宪法将权力授予阿卜杜勒-卡里姆·卡西姆领导之部长会议，以三人主权委员会为国家元首。'
        '1963年2月复兴党政变、同年11月阿卜杜勒-萨拉姆·阿里夫政变、1968年7月17日复兴党政变、萨达姆·侯赛因继任（1979年）及1958、1964、1968、1970年诸临时宪法，皆为同一共和国之阶段（v1.9）。'
        '1990年8月被入侵并吞并之科威特从未计入伊拉克（§7b D4 b；见管辖地行）。1991年起义后政府撤出库尔德北部（1991年10月），库尔德斯坦地区政府在盟国禁飞区下统治该地至2003年（人权观察；1991年后不计入巴格达之度量）。'
        '以美国主导之入侵与巴格达陷落（2003年4月9日）告终；占领（联盟驻伊临时管理当局，见管辖地行）延至2004年6月。' + T_A[1] + '1958年（革命政府之宣告与临时宪法）。')
SPN(IRQ1, 1, ISRC1, IQ1, IQ1z, start=1958, end=2003, start_precision='exact', end_precision='exact')
d.set_polity(IRQ1, enwiki='Ba\'athist Iraq', wikidata='Q3108185', source=W)
rp(IRQ1, [P(1958, 1963, 'Qasim\'s republic', '卡西姆之共和国',
            'From the 14 July Revolution (1958): Qasim\'s rule with the Sovereignty Council, the land reform, the break with Arif and the Ba\'ath, the Kurdish war (1961), the claim to Kuwait, until his overthrow (8 February 1963).',
            '自七月十四日革命（1958年）起：卡西姆与主权委员会之统治，土地改革，与阿里夫及复兴党决裂，库尔德战争（1961年），对科威特之主张，至其被推翻（1963年2月8日）止。'),
          P(1963, 1968, 'The Ba\'athist interlude and the Arif brothers', '复兴党插曲与阿里夫兄弟',
            'From the Ramadan Revolution (February 1963): the Ba\'athist National Guard, Abd al-Salam Arif\'s coup (November 1963), the nationalisations (1964), Abd al-Rahman Arif\'s presidency (1966), the war of 1967, until the coup of 17 July 1968.',
            '自斋月革命（1963年2月）起：复兴党国民卫队，阿卜杜勒-萨拉姆·阿里夫政变（1963年11月），国有化（1964年），阿卜杜勒-拉赫曼·阿里夫任总统（1966年），1967年战争，至1968年7月17日政变止。'),
          P(1968, 1979, 'Ba\'athist Iraq under al-Bakr', '贝克尔治下之复兴党伊拉克',
            'From the coup of 17 July 1968, a period of its own in historiography: al-Bakr\'s Revolutionary Command Council, the oil nationalisation (1972), the Kurdish autonomy law and war (1970–1975), the Algiers Agreement (1975), until al-Bakr\'s resignation (16 July 1979).',
            '自1968年7月17日政变起，史学视为独立时期：贝克尔之革命指挥委员会，石油国有化（1972年），库尔德自治法与战争（1970—1975年），《阿尔及尔协议》（1975年），至贝克尔辞职（1979年7月16日）止。'),
          P(1979, 1991, 'Saddam Hussein\'s wars', '萨达姆·侯赛因之战争',
            'From Saddam Hussein\'s accession and the purge of 1979: the Iran–Iraq War (1980–1988), the Anfal campaign and Halabja (1988), the invasion of Kuwait (1990), until the defeat in the Gulf War (February 1991).',
            '自萨达姆·侯赛因继任与1979年清洗起：两伊战争（1980—1988年），安法尔行动与哈拉卜贾（1988年），入侵科威特（1990年），至海湾战争战败（1991年2月）止。'),
          P(1991, 2003, 'Sanctions and the no-fly zones', '制裁与禁飞区',
            'From the defeat of 1991: the uprisings and their suppression, the loss of the Kurdish north, the UN sanctions and oil-for-food (1996), the weapons inspections, until the US-led invasion (March–April 2003).',
            '自1991年战败起：起义及其镇压，失去库尔德北部，联合国制裁与石油换食品（1996年），武器核查，至美国主导之入侵（2003年3—4月）止。')], src=ISRC1)

# ------------------------------------------------------------------ 1c. Republic of Iraq from 2004 (P01349; D2 a: from 28 June 2004)
ISRC2 = 'enwiki;' + UNSC
IQ2 = ('The Republic of Iraq after the occupation. Counted from 28 June 2004 (D2 a), when the Coalition Provisional Authority dissolved and handed "full responsibility and authority" '
       'to the sovereign Interim Government under Ayad Allawi (UNSC 1546; NDU): the occupation of 2003–2004 had ended the earlier republic (v1.9; administration row), and the US-led '
       'multinational force stayed by the government\'s consent under a UN mandate and from 2009 under the Status of Forces Agreement (§2 I2 T2: foreign troops present by agreement). '
       'The Transitional Administrative Law governed until the constitution of 15 October 2005 and the first permanent government (20 May 2006; D2 b would start there). A federal '
       'parliamentary republic, with the Kurdistan Region as a federal region (X0617). The Islamic State held a third of the country 2014–2017 (counted to P01998). After the election of '
       'November 2025, Nizar Amedi was elected president (11 April 2026) and Ali al-Zaidi\'s government won confidence (14 May 2026; Al Jazeera). ' + T_A[0] + '2004 (the Interim Government\'s acts).')
IQ2z = ('占领后之伊拉克共和国。自2004年6月28日起算（D2 a）：是日联盟驻伊临时管理当局解散，将“全部责任与权力”移交伊亚德·阿拉维领导之主权临时政府（联合国安理会第1546号决议；美国国防大学）；'
        '2003—2004年之占领已终结此前之共和国（v1.9；见管辖地行），美国主导之多国部队经政府同意依联合国授权驻留，2009年起依《驻军地位协定》（§2 I2 T2：依协议驻留之外国军队）。'
        '《过渡行政法》施行至2005年10月15日宪法与首届常设政府（2006年5月20日；D2 b自此起算）。联邦议会共和国，库尔德斯坦地区为联邦地区（X0617）。2014—2017年伊斯兰国据全国三分之一（计入P01998）。'
        '2025年11月选举后，尼扎尔·阿米迪当选总统（2026年4月11日），阿里·扎伊迪政府获信任（2026年5月14日；半岛电视台）。' + T_A[1] + '2004年（临时政府文书）。')
SPN(IRQ2, 1, ISRC2, IQ2, IQ2z, start=2004, end='', start_precision='exact', end_precision='')
d.set_polity(IRQ2, enwiki='Iraq', wikidata='Q796', qualifier_en='2004–', qualifier_zh='2004年—', founder_en='Ayad Allawi', founder_zh='伊亚德·阿拉维', source=W)
rp(IRQ2, [P(2004, 2014, 'The new republic under American forces and after', '美军驻留及其后之新共和国',
            'From the transfer of sovereignty (2004): the elections and the constitution of 2005, the sectarian civil war (2006–2008), the surge, the withdrawal of US troops (2011), Maliki\'s governments, until the fall of Mosul (June 2014).',
            '自主权移交（2004年）起：2005年诸选举与宪法，教派内战（2006—2008年），增兵，美军撤离（2011年），马利基诸政府，至摩苏尔陷落（2014年6月）止。'),
          P(2014, 2017, 'The war against the Islamic State', '对伊斯兰国之战',
            'From the fall of Mosul (2014): the Popular Mobilization Forces, Abadi\'s government, the coalition air war, the battles of Ramadi, Fallujah and Mosul, until the declaration of victory (9 December 2017).',
            '自摩苏尔陷落（2014年）起：人民动员力量，阿巴迪政府，联军空袭，拉马迪、费卢杰与摩苏尔之战，至宣布胜利（2017年12月9日）止。'),
          P(2017, '', 'After the Islamic State', '伊斯兰国之后',
            'From the victory of 2017: the Kurdish referendum and the retaking of Kirkuk (2017), the Tishreen protests (2019–2021), the governments of Abdul-Mahdi, Kadhimi and Sudani, the census of 2024, Zaidi\'s government (2026), to the present.',
            '自2017年胜利起：库尔德公投与收复基尔库克（2017年），十月抗议（2019—2021年），阿卜杜勒-迈赫迪、卡迪米与苏达尼诸政府，2024年人口普查，扎伊迪政府（2026年），至今。')], src=ISRC2)

# ------------------------------------------------------------------ 1d. Islamic Republic of Iran (P01275)
NSRC = 'enwiki;' + USIP
IR1 = ('The Islamic Republic of Iran. Starts on 11 February 1979, when the army declared its neutrality, Bakhtiar\'s government fell and the Interim Government that Khomeini had named under '
       'Mehdi Bazargan (4 February) took power; the referendum of 30–31 March proclaimed the Islamic Republic (1 April 1979) and the constitution of 3 December 1979 made Khomeini the '
       'Supreme Leader (velayat-e faqih) over an elected president and Majles. A theocratic republic (Appendix B): the Supreme Leader is head of state and commands the armed forces and '
       'the Revolutionary Guards; the president (with a prime minister until the constitution was amended in 1989) heads the government. The Iran–Iraq War (1980–1988), the presidencies and '
       'the protests of 2009, 2022 and 2025–2026 are phases. In the war that the United States and Israel launched on 28 February 2026 Ali Khamenei was killed; the Assembly of Experts '
       'chose his son Mojtaba Khamenei (8 March 2026); a ceasefire of April was followed by the closure of the Strait of Hormuz, a US blockade and talks without a settlement (Reuters, '
       'November 2026). ' + T_A[0] + '1979 (the Interim Government\'s and the Revolutionary Council\'s acts).')
IR1z = ('伊朗伊斯兰共和国。1979年2月11日起算：是日军队宣布中立，巴赫蒂亚尔政府倒台，霍梅尼所任命之迈赫迪·巴扎尔甘临时政府（2月4日）掌权；3月30—31日公投宣布伊斯兰共和国（1979年4月1日），'
        '1979年12月3日宪法以霍梅尼为最高领袖（法基赫监护），其下设民选总统与议会。神权共和制（附录B）：最高领袖为国家元首，统率武装力量与革命卫队；总统（至1989年修宪前另设总理）领导政府。'
        '两伊战争（1980—1988年）、历届总统任期及2009、2022与2025—2026年之抗议为阶段。在美国与以色列于2026年2月28日发动之战争中阿里·哈梅内伊遇害；专家会议推选其子穆杰塔巴·哈梅内伊（2026年3月8日）；'
        '4月停火后继以霍尔木兹海峡封锁、美国封锁与无果之谈判（路透社，2026年11月）。' + T_A[1] + '1979年（临时政府与革命委员会文书）。')
SPN(IRN, 1, NSRC, IR1, IR1z, start=1979, end='', start_precision='exact', end_precision='')
d.set_polity(IRN, enwiki='Iran', wikidata='Q794', source=W)
rp(IRN, [P(1979, 1989, 'Khomeini\'s revolution and the war with Iraq', '霍梅尼之革命与两伊战争',
           'From the revolution (1979): the Interim Government, the hostage crisis, the constitution, the purge of the left and the liberals, the Iran–Iraq War (1980–1988), the executions of 1988, until Khomeini\'s death (3 June 1989).',
           '自革命（1979年）起：临时政府，人质危机，宪法，清洗左派与自由派，两伊战争（1980—1988年），1988年处决，至霍梅尼卒（1989年6月3日）止。'),
         P(1989, 1997, 'Khamenei and Rafsanjani\'s reconstruction', '哈梅内伊与拉夫桑贾尼之重建',
           'From Khamenei\'s succession and the constitutional amendments (1989): Rafsanjani\'s presidency and post-war reconstruction, until the election of Khatami (May 1997).',
           '自哈梅内伊继任与修宪（1989年）起：拉夫桑贾尼任总统与战后重建，至哈塔米当选（1997年5月）止。'),
         P(1997, 2005, 'The reform era', '改革时期',
           'From Khatami\'s election (1997): the reformist press and Majles, the student protests of 1999, the nuclear programme disclosed (2002), until Ahmadinejad\'s election (2005).',
           '自哈塔米当选（1997年）起：改革派报刊与议会，1999年学生抗议，核计划曝光（2002年），至艾哈迈迪内贾德当选（2005年）止。'),
         P(2005, 2013, 'Ahmadinejad and the Green Movement', '艾哈迈迪内贾德与绿色运动',
           'From Ahmadinejad\'s election (2005): the oil boom, the disputed election and the Green Movement (2009), the UN and EU sanctions, until Rouhani\'s election (June 2013).',
           '自艾哈迈迪内贾德当选（2005年）起：石油繁荣，有争议之选举与绿色运动（2009年），联合国与欧盟制裁，至鲁哈尼当选（2013年6月）止。'),
         P(2013, 2021, 'Rouhani and the nuclear deal', '鲁哈尼与核协议',
           'From Rouhani\'s election (2013): the nuclear deal (2015), the wars in Syria and Iraq, the US withdrawal and "maximum pressure" (2018), the protests of 2017–2019, until Raisi\'s election (June 2021).',
           '自鲁哈尼当选（2013年）起：核协议（2015年），叙利亚与伊拉克之战，美国退约与“极限施压”（2018年），2017—2019年抗议，至莱希当选（2021年6月）止。'),
         P(2021, 2026, 'Raisi, Pezeshkian and the uprisings', '莱希、佩泽希齐扬与起义',
           'From Raisi\'s election (2021): the Mahsa Amini protests (2022), Raisi\'s death (2024), Pezeshkian\'s election, the Twelve-Day War (2025), the uprising and massacres of 2025–2026, until the war of 28 February 2026.',
           '自莱希当选（2021年）起：马赫萨·阿米尼抗议（2022年），莱希遇难（2024年），佩泽希齐扬当选，十二日战争（2025年），2025—2026年之起义与屠杀，至2026年2月28日之战争止。'),
         P(2026, '', 'The war of 2026 and Mojtaba Khamenei', '2026年战争与穆杰塔巴·哈梅内伊',
           'From the US–Israeli attack of 28 February 2026, a period of its own: the killing of Ali Khamenei, Mojtaba Khamenei\'s election (8 March), the closure of the Strait of Hormuz, the ceasefire of April and the US blockade, to the present.',
           '自2026年2月28日美以进攻起，自成一期：阿里·哈梅内伊遇害，穆杰塔巴·哈梅内伊当选（3月8日），霍尔木兹海峡封锁，4月停火与美国封锁，至今。')], src=NSRC)

# ------------------------------------------------------------------ 2. names
NAMES = [(JOR, 'official', 'Hashemite Kingdom of Transjordan', '外约旦哈希姆王国', '1946', '1949', 'The official name until 26 April 1949 (enwiki "Emirate of Transjordan")', '1949年4月26日前之正式名称（英文维基“外约旦酋长国”）'),
         (JOR, 'official', 'Hashemite Kingdom of Jordan', '约旦哈希姆王国', '1949', '', 'The official name from 26 April 1949 (enwiki)', '1949年4月26日起之正式名称（英文维基）'),
         (IRQ1, 'official', 'Iraqi Republic', '伊拉克共和国', '1958', '1968', 'Al-Jumhuriya al-Iraqiya of the interim constitutions of 1958 and 1964 (enwiki "First Republic of Iraq")', '1958与1964年临时宪法之国号（英文维基“伊拉克第一共和国”）'),
         (IRQ1, 'historiographic', 'First Iraqi Republic', '伊拉克第一共和国', '1958', '1968', 'Historiography\'s name for the years before the Ba\'athist coup of 1968 (enwiki "First Republic of Iraq")', '1968年复兴党政变前之史学名称（英文维基“伊拉克第一共和国”）'),
         (IRQ2, 'official', 'Republic of Iraq', '伊拉克共和国', '', '', 'The official name (constitution of 2005, art. 1)', '正式名称（2005年宪法第1条）'),
         (IRN, 'official', 'Islamic Republic of Iran', '伊朗伊斯兰共和国', '', '', 'The official name from the referendum of 1979 (enwiki)', '1979年公投起之正式名称（英文维基）')]
for pid, typ, en, zh, s, e, nen, nzh in NAMES:
    d.add_name(pid, typ, en, zh, start=s, end=e, source=W, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 3. RULERS
USED = set()
def row(rid):
    return next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
def R(pid, rid, en, zh, s, e, title, role, *, sp='exact', ep='exact', cert='probable', x_en='', x_zh='', src=W, lst=('enwiki', '英文维基'), acting='false'):
    if rid and en is None:
        en, zh = row(rid)['name_en'], row(rid)['name_zh']
    ae = az = ''
    m = re.match(r'^(.*?) \((.*)\)$', en)
    if m:
        en, ae = m.group(1), m.group(2)
        mz = re.match(r'^(.*?)（(.*)）$', zh)
        assert mz, (en, zh)
        zh, az = mz.group(1), mz.group(2)
    f = dict(name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role, certainty=cert, start_precision=sp, end_precision=(ep if e != '' else ''),
             is_acting=acting, alt_name_en=ae, alt_name_zh=az,
             note_en=f'{lst[0]}' + (f': {x_en}' if x_en else ''), note_zh=f'{lst[1]}' + (f'：{x_zh}' if x_zh else ''))
    if rid:
        assert rid not in USED, rid
        assert row(rid)['polity_id'] == pid, (rid, pid, row(rid)['polity_id'])
        d.set_ruler(rid, source=src, **f); USED.add(rid)
        return rid
    return d.add_ruler(pid, source=src, **{k: v for k, v in f.items() if k not in ('name_en', 'name_zh', 'start', 'end', 'title_id', 'role')},
                       name_en=en, name_zh=zh, start=str(s), end=str(e), title_id=title, role=role)
def RR(pid, lst, rows, src, cert='probable', title='title.prime_minister'):
    """rows: (rid, en, zh, s, e, role, sp, ep, x_en, x_zh[, cert[, title[, acting]]]); en None = keep the legacy names"""
    for r in rows:
        rid, en, zh, s, e, ro, sp, ep, xe, xz = r[:10]
        R(pid, rid, en, zh, s, e, (r[11] if len(r) > 11 and r[11] else title), ro, sp=sp, ep=ep, cert=(r[10] if len(r) > 10 and r[10] else cert), lst=lst, x_en=xe, x_zh=xz,
          src=src, acting=(r[12] if len(r) > 12 else 'false'))
MO, HG, HS, ER, PL, RG = 'monarch', 'head_of_government', 'head_of_state', 'effective_ruler', 'party_leader', 'regent'
X = 'exact'
PM, PRES, KING, SL, REG, IRB = 'title.prime_minister', 'title.president', 'title.king', 'title.supreme_leader', 'title.regent', 'title.regional_secretary_of_irb'
N = None
def dd(a, b=''):
    """'25 May 1946 – 4 February 1947' style note pair; months in Chinese"""
    def zh(x):
        dd_, mm, yy = x.split()
        mz = {'January': 1, 'February': 2, 'March': 3, 'April': 4, 'May': 5, 'June': 6, 'July': 7, 'August': 8, 'September': 9, 'October': 10, 'November': 11, 'December': 12}[mm]
        return f'{yy}年{mz}月{dd_}日'
    if b:
        return f'{a} – {b}', f'{zh(a)}—{zh(b)}'
    return f'from {a}', f'{zh(a)}起'

# --- Jordan (kings, a regent, prime ministers); acting tenures under a month left out (Ibrahim Hashem 21 December 1955 – 8 January 1956)
LJO = ('enwiki "List of kings of Jordan" and "List of prime ministers of Jordan" (tables)', '英文维基“约旦国王列表”与“约旦首相列表”（表）')
JOS = W + ';' + JVLJ
RR(JOR, LJO, [
    ('R020779', N, N, 1946, 1951, MO, X, X, 'emir of Transjordan from 1921; king from 25 May 1946; assassinated at al-Aqsa, Jerusalem, 20 July 1951', '1921年起为外约旦埃米尔；1946年5月25日称王；1951年7月20日于耶路撒冷阿克萨清真寺遇刺', '', KING),
    (None, 'Nayef bin Abdullah', '纳伊夫·本·阿卜杜拉', 1951, 1951, RG, X, X, 'regent for his half-brother Talal, then under treatment abroad, 20 July – 6 September 1951 (enwiki "Prince Nayef bin Abdullah")', '为在国外就医之异母兄塔拉勒摄政，1951年7月20日—9月6日（英文维基“纳伊夫·本·阿卜杜拉亲王”）', '', REG),
    ('R020784', N, N, 1951, 1952, MO, X, X, 'king from 20 July 1951 (took up his duties 6 September); deposed by parliament on grounds of mental illness, 11 August 1952', '1951年7月20日即位（9月6日亲政）；1952年8月11日以精神疾病为由被议会废黜', '', KING),
    ('R020786', N, N, 1952, 1999, MO, X, X, 'king from 11 August 1952 (a regency council until he came of age, 2 May 1953); d. 7 February 1999', '1952年8月11日即位（1953年5月2日成年前设摄政委员会）；1999年2月7日卒', '', KING),
    ('R020832', N, N, 1999, '', MO, X, '', 'from 7 February 1999', '1999年2月7日起', '', KING)] +
   [(rid, N, N, s, e, HG, X, (X if e != '' else ''), *dd(a, b)) for rid, s, e, a, b in [
    ('R020778', 1946, 1947, '25 May 1946', '4 February 1947'), ('R020780', 1947, 1947, '4 February 1947', '28 December 1947'),
    ('R020781', 1947, 1950, '28 December 1947', '12 April 1950'), ('R020782', 1950, 1950, '12 April 1950', '4 December 1950'),
    ('R020783', 1950, 1951, '4 December 1950', '25 July 1951'), ('R020785', 1951, 1953, '25 July 1951', '5 May 1953'),
    ('R020787', 1953, 1954, '5 May 1953', '4 May 1954'), ('R020788', 1954, 1955, '4 May 1954', '30 May 1955'),
    ('R020789', 1955, 1955, '30 May 1955', '15 December 1955'), ('R020790', 1955, 1955, '15 December 1955', '21 December 1955'),
    ('R020791', 1956, 1956, '8 January 1956', '22 May 1956'), ('R020792', 1956, 1956, '22 May 1956', '1 July 1956'),
    ('R020793', 1956, 1956, '1 July 1956', '29 October 1956'), ('R020794', 1956, 1957, '29 October 1956', '13 April 1957'),
    ('R020795', 1957, 1957, '15 April 1957', '24 April 1957'), ('R020796', 1957, 1958, '24 April 1957', '18 May 1958'),
    ('R020797', 1958, 1959, '18 May 1958', '6 May 1959'), ('R020798', 1959, 1960, '6 May 1959', '29 August 1960'),
    ('R020799', 1960, 1962, '29 August 1960', '28 January 1962'), ('R020800', 1962, 1963, '28 January 1962', '27 March 1963'),
    ('R020801', 1963, 1963, '27 March 1963', '21 April 1963'), ('R020802', 1963, 1964, '21 April 1963', '6 July 1964'),
    ('R020803', 1964, 1965, '6 July 1964', '14 February 1965'), ('R020804', 1965, 1967, '14 February 1965', '4 March 1967'),
    ('R020805', 1967, 1967, '4 March 1967', '23 April 1967'), ('R020806', 1967, 1967, '23 April 1967', '7 October 1967'),
    ('R020807', 1967, 1969, '7 October 1967', '24 March 1969'), ('R020808', 1969, 1969, '24 March 1969', '13 August 1969'),
    ('R020809', 1969, 1970, '13 August 1969', '27 June 1970'), ('R020810', 1970, 1970, '27 June 1970', '16 September 1970'),
    ('R020811', 1970, 1970, '16 September 1970', '26 September 1970'), ('R020812', 1970, 1970, '26 September 1970', '28 October 1970'),
    ('R020813', 1970, 1971, '28 October 1970', '28 November 1971'), ('R020814', 1971, 1973, '29 November 1971', '26 May 1973'),
    ('R020815', 1973, 1976, '26 May 1973', '13 July 1976'), ('R020816', 1976, 1979, '13 July 1976', '19 December 1979'),
    ('R020817', 1979, 1980, '19 December 1979', '3 July 1980'), ('R020818', 1980, 1980, '3 July 1980', '28 August 1980'),
    ('R020819', 1980, 1984, '28 August 1980', '10 January 1984'), ('R020820', 1984, 1985, '10 January 1984', '4 April 1985'),
    ('R020821', 1985, 1989, '4 April 1985', '27 April 1989'), ('R020822', 1989, 1989, '27 April 1989', '4 December 1989'),
    ('R020823', 1989, 1991, '4 December 1989', '19 June 1991'), ('R020824', 1991, 1991, '19 June 1991', '21 November 1991'),
    ('R020825', 1991, 1993, '21 November 1991', '29 May 1993'), ('R020826', 1993, 1995, '29 May 1993', '7 January 1995'),
    ('R020827', 1995, 1996, '7 January 1995', '4 February 1996'), ('R020828', 1996, 1997, '4 February 1996', '9 March 1997'),
    ('R020829', 1997, 1998, '9 March 1997', '20 August 1998'), ('R020830', 1998, 1999, '20 August 1998', '4 March 1999'),
    ('R020831', 1999, 2000, '4 March 1999', '19 June 2000'), ('R020833', 2000, 2003, '19 June 2000', '25 October 2003'),
    ('R020834', 2003, 2005, '25 October 2003', '6 April 2005'), ('R020835', 2005, 2005, '6 April 2005', '27 November 2005'),
    ('R020836', 2005, 2007, '27 November 2005', '25 November 2007'), ('R020837', 2007, 2009, '25 November 2007', '14 December 2009'),
    ('R020838', 2009, 2011, '14 December 2009', '9 February 2011'), ('R020839', 2011, 2011, '9 February 2011', '24 October 2011'),
    ('R020840', 2011, 2012, '24 October 2011', '2 May 2012'), ('R020841', 2012, 2012, '2 May 2012', '11 October 2012'),
    ('R020842', 2012, 2016, '11 October 2012', '1 June 2016'), ('R020843', 2016, 2018, '1 June 2016', '14 June 2018'),
    ('R020844', 2018, 2020, '14 June 2018', '12 October 2020'), ('R020845', 2020, 2024, '12 October 2020', '15 September 2024'),
    ('R020846', 2024, '', '15 September 2024', '')]], JOS)

# --- Iraq 1958–2003
LI1 = ('enwiki "List of presidents of Iraq" and "List of prime ministers of Iraq" (tables)', '英文维基“伊拉克总统列表”与“伊拉克总理列表”（表）')
I1S = W + ';' + NDU
SAD, BAK = ('Saddam Hussein', '萨达姆·侯赛因'), ('Ahmed Hassan al-Bakr', '艾哈迈德·哈桑·贝克尔')
RR(IRQ1, LI1, [
    ('R021402', N, N, 1958, 1963, HS, X, X, 'Chairman of the Sovereignty Council (the collective head of state), 14 July 1958 – 8 February 1963 (deposed)', '主权委员会主席（集体国家元首），1958年7月14日—1963年2月8日（被废）', '', PRES),
    ('R021403', N, N, 1958, 1963, HG, X, X, 'prime minister and the effective ruler, 14 July 1958 – 8 February 1963 (overthrown and shot)', '总理与实际统治者，1958年7月14日—1963年2月8日（被推翻并枪决）'),
    ('R021406', N, N, 1963, 1966, HS, X, X, 'Chairman of the National Council of the Revolutionary Command and president, 8 February 1963 – 13 April 1966 (killed in a helicopter crash)', '革命指挥全国委员会主席与总统，1963年2月8日—1966年4月13日（直升机失事遇难）', '', PRES),
    ('R021404', N, N, 1963, 1963, HG, X, X, '8 February – 18 November 1963 (deposed by Arif\'s coup)', '1963年2月8日—11月18日（为阿里夫政变所废）'),
    ('R021405', N, N, 1963, 1965, HG, X, X, '20 November 1963 – 6 September 1965', '1963年11月20日—1965年9月6日'),
    ('R021407', N, N, 1965, 1965, HG, X, X, '6–21 September 1965 (fled after a failed coup)', '1965年9月6—21日（政变失败后出逃）'),
    ('R021408', N, N, 1965, 1966, HG, X, X, '21 September 1965 – 9 August 1966 (acting president 13–16 April 1966)', '1965年9月21日—1966年8月9日（1966年4月13—16日代理总统）'),
    ('R021410', N, N, 1966, 1968, HS, X, X, '16 April 1966 – 17 July 1968 (deposed)', '1966年4月16日—1968年7月17日（被废）', '', PRES),
    ('R021409', N, N, 1966, 1967, HG, X, X, '9 August 1966 – 10 May 1967', '1966年8月9日—1967年5月10日'),
    ('R021411', N, N, 1967, 1967, HG, X, X, 'prime minister as well as president, 10 May – 10 July 1967', '兼任总理，1967年5月10日—7月10日'),
    ('R021412', N, N, 1967, 1968, HG, X, X, '10 July 1967 – 17 July 1968 (deposed)', '1967年7月10日—1968年7月17日（被废）'),
    (None, 'Abd al-Razzaq al-Nayef', '阿卜杜勒-拉扎克·纳伊夫', 1968, 1968, HG, X, X, '17–30 July 1968 (removed by the Ba\'athists and exiled)', '1968年7月17—30日（为复兴党人所逐并流放）'),
    ('R021951', N, N, 1968, 1979, PL, X, X, 'Regional Secretary of the Ba\'ath Party\'s Iraqi branch, leading it in power from the coup of 17 July 1968 to his resignation, 16 July 1979', '复兴党伊拉克地区书记，自1968年7月17日政变至1979年7月16日辞职执政', '', IRB),
    ('R021952', N, N, 1968, 1979, HS, X, X, 'president and Chairman of the Revolutionary Command Council, 17 July 1968 – 16 July 1979', '总统兼革命指挥委员会主席，1968年7月17日—1979年7月16日', '', PRES),
    (None, *BAK, 1968, 1979, HG, X, X, 'prime minister as well, 31 July 1968 – 16 July 1979', '兼任总理，1968年7月31日—1979年7月16日'),
    ('R021953', N, N, 1979, 2003, PL, X, X, 'Regional Secretary from 16 July 1979 until the fall of Baghdad, 9 April 2003', '1979年7月16日起任地区书记，至巴格达陷落（2003年4月9日）', '', IRB),
    ('R021954', N, N, 1979, 2003, HS, X, X, 'president and Chairman of the Revolutionary Command Council, 16 July 1979 – 9 April 2003', '总统兼革命指挥委员会主席，1979年7月16日—2003年4月9日', '', PRES),
    (None, *SAD, 1979, 1991, HG, X, X, 'prime minister as well, 16 July 1979 – 23 March 1991', '兼任总理，1979年7月16日—1991年3月23日'),
    (None, 'Sa\'dun Hammadi', '萨顿·哈马迪', 1991, 1991, HG, X, X, '23 March – 13 September 1991', '1991年3月23日—9月13日'),
    (None, 'Mohammed Hamza al-Zubaidi', '穆罕默德·哈姆扎·祖贝迪', 1991, 1993, HG, X, X, '16 September 1991 – 5 September 1993', '1991年9月16日—1993年9月5日'),
    (None, 'Ahmad Husayn Khudayir as-Samarrai', '艾哈迈德·侯赛因·胡代尔·萨马赖', 1993, 1994, HG, X, X, '5 September 1993 – 29 May 1994', '1993年9月5日—1994年5月29日'),
    (None, *SAD, 1994, 2003, HG, X, X, 'prime minister again, 29 May 1994 – 9 April 2003', '再任总理，1994年5月29日—2003年4月9日')], I1S)

# --- Iraq from 2004
LI2 = ('enwiki "List of presidents of Iraq" and "List of prime ministers of Iraq" (tables)', '英文维基“伊拉克总统列表”与“伊拉克总理列表”（表）')
I2S = W + ';' + ALJ26
RR(IRQ2, LI2, [
    ('R023400', N, N, 2004, 2005, HS, X, X, 'interim president, 28 June 2004 (named 1 June) – 7 April 2005', '临时总统，2004年6月28日（6月1日任命）—2005年4月7日', '', PRES),
    ('R023403', N, N, 2005, 2014, HS, X, X, '7 April 2005 – 24 July 2014', '2005年4月7日—2014年7月24日', '', PRES),
    ('R023405', N, N, 2014, 2018, HS, X, X, '24 July 2014 – 2 October 2018', '2014年7月24日—2018年10月2日', '', PRES),
    ('R023408', N, N, 2018, 2022, HS, X, X, '2 October 2018 – 17 October 2022', '2018年10月2日—2022年10月17日', '', PRES),
    ('R023410', N, N, 2022, 2026, HS, X, X, '17 October 2022 – 12 April 2026', '2022年10月17日—2026年4月12日', '', PRES),
    ('R023412', 'Nizar Amidi (Nizar Amedi)', '尼扎尔·阿米迪（尼扎尔·阿梅迪）', 2026, '', HS, X, '', 'elected by parliament 11 April 2026, in office from 12 April 2026', '2026年4月11日由议会选出，4月12日就任', '', PRES),
    ('R023401', N, N, 2004, 2005, HG, X, X, 'interim prime minister, 28 June 2004 (named 1 June) – 3 May 2005', '临时总理，2004年6月28日（6月1日任命）—2005年5月3日'),
    ('R023402', N, N, 2005, 2006, HG, X, X, 'transitional prime minister, 3 May 2005 – 20 May 2006', '过渡总理，2005年5月3日—2006年5月20日'),
    ('R023404', N, N, 2006, 2014, HG, X, X, '20 May 2006 – 8 September 2014', '2006年5月20日—2014年9月8日'),
    ('R023406', N, N, 2014, 2018, HG, X, X, '8 September 2014 – 25 October 2018', '2014年9月8日—2018年10月25日'),
    ('R023407', N, N, 2018, 2020, HG, X, X, '25 October 2018 – 7 May 2020 (caretaker after his resignation in December 2019)', '2018年10月25日—2020年5月7日（2019年12月辞职后看守）'),
    ('R023409', N, N, 2020, 2022, HG, X, X, '7 May 2020 – 27 October 2022', '2020年5月7日—2022年10月27日'),
    ('R023411', N, N, 2022, 2026, HG, X, X, '27 October 2022 – 14 May 2026 (caretaker after the election of November 2025)', '2022年10月27日—2026年5月14日（2025年11月选举后看守）'),
    ('R023413', N, N, 2026, '', HG, X, '', 'designated 27 April 2026; sworn in after the vote of confidence, 14 May 2026', '2026年4月27日受命组阁；5月14日获信任投票后宣誓就职')], I2S)

# --- Iran (Supreme Leaders; presidents; prime ministers 1979–1989); interim councils without a named head left out
LIR = ('enwiki "Supreme Leader of Iran", "List of presidents of Iran" and "List of prime ministers of Iran" (tables)', '英文维基“伊朗最高领袖”“伊朗总统列表”与“伊朗总理列表”（表）')
IRS = W + ';' + USIP + ';' + REU26
RR(IRN, LIR, [
    ('R022552', N, N, 1979, 1989, HS, X, X, 'Leader of the Revolution from 11 February 1979 (he had named Bazargan on 4 February); Supreme Leader under the constitution from 3 December 1979; d. 3 June 1989', '1979年2月11日起为革命领袖（2月4日已任命巴扎尔甘）；1979年12月3日起依宪法为最高领袖；1989年6月3日卒', '', SL),
    ('R022556', N, N, 1989, 2026, HS, X, X, 'Supreme Leader 4 June 1989 – 28 February 2026, killed in the US–Israeli strikes on Tehran', '最高领袖，1989年6月4日—2026年2月28日，于美以空袭德黑兰时遇害', '', SL),
    ('R022563', N, N, 2026, '', HS, X, '', 'chosen by the Assembly of Experts 8 March 2026 (a constitutional council acted in the interval)', '2026年3月8日由专家会议推选（其间由宪法规定之委员会代行）', '', SL),
    ('R022553', N, N, 1980, 1981, HG, X, X, '4 February 1980 – 22 June 1981 (impeached and dismissed)', '1980年2月4日—1981年6月22日（遭弹劾罢免）', '', PRES),
    (None, 'Mohammad-Ali Rajai', '穆罕默德-阿里·拉贾伊', 1981, 1981, HG, X, X, 'president 2–30 August 1981 (killed by a bomb with his prime minister)', '总统，1981年8月2—30日（与总理同遭炸弹炸死）', '', PRES),
    ('R022554', N, N, 1981, 1989, HG, X, X, 'president 9 October 1981 – 16 August 1989', '总统，1981年10月9日—1989年8月16日', '', PRES),
    ('R022555', N, N, 1989, 1997, HG, X, X, '16 August 1989 – 3 August 1997 (the first president to head the government after the office of prime minister was abolished)', '1989年8月16日—1997年8月3日（总理一职废除后首位领导政府之总统）', '', PRES),
    ('R022557', N, N, 1997, 2005, HG, X, X, '3 August 1997 – 3 August 2005', '1997年8月3日—2005年8月3日', '', PRES),
    ('R022558', N, N, 2005, 2013, HG, X, X, '3 August 2005 – 3 August 2013', '2005年8月3日—2013年8月3日', '', PRES),
    ('R022559', N, N, 2013, 2021, HG, X, X, '3 August 2013 – 3 August 2021', '2013年8月3日—2021年8月3日', '', PRES),
    ('R022560', N, N, 2021, 2024, HG, X, X, '3 August 2021 – 19 May 2024 (killed in a helicopter crash)', '2021年8月3日—2024年5月19日（直升机失事遇难）', '', PRES),
    ('R022561', N, N, 2024, 2024, HG, X, X, 'acting 19 May – 28 July 2024', '2024年5月19日—7月28日代理', '', PRES, 'true'),
    ('R022562', N, N, 2024, '', HG, X, '', 'from 28 July 2024', '2024年7月28日起', '', PRES),
    (None, 'Mehdi Bazargan', '迈赫迪·巴扎尔甘', 1979, 1979, HG, X, X, 'prime minister of the Interim Government, named 4 February, in power 11 February – 6 November 1979 (resigned after the seizure of the US embassy; the Revolutionary Council then governed)', '临时政府总理，2月4日任命，1979年2月11日—11月6日执政（美国使馆被占后辞职，其后由革命委员会理政）'),
    (None, *('Mohammad-Ali Rajai', '穆罕默德-阿里·拉贾伊'), 1980, 1981, HG, X, X, 'prime minister 12 August 1980 – 4 August 1981', '总理，1980年8月12日—1981年8月4日'),
    (None, 'Mohammad-Javad Bahonar', '穆罕默德-贾瓦德·巴霍纳尔', 1981, 1981, HG, X, X, '4–30 August 1981 (killed by a bomb)', '1981年8月4—30日（遭炸弹炸死）'),
    (None, 'Mohammad-Reza Mahdavi Kani', '穆罕默德-礼萨·马赫达维·卡尼', 1981, 1981, HG, X, X, 'interim prime minister 2 September – 31 October 1981', '临时总理，1981年9月2日—10月31日', '', '', 'true'),
    (None, 'Mir-Hossein Mousavi', '米尔-侯赛因·穆萨维', 1981, 1989, HG, X, X, '31 October 1981 – 16 August 1989, when the office was abolished', '1981年10月31日—1989年8月16日，是日该职废除')], IRS)

# ------------------------------------------------------------------ 4. attributes (§7)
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
CONST, MIL_, PARTY, PARL, THEOR = ('gov.mon.constitutional', 'gov.military', 'gov.party', 'gov.rep.parliamentary', 'gov.theo_republic')
def S(pid, govs, caps, rel, lang, eth, ideo=()):
    """rel/lang/eth/ideo rows: (value, en, zh[, cert[, start, end[, role]]])"""
    s_, e_ = whole(pid)
    for i, g_ in enumerate(govs):
        att_rng(pid, 'government_type', g_[0], '', g_[3] or s_, g_[4] or e_, 'true' if i == 0 else 'false', g_[1], g_[2])
    for i, c in enumerate(caps):
        p_, a, b = c[0], c[1] or s_, c[2] or e_
        att_rng(pid, 'capital', p_, c[5] if len(c) > 5 else 'seat', a, b, 'true' if i == 0 else 'false', c[3], c[4], c[6] if len(c) > 6 else 'probable')
    for attr, rows, role0 in (('religion', rel, 'official'), ('language', lang, 'official'), ('ethnic_group', eth, 'ruling'), ('ideology', ideo, 'official')):
        for i, r in enumerate(rows):
            v, en, zh = r[:3]
            a, b = (r[4] or s_, r[5] or e_) if len(r) > 5 else (s_, e_)
            att_rng(pid, attr, v, r[6] if len(r) > 6 else role0, a, b, 'true' if i == 0 else 'false', en, zh, (r[3] if len(r) > 3 and r[3] else 'probable'))
AR_L = [('lang.arabic', 'Arabic', '阿拉伯语')]
t_ = next(x for x in d.t['vocab/places'] if x['id'] == 'place.amman')
if not t_['lat']:
    d.set_term('places', 'place.amman', lat='31.95', lon='35.933', wikidata='Q3805', source=W, reason='coordinates and QID from the enwiki API (S214)')
S(JOR, [(CONST, 'Constitutional monarchy under the constitutions of 1947 and 1952: the king appoints and dismisses governments and may dissolve parliament; martial law 1967–1989, parliament suspended 1974–1984',
         '依1947与1952年宪法之君主立宪制：国王任免政府并可解散议会；1967—1989年戒严，1974—1984年议会停开', 0, 0)],
  [('place.amman', 0, 0, 'Amman', '安曼')],
  [('rel.sunni_islam', 'Islam the religion of the state (constitution of 1952, art. 2); Sunni majority', '伊斯兰教为国教（1952年宪法第2条）；逊尼派居多')], AR_L,
  [('eth.arab', 'Arabs (East Bank Jordanians and Palestinians; the Hashemite dynasty)', '阿拉伯人（东岸约旦人与巴勒斯坦人；哈希姆王室）')])
S(IRQ1, [(MIL_, 'Military rule: Qasim and the Free Officers (1958–1963), the Ba\'athist and Arif regimes (1963–1968) under interim constitutions, with the Arab Socialist Union as the only party from 1964',
          '军政：卡西姆与自由军官（1958—1963年），复兴党与阿里夫政权（1963—1968年），依临时宪法，1964年起阿拉伯社会主义联盟为唯一政党', 0, 1968),
         (PARTY, 'Ba\'athist one-party state ruled through the Revolutionary Command Council, the party and the security services; power concentrated in Saddam Hussein from 1979',
          '经革命指挥委员会、党与安全机构统治之复兴党一党制国家；1979年起权力集中于萨达姆·侯赛因', 1968, 0)],
  [('place.baghdad', 0, 0, 'Baghdad', '巴格达')],
  [('rel.islam', 'Islam the religion of the state (interim constitutions of 1958, 1964 and 1970); a Shia majority under a mostly Sunni Arab leadership', '伊斯兰教为国教（1958、1964与1970年临时宪法）；什叶派居多，领导层多为逊尼派阿拉伯人')],
  AR_L + [('lang.kurdish', 'Kurdish, official with Arabic in the Kurdish region (interim constitution of 1970, art. 7)', '库尔德语，于库尔德地区与阿拉伯语并为官方语言（1970年临时宪法第7条）', '', 1970, 0, 'official')],
  [('eth.arab', 'Arabs (Sunni Arab officers and, from 1968, the Ba\'athists of Tikrit)', '阿拉伯人（逊尼派阿拉伯军官，1968年起提克里特之复兴党人）')],
  [('ideo.arab_socialism', 'Arab socialism: the land reform of 1958 and the nationalisations of 1964 and 1972', '阿拉伯社会主义：1958年土地改革及1964与1972年国有化', '', 1958, 0),
   ('ideo.baathism', 'Ba\'athism, the state doctrine from 1968', '复兴党主义，1968年起为国家学说', '', 1968, 0)])
S(IRQ2, [(PARL, 'Federal parliamentary republic: the Transitional Administrative Law (2004) and the constitution of 2005; the prime minister heads the government, a president elected by parliament',
          '联邦议会共和国：《过渡行政法》（2004年）与2005年宪法；总理领导政府，总统由议会选出', 0, 0)],
  [('place.baghdad', 0, 0, 'Baghdad', '巴格达')],
  [('rel.islam', 'Islam the official religion and a foundation source of legislation (constitution of 2005, art. 2); a Shia majority', '伊斯兰教为官方宗教与立法之基本来源（2005年宪法第2条）；什叶派居多')],
  AR_L + [('lang.kurdish', 'Kurdish, official with Arabic (constitution of 2005, art. 4)', '库尔德语，与阿拉伯语并为官方语言（2005年宪法第4条）', '', 0, 0, 'official')],
  [('eth.arab', 'Arabs (Shia-led governments; a Kurdish president by convention)', '阿拉伯人（什叶派主导之政府；依惯例总统为库尔德人）')])
S(IRN, [(THEOR, 'Theocratic republic under the constitution of 1979 (amended 1989): the Supreme Leader (velayat-e faqih) above an elected president and Majles, the Guardian Council vetting candidates and laws',
         '依1979年宪法（1989年修订）之神权共和制：最高领袖（法基赫监护）居民选总统与议会之上，宪法监护委员会审查候选人与法律', 0, 0)],
  [('place.tehran', 0, 0, 'Tehran', '德黑兰')],
  [('rel.twelver_islam', 'Twelver Ja\'fari Shia Islam the official religion (constitution, art. 12)', '十二伊玛目派贾法里什叶派伊斯兰教为官方宗教（宪法第12条）')],
  [('lang.persian', 'Persian, the official language (constitution, art. 15)', '波斯语，官方语言（宪法第15条）')],
  [('eth.persian', 'Persians (with an Azerbaijani share in the elite, the Khameneis among them)', '波斯人（精英中有阿塞拜疆人，哈梅内伊家族即是）')],
  [('ideo.islamism', 'Islamic government under the guardianship of the jurist (velayat-e faqih)', '法基赫监护下之伊斯兰政府')])

# ------------------------------------------------------------------ 5. measures (§7b): one row per graded phase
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
def UNP(p, py):
    return PP(p, py, POP, f'UN World Population Prospects 2024, mid-year {py}, {p:g} million (StatisticsTimes).', f'联合国《世界人口展望》2024年版，{py}年年中{p:g}百万（StatisticsTimes）。')
JA = ('East Bank Jordan, 89,342 km² (enwiki "Jordan"); the West Bank under Israeli military government after 1967 counts to no polity (§7b).',
      '约旦河东岸约旦，89,342平方公里（英文维基“约旦”）；1967年后以色列军事管制下之约旦河西岸不计入任何政体（§7b）。')
JW = ('the East Bank (89,342 km²) and the West Bank with East Jerusalem (5,655 km², enwiki "West Bank"), annexed on 24 April 1950 and counted from then (D1 a); Cliopatria "Kingdom of Jordan" draws 103.5–103.7 thousand km² for 1949–1966.',
      '约旦河东岸（89,342平方公里）与含东耶路撒冷之约旦河西岸（5,655平方公里，英文维基“约旦河西岸”），1950年4月24日吞并并自此计入（D1 a）；Cliopatria“Kingdom of Jordan”1949—1966年绘为10.35万至10.37万平方公里。')
IA = ('Iraq, 438,317 km² (enwiki "Iraq"); Cliopatria "Iraqi Republic" draws 431.9–434.1 thousand km².', '伊拉克，438,317平方公里（英文维基“伊拉克”）；Cliopatria“Iraqi Republic”绘为43.19万至43.41万平方公里。')
NA = ('Iran, 1,648,195 km² (enwiki "Iran"); Cliopatria "Islamic Republic of Iran" draws 1,624–1,627 thousand km².', '伊朗，1,648,195平方公里（英文维基“伊朗”）；Cliopatria“Islamic Republic of Iran”绘为162.4万至162.7万平方公里。')
DJ, DIR = 'Demographics of Jordan', 'Demographics of Iran'
def JP(p, py):
    return PP(p, py, W, f'Department of Statistics average population {py}, {p:g} million (enwiki "{DJ}").', f'约旦统计局{py}年平均人口，{p:g}百万（英文维基“约旦人口”）。')
def NP(p, py):
    return PP(p, py, W, f'UN estimate {py}, {p:g} million (enwiki "{DIR}").', f'{py}年联合国估计，{p:g}百万（英文维基“伊朗人口”）。')
MEAS = {
    JOR: [M(PA(95.0, 1955, W + ';' + CLIO, JW[0], JW[1], meth='derived'),
            EP(1.5, 1957, PALQ, 'between about 1.21 million in 1949 (West Bank 740,000, East Bank 470,000; PalQuest) and the census of 1961 (about 1.7 million on both banks).',
               '介于1949年约121万（约旦河西岸74万、东岸47万；巴勒斯坦研究所）与1961年人口普查（两岸约170万）之间。')),
          M(PA(95.0, 1965, W + ';' + CLIO, JW[0], JW[1], meth='derived'),
            EP(2.1, 1966, W, 'the census of 1961 counted about 1.7 million on both banks (East Bank 900,800 by the Department of Statistics, enwiki "' + DJ + '"; West Bank 729,804 without East Jerusalem); about 3% a year growth to 1966.',
               '1961年人口普查两岸约170万（东岸900,800，据统计局，英文维基“约旦人口”；西岸729,804，不含东耶路撒冷）；年增约3%至1966年。')),
          M(PA(89.342, 1989, W, JA[0], JA[1]), JP(3.144, 1989)),
          M(PA(89.342, 1999, W, JA[0], JA[1]), JP(4.738, 1999)),
          M(PA(89.342, 2011, W, JA[0], JA[1]), JP(6.846, 2011)),
          M(PA(89.342, 2025, W, JA[0], JA[1]), JP(11.937, 2025))],
    IRQ1: [M(PA(438.317, 1960, W, IA[0], IA[1]), UNP(7.668, 1963)),
           M(PA(438.317, 1965, W, IA[0], IA[1]), UNP(9.085, 1968)),
           M(PA(438.317, 1975, W, IA[0], IA[1]), UNP(13.17, 1979)),
           M(PA(438.317, 1985, W, IA[0] + ' Kuwait, annexed in 1990, is not counted (§7b D4 b).', IA[1] + '1990年被吞并之科威特不计入（§7b D4 b）。'), UNP(17.767, 1991)),
           M(PA(438.317, 1991, W + ';' + HRWK, IA[0] + ' The whole country until October 1991, when the government withdrew from the Kurdish north (HRW); afterwards about 40 thousand km² less.',
                IA[1] + '至1991年10月政府撤出库尔德北部前为全国（人权观察）；此后约少4万平方公里。'),
            PP(22.9, 2002, POP + ';' + UNCEN, 'UN WPP 2024 mid-year 2002, 26.0 million (StatisticsTimes), less about 12% for the three Kurdish governorates outside Baghdad\'s control (their share in 1987, UN review of the 1997 census): about 22.9 million.',
               '联合国《世界人口展望》2024年版2002年年中26.0百万（StatisticsTimes），减去巴格达控制以外三库尔德省约12%（其1987年占比，联合国对1997年普查之评估）：约22.9百万。', meth='derived'))],
    IRQ2: [M(PA(438.317, 2010, W, IA[0], IA[1]), UNP(36.55, 2014)),
           M(PA(438.317, 2017, W, IA[0] + ' The whole country after the recapture of 2017; the territory the Islamic State held in 2014–2017 counts to it (P01998).',
                IA[1] + '2017年收复后之全国；伊斯兰国2014—2017年所据之地计入其名下（P01998）。'), UNP(39.337, 2017)),
           M(PA(438.317, 2024, W, IA[0], IA[1]),
             PP(46.119, 2024, W + ';' + COSIT, 'general census of 20–21 November 2024, 46,118,793 (CSO; enwiki "Iraq").', '2024年11月20—21日人口普查，46,118,793（中央统计局；英文维基“伊拉克”）。', cert='', meth='census'))],
    IRN: [M(PA(1648.195, 1985, W, NA[0], NA[1]), NP(53.645, 1989)),
          M(PA(1648.195, 1995, W, NA[0], NA[1]), NP(62.481, 1997)),
          M(PA(1648.195, 2000, W, NA[0], NA[1]), NP(70.183, 2005)),
          M(PA(1648.195, 2010, W, NA[0], NA[1]), NP(78.459, 2013)),
          M(PA(1648.195, 2020, W, NA[0], NA[1]), NP(87.923, 2021)),
          M(PA(1648.195, 2025, W, NA[0], NA[1]),
            PP(92.418, 2025, W, '2025 estimate on the UN series, 92,417,681 (Worldometer, enwiki "Iran").', '2025年依联合国序列之估计，92,417,681（Worldometer，英文维基“伊朗”）。')),
          M(PA(1648.195, 2026, W, NA[0], NA[1]),
            EP(93.0, 2026, W, 'the 2025 estimate of 92.4 million (enwiki "Iran") with a year\'s growth at about 0.7%.', '2025年估计92.4百万（英文维基“伊朗”）加约0.7%之一年增长。'))]}
GRADED = LEGA
def put_measure(sid, v):
    d.set_measure(sid, area_kkm2=f'{float(v[0]):g}', area_year=str(v[1]), area_method=v[2], area_source=v[3], area_certainty=v[4],
                  population_m=f'{float(v[5]):g}', population_year=str(v[6]), population_method=v[7], population_source=v[8], population_certainty=v[9],
                  note_en=v[10], note_zh=v[11], source=';'.join(dict.fromkeys(x for x in (';'.join([v[3], v[8]])).split(';') if x)))
for pid in GRADED:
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
def eid(name):
    return next(x['event_id'] for x in d.t['events'] if x['name_en'] == name)
d.link_event(eid('14 July Revolution'), IRQ1, 'party', 'start', source=W)
d.link_event(eid('Iranian revolution'), IRN, 'party', 'start', source=W)
d.link_event(eid('Six-Day War'), JOR, 'party', 'phase', source=W)
d.link_event(eid('Fall of Mosul'), IRQ2, 'affected', 'phase', source=W)
EVS = [
    ('Treaty of London (1946)', '伦敦条约（1946年）', 'evt.treaty', 1946, 1946, [(JOR, 'party', 'start'), (UK, 'party', '')],
     'Britain recognised Transjordan as a sovereign independent state (22 March 1946); the parliament ratified it and proclaimed Abdullah king (25 May 1946).', '英国承认外约旦为主权独立国家（1946年3月22日）；议会批准之并拥立阿卜杜拉为王（1946年5月25日）。', dict(wikidata='Q541293')),
    ('Jordanian annexation of the West Bank', '约旦吞并约旦河西岸', 'evt.annexation', 1950, 1950, [(JOR, 'party', '')],
     'The Jordanian parliament, with deputies from both banks, voted the union of the West Bank and East Jerusalem with the kingdom (24 April 1950); recognised by Britain, Iraq and perhaps Pakistan.',
     '有两岸议员之约旦议会表决约旦河西岸与东耶路撒冷并入王国（1950年4月24日）；英国、伊拉克或另有巴基斯坦承认。', dict(wikidata='Q2893000')),
    ('Assassination of Abdullah I of Jordan', '约旦阿卜杜拉一世遇刺', 'evt.assassination', 1951, 1951, [(JOR, 'party', '')],
     'A Palestinian gunman shot King Abdullah at the al-Aqsa Mosque in Jerusalem (20 July 1951).', '一名巴勒斯坦枪手于耶路撒冷阿克萨清真寺枪杀阿卜杜拉国王（1951年7月20日）。', dict(wikidata='Q131564576', place_id='place.jerusalem')),
    ('1957 alleged Jordanian military coup attempt', '1957年约旦所谓军事政变未遂事件', 'evt.coup', 1957, 1957, [(JOR, 'party', 'phase')],
     'After the dismissal of Nabulsi\'s government (10 April 1957) Hussein faced down the Nasserist officers at Zarqa (13 April), purged the army and ruled by martial law with American aid.',
     '纳布尔西政府被解散（1957年4月10日）后，侯赛因于扎尔卡压服纳赛尔派军官（4月13日），清洗军队，并在美国援助下以戒严统治。', dict(wikidata='Q38250782')),
    ('Constitution of Jordan', '约旦宪法', 'evt.constitution', 1952, 1952, [(JOR, 'party', '')],
     'Promulgated by King Talal (8 January 1952): a hereditary constitutional monarchy with a government responsible to parliament.', '塔拉勒国王颁布（1952年1月8日）：政府对议会负责之世袭君主立宪制。', dict(wikidata='Q5164200')),
    ('Black September', '黑色九月', 'evt.civil_war', 1970, 1971, [(JOR, 'party', '')],
     'The Jordanian army fought the Palestinian fedayeen (from September 1970) and drove the PLO out of the kingdom (July 1971).', '约旦军队与巴勒斯坦游击队交战（1970年9月起），将巴解组织逐出王国（1971年7月）。', dict(wikidata='Q154288')),
    ('1989 Jordanian protests', '1989年约旦抗议', 'evt.revolt', 1989, 1989, [(JOR, 'party', 'phase')],
     'Riots in Ma\'an and the south against price rises under an IMF programme (April 1989) led to the elections of November 1989 and the end of martial law.', '马安与南部反对国际货币基金组织方案下涨价之骚乱（1989年4月），导致1989年11月选举与戒严终结。', dict(wikidata='Q12249765')),
    ('2005 Amman bombings', '2005年安曼爆炸案', 'evt.mass_atrocity', 2005, 2005, [(JOR, 'affected', '')],
     'Suicide bombers of al-Qaeda in Iraq attacked three hotels in Amman, killing 60 people (9 November 2005).', '伊拉克基地组织之自杀式袭击者袭击安曼三家酒店，致60人死亡（2005年11月9日）。', dict(wikidata='Q2474047', place_id='place.amman')),
    ('2011–2012 Jordanian protests', '2011—2012年约旦抗议', 'evt.revolt', 2011, 2012, [(JOR, 'party', 'phase')],
     'Protests for reform in the Arab Spring brought changes of government and the constitutional amendments of 2011.', '阿拉伯之春中要求改革之抗议带来政府更迭与2011年修宪。', dict(wikidata='Q555833')),
    ('Ramadan Revolution', '斋月革命', 'evt.coup', 1963, 1963, [(IRQ1, 'party', 'phase')],
     'Ba\'athist and nationalist officers overthrew and shot Qasim (8–9 February 1963); Abd al-Salam Arif became president.', '复兴党与民族主义军官推翻并枪决卡西姆（1963年2月8—9日）；阿卜杜勒-萨拉姆·阿里夫任总统。', dict(wikidata='Q2578241')),
    ('November 1963 Iraqi coup d\'état', '1963年11月伊拉克政变', 'evt.coup', 1963, 1963, [(IRQ1, 'party', '')],
     'President Arif and the army expelled the Ba\'athists and their National Guard from power (18 November 1963).', '阿里夫总统与军队将复兴党人及其国民卫队逐出政权（1963年11月18日）。', dict(wikidata='Q449436')),
    ('17 July Revolution', '七月十七日革命', 'evt.coup', 1968, 1968, [(IRQ1, 'party', 'phase')],
     'The Ba\'ath Party with officers of the Republican Guard deposed Abd al-Rahman Arif (17 July 1968) and then ousted its allies (30 July).', '复兴党与共和国卫队军官废黜阿卜杜勒-拉赫曼·阿里夫（1968年7月17日），继而驱逐其盟友（7月30日）。', dict(wikidata='Q4120226')),
    ('1979 Ba\'ath Party purge', '1979年复兴党清洗', 'evt.succession', 1979, 1979, [(IRQ1, 'party', 'phase')],
     'Al-Bakr resigned and Saddam Hussein became president (16 July 1979), then had dozens of party leaders denounced and executed (22 July).', '贝克尔辞职，萨达姆·侯赛因任总统（1979年7月16日），继而揭发并处决数十名党的领导人（7月22日）。', dict(wikidata='Q30324200')),
    ('Iran–Iraq War', '两伊战争', 'evt.war', 1980, 1988, [(IRQ1, 'party', ''), (IRN, 'party', '')],
     'Iraq invaded Iran (22 September 1980); after eight years and some half a million dead the war ended with UN Resolution 598 (20 August 1988) on the pre-war border.', '伊拉克入侵伊朗（1980年9月22日）；历八年、约五十万人死亡后，依联合国第598号决议于战前边界停战（1988年8月20日）。', dict(wikidata='Q82664')),
    ('Anfal campaign', '安法尔行动', 'evt.mass_atrocity', 1986, 1989, [(IRQ1, 'party', '')],
     'The Iraqi army\'s genocidal campaign against the Kurds of the north (1986–1989), with the chemical attack on Halabja (16 March 1988); 50,000–100,000 or more killed.', '伊拉克军队对北部库尔德人之种族灭绝行动（1986—1989年），含哈拉卜贾化学武器袭击（1988年3月16日）；死者五万至十万以上。', dict(wikidata='Q529723')),
    ('Iraqi invasion of Kuwait', '伊拉克入侵科威特', 'evt.invasion', 1990, 1990, [(IRQ1, 'party', ''), (KWT, 'affected', '')],
     'Iraq overran Kuwait (2 August 1990) and annexed it as its nineteenth province (28 August).', '伊拉克攻占科威特（1990年8月2日）并将其吞并为第十九省（8月28日）。', dict(wikidata='Q856650')),
    ('Gulf War', '海湾战争', 'evt.war', 1990, 1991, [(IRQ1, 'party', ''), (KWT, 'party', ''), (USA, 'party', ''), (UK, 'party', '')],
     'A US-led coalition under UN mandate drove Iraq out of Kuwait (air war from 17 January, ground war 24–28 February 1991).', '联合国授权之美国主导联军将伊拉克逐出科威特（1月17日起空袭，1991年2月24—28日地面战）。', dict(wikidata='Q37643')),
    ('1991 Iraqi uprisings', '1991年伊拉克起义', 'evt.revolt', 1991, 1991, [(IRQ1, 'party', 'phase')],
     'Shia and Kurdish risings after the Gulf War (March–April 1991) were crushed; the Kurds kept the north under the allied no-fly zone, and the government withdrew in October.', '海湾战争后什叶派与库尔德人起义（1991年3—4月）被镇压；库尔德人在盟国禁飞区下保有北部，政府于10月撤出。', dict(wikidata='Q760002')),
    ('2003 invasion of Iraq', '2003年入侵伊拉克', 'evt.invasion', 2003, 2003, [(IRQ1, 'affected', 'end'), (USA, 'party', ''), (UK, 'party', '')],
     'US-led forces invaded (20 March 2003) and took Baghdad (9 April), ending the Ba\'athist government; the Coalition Provisional Authority ruled until June 2004.', '美国主导之部队入侵（2003年3月20日）并攻取巴格达（4月9日），终结复兴党政府；联盟驻伊临时管理当局统治至2004年6月。', dict(wikidata='Q107802', place_id='place.baghdad')),
    ('2005 Iraqi constitutional referendum', '2005年伊拉克宪法公投', 'evt.constitution', 2005, 2005, [(IRQ2, 'party', '')],
     'Voters approved the federal constitution (15 October 2005), under which the permanent government took office in May 2006.', '选民通过联邦宪法（2005年10月15日），常设政府依之于2006年5月就职。', dict(wikidata='Q3454906')),
    ('Iraqi civil war (2006–2008)', '伊拉克内战（2006—2008年）', 'evt.civil_war', 2006, 2008, [(IRQ2, 'party', '')],
     'Sectarian war between Shia militias and Sunni insurgents after the bombing of the Samarra mosque (February 2006), with tens of thousands killed, until the surge and the Awakening.', '萨迈拉清真寺爆炸（2006年2月）后什叶派民兵与逊尼派叛军之教派战争，数万人死亡，至增兵与“觉醒”运动止。', dict(wikidata='Q17183365')),
    ('War in Iraq (2013–2017)', '伊拉克战争（2013—2017年）', 'evt.war', 2013, 2017, [(IRQ2, 'party', '')],
     'The war of the Iraqi government, the Kurds and a US-led coalition against the Islamic State, from its rise in Anbar (December 2013) to the declaration of victory (9 December 2017).', '伊拉克政府、库尔德人与美国主导之联军对伊斯兰国之战，自其于安巴尔兴起（2013年12月）至宣布胜利（2017年12月9日）。', dict(wikidata='Q17984356')),
    ('2017 Kurdistan Region independence referendum', '2017年库尔德斯坦地区独立公投', 'evt.election', 2017, 2017, [(IRQ2, 'affected', 'phase')],
     'The Kurdistan Region voted for independence (25 September 2017); the federal government retook Kirkuk (16 October) and no independence was proclaimed.', '库尔德斯坦地区投票支持独立（2017年9月25日）；联邦政府收复基尔库克（10月16日），未宣布独立。', dict(wikidata='Q18206659')),
    ('2019–2021 Iraqi protests', '2019—2021年伊拉克抗议', 'evt.revolt', 2019, 2021, [(IRQ2, 'party', '')],
     'The Tishreen movement against corruption and the sectarian system (from 1 October 2019), in which some 600 protesters were killed, brought down Abdul-Mahdi\'s government.', '反对腐败与教派体制之“十月”运动（2019年10月1日起），约600名抗议者遇害，推倒阿卜杜勒-迈赫迪政府。', dict(wikidata='Q72367808')),
    ('1979 Iranian Islamic Republic referendum', '1979年伊朗伊斯兰共和国公投', 'evt.election', 1979, 1979, [(IRN, 'party', '')],
     'A referendum (30–31 March 1979) approved the Islamic Republic, proclaimed by Khomeini on 1 April.', '公投（1979年3月30—31日）通过伊斯兰共和国，霍梅尼于4月1日宣布成立。', dict(wikidata='Q4231692')),
    ('1988 executions of Iranian political prisoners', '1988年伊朗处决政治犯事件', 'evt.mass_atrocity', 1988, 1988, [(IRN, 'party', '')],
     'On Khomeini\'s order commissions executed thousands of political prisoners, mostly of the Mojahedin-e Khalq (July–September 1988).', '依霍梅尼之命，委员会处决数千名政治犯，多为人民圣战者组织成员（1988年7—9月）。', dict(wikidata='Q1907554')),
    ('Death and state funeral of Ruhollah Khomeini', '鲁霍拉·霍梅尼之死与国葬', 'evt.succession', 1989, 1989, [(IRN, 'party', 'phase')],
     'Khomeini died (3 June 1989) and the Assembly of Experts chose Ali Khamenei as Supreme Leader (4 June); the constitution was amended in July.', '霍梅尼卒（1989年6月3日），专家会议推选阿里·哈梅内伊为最高领袖（6月4日）；7月修宪。', dict(wikidata='Q28713898')),
    ('1997 Iranian presidential election', '1997年伊朗总统选举', 'evt.election', 1997, 1997, [(IRN, 'party', 'phase')],
     'The reformist Mohammad Khatami won with about 70 percent of the vote (23 May 1997).', '改革派穆罕默德·哈塔米以约70%之得票胜选（1997年5月23日）。', dict(wikidata='Q1672404')),
    ('2005 Iranian presidential election', '2005年伊朗总统选举', 'evt.election', 2005, 2005, [(IRN, 'party', 'phase')],
     'Mahmoud Ahmadinejad defeated Rafsanjani in the run-off (24 June 2005).', '马哈茂德·艾哈迈迪内贾德于第二轮击败拉夫桑贾尼（2005年6月24日）。', dict(wikidata='Q251830')),
    ('2009 Iranian presidential election protests', '2009年伊朗总统选举抗议', 'evt.revolt', 2009, 2010, [(IRN, 'party', '')],
     'The Green Movement protested the declared re-election of Ahmadinejad (from 13 June 2009) and was suppressed.', '绿色运动抗议宣布之艾哈迈迪内贾德连任（2009年6月13日起），遭镇压。', dict(wikidata='Q854206')),
    ('2013 Iranian presidential election', '2013年伊朗总统选举', 'evt.election', 2013, 2013, [(IRN, 'party', 'phase')],
     'Hassan Rouhani won in the first round on a platform of engagement with the West (14 June 2013).', '哈桑·鲁哈尼以与西方接触为纲领于首轮胜选（2013年6月14日）。', dict(wikidata='Q626198')),
    ('Joint Comprehensive Plan of Action', '联合全面行动计划', 'evt.treaty', 2015, 2015, [(IRN, 'party', ''), (USA, 'party', ''), (UK, 'party', '')],
     'Iran and the P5+1 agreed limits on its nuclear programme in exchange for sanctions relief (14 July 2015); the United States withdrew in May 2018.', '伊朗与五常加一议定限制其核计划以换取解除制裁（2015年7月14日）；美国于2018年5月退出。', dict(wikidata='Q17001802')),
    ('2021 Iranian presidential election', '2021年伊朗总统选举', 'evt.election', 2021, 2021, [(IRN, 'party', 'phase')],
     'Ebrahim Raisi won after the Guardian Council barred most rivals, on the lowest turnout since 1979 (18 June 2021).', '宪法监护委员会排除多数对手后，易卜拉欣·莱希以1979年以来最低投票率胜选（2021年6月18日）。', dict(wikidata='Q30640701')),
    ('Mahsa Amini protests', '马赫萨·阿米尼抗议', 'evt.revolt', 2022, 2023, [(IRN, 'party', '')],
     'Nationwide protests after the death in custody of Mahsa Amini (16 September 2022), under the slogan "Woman, Life, Freedom", suppressed with hundreds killed.', '马赫萨·阿米尼在羁押中死亡（2022年9月16日）后之全国抗议，口号“妇女、生命、自由”，遭镇压，数百人死亡。', dict(wikidata='Q114065797')),
    ('2025–2026 Iranian protests', '2025—2026年伊朗抗议', 'evt.revolt', 2025, 2026, [(IRN, 'party', '')],
     'Nationwide protests from 28 December 2025, the largest since 1979, were met with live fire and massacres that killed thousands (January 2026).', '2025年12月28日起之全国抗议，为1979年以来最大规模，遭实弹镇压与屠杀，数千人死亡（2026年1月）。', dict(wikidata='Q137612545')),
    ('2026 Iran war', '2026年伊朗战争', 'evt.war', 2026, '', [(IRN, 'party', 'phase'), (ISR, 'party', ''), (USA, 'party', '')],
     'The United States and Israel attacked Iran (28 February 2026), killing Ali Khamenei; Iran closed the Strait of Hormuz; a ceasefire from 8 April was followed by a US blockade and talks without a settlement.',
     '美国与以色列进攻伊朗（2026年2月28日），阿里·哈梅内伊遇害；伊朗封锁霍尔木兹海峡；4月8日起停火，继以美国封锁与无果之谈判。', dict(wikidata='Q138503695', source='enwiki;' + REU26)),
    ('Assassination of Ali Khamenei', '阿里·哈梅内伊遇害', 'evt.assassination', 2026, 2026, [(IRN, 'party', '')],
     'The Supreme Leader was killed with members of his family and officials in the opening strikes on Tehran (28 February 2026).', '最高领袖于对德黑兰之首轮空袭中与家人及官员一同遇害（2026年2月28日）。', dict(wikidata='Q138507700', place_id='place.tehran'))]
for en, zh, typ, s, e, links, nen, nzh, kw in EVS:
    src = kw.pop('source', W)
    ev(en, zh, typ, s, e, links, nen, nzh, src=src, **kw)

# ------------------------------------------------------------------ 7. records (S184 C258, C259, C272; D3 a)
REC = [('Azerbaijan People\'s Government', '阿塞拜疆人民政府', 1945, 1946, 'i3', PAH, 'enwiki;' + IRAM,
        'Tested in B28 (S184 C258; S214 D3 a): Pishevari\'s Democratic Party took Tabriz under the Soviet occupation and announced an autonomous government for Iranian Azerbaijan '
        '"within the framework of Iran\'s independence" (12 December 1945; İRAM); it gave up its autonomy by the agreement with Tehran of 13 June 1946 and fell when the Iranian army '
        're-entered Tabriz (December 1946). It proclaimed autonomy, not a state (I3), and stood behind the Soviet army (I2 T3).',
        'B28测试（S184 C258；S214 D3 a）：皮谢瓦里之民主党在苏联占领下取大不里士，宣布在“伊朗独立框架内”成立伊朗阿塞拜疆自治政府（1945年12月12日；安卡拉伊朗研究中心）；'
        '依1946年6月13日与德黑兰之协议放弃自治，伊朗军队重入大不里士时（1946年12月）覆灭。所宣布者为自治而非国家（I3），且依恃苏军（I2 T3）。'),
       ('Republic of Mahabad', '马哈巴德共和国', 1946, 1946, 'i3', PAH, 'enwiki',
        'Tested in B28 (S184 C259; S214 D3 a): Qazi Muhammad proclaimed the Kurdish republic at Mahabad (22 January 1946) over Mahabad, Bukan, Oshnavieh, Piranshahr and Naqadeh; its manifesto '
        'sought autonomy for the Kurds "within the Iranian state", and it ended when the Iranian army entered Mahabad (15 December 1946), under eleven months and dependent on Soviet backing (I3, I2 T3).',
        'B28测试（S184 C259；S214 D3 a）：卡齐·穆罕默德于马哈巴德宣布库尔德共和国（1946年1月22日），据马哈巴德、布坎、奥什纳维耶、皮兰沙赫尔与纳加代；其宣言求库尔德人“在伊朗国家之内”自治，'
        '伊朗军队进入马哈巴德时（1946年12月15日）终结，不足十一个月，且依赖苏联支持（I3，I2 T3）。'),
       ('Islamic Emirate of Kurdistan', '库尔德斯坦伊斯兰酋长国', 2001, 2003, 'i3', IRQ1, 'enwiki;' + HRWA + ';' + ICG,
        'Tested in B28 (S184 C272): Ansar al-Islam (formed September–December 2001) held a handful of villages around Biyara and Tawela near Halabja (HRW; the ICG\'s "handful of villages", about 36 by '
        'RFE/RL) until the PUK–US offensive of March 2003. The contemporary reports describe an armed group\'s enclave under its decrees, not a proclaimed state; the claim of a declaration of '
        'independence rests on a recent enwiki article without independent support (S151 R6 note: no proclaimed state, I3).',
        'B28测试（S184 C272）：伊斯兰辅士（2001年9—12月成立）据哈拉卜贾附近比亚拉与塔韦拉周围少数村庄（人权观察；国际危机组织称“少数村庄”，自由欧洲电台称约36村），至2003年3月库尔德斯坦爱国联盟与美军进攻止。'
        '同时代报告描述为武装团体依其法令统治之飞地，而非宣告之国家；宣布独立之说仅见于近年英文维基条目，无独立来源佐证（S151 R6说明：未宣告国家，I3）。')]
for en, zh, s, e, oc, rel, src, ren, rzh in REC:
    d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, region_id=WA, outcome=oc, reason_en=ren, reason_zh=rzh, source=src, related_polity_id=rel,
                    start_precision='exact', end_precision='exact')

# ------------------------------------------------------------------ 8. administrations (W10)
ADM = [
    ('Emirate of Transjordan', '外约旦酋长国', 'mandate', 1921, 1946, UK, JOR, 'JOR', 'Q1121819',
     'Abdullah\'s emirate under the British Mandate for Palestine (from 11 April 1921; the Anglo-Transjordanian agreement of 1928), until the kingdom\'s independence (25 May 1946).',
     '英国巴勒斯坦委任统治下之阿卜杜拉酋长国（1921年4月11日起；1928年英约协定），至王国独立（1946年5月25日）止。', 'enwiki'),
    ('Jordanian military administration of the West Bank', '约旦对约旦河西岸之军事管理', 'military_occupation', 1948, 1950, JOR, PSE, 'PSE', '',
     'The part of Mandatory Palestine held by the Arab Legion from the war of 1948 (the Jericho Conference of December 1948) until the annexation of 24 April 1950 (D1 a; under D1 b the row would run to 1967).',
     '1948年战争起阿拉伯军团所据之委任统治巴勒斯坦部分（1948年12月杰里科会议），至1950年4月24日吞并止（D1 a；依D1 b此行延至1967年）。', 'enwiki;' + PALQ),
    ('Iraqi occupation of Kuwait', '伊拉克占领科威特', 'military_occupation', 1990, 1991, IRQ1, '', 'KWT', '',
     'Kuwait under Iraqi military rule after the invasion of 2 August 1990 (annexed on 28 August; the puppet Republic of Kuwait X0615), until the liberation (26–28 February 1991); the Al Sabah government sat in exile.',
     '1990年8月2日入侵后伊拉克军事统治下之科威特（8月28日被吞并；傀儡科威特共和国X0615），至解放（1991年2月26—28日）止；萨巴赫政府流亡。', 'enwiki'),
    ('Coalition Provisional Authority', '联盟驻伊拉克临时管理当局', 'military_occupation', 2003, 2004, USA + ';' + UK, IRQ2, 'IRQ', 'Q965174',
     'The occupation of Iraq after the fall of Baghdad (ORHA from April, the CPA under Paul Bremer from May 2003, with the Iraqi Governing Council), until the transfer of authority to the Interim Government (28 June 2004).',
     '巴格达陷落后对伊拉克之占领（4月起为重建与人道援助办公室，2003年5月起为保罗·布雷默领导之临时管理当局，另有伊拉克管理委员会），至向临时政府移交权力（2004年6月28日）止。', 'enwiki;' + UNSC)]
for en, zh, typ, s, e, adm, nat, cc, q, nen, nzh, src in ADM:
    d.add_administration(name_en=en, name_zh=zh, type=typ, start=s, end=e, admin_polity_ids=adm, source=src, start_precision='exact', end_precision='exact',
                         present_day_codes=cc, certainty='probable', note_en=nen, note_zh=nzh, native_polity_id=nat, wikidata=q)

# ------------------------------------------------------------------ 9. relations: none new (P01100 -> P01155, P01155 -> P01349, P01094 -> P01275 kept)

# ------------------------------------------------------------------ 10. flags (§7c strict)
FLG = [(JOR, 1946, '', 'Flag of Jordan.svg', 'official', 'Flag of Jordan', '约旦国旗',
        'Black, white and green with a red chevron and a white seven-pointed star, adopted for Transjordan on 16 April 1928 and kept at independence (enwiki "Flag of Jordan").', '黑白绿三色饰红色三角与白色七角星，1928年4月16日为外约旦采用，独立后沿用（英文维基“约旦国旗”）。'),
       (IRQ1, 1958, 1959, 'Flag of Iraq (1924–1959).svg', 'official', 'Flag of the Kingdom of Iraq', '伊拉克王国国旗',
        'The flag of the kingdom stayed in use until the republic\'s Law 102 of 1959 (enwiki "Flag of Iraq").', '王国国旗沿用至共和国1959年第102号法律（英文维基“伊拉克国旗”）。'),
       (IRQ1, 1959, 1963, 'Flag of Iraq (1959–1963).svg', 'official', 'Flag of the Iraqi Republic (1959)', '伊拉克共和国国旗（1959年）',
        'Black, white and green vertically with a red eight-pointed star and a yellow sun, Law 102 of 1959 (enwiki "Flag of Iraq").', '黑白绿竖三色饰红色八角星与黄色太阳，1959年第102号法律（英文维基“伊拉克国旗”）。'),
       (IRQ1, 1963, 1991, 'Flag of Iraq (1963–1991).svg', 'official', 'Flag of Iraq (1963)', '伊拉克国旗（1963年）',
        'Red, white and black with three green stars, Law 28 of 31 July 1963 (enwiki "Flag of Iraq").', '红白黑三色饰三颗绿星，1963年7月31日第28号法律（英文维基“伊拉克国旗”）。'),
       (IRQ1, 1991, 2003, 'Flag of Iraq (1991–2004).svg', 'official', 'Flag of Iraq (1991)', '伊拉克国旗（1991年）',
        'The takbir added between the stars in January 1991, said to be in Saddam Hussein\'s hand (enwiki "Flag of Iraq").', '1991年1月于星间加入塔克比尔，据称为萨达姆·侯赛因手书（英文维基“伊拉克国旗”）。'),
       (IRQ2, 2004, 2008, 'Flag of Iraq (2004–2008).svg', 'official', 'Flag of Iraq (2004)', '伊拉克国旗（2004年）',
        'The 1991 flag with the takbir in Kufic script, unveiled on 28 July 2004 (enwiki "Flag of Iraq").', '1991年旗之塔克比尔改为库法体，2004年7月28日启用（英文维基“伊拉克国旗”）。'),
       (IRQ2, 2008, '', 'Flag of Iraq.svg', 'official', 'Flag of Iraq', '伊拉克国旗',
        'The stars removed, the takbir in dark green, adopted on 22 January 2008 (enwiki "Flag of Iraq").', '去除星，塔克比尔为深绿色，2008年1月22日通过（英文维基“伊拉克国旗”）。'),
       (IRN, 1980, '', 'Flag of Iran.svg', 'official', 'Flag of the Islamic Republic of Iran', '伊朗伊斯兰共和国国旗',
        'Green, white and red with the emblem and the takbir repeated 22 times, adopted on 29 July 1980; the earlier tricolour stayed in use until then (enwiki "Flag of Iran").', '绿白红三色饰国徽与重复22次之塔克比尔，1980年7月29日通过；此前沿用旧三色旗（英文维基“伊朗国旗”）。')]
for pid, s, e, f, evd, en, zh, nen, nzh in FLG:
    d.add_flag(pid, start=s, end=e, commons_file=f, evidence=evd, source=W, name_en=en, name_zh=zh, certainty='probable', start_precision='exact', end_precision=('exact' if e != '' else ''),
               note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 10b. Cliopatria crosswalk (v0.21, checked 2026-11-18)
CW = [(JOR, 'Kingdom of Jordan', 'same', 'Q810', 'Snapshots 1947–2024 (103.5–103.7 thousand km² with the West Bank 1949–1966; 90.2 from 1967; none for 1958–1959)', '快照1947—2024年（1949—1966年含约旦河西岸10.35万至10.37万平方公里；1967年起9.02万；1958—1959年无）'),
      (IRQ1, 'Iraqi Republic', 'part', 'Q796', 'Snapshots 1960–2005 (434 thousand km²; 1990 with Kuwait, 456.5; none for 1958–1959; the 2004–2005 years belong to P01349)', '快照1960—2005年（43.4万平方公里；1990年含科威特45.65万；1958—1959年无；2004—2005年属P01349）'),
      (IRQ2, 'Iraqi Republic', 'part', 'Q796', 'The 2000–2005 snapshot covers 2004–2005', '2000—2005年快照涵盖2004—2005年'),
      (IRQ2, 'Republic of Iraq', 'part', 'Q796', 'Snapshots 2014–2024 (438.7 thousand km², drawn without the Islamic State\'s territory removed; none for 2006–2013)', '快照2014—2024年（43.87万平方公里，未扣除伊斯兰国所据之地；2006—2013年无）'),
      (IRN, 'Islamic Republic of Iran', 'same', 'Q794', 'Snapshots 1979–2024 (1,624–1,627 thousand km²)', '快照1979—2024年（162.4万至162.7万平方公里）')]
for pid, nm, rel, q, nen, nzh in CW:
    d.set_crosswalk(pid, nm, relation=rel, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11. ratings, rubric v2.1 (prompt rating-v1). Anchors compared: #24 USSR 1946–1964, #26 Republic of Ghana 1993– (typical
#     current state), #6 Western Qin (typical small state), #15 Seventh–Eighth Dynasty of Egypt (collapse); for the region Pahlavi Iran, the Kingdom of Iraq, Türkiye (S212), Syria and Israel (S213).
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
TC = g('C', 'The usual technology of its region and time.', '本地区与时代通行之技术。')
SC = g('C', 'Ordinary for its region and time.', '本地区与时代之一般水平。')
CU = g('C', 'Ordinary output of press, schools and arts.', '报刊、学校与艺术之一般成就。')
RT = {}
RT[JOR] = [CC(g('C', 'Poor farming state living on British subsidies.', '依赖英国补贴之贫穷农业国。'), g('B', 'The Arab Legion, the best Arab army of 1948, held the West Bank.', '阿拉伯军团为1948年最强之阿拉伯军队，守住约旦河西岸。'),
              CU, TC, g('C', 'A small court and British-trained administration.', '小朝廷与英国训练之行政。'), g('C', 'Absorbed half a million refugees.', '收容五十万难民。')),
           CC(g('C', 'Aid-dependent; tourism and phosphates.', '依赖援助；旅游与磷酸盐。'), g('C', 'Lost the West Bank in six days (1967).', '六日内失约旦河西岸（1967年）。'),
              CU, TC, g('C', 'The king\'s personal rule survived plots and coups.', '国王亲政历经密谋与政变而存续。'), SC),
           CC(g('C', 'Remittances and Gulf aid in the oil boom.', '石油繁荣中之侨汇与海湾援助。'), g('C', 'Crushed the fedayeen (1970–1971).', '击溃游击队（1970—1971年）。'), CU, TC,
              g('C', 'Martial law; parliament suspended 1974–1984.', '戒严；1974—1984年议会停开。'), g('C', 'Schools and health spread fast.', '学校与卫生迅速普及。')),
           CC(g('C', 'Debt crisis and IMF reform.', '债务危机与国际货币基金组织改革。'), g('C', 'A small professional army at peace.', '和平中之小型职业军队。'), CU, TC,
              g('B', 'Elections, a national charter and peace with Israel.', '选举、国民宪章与对以色列和约。'), g('B', 'Literacy and health well above the region.', '识字率与卫生远高于本地区。')),
           CC(g('C', 'Free-trade reform; growth on aid and services.', '自由贸易改革；依援助与服务业增长。'), g('C', 'A small professional army at peace.', '和平中之小型职业军队。'), CU, TC,
              g('B', 'A stable monarchy with a capable civil service.', '稳定之君主制与干练之文官。'), g('B', 'High literacy; refugees from Iraq.', '识字率高；接收伊拉克难民。')),
           CC(g('C', 'Slow growth, high debt and unemployment.', '增长缓慢，债务与失业高企。'), g('C', 'Took part in the coalition against the Islamic State.', '参与对伊斯兰国之联军。'), CU, TC,
              g('B', 'A stable monarchy through the Arab Spring.', '历阿拉伯之春而稳定之君主制。'), g('B', 'Services strained by over a million Syrian refugees.', '逾百万叙利亚难民使公共服务吃紧。'))]
RT[IRQ1] = [CC(g('B', 'Oil revenues and the land reform.', '石油收入与土地改革。'), g('C', 'A coup-making army; the Kurdish war from 1961.', '发动政变之军队；1961年起库尔德战争。'),
               g('B', 'Baghdad\'s modern art and poetry.', '巴格达之现代艺术与诗歌。'), TC, g('C', 'One-man rule by Qasim.', '卡西姆一人统治。'), SC),
            CC(g('B', 'Oil and the nationalisations of 1964.', '石油与1964年国有化。'), g('C', 'A coup-making army; the Kurdish war.', '发动政变之军队；库尔德战争。'),
               g('B', 'Baghdad\'s modern art and poetry.', '巴格达之现代艺术与诗歌。'), TC, g('C', 'Coups and military cabinets.', '政变与军人内阁。'), SC),
            CC(g('B', 'Oil nationalised (1972) and the oil boom.', '石油国有化（1972年）与石油繁荣。'), g('B', 'A large, well-armed army.', '庞大而装备精良之军队。'),
               g('B', 'State patronage of art and archaeology.', '国家资助艺术与考古。'), TC, g('B', 'A centralised party state with a growing bureaucracy.', '官僚扩张之集权党国。'),
               g('B', 'The literacy campaign and free health care.', '扫盲运动与免费医疗。')),
            CC(g('C', 'Eight years of war left huge debts.', '八年战争留下巨额债务。'), g('B', 'One of the largest armies; held Iran, lost the Gulf War.', '最庞大军队之一；挡住伊朗，败于海湾战争。'),
               CU, g('C', 'Missiles and chemical weapons; a nuclear programme destroyed (1981).', '导弹与化学武器；核计划被毁（1981年）。'),
               g('B', 'A totalitarian state of great capacity.', '能力极强之极权国家。'), g('D', 'War dead and the Anfal genocide.', '战争死亡与安法尔种族灭绝。')),
            CC(g('D', 'Sanctions wrecked the economy.', '制裁摧毁经济。'), g('D', 'Lost the north; no-fly zones over the rest.', '失北部；其余地区受禁飞区限制。'), CU, TC,
               g('C', 'A repressive state that lost the Kurdish north.', '失去库尔德北部之高压国家。'), g('D', 'Child mortality rose under sanctions.', '制裁下儿童死亡率上升。'))]
RT[IRQ2] = [CC(g('C', 'Oil revenues amid war and corruption.', '战争与腐败中之石油收入。'), g('D', 'Depended on US forces; collapsed at Mosul (2014).', '依赖美军；于摩苏尔崩溃（2014年）。'), CU, TC,
               g('D', 'Sectarian civil war and weak institutions.', '教派内战与薄弱之机构。'), g('D', 'Tens of thousands killed; millions displaced.', '数万人死亡，数百万人流离。')),
            CC(g('D', 'Oil price collapse and war costs.', '油价暴跌与战争开支。'), g('C', 'Retook Mosul with the coalition and militias.', '与联军及民兵收复摩苏尔。'), CU, TC,
               g('D', 'Lost a third of the country to the Islamic State.', '三分之一国土失于伊斯兰国。'), g('D', 'Genocide of the Yazidis; millions displaced.', '雅兹迪种族灭绝；数百万人流离。')),
            CC(g('C', 'Oil-dependent economy with a swollen public payroll.', '依赖石油、公职人员膨胀之经济。'), g('C', 'An army beside autonomous militias.', '与自主民兵并存之军队。'), CU, TC,
               g('C', 'Elected governments with militias and protests.', '民选政府，民兵与抗议并存。'), SC)]
RT[IRN] = [CC(g('C', 'Revolution, sanctions and war.', '革命、制裁与战争。'), g('B', 'Held off Iraq for eight years.', '抵挡伊拉克八年。'), g('B', 'Revolutionary art and a new cinema.', '革命艺术与新电影。'), TC,
              g('B', 'New revolutionary institutions and the Guards.', '新革命机构与革命卫队。'), g('C', 'War losses and mass executions.', '战争损失与大规模处决。')),
           CC(g('B', 'Post-war reconstruction under Rafsanjani.', '拉夫桑贾尼之战后重建。'), g('B', 'Rebuilt forces and missiles.', '重建部队与导弹。'), g('B', 'Iranian cinema won world prizes.', '伊朗电影获世界大奖。'), TC,
              g('B', 'A stable theocratic order.', '稳定之神权秩序。'), g('B', 'Health network and literacy spread.', '卫生网络与识字普及。')),
           CC(g('B', 'Oil, gas and industry; reforms.', '石油、天然气与工业；改革。'), g('B', 'A regional military and missile power.', '区域军事与导弹强国。'), g('B', 'Cinema and literature of world rank.', '世界级之电影与文学。'),
              g('B', 'Nuclear and missile programmes.', '核与导弹计划。'), g('B', 'Elected reformers under the Leader.', '最高领袖下之民选改革派。'), g('B', 'Literacy and life expectancy high.', '识字率与预期寿命高。')),
           CC(g('B', 'Oil boom, then sanctions (2010).', '石油繁荣，继以制裁（2010年）。'), g('B', 'Proxies across the region.', '遍布地区之代理力量。'), g('B', 'Cinema of world rank (an Oscar, 2012).', '世界级电影（2012年获奥斯卡）。'),
              g('B', 'Satellite launch (2009) and enrichment.', '卫星发射（2009年）与铀浓缩。'), g('B', 'Strong institutions despite the 2009 crisis.', '虽有2009年危机，机构仍强。'), SC),
           CC(g('C', 'Sanctions and "maximum pressure".', '制裁与“极限施压”。'), g('B', 'Decisive in Syria and Iraq.', '于叙利亚与伊拉克具决定作用。'), g('B', 'Cinema and literature of world rank.', '世界级之电影与文学。'),
              g('B', 'Missiles, drones and enrichment.', '导弹、无人机与铀浓缩。'), g('B', 'Stable institutions, contested elections.', '机构稳定，选举受争议。'), SC),
           CC(g('C', 'High inflation and a falling rial.', '高通胀与里亚尔贬值。'), g('B', 'Missile strikes on Israel; lost the Twelve-Day War.', '对以色列之导弹打击；败于十二日战争。'), CU,
              g('B', 'Missiles and drones exported.', '出口导弹与无人机。'), g('C', 'Repression of mass uprisings.', '镇压大规模起义。'), g('C', 'Thousands killed in the crackdowns.', '镇压中数千人遇害。')),
           CC(g('D', 'War, blockade and a closed Hormuz.', '战争、封锁与关闭之霍尔木兹。'), g('C', 'Lost its leader; closed the Strait of Hormuz.', '失去领袖；封锁霍尔木兹海峡。'), CU, TC,
              g('C', 'A wartime succession held the regime together.', '战时继承维系政权。'), g('D', 'War damage, shortages and repression.', '战争破坏、短缺与镇压。'))]
RSRC = {JOR: JSRC, IRQ1: ISRC1, IRQ2: ISRC2, IRN: NSRC}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid in GRADED:
    rows = ph_rows(pid)
    assert len(rows) == len(RT[pid]), (pid, len(rows), len(RT[pid]))
    for (sid, s, e), gr in zip(rows, RT[pid]):
        rate(sid, gr, RSRC[pid])
for pid in GRADED:
    if any(r['scope_id'] == pid for r in d.t['ratings']):
        d.delete_rating(pid, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 12. nominal years asserted (standards v1.44, V46)
for pid in GRADED:
    for sp_ in d.spans(pid):
        assert '{' not in sp_['note_en'] + sp_['note_zh'], (pid, sp_['note_en'][:80])
import nominal_labels
for pid in GRADED:
    for sp_ in d.spans(pid):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid):
        raise AssertionError(('ruler outside the spans', pid, r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
