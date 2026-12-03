"""S331 — S3-G15-B9: the modern Horn. The Derg (P01244), the Federal Democratic Republic of Ethiopia (P01305), the State of Eritrea
(P01339), the Republic of Djibouti (P01267), the Somali Republic (P01162), the Somali Democratic Republic (P01224), the Republic of
Somaliland (P01320) and the Federal Republic of Somalia (P01343) re-phased by government type and their ruler lists checked; the deferred
test of the Afar sultanates of the Gulf of Tadjoura (X1425, S325 D5) decided; Somalia's regional administrations recorded (S322 C079, R5 a);
Italian Eritrea, French Somaliland, the French Territory of the Afars and the Issas, the British Military Administrations of Eritrea and
Somalia and the Trust Territory of Somaliland as administrations (W10; S322 C064). Standards v1.62 (R4: a protection treaty ends a state
in the year the protecting power first acted on it; R5: a government that claims only to be a unit of the state it seeks to restore is not
a polity; S217 R3 a: rival governments; S309 D1: prime ministers by the dismissal test pending the Stage 3 close).
Every ruler row checked against the English Wikipedia (the rendered lists named in the sources below) and an independent list:
WorldStatesmen "Ethiopia", "Eritrea", "Djibouti" and "Somalia", read 2026-11-30; office changes after June 2026 checked by web search.
PROPOSED 2026-11-30 (S331). Report notes/sessions/2026-11-30-S331-G15-B9.md. Templates: changes/S330_G15_B8.py, changes/S321_G14_B7.py.

W11 (revised S199): this proposal carries the a outcomes only; a chosen b is written and tested at application.
Decisions (see the report):
  D1 The Derg (1974–1991): 'a' gov.military to the PDRE (September 1987), gov.party.communist 1987–1991; no effective-ruler row for Mengistu
     before February 1977 | 'b' gov.party.communist from the founding of the WPE (September 1984), a phase 1984–1987.
  D2 The FDRE after 1995: 'a' gov.rep.parliamentary (legal opposition parties; the EPRDF and the Prosperity Party dominant) | 'b' gov.party
     1995–2018 (the EPRDF front as a single ruling party, 99.6% of the seats in 2015).
  D3 Eritrea from 1993: 'a' gov.party (the PFDJ the only legal party) | 'b' gov.personalist from 2002 (the National Assembly's last session).
  D4 Djibouti: 'a' gov.rep.presidential 1977–1981 and from 1992, gov.party 1981–1992 (the RPP the only legal party, October 1981 – September
     1992), Barkat Gourad Hamadou as head of government for the one-party years | 'b' gov.party from independence (1977–1992), the three prime
     ministers of 1977–1981 added.
  D5 The Somali Democratic Republic: 'a' gov.military 1969–1976, gov.party.communist 1976–1991 (the SRC revived in 1980 noted) | 'b'
     gov.military again from October 1980 (the SRC re-established by decree), a phase 1980–1988.
  D6 Somaliland: 'a' gov.provisional 1991–1993 (the SNM government), gov.rep.presidential from the Borama charter (1993) | 'b'
     gov.provisional to the first presidential election (2003).
  D7 Somalia's amendments of 30 March 2024: 'a' gov.rep.parliamentary kept (the president appoints the prime minister without the House's
     approval; the House's confidence vote stays) | 'b' a phase from 2024 as an executive presidency: president only (−1 row from 2024).
  D8 The Afar sultanate of Tadjoura (X1425): 'a' added, c. 1810–1875 (the Dardar at Tadjoura to the Egyptian garrison of 1875), tier A |
     'b' added, c. 1810–1884 (the Egyptian garrison read as an occupation of the port only; end at the French protectorate, R4).
  D9 The records: 'a' X1425 re-read for Gobaad and Rahayta `i4`; X1468 Somalia's regional administrations `i1` (R5 a); X1469 the Interim
     Government of Somalia and the rival interim presidencies (1991–2000) `i3` | 'b' see the report.
Run from the repo root:  python changes/S331_G15_B9.py   then  python scripts/validate.py
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'scripts'))
from edit_ops import Data

d = Data('.', session='S331')
DATE = '2026-11-30'
W = 'enwiki'
DRG, FDR, ERI, DJI, SR, SDR, SLD, FRS = 'P01244', 'P01305', 'P01339', 'P01267', 'P01162', 'P01224', 'P01320', 'P01343'
EMP, AUS = 'P00602', 'P00876'
UK, ITA, ITR, FR2E, FR3, VCH, FR4, FR5, EGY, ISR = 'P00859', 'P00870', 'P01120', 'P01008', 'P01033', 'P02099', 'P01115', 'P01157', 'P00924', 'P01133'
TAG = ('S3-G15-B9 (S331): ', 'S3-G15-B9（S331）：')
F, T = 'false', 'true'
CT, PB, DP = 'certain', 'probable', 'disputed'
CA, XA, YR, UN = 'circa', 'exact', '', 'unknown'

# ------------------------------------------------------------------ sources (2026-11-30)
S = dict(
    DRW=('enwiki_ethiopia_g15b9', 'English Wikipedia, "Derg", "People\'s Democratic Republic of Ethiopia", "Government of the Derg", '
         '"Workers\' Party of Ethiopia", "Transitional Government of Ethiopia", "Ethiopia", "List of heads of state of Ethiopia" and "List of heads '
         'of government of Ethiopia" (rendered tables), "Demographics of Ethiopia" (UN table), "Flag of Ethiopia", "2026 Ethiopian general election", '
         '"2026 Ethiopian offensive", "2026 Eritrean incursion into Ethiopia" (built-in browser, through the API, S331)', 'https://en.wikipedia.org/wiki/Derg',
         'The Derg deposed Haile Selassie on 12 September 1974 and renamed itself the Provisional Military Administrative Council three days later; '
         'Aman Andom acting head of state 15 September – 17 November 1974 (killed 23 November), Mengistu acting 17–28 November, Tafari Benti 28 '
         'November 1974 – 3 February 1977, Mengistu 3 February 1977 – 10 September 1987, then President of the PDRE to 21 May 1991, Tesfaye Gebre Kidan '
         'acting to 27 May; "Mengistu did not emerge as the leader of the Derg until after the 3 February 1977 shootout"; monarchy abolished March '
         '1975; WPE founded 1984; the 1987 constitution in force 22 February 1987 after the referendum of 1 February, the PDRE proclaimed 10–12 September '
         '1987; prime ministers Fikre Selassie Wogderess 10 September 1987 – 8 November 1989, Hailu Yimenu (acting) to 26 April 1991, Tesfaye Dinka (acting) '
         'to 28 May 1991 (and to 6 June under the TGE); TGE: Meles Zenawi 28 May 1991 – 21 August 1995, Tamrat Layne 6 June 1991 – 22 August 1995 '
         '(Transitional Period Charter, July 1991); FDRE presidents Negasso Gidada 22 August 1995 – 8 October 2001, Girma Wolde-Giorgis to 7 October 2013, '
         'Mulatu Teshome to 25 October 2018, Sahle-Work Zewde to 7 October 2024, Taye Atske Selassie from 7 October 2024; prime ministers Meles 22 '
         'August 1995 – 20 August 2012, Hailemariam Desalegn to 2 April 2018, Abiy Ahmed from 2 April 2018 (Prosperity Party from December 2019; '
         're-elected 2021 and 2026); general election 1 June 2026 (Prosperity Party 438 seats; no voting in Tigray); the TPLF-led offensive of 23 '
         'September 2026 and the Eritrean deployment into Tigray (29 September – 6 October 2026); Derg area 1,221,900 km² (1987), Ethiopia '
         '1,104,300 km².'),
    WSE=('worldstatesmen_ethiopia_g15b9', 'WorldStatesmen, "Ethiopia" (Ethiopia.html), read 2026-11-30 (S331)', 'https://www.worldstatesmen.org/Ethiopia.html',
         '12 Sep 1974 Ethiopia (from 20 Dec 1974 "Socialist Ethiopia"); 21 Mar 1975 monarchy abolished; Asfa Wossen designated emperor 21 Sep 1974, does '
         'not take office; Chairman of the PMAC Aman Mikael Andom 12 Sep – 23 Nov 1974; First Deputy Chairman Mengistu 23–28 Nov 1974; Chairman Tafari '
         'Benti 28 Nov 1974 – 3 Feb 1977; First Deputy Chairman Mengistu 3–11 Feb 1977; Chairman Mengistu 11 Feb 1977 – 10 Sep 1987 (COPWE 1979, EWP '
         '1984); Presidents Mengistu 10 Sep 1987 – 21 May 1991, Tesfaye Gebre Kidan (acting) 21–27 May 1991; Chairman of the EPRDF Supreme Council '
         'Meles Zenawi 27 May – 23 Jul 1991, President of the Transitional Government 23 Jul 1991 – 22 Aug 1995; Presidents Negasso, Girma, Mulatu, '
         'Sahle-Work (f), Taye (from 7 Oct 2024); prime ministers: post abolished 12 Sep 1974 – 10 Sep 1987, Fikre Selassie 10 Sep 1987 – 8 Nov 1989, '
         'Hailu Yimenu (acting) to 26 Apr 1991, Tesfaye Dinka (acting) to 6 Jun 1991, Tamrat Layne 6 Jun 1991 – 22 Aug 1995, Meles 23 Aug 1995 – 20 Aug '
         '2012, Hailemariam (acting to 21 Sep 2012) to 2 Apr 2018, Abiy from 2 Apr 2018; COPWE Dec 1979 – 12 Sep 1984 and General Secretary of the EWP '
         '12 Sep 1984 – 21 May 1991 Mengistu; 12 Sep 1987 PDRE; 22 Aug 1995 FDRE.'),
    ETX=('ethiopia_independent_g15b9', 'Ethiopia independent sources: Encyclopaedia Britannica, "Socialist Ethiopia (1974–91)" and "Provisional '
         'Military Administrative Council"; Library of Congress Country Studies, Ethiopia, "The 1987 Constitution" (countrystudies.us); news of 2026: '
         'Al Jazeera (21 June 2026), DW and RFI (21–22 June 2026), Xinhua/China Daily, Capital FM and Dawan Africa (5–8 October 2026) (search '
         'extracts, 2026-11-30)', 'https://www.britannica.com/place/Ethiopia/Socialist-Ethiopia-1974-91',
         '"In 1984 the Workers\' Party of Ethiopia was formed, with Mengistu as secretary-general, and in 1987 a new parliament inaugurated the '
         'People\'s Democratic Republic of Ethiopia, with Mengistu as president" (Britannica); the constitution took effect on 22 February 1987 "although '
         'it was not until September that the new government was fully in place and the PMAC formally abolished" (LoC); the House of Peoples\' '
         'Representatives reappointed Abiy Ahmed for a five-year term on 5 October 2026 in the presence of President Taye Atske-Selassie.'),
    ERW=('enwiki_eritrea_g15b9', 'English Wikipedia, "Eritrea", "President of Eritrea" (rendered table), "Provisional Government of Eritrea '
         '(1991–1993)", "Politics of Eritrea", "People\'s Front for Democracy and Justice", "Flag of Eritrea", "Italian Eritrea", "British Military '
         'Administration (Eritrea)" (built-in browser, S331)', 'https://en.wikipedia.org/wiki/Eritrea',
         'Isaias Afwerki Secretary-General of the Provisional Government of Eritrea 24 May 1991 – 24 May 1993, President from 24 May 1993 (EPLF; PFDJ '
         'from February 1994); "a single-party presidential republican totalitarian dictatorship ... The People\'s Front for Democracy and Justice is the '
         'only political party legally permitted"; constitution ratified 1997, not implemented; the National Assembly last met in January 2002; the war '
         'with Ethiopia 1998–2000 and the peace of July 2018; flag adopted 5 December 1995 (first hoisted in its earlier form 24 May 1993); area about '
         '120,000 km²; population "3.5–6.4 million" (2024 estimate).'),
    WSR=('worldstatesmen_eritrea_g15b9', 'WorldStatesmen, "Eritrea" (Eritrea.html), read 2026-11-30 (S331)', 'https://www.worldstatesmen.org/Eritrea.html',
         '15 Nov 1869 Assab bought for the Rubattino company; 5 Jul 1882 Assab taken over by the Italian government; 6 Feb 1885 Massawa (annexed 2 Dec '
         '1885); 1 Jan 1890 Italian colony (Eritrea); 1 Jun 1936 part of Italian East Africa; British invasion from 22 Jan 1941 (Asmara 1 Apr, Massawa 8 '
         'Apr, Assab 11 Jun 1941); 19 May 1941 – 15 Sep 1952 British administration (British Military Administrators, then Chief Administrators; UN '
         'Transitional Administration 19 Feb 1951 – 15 Sep 1952); 15 Sep 1952 federated with Ethiopia; 14 Nov 1962 an integral part of Ethiopia; 24 May '
         '1991 Asmara liberated by the EPLF; 29 May 1991 Provisional Government (de facto independence); 25 Apr 1993 referendum 99.8%; Secretary-general '
         'of the Provisional Government Isaias Afewerki 29 May 1991 – 24 May 1993; President from 24 May 1993 (EPLF; 1994 PFDJ); EWP "1984–1990 only legal '
         'party".'),
    ERX=('eritrea_independent_g15b9', 'Eritrea independent sources: Freedom House, Freedom in the World 2021 and 2024 (Eritrea); Countries at the '
         'Crossroads 2005 and 2007 (refworld.org); International Constitutional Law, Bern (servat.unibe.ch), "Eritrea"; BTI 2024 Country Report '
         '(search extracts, 2026-11-30)', 'https://freedomhouse.org/country/eritrea/freedom-world/2024',
         'The PFDJ, headed by President Isaias Afwerki, "is the sole political party"; an unelected Transitional National Assembly chose Isaias to serve '
         'as president until elections under a new constitution; the constitution ratified on 23 May 1997 has not been implemented; no national election '
         'since 1993.'),
    DJW=('enwiki_djibouti_g15b9', 'English Wikipedia, "Djibouti", "Politics of Djibouti", "President of Djibouti" and "Prime Minister of Djibouti" '
         '(rendered tables), "Djiboutian Civil War", "People\'s Rally for Progress", "2026 Djiboutian presidential election", "Demographics of '
         'Djibouti" (UN table), "French Somaliland", "French Territory of the Afars and the Issas", "Obock", "Tadjoura", "Rahayta", "Flag of Djibouti" '
         '(built-in browser and search extracts, S331)', 'https://en.wikipedia.org/wiki/Djibouti',
         'Independence 27 June 1977; Hassan Gouled Aptidon president 27 June 1977 – 8 May 1999, Ismaïl Omar Guelleh from 8 May 1999 (re-elected 1999, '
         '2005, 2011, 2016, 2021 and 10 April 2026 after the age limit was lifted on 26 October / 2 November 2025); prime ministers Gouled 27 June – 12 July '
         '1977, Ahmed Dini 12 July 1977 – 5 February 1978, Abdallah Mohamed Kamil 5 February – 2 October 1978, Barkat Gourad Hamadou 2 October 1978 – 7 March '
         '2001, Dileita Mohamed Dileita to 1 April 2013, Abdoulkader Kamil Mohamed from 1 April 2013; the RPP (founded 4 March 1979) "the only legal '
         'party from 1981 until 1992"; constitution approved September 1992 with four parties; FRUD insurgency from November 1991, peace 1994, final '
         'accord 12 May 2001; "The president serves as both the head of state and head of government" (amendment of April 2010, term limits removed); '
         'Tadjoura: after the Adoimara defeated the Asahyamara (1810) the port "became the seat of an Afar sultan known as the Dardar" whose "actual '
         'authority did not stretch beyond Lake Assal"; Haji Sharmarke collected tribute from it; treaties of friendship with the sultans of Raheita, '
         'Tadjoura and Gobaad (1862); "Obock remained the only place on the northern coast of the Gulf of Tadjoura with a colonial administrative office" '
         'until the French occupation of Tadjoura in 1927; French Somaliland established 1884, an overseas territory from 27 October 1946, renamed the '
         'French Territory of the Afars and the Issas 5 July 1967; flag first raised 27 June 1977.'),
    WSD=('worldstatesmen_djibouti_g15b9', 'WorldStatesmen, "Djibouti" (Djibouti.html; Gobaad, Tadjoura, Rahayta), read 2026-11-30 (S331)',
         'https://www.worldstatesmen.org/Djibouti.html',
         '11 Mar 1862 Obock bought from the Afar chiefs, unoccupied until 29 Dec 1883 (Obock colony); 24 Jun 1884 protection treaty with the sultan of '
         'Tadjoura; 1 Aug 1884 Obock and Protectorates; 18 Oct 1884 Sagallo ceded; 10 Jan 1885 Rahayta; 20 May 1896 French Somali Coast; Vichy 16 Jun 1940 '
         '– 28 Dec 1942; 27 Oct 1946 overseas territory; 5 Jul 1967 TFAI; 27 Jun 1977 independence; commandants and governors from Lagarde (29 Dec 1883), '
         'high commissioners 3 Jul 1967 – 27 Jun 1977; presidents Gouled 27 Jun 1977 – 8 May 1999 (LPAI/RPI/RPP), Guelleh from 8 May 1999; prime ministers as '
         'enwiki. Tadjoura (Dardar): c.1450 `Asa Kamil … c.1800–1820 Mandaytu bin Hamad, 1821–1859 "Ad\'allom" Muhammad bin Hummad, 1860 – 9 Mar 1862 '
         'Muhammad bin Mandaytu, 1863–1879 Hummad bin Ad\'allom Muhammad, 1880 – 24 Aug 1912 Hummad bin Muhammad …, 26 Oct 2022 – Ali Habib Ahmed; 21 Sep '
         '1884 French protectorate. Gobaad (Debné): "tributary to Awsa"; sultans … – 1801 Arbahim, 1830–1860 Looyta, 1863–1864 Husen, 1864–1902 Hummad '
         'bin Lo\'oytá …; 2 Feb 1885 French protectorate; 1932 abolished. Rahayta (Dardar): c.1600 Gibdi Ahmad … c.1839 Mahammad bin Burhan Saddik, 1862–1863 '
         'Dini bin Mahammad, 1863 – 20 Oct 1884 Burhan said Asa; 15 Nov 1869 Assab sold; 20 Sep 1880 Italian protectorate treaty; 10 Jan 1885 French.'),
    DJX=('djibouti_independent_g15b9', 'Djibouti independent sources: Encyclopaedia Britannica, "Djibouti: Multiparty politics and civil war", '
         '"history of Djibouti" and "Djibouti: Government and society"; University of Central Arkansas, Dynamic Analysis of Dispute Management project, '
         '"Djibouti (1977–present)"; refworld chronology (UNHCR archive); IDEA Democracy Tracker, April 2026; Africanews (18 May 2026), The Star and '
         'People Daily (9 May 2026) (search extracts, 2026-11-30)', 'https://www.britannica.com/place/Djibouti/Multiparty-politics-and-civil-war',
         '"From 1981 until 1992 Djibouti had a single-party system, with the Popular Assembly for Progress ... being the sole legal party"; "Djibouti did '
         'not adopt a constitution until 1992 ... Prior to that the country was governed by nine constitutional articles that had been adopted in 1981" '
         '(Britannica); the National Assembly made the RPP the only legal party on 19 October 1981; the constitution approved by referendum on 4 '
         'September 1992 (UCA); Guelleh re-elected on 10 April 2026 and sworn in on 9 May 2026; Prime Minister Abdoulkader Kamil Mohamed in office in '
         'May 2026.'),
    TDX=('tadjoura_independent_g15b9', 'Tadjoura independent sources: India Office Records, Aden residency papers on the treaty of 1840 with the '
         'Sultan of Tadjoura (Qatar Digital Library, IOR transcription); Flags of the World, "Sultanate of Tadjoura"; Project MUSE, article on the '
         'Egyptian Somali coast (the districts of Tadjura, Berbera, Zeila and Harar attached to the Sudan in 1877); A. Imbert-Vier, "Living the War Far '
         'Away from the Front" (OpenEdition, CFEE); Académie des sciences d\'outre-mer, note on the treaties of September 1884 (search extracts, 2026-11-30)',
         'https://www.qdl.qa/en/archive/81055/vdc_100023282030.0x00000f',
         'A treaty of 1840 between the Aden authorities and "Sultan Mahomed bin Mohummed of Tadjoura": the sultan promised "not to enter into any Treaty '
         'with any European or other Power" and sold the island of Musha (QDL); the Dardar of Tadjoura accepted a British protectorate in 1840 (FOTW); '
         'in 1875 Egyptian troops "tried to get inside the Horn from three ports they had inherited from the Ottoman Empire (Massawa, Tadjoura, Zayla)" '
         '(Imbert-Vier); on Gordon\'s appointment (1877) the Khedive attached "the districts of Tadjura, Berbera, Zeila, and Harar" to the Sudan (MUSE); '
         'the treaties of September 1884 with Lagarde forbade the sultans any agreement with a foreign power.'),
    SOW=('enwiki_somalia_g15b9', 'English Wikipedia, "Somali Republic", "Somali Democratic Republic", "Supreme Revolutionary Council (Somalia)", '
         '"Somali Revolutionary Socialist Party", "List of presidents of Somalia" and "Prime Minister of Somalia" (rendered tables), "Somalia", '
         '"Transitional National Government of Somalia", "Transitional Federal Government of Somalia", "Federal Government of Somalia", '
         '"Constitutional crisis in Somalia", "2026 in Somalia", "Trust Territory of Somaliland", "Islamic Courts Union", "Demographics of Somalia" (UN '
         'table), "Flag of Somalia" (built-in browser, S331)', 'https://en.wikipedia.org/wiki/List_of_presidents_of_Somalia',
         'Presidents: Aden Adde 1 July 1960 – 10 June 1967, Abdirashid Shermarke to 15 October 1969 (assassinated), Mukhtar Mohamed Hussein (acting) to '
         '21 October 1969, Siad Barre 21 October 1969 – 26 January 1991, Ali Mahdi (Interim Government, de facto to 2000), vacant 1997–2000, Abdiqasim '
         'Salad Hassan 27 August 2000 – 14 October 2004, Abdullahi Yusuf Ahmed to 29 December 2008, Aden Madobe (acting) to 31 January 2009, Sharif Sheikh '
         'Ahmed to 20 August 2012, Muse Hassan Abdulle and Mohamed Osman Jawari (acting) to 16 September 2012, Hassan Sheikh Mohamud to 16 February 2017, '
         'Mohamed Abdullahi Mohamed to 23 May 2022, Hassan Sheikh Mohamud from 23 May 2022 ("disputed since 15 May 2026"); prime ministers Egal 1–12 July '
         '1960, Shermarke 12 July 1960 – 14 June 1964, Abdirizak Haji Hussein to 15 July 1967, Egal to 21 October 1969, post abolished to 1 February 1987, '
         'Samatar to 3 September 1990, Hawadle Madar to 24 January 1991, Galaydh 8 October 2000 – 28 October 2001, Hassan Abshir Farah 12 November 2001 – '
         '8 November 2003, Muhammad Abdi Yusuf to 1 November 2004, Ghedi to 29 October 2007, Nur Hassan Hussein 24 November 2007 – 14 February 2009, '
         'Sharmarke to 24 September 2010, Gonjeh (acting) to 1 November 2010, Mohamed Abdullahi Mohamed to 19 June 2011, Abdiweli Gaas to 20 August 2012 '
         '(acting to 17 October 2012), Shirdon to 21 December 2013, Abdiweli Sheikh Ahmed to 24 December 2014, Sharmarke to 1 March 2017, Khaire to 25 July '
         '2020, Gulaid (acting) to 23 September 2020, Roble to 25 June 2022, Hamza Abdi Barre from 25 June 2022; the SRC "ruled Somalia from 1969 to '
         '1976", dissolved itself in July 1976 for the SRSP (the only legal party), re-established by Presidential Decree on 23 October 1980; the '
         'amendments of 30 March 2024 grant "the president authority to appoint the prime minister without requiring parliamentary approval"; "On 15 '
         'May 2026, Mohamud\'s presidential term officially ended with no election agreement".'),
    WSS=('worldstatesmen_somalia_g15b9', 'WorldStatesmen, "Somalia" (Somalia.html; Somaliland, Italian Somaliland), read 2026-11-30 (S331)',
         'https://www.worldstatesmen.org/Somalia.html',
         '20 Mar 1941 – 1 Apr 1950 British administration of Italian Somalia (Chief Political Officers, Chief Administrators Wickham, de Candole, Gamble); '
         '1 Apr 1950 UN trust territory under Italian administration (Administrators Fornari, Martino, Anzilotti, Di Stefano; Prime Minister Abdullahi '
         'Issa 29 Feb 1956 – 1 Jul 1960); 26 Jun 1960 State of Somaliland; 1 Jul 1960 Somali Republic; 21 Oct 1969 Somali Democratic Republic; President of '
         'the SRC Siad Barre 21 Oct 1969 – 1 Jul 1976, President 1 Jul 1976 – 27 Jan 1991, Secretary-general of the SRSP 1 Jul 1976 – 27 Jan 1991; '
         'Presidents Aden Abdullah Osman Dar 1 Jul 1960 – 10 Jun 1967 (provisional to 6 Jul 1961), Shermarke to 15 Oct 1969, Mukhtar (acting) to 21 Oct; '
         'prime ministers 13 Jul 1960 – 14 Jun 1964 Shermarke, Abdirizak (acting to 27 Sep 1964) to 15 Jul 1967, Egal to 1 Nov 1969; 1 Jan 1991 Somalia '
         'collapses; 27 Jul 1992 – 27 Aug 2000 "without a government"; Abdiqasim 27 Aug 2000 (in Arta exile to 14 Oct 2000), Abdullahi Yusuf 14 Oct 2004 '
         '(Nairobi to 13 Jun 2005, Jowhar from 26 Jul 2005, Baidoa from 26 Feb 2006, Mogadishu from 8 Jan 2007), Sharif Sheikh Ahmed of the Islamic Courts '
         '5 Jun – 28 Dec 2006 controlling Mogadishu, Madobe (acting) 29 Dec 2008 – 31 Jan 2009, Sharif 31 Jan 2009 – 20 Aug 2012, Hassan Sheikh 16 Sep 2012 '
         '– 8 Feb 2017, Farmajo 8 Feb 2017 – 23 May 2022, Hassan Sheikh from 23 May 2022; prime ministers with dates to Hamza Abdi Barre from 25 Jun 2022; '
         'Ali Mahdi (interim) 29 Jan 1991 – 4 Apr 1997, the Aidids "interim, in opposition" 1995–1998, the National Salvation Council 1997–2000; '
         'Somaliland: British military governors 16 Mar 1941 – 14 Nov 1948, governors to 25 Jun 1960, Egal 26 Jun – 1 Jul 1960, Presidents Tuur 28 May 1991 – '
         '16 May 1993, Egal to 3 May 2002, Riyale to 27 Jul 2010, Silanyo to 14 Dec 2017, Bihi to 12 Dec 2024, Irro from 12 Dec 2024; Jubaland 1998–2001, '
         'from 2013; Puntland from 1998; Southwestern 2002–2005, from 2014; Galmudug from 2006; Himan & Heeb 2008–2015; Hiiraan-Shabelle from 2016; '
         'Northeastern (Khaatumo) 2012–2017, from 2023; Maakhir 2007–2009.'),
    SOX=('somalia_independent_g15b9', 'Somalia independent sources: globalsecurity.org, "Somalia" (the SRC); UN Political Office for Somalia, '
         '"Timeline of the Somali Constitutional Process 2004–2012" (osesgy.unmissions.org); news of 2026: The Standard (Nairobi), Al Jazeera (19 '
         'November 2026), AllAfrica (6 and 9 November 2026), Ahram Online/AFP (5 November 2026), The Rio Times (5 November 2026), Somali Guardian, Garowe '
         'Online (search extracts, 2026-11-30)', 'https://osesgy.unmissions.org/sites/default/files/old_dnn/Timeline%20of%20the%20Somali%20Constitutional%20Process.pdf',
         'The SRC "installed Siad Barre as its president" (globalsecurity); Transitional Federal Charter adopted August 2004, TFG established September–'
         'October 2004, the Provisional Constitution adopted by the National Constituent Assembly on 1 August 2012, the Federal Government from 20 August '
         '2012 (UNPOS); the Supreme Court ruled on 5 November 2026 that the president\'s term expired on 15 May 2026 and parliament\'s on 14 April 2026 and '
         'ordered elections within 90 days; the president had dismissed the chief justice on 4 November and the federal government rejected the ruling; '
         'Hassan Sheikh Mohamud remains in office.'),
    SLW=('enwiki_somaliland_g15b9', 'English Wikipedia, "Somaliland", "List of presidents of Somaliland" (rendered table), "Politics of Somaliland", '
         '"Somaliland Declaration of Independence", "2001 Somaliland constitutional referendum", "2024 Somaliland presidential election", "Flag of '
         'Somaliland" (built-in browser and search extracts, S331)', 'https://en.wikipedia.org/wiki/Somaliland',
         'Declaration of 18 May 1991 at Burao by the sultans of the northern clans and the SNM; presidents Tuur 28 May 1991 – 16 May 1993, Egal 16 May '
         '1993 – 3 May 2002 (died), Riyale 3 May 2002 – 27 July 2010, Silanyo to 13 December 2017, Bihi to 13 December 2024, Irro from 13 December 2024; the '
         'Borama Conference (1993) set up "an Executive, with a President, Vice President" and a bicameral legislature with the guurti; constitution '
         'approved 31 May 2001 (97.1%); first presidential election 14 April 2003; "On 26 December 2025, Israel became the first and only United Nations '
         'member state to formally recognise Somaliland"; after the Las Anod conflict (from 2022/2023) Somaliland lost much of its east to SSC-Khatumo; '
         'flag adopted 14/15 October 1996; area 177,125 km²; population 6,200,000 (2024 estimate).'),
    SLX=('somaliland_independent_g15b9', 'Somaliland independent sources: Encyclopaedia Britannica, "Somaliland"; "Peace, Education, and Economic '
         'Development in Somaliland" (Project MUSE); African Arguments, "Somaliland at 30" (May 2021); International Crisis Group, "Somaliland: '
         'Democratisation and its Discontents" (Africa Report 66); refworld chronology (UNHCR archive) (search extracts, 2026-11-30)',
         'https://www.britannica.com/place/Somaliland',
         '"In May 1991 they announced that the 1960 federation was no longer valid and declared their region to be an independent state, henceforth to '
         'be known as the Republic of Somaliland" (Britannica); the Third National Congress at Borama (1993) and the charter on which the constitution of '
         '2001 rests (MUSE); "factional rule (1991–1993)" (ICG); Egal elected president on 5 May 1993 (refworld).'),
)
for k, (sid, cit, url, note) in S.items():
    d.add_source(sid, cit, url, DATE, note)
    globals()[k] = sid
X2 = lambda *a: ';'.join(dict.fromkeys(';'.join(a).split(';')))
CLIO = 'cliopatria'

# ------------------------------------------------------------------ vocabulary terms
for tid, en, zh, nen, nzh, g, src in [
        ('title.chairman_of_the_pmac_ethiopia', 'Chairman of the Provisional Military Administrative Council', '临时军事行政委员会主席',
         'Head of the Derg and of the Ethiopian state, 1974–1987', '德尔格与埃塞俄比亚国家首脑，1974—1987年', 'n', X2(DRW, WSE)),
        ('title.president_of_the_transitional_government_ethiopia', 'President of the Transitional Government of Ethiopia', '埃塞俄比亚过渡政府总统',
         'Head of state of Ethiopia under the Transitional Period Charter, 1991–1995', '依《过渡时期宪章》之埃塞俄比亚国家元首，1991—1995年', 'n', X2(DRW, WSE)),
        ('title.secretary_general_of_the_provisional_government_eritrea', 'Secretary-General of the Provisional Government of Eritrea', '厄立特里亚临时政府秘书长',
         'Head of the Provisional Government of Eritrea, 1991–1993', '厄立特里亚临时政府首脑，1991—1993年', 'n', X2(ERW, WSR))]:
    d.add_term('titles', source=src, id=tid, en=en, zh=zh, note_en=nen, note_zh=nzh, gender=g)
PLACES = [('place.tadjoura', 'Tadjoura', '塔朱拉', 'The port on the northern shore of the Gulf of Tadjoura, seat of the Dardar sultans',
           '塔朱拉湾北岸之港，达尔达尔苏丹驻地', 'Tadjoura', '塔朱拉', 'DJI', 'Tadjoura', DJW),
          ('place.jowhar', 'Jowhar', '乔哈尔', 'Seat of the Transitional Federal Government in 2005–2006', '2005—2006年过渡联邦政府驻地',
           'Jowhar', '乔哈尔', 'SOM', 'Jowhar', SOW),
          ('place.baidoa', 'Baidoa', '拜多阿', 'Seat of the Transitional Federal Government and Parliament in 2006–2007', '2006—2007年过渡联邦政府与议会驻地',
           'Baidoa', '拜多阿', 'SOM', 'Baidoa', SOW)]
for pid_, en, zh, nen, nzh, men, mzh, cc, wiki, src in PLACES:
    d.add_term('places', source=src, id=pid_, en=en, zh=zh, note_en=nen, note_zh=nzh, modern_en=men, modern_zh=mzh, country=cc)
    d.request_wikidata('places', pid_, wiki)

SRC = {DRG: X2(W, DRW, WSE, ETX), FDR: X2(W, DRW, WSE, ETX), ERI: X2(W, ERW, WSR, ERX), DJI: X2(W, DJW, WSD, DJX),
       SR: X2(W, SOW, WSS, SOX), SDR: X2(W, SOW, WSS, SOX), SLD: X2(W, SLW, WSS, SLX), FRS: X2(W, SOW, WSS, SOX)}


def P(s, e, en, zh, nen, nzh, short=None, long_=None):
    n = abs(int(e or 2026) - int(s))
    if n < 10:
        nen, nzh = f'Short phase: {short[0]}. ' + nen, f'短阶段：{short[1]}。' + nzh
    if n > 150:
        nen, nzh = f'Long phase: {long_[0]}. ' + nen, f'长阶段：{long_[1]}。' + nzh
    return {'start': str(s), 'end': str(e), 'name_en': en, 'name_zh': zh, 'note_en': nen, 'note_zh': nzh}


# ------------------------------------------------------------------ 1. legacy undated rows cleared (replaced below)
OLD = [DRG, FDR, ERI, DJI, SR, SDR, SLD, FRS]
for pid_ in OLD:
    for r in [x for x in d.t['polity_attributes'] if x['polity_id'] == pid_]:
        d.delete_attribute(pid_, r['attribute'], r['value_id'], r['role'], r['start'], reason='replaced by dated rows over the whole polity, checked in the batch (§7)', source=W)
    d.delete_measure(pid_, reason='legacy polity-level row replaced by per-phase rows (§7b)', source=W)
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 2. new polity (D8 a): the Afar sultanate of Tadjoura
TDSRC = X2(W, DJW, WSD, TDX)
TDJ = d.add_polity(fields=dict(region_id='reg.east_africa', evidence_tier='A', name_en='Sultanate of Tadjoura', name_zh='塔朱拉苏丹国',
                               founder_en='Mandaytu bin Hamad', founder_zh='曼代图·本·哈马德', present_day_codes='DJI'),
    spans=[dict(start=1810, end=1875, start_precision=CA, end_precision=XA, certainty=PB, source=TDSRC, note_en=TAG[0] +
        'The Afar sultanate of the Dardar at the port of Tadjoura on the Gulf of Tadjoura, deferred in S325 (X1425, D5) and tested here (D8 a). '
        'Start c. 1810: after the Adoimara ("white house") Afar defeated the Asahyamara (1810), Tadjoura "became the seat of an Afar sultan known as '
        'the Dardar" (enwiki after Abir), who claimed the northern Adoimara to the borders of Shewa while his "actual authority did not stretch beyond '
        'Lake Assal"; Mandaytu bin Hamad (c. 1800–1820) is the first sultan of the WorldStatesmen list placed there. Traditional (nominal) start: c. 1450 '
        '(`Asa Kamil, the first name of the Dardar list, which is schematic, at thirty-year intervals, before 1800; the coast was under Adal from 1415 to '
        '1559). The sultans made their own treaties: with the Aden authorities (1840, Sultan Muhammad bin Hummad, who sold the island of Musha and '
        'promised to treat with no other power; no act of Britain on it followed, R4) and with France (1862); the Mudaito of Aussa sacked the town (1814) '
        'and Haji Sharmarke of Zeila took tribute from it (1840s–1855), neither choosing its sultan (V1). Ends (D8 a) when the Khedive\'s troops took and '
        'garrisoned Tadjoura (1875) as one of the three ports from which Munzinger marched inland; it was governed as an Egyptian district (attached to '
        'the Sudan in 1877; A0744) until the evacuation of 1884, when the sultan signed the French protection treaty of 24 June / 21 September 1884, '
        'acted on in the same year with the cession of Sagallo (18 October 1884). Nominal end: 1927 (the sultans under the French protectorate until '
        'France occupied Tadjoura in 1927; the Dardar sultanate continues as a traditional office, Ali Habib Ahmed from 2022). Evidence tier A (I4 '
        'v1.24): the treaty of 1840 names the reigning sultan, before the midpoint of the span (1842).',
        note_zh=TAG[1] +
        '塔朱拉湾塔朱拉港达尔达尔之阿法尔苏丹国，S325暂缓（X1425，D5），于此检验（D8 a）。起始约1810年：阿多伊马拉（“白家”）阿法尔人击败阿萨亚马拉（1810年）后，塔朱拉“成为称为达尔达尔之阿法尔苏丹'
        '驻地”（英文维基据阿比尔），其自称统辖北部阿多伊马拉至绍阿边境，而“实际权力不出阿萨勒湖”；曼代图·本·哈马德（约1800—1820年）为WorldStatesmen王表中首位居此之苏丹。传统（名义）起始：约1450年'
        '（WorldStatesmen达尔达尔王表首名阿萨·卡米勒，1800年前之王表系每隔三十年排列之示意，1415—1559年沿岸属阿达勒）。诸苏丹自行订约：与亚丁当局（1840年，苏丹穆罕默德·本·胡迈德售穆沙岛并允不与他国订约；'
        '英国其后未据此行事，R4）及与法国（1862年）；奥萨之穆代托人劫掠该城（1814年），泽拉之哈吉·沙尔马克向其征贡（19世纪40年代至1855年），均未择立其苏丹（V1）。止于（D8 a）赫迪夫军队攻取并驻守塔朱拉'
        '（1875年），以之为蒙青格尔进军内陆之三港之一；此后作为埃及之区（1877年隶苏丹；A0744）治理至1884年撤离，苏丹遂签1884年6月24日／9月21日之法国保护条约，同年以割让萨加洛（1884年10月18日）付诸实行。'
        '名义终止：1927年（诸苏丹处法国保护下至1927年法国占领塔朱拉；达尔达尔苏丹延续为传统职位，2022年起为阿里·哈比卜·艾哈迈德）。证据等级A（I4 v1.24）：1840年条约载在位苏丹之名，早于时段中点（1842年）。')],
    phases=[P(1810, 1840, 'The Dardar at Tadjoura', '达尔达尔居塔朱拉',
              'From the Adoimara victory and the sultan\'s seat at Tadjoura (c. 1810): Mandaytu bin Hamad, the Mudaito sack of the town (1814), Ad\'allom '
              'Muhammad\'s accession (1821), the caravan trade of Shewa and Aussa through the port and the yearly bazaar, until the treaty with Aden (1840).',
              '自阿多伊马拉获胜、苏丹驻于塔朱拉（约1810年）起：曼代图·本·哈马德，穆代托人劫掠该城（1814年），阿达洛姆·穆罕默德即位（1821年），绍阿与奥萨商队经该港贸易及每年之集市，至与亚丁订约（1840年）止。'),
            P(1840, 1875, 'The slave port and the treaties', '奴隶港与诸条约',
              'From the treaty with Aden and the sale of Musha (1840): Harris\'s and Rochet d\'Héricourt\'s missions to Shewa, the slave and ivory trade, Haji '
              'Sharmarke\'s tribute, the French treaty of 1862 and the sale of Obock, Hummad bin Ad\'allom Muhammad, until the Egyptian garrison (1875) (D8 a).',
              '自与亚丁订约并售穆沙岛（1840年）起：哈里斯与罗谢·德里古赴绍阿之使团，奴隶与象牙贸易，哈吉·沙尔马克之贡，1862年法国条约与出售奥博克，胡迈德·本·阿达洛姆·穆罕默德，至埃及驻军（1875年）止（D8 a）。')],
    ratings={}, source=TDSRC, reason_en='X1425 tested (S331 D8 a): the Sultanate of Tadjoura, c. 1810–1875')
NEWP = [TDJ]

# ------------------------------------------------------------------ 3. spans and re-phasing of the eight polities in the data
def SP(pid_, no, s, e, sp, ep, cert, nen, nzh):
    d.set_span(pid_, no, start=s, end=e, start_precision=sp, end_precision=ep, certainty=cert, source=SRC[pid_],
               note_en=TAG[0] + nen, note_zh=TAG[1] + nzh, drop_phases=True)

d.set_polity(DRG, source=SRC[DRG], enwiki='Derg', wikidata='Q828005')
SP(DRG, 1, 1974, 1991, XA, XA, CT,
   'The Derg (Provisional Military Administrative Council) deposed Haile Selassie on 12 September 1974 and ruled as the Provisional Military '
   'Government of Socialist Ethiopia; the monarchy was abolished on 21 March 1975 (Asfa Wossen, designated king, never took office). The stored start '
   'is the takeover itself (no earlier start is claimed). Phases follow the government type (A.3; D1 a): the collective junta of Aman Andom and '
   'Tafari Benti, Mengistu Haile Mariam\'s chairmanship from February 1977 (the Red Terror, the Ogaden War, COPWE in 1979 and the Workers\' Party in '
   '1984 under military rule), and the People\'s Democratic Republic of Ethiopia under the constitution of 22 February 1987, inaugurated on 10–12 '
   'September 1987 with the WPE as the only legal party: later steps of the regime that founded the polity (v1.14). Ends when Mengistu fled (21 May '
   '1991) and the EPRDF took Addis Ababa (28 May 1991); Eritrea had been taken by the EPLF on 24 May. The regime was overthrown, so no later end is '
   'recorded for it.',
   '德尔格（临时军事行政委员会）于1974年9月12日废黜海尔·塞拉西，以社会主义埃塞俄比亚临时军政府之名执政；君主制于1975年3月21日废除（被指定为国王之阿斯法·沃森从未就位）。所存起始即接管本身（未有更早之起始）。'
   '阶段依政体划分（A.3；D1 a）：阿曼·安多姆与塔费里·本蒂之集体军政，1977年2月起门格斯图·海尔·马里亚姆任主席（红色恐怖、欧加登战争、1979年之埃塞俄比亚劳动人民党组织委员会与1984年之工人党，'
   '均在军政之下），以及依1987年2月22日宪法、于1987年9月10—12日成立、以工人党为唯一合法政党之埃塞俄比亚人民民主共和国：均为建立该政体之政权的后续步骤（v1.14）。止于门格斯图出逃（1991年5月21日）'
   '与埃革阵攻克亚的斯亚贝巴（1991年5月28日）；厄人阵已于5月24日取厄立特里亚。政权被推翻，故不另记其后之终止。')

d.set_polity(FDR, source=SRC[FDR], enwiki='Ethiopia', wikidata='Q115')
SP(FDR, 1, 1991, '', XA, '', CT,
   'The EPRDF took Addis Ababa on 28 May 1991 after Mengistu fled: an armed overthrow of the regime, a new polity (as Syria 2024). The stored start '
   'is the capture of the capital (no earlier start is claimed). Phases follow the government type and the heads of government (A.3; D2 a): the '
   'Transitional Government under the Transitional Period Charter (July 1991) with Eritrea\'s secession recognised (1993); the parliamentary federal '
   'republic of the constitution of 1994, in force with the new institutions on 21–22 August 1995, under Meles Zenawi (the war with Eritrea '
   '1998–2000, the disputed election of 2005), Hailemariam Desalegn, and Abiy Ahmed from April 2018 (the Prosperity Party from December 2019); the '
   'Tigray war (November 2020 – the Pretoria agreement of 2 November 2022) and after it the Fano and OLA insurgencies, the election of 1 June 2026 '
   'and the TPLF-led offensive of September 2026 with the Eritrean incursion. The state continues, so no end is recorded.',
   '门格斯图出逃后埃革阵于1991年5月28日攻克亚的斯亚贝巴：政权为武力推翻，为新政体（如2024年之叙利亚）。所存起始即攻克首都（未有更早之起始）。阶段依政体与政府首脑划分（A.3；D2 a）：依《过渡时期宪章》'
   '（1991年7月）之过渡政府，承认厄立特里亚分离（1993年）；依1994年宪法、于1995年8月21—22日新机构成立时施行之议会制联邦共和国，梅莱斯·泽纳维时期（1998—2000年与厄立特里亚之战，2005年有争议之选举）、'
   '海尔马里亚姆·德萨莱尼时期，以及2018年4月起阿比·艾哈迈德时期（2019年12月起繁荣党）；提格雷战争（2020年11月至2022年11月2日比勒陀利亚协议）及其后之法诺与奥罗莫解放军叛乱、2026年6月1日选举、'
   '2026年9月提人阵主导之攻势与厄立特里亚越境。国家延续，故未记终止。')

d.set_polity(ERI, source=SRC[ERI], enwiki='Eritrea', wikidata='Q986')
SP(ERI, 1, 1991, '', XA, '', CT,
   'The EPLF took Asmara on 24 May 1991 and formed the Provisional Government of Eritrea (29 May 1991), de facto independent of Ethiopia with the new '
   'Ethiopian government\'s consent (I1). The stored start is de facto independence; formal independence followed the UN-observed referendum of '
   '23–25 April 1993 on 24 May 1993 (no earlier start is claimed). Phases follow the government type and the wars (A.3; D3 a): the Provisional '
   'Government (1991–1993); the State of Eritrea under Isaias Afwerki with the PFDJ (the EPLF renamed, February 1994) as the only legal party, the '
   'constitution of 1997 never applied; the war with Ethiopia (May 1998 – the Algiers agreement of December 2000); the "no war, no peace" years with '
   'the arrests of September 2001 and the Assembly unconvened after January 2002; and the peace with Ethiopia of July 2018, the Tigray war and the '
   'renewed confrontation of 2025–2026. The state continues, so no end is recorded.',
   '厄人阵于1991年5月24日攻克阿斯马拉，组成厄立特里亚临时政府（1991年5月29日），经埃塞俄比亚新政府同意而事实独立于埃塞俄比亚（I1）。所存起始即事实独立；经联合国监督之1993年4月23—25日公投后于1993年5月24日正式独立'
   '（未有更早之起始）。阶段依政体与战争划分（A.3；D3 a）：临时政府（1991—1993年）；伊萨亚斯·阿费沃尔基治下之厄立特里亚国，以人民民主正义阵线（1994年2月由厄人阵改名）为唯一合法政党，1997年宪法从未施行；'
   '与埃塞俄比亚之战（1998年5月至2000年12月阿尔及尔协议）；“不战不和”时期，2001年9月之逮捕与2002年1月后国民议会不再召开；以及2018年7月与埃塞俄比亚之和平、提格雷战争与2025—2026年之重新对峙。国家延续，故未记终止。')

d.set_polity(DJI, source=SRC[DJI], enwiki='Djibouti', wikidata='Q977')
SP(DJI, 1, 1977, '', XA, '', CT,
   'Independence of the French Territory of the Afars and the Issas as the Republic of Djibouti on 27 June 1977, after the referendum of 8 May 1977. '
   'The stored start is independence itself (no earlier start is claimed). Phases follow the government type (A.3; D4 a): Hassan Gouled Aptidon\'s '
   'presidency under the constitutional laws of 1977; the one-party state of the RPP (the only legal party from 19–24 October 1981) with the nine '
   'constitutional articles of 1981, the Afar FRUD insurgency from November 1991; the constitution approved by referendum on 4 September 1992 with four '
   'parties allowed (fully multiparty from 2002), the civil war to the accords of 1994 and 2001; and Ismaïl Omar Guelleh\'s presidency from 8 May 1999, '
   'the term limits removed in 2010 and the age limit in 2025, re-elected on 10 April 2026. The state continues, so no end is recorded.',
   '法属阿法尔和伊萨领地经1977年5月8日公投，于1977年6月27日以吉布提共和国独立。所存起始即独立本身（未有更早之起始）。阶段依政体划分（A.3；D4 a）：哈桑·古莱德·阿普蒂敦依1977年诸宪法性法律之总统任期；'
   '争取进步人民联盟之一党制国家（1981年10月19—24日起为唯一合法政党），依1981年之九条宪法条款，1991年11月起阿法尔恢复团结与民主阵线叛乱；1992年9月4日公投通过、允许四党之宪法（2002年起完全多党），'
   '内战至1994与2001年之协定；以及1999年5月8日起伊斯梅尔·奥马尔·盖莱之总统任期，2010年取消任期限制，2025年取消年龄限制，2026年4月10日连任。国家延续，故未记终止。')

d.set_polity(SR, source=SRC[SR], enwiki='Somali Republic', wikidata='Q7559152')
SP(SR, 1, 1960, 1969, XA, XA, CT,
   'The union of the State of Somaliland (independent 26 June 1960; five days, too short for I3: X1412) and the Trust Territory of Somaliland under '
   'Italian administration as the Somali Republic on 1 July 1960 (the Act of Union of 31 January 1961, retroactive). The stored start is the union '
   'itself (no earlier start is claimed). A parliamentary republic under the constitution approved by referendum on 20 June 1961 (A.3), with '
   'Presidents Aden Adde and Abdirashid Ali Shermarke beside their prime ministers. Ends with the coup of 21 October 1969 after Shermarke\'s '
   'assassination (15 October), whose Supreme Revolutionary Council founded the Somali Democratic Republic (v1.14). The Somali state lived on in the '
   'Democratic Republic (P01224), so no later end is recorded for it.',
   '索马里兰国（1960年6月26日独立；五日，未满I3：X1412）与意大利管理之索马里兰托管领土于1960年7月1日合并为索马里共和国（1961年1月31日之《联合法》溯及生效）。所存起始即合并本身（未有更早之起始）。'
   '依1961年6月20日公投通过之宪法为议会制共和国（A.3），亚丁·阿卜杜拉与阿卜迪拉希德·阿里·舍马克两任总统与其总理并存。止于舍马克遇刺（10月15日）后1969年10月21日之政变，其最高革命委员会建立索马里民主共和国（v1.14）。'
   '索马里国家以民主共和国（P01224）延续，故不另记其后之终止。')

d.set_polity(SDR, source=SRC[SDR], enwiki='Somali Democratic Republic', wikidata='Q1477220')
SP(SDR, 1, 1969, 1991, XA, XA, CT,
   'Siad Barre\'s Supreme Revolutionary Council seized power on 21 October 1969 and renamed the state the Somali Democratic Republic; it proclaimed '
   'scientific socialism (1970). The stored start is the coup itself (no earlier start is claimed). Phases follow the government type (A.3; D5 a): the '
   'military rule of the SRC; the one-party state of the Somali Revolutionary Socialist Party from July 1976 (the Ogaden War of 1977–1978, the '
   'constitution of 1979; the SRC revived by decree on 23 October 1980 beside the party); and the civil war from the SNM offensive of May 1988 and '
   'the destruction of Hargeisa. Ends with the collapse of the state when Barre fled Mogadishu (26 January 1991). Factional interim governments '
   'followed without a territory beyond parts of the capital (X1469), so no later end is recorded for it.',
   '西亚德·巴雷之最高革命委员会于1969年10月21日夺权，改国号为索马里民主共和国；宣布科学社会主义（1970年）。所存起始即政变本身（未有更早之起始）。阶段依政体划分（A.3；D5 a）：最高革命委员会之军政；'
   '1976年7月起索马里革命社会主义党之一党制国家（1977—1978年欧加登战争，1979年宪法；1980年10月23日以法令于党外恢复最高革命委员会）；以及自1988年5月索马里民族运动之攻势与哈尔格萨被毁起之内战。'
   '止于巴雷逃离摩加迪沙、国家崩溃（1991年1月26日）。其后之派系临时政府所据不出首都部分地区（X1469），故不另记其后之终止。')

d.set_polity(SLD, source=SRC[SLD], enwiki='Somaliland', wikidata='Q34754')
SP(SLD, 1, 1991, '', XA, '', CT,
   'The Burao conference of the northern clans and the SNM declared the restoration of Somaliland\'s independence within the borders of the former '
   'British protectorate on 18 May 1991, after the collapse of the Somali state; unrecognised by any UN member until Israel\'s recognition of 26 '
   'December 2025, it has held and governed its territory since 1991 (I1, I3). Nominal start: 1960 (the State of Somaliland of 26 June – 1 July 1960, '
   'whose independence the republic claims to restore; five days, too short for I3: X1412). Phases follow the government type and the elections '
   '(A.3; D6 a): the SNM government of Tuur (1991–1993); the national charter of the Borama conference (May 1993) with an executive president and '
   'the guurti, Egal\'s presidency, the constitution approved on 31 May 2001 and Riyale\'s succession; the elected presidencies from the first '
   'presidential election of 14 April 2003 (Riyale, Silanyo); and the presidencies of Bihi and Irro from December 2017, with the loss of Las Anod and '
   'the east to SSC-Khatumo (2023) and the Israeli recognition. The state continues, so no end is recorded.',
   '北方诸氏族与索马里民族运动之布劳会议于索马里国家崩溃后，于1991年5月18日宣布在原英国保护地疆界内恢复索马里兰独立；在以色列于2025年12月26日承认之前未获任何联合国会员国承认，惟自1991年起据有并治理其领土（I1、I3）。'
   '名义起始：1960年（1960年6月26日至7月1日之索马里兰国，本共和国自称恢复其独立；五日，未满I3：X1412）。阶段依政体与选举划分（A.3；D6 a）：图尔之索马里民族运动政府（1991—1993年）；'
   '博拉马会议（1993年5月）之《国家宪章》，设行政总统与长老院，埃加勒任总统，2001年5月31日通过宪法与里亚莱继任；2003年4月14日首次总统选举起之民选总统（里亚莱、西拉尼奥）；以及2017年12月起比希与伊罗之总统任期，'
   '拉斯阿诺德与东部失于SSC—哈图莫（2023年）及以色列之承认。国家延续，故未记终止。')

d.set_polity(FRS, source=SRC[FRS], enwiki='Somalia', wikidata='Q1045')
SP(FRS, 1, 2000, '', XA, '', CT,
   'After nine years without a central government, the Arta conference (20 April – 5 May 2000) formed the Transitional National Government, whose '
   'president was elected on 27 August 2000 and held parts of Mogadishu from October 2000 (I3 case note S32: counted from the first government '
   'holding territory). Nominal start: 1960 (the Somali Republic, whose continuity the transitional and federal governments claim; the stored start is '
   'the first government holding territory after 1991). The Transitional Federal Government (formed in Nairobi, October 2004; at Jowhar from July 2005, '
   'Baidoa from February 2006, Mogadishu from January 2007 after the Ethiopian intervention against the Islamic Courts) and the Federal Government '
   'under the provisional constitution of 1 August 2012 (from 20 August 2012) are successive governments of the same re-founded state (v1.9). Phases '
   'follow the government type and the presidencies (A.3; D7 a): provisional to 2012, parliamentary from 2012, the amendments of 30 March 2024 and '
   'the dispute over the president\'s mandate after 15 May 2026 (the Supreme Court\'s ruling of 5 November 2026 rejected by the government). Large '
   'areas held by al-Shabaab, and Somaliland and Puntland, lie outside its control (I1 partly met; R5 a: the member states are units of it, X1468). '
   'The state continues, so no end is recorded.',
   '经九年无中央政府后，阿尔塔会议（2000年4月20日至5月5日）组成过渡全国政府，其总统于2000年8月27日选出，2000年10月起据有摩加迪沙部分地区（S32之I3案例说明：自首个实际控制领土之政府起算）。'
   '名义起始：1960年（索马里共和国，过渡与联邦政府均自称承其连续性；所存起始为1991年后首个控制领土之政府）。过渡联邦政府（2004年10月于内罗毕组成；2005年7月起驻乔哈尔，2006年2月起驻拜多阿，'
   '埃塞俄比亚干预伊斯兰法院后2007年1月起驻摩加迪沙）与依2012年8月1日临时宪法之联邦政府（2012年8月20日起）为同一重建国家之相继政府（v1.9）。阶段依政体与总统任期划分（A.3；D7 a）：至2012年为临时政府，'
   '2012年起为议会制，2024年3月30日修宪及2026年5月15日后关于总统任期之争议（最高法院2026年11月5日之裁决遭政府拒绝）。青年党所据大片地区以及索马里兰与邦特兰均在其控制之外（I1部分满足；R5 a：各联邦成员州为其单位，X1468）。'
   '国家延续，故未记终止。')

PH = {}
PH[DRG] = d.rephase(DRG, [
    P(1974, 1977, 'The collective junta', '集体军政',
      'From the deposition of Haile Selassie (12 September 1974): Aman Andom\'s chairmanship and the Massacre of the Sixty (23 November 1974), Tafari '
      'Benti as chairman with Mengistu and Atnafu Abate as vice-chairmen, the abolition of the monarchy and the land reform (March 1975), the '
      'nationalisations and the zemecha, until the shootout of 3 February 1977.',
      '自废黜海尔·塞拉西（1974年9月12日）起：阿曼·安多姆任主席与“六十人屠杀”（1974年11月23日），塔费里·本蒂任主席、门格斯图与阿特纳富·阿巴特为副主席，废除君主制与土地改革（1975年3月），'
      '国有化与“泽梅恰”运动，至1977年2月3日之枪战止。',
      short=('two and a half years of collective military rule', '两年半之集体军政')),
    P(1977, 1987, 'Mengistu\'s chairmanship', '门格斯图任主席时期',
      'From Mengistu\'s chairmanship (3–11 February 1977): the Red Terror, the Somali invasion of the Ogaden and its defeat with Soviet and Cuban aid '
      '(1977–1978), COPWE (1979), the famine of 1983–1985 and resettlement, the Workers\' Party of Ethiopia (September 1984), the wars in Eritrea and '
      'Tigray, until the People\'s Democratic Republic (1987) (D1 a).',
      '自门格斯图任主席（1977年2月3—11日）起：红色恐怖，索马里入侵欧加登及在苏联与古巴援助下将其击退（1977—1978年），埃塞俄比亚劳动人民党组织委员会（1979年），1983—1985年饥荒与移民，'
      '埃塞俄比亚工人党（1984年9月），厄立特里亚与提格雷之战，至人民民主共和国（1987年）止（D1 a）。'),
    P(1987, 1991, 'The People\'s Democratic Republic', '人民民主共和国',
      'From the constitution of 22 February 1987 and the PDRE inaugurated in September 1987: Mengistu as president and general secretary, the '
      'defeats at Afabet (1988) and in Tigray, the failed coup of May 1989, the WPE\'s renunciation of Marxism–Leninism (March 1990), until Mengistu '
      'fled and the EPRDF took Addis Ababa (May 1991).',
      '自1987年2月22日宪法及1987年9月成立之人民民主共和国起：门格斯图任总统兼总书记，阿法贝特（1988年）与提格雷之败，1989年5月政变未遂，工人党放弃马克思列宁主义（1990年3月），至门格斯图出逃、埃革阵攻克亚的斯亚贝巴（1991年5月）止。',
      short=('four years of the one-party republic before its fall', '覆亡前四年之一党制共和国'))],
    source=SRC[DRG], reason='S331: re-cut by government type (A.3; D1 a)')
PH[FDR] = d.rephase(FDR, [
    P(1991, 1995, 'The Transitional Government', '过渡政府',
      'From the capture of Addis Ababa (28 May 1991): the Transitional Period Charter and the Council of Representatives (July 1991), ethnic regions, '
      'the OLF\'s withdrawal (1992), Eritrea\'s independence (1993), the constitution of December 1994, until the federal institutions took office (21–22 '
      'August 1995).',
      '自攻克亚的斯亚贝巴（1991年5月28日）起：《过渡时期宪章》与代表委员会（1991年7月），民族区域，奥罗莫解放阵线退出（1992年），厄立特里亚独立（1993年），1994年12月宪法，至联邦机构就职（1995年8月21—22日）止。',
      short=('four years of transition to the federal constitution', '向联邦宪法过渡之四年')),
    P(1995, 2012, 'Meles Zenawi\'s federal republic', '梅莱斯·泽纳维之联邦共和国',
      'From the FDRE (22 August 1995): Meles Zenawi as prime minister and the EPRDF\'s dominance, the war with Eritrea (1998–2000), the split in the TPLF '
      '(2001), the disputed election and crackdown of 2005, the intervention in Somalia (2006–2009), the developmental state and the Grand Renaissance '
      'Dam begun (2011), until his death (20 August 2012).',
      '自联邦民主共和国成立（1995年8月22日）起：梅莱斯·泽纳维任总理与埃革阵独大，与厄立特里亚之战（1998—2000年），提人阵分裂（2001年），2005年有争议之选举与镇压，干预索马里（2006—2009年），'
      '发展型国家与复兴大坝动工（2011年），至其卒（2012年8月20日）止。'),
    P(2012, 2018, 'Hailemariam Desalegn', '海尔马里亚姆·德萨莱尼',
      'From Hailemariam Desalegn\'s succession (20 August 2012): the EPRDF\'s 100% of the seats (2015), the Oromo and Amhara protests and the states of '
      'emergency (2016–2018), until his resignation and Abiy Ahmed\'s election (2 April 2018).',
      '自海尔马里亚姆·德萨莱尼继任（2012年8月20日）起：埃革阵囊括全部议席（2015年），奥罗莫与阿姆哈拉抗议及紧急状态（2016—2018年），至其辞职、阿比·艾哈迈德当选（2018年4月2日）止。',
      short=('six years between Meles\'s death and Abiy\'s election', '梅莱斯卒至阿比当选之六年')),
    P(2018, 2020, 'Abiy\'s reforms', '阿比之改革',
      'From Abiy Ahmed\'s election (2 April 2018): the release of prisoners and the return of exiled movements, the peace with Eritrea (July 2018) and '
      'the Nobel Peace Prize (2019), the Prosperity Party in place of the EPRDF (December 2019) without the TPLF, the election postponed (2020), until '
      'the Tigray war (4 November 2020).',
      '自阿比·艾哈迈德当选（2018年4月2日）起：释放囚犯与流亡运动回归，与厄立特里亚和平（2018年7月）与诺贝尔和平奖（2019年），繁荣党取代埃革阵（2019年12月）而提人阵未加入，选举推迟（2020年），至提格雷战争（2020年11月4日）止。',
      short=('two years of reform before the Tigray war', '提格雷战争前两年之改革')),
    P(2020, 2022, 'The Tigray war', '提格雷战争',
      'From the TPLF attack on the Northern Command and the federal offensive (4 November 2020): the Eritrean intervention, the siege and famine of '
      'Tigray, the election of June 2021, the TPLF advance to Debre Birhan (November 2021), until the Pretoria agreement (2 November 2022).',
      '自提人阵袭击北方司令部与联邦攻势（2020年11月4日）起：厄立特里亚干预，提格雷之围困与饥荒，2021年6月选举，提人阵推进至德布雷比尔汉（2021年11月），至比勒陀利亚协议（2022年11月2日）止。',
      short=('the two years of the war in Tigray', '提格雷两年战争')),
    P(2022, '', 'After the Pretoria agreement', '比勒陀利亚协议之后',
      'From the Pretoria agreement (2 November 2022): the interim administration in Tigray, the Fano insurgency in Amhara (from 2023) and the OLA in '
      'Oromia, the memorandum with Somaliland (January 2024), the TPLF\'s deregistration (May 2025), the election of 1 June 2026 and Abiy\'s second '
      'term (5 October 2026), the TPLF-led offensive (23 September 2026) and the Eritrean incursion into Tigray.',
      '自比勒陀利亚协议（2022年11月2日）起：提格雷临时行政，阿姆哈拉之法诺叛乱（2023年起）与奥罗米亚之奥罗莫解放军，与索马里兰之备忘录（2024年1月），提人阵被撤销登记（2025年5月），'
      '2026年6月1日选举与阿比第二任期（2026年10月5日），提人阵主导之攻势（2026年9月23日）与厄立特里亚越境进入提格雷。',
      short=('four years since the Pretoria agreement, with renewed war in 2026', '比勒陀利亚协议以来四年，2026年战事复起'))],
    source=SRC[FDR], reason='S331: re-cut by government type and heads of government (A.3; D2 a)')
PH[ERI] = d.rephase(ERI, [
    P(1991, 1993, 'The Provisional Government', '临时政府',
      'From the liberation of Asmara (24 May 1991) and the Provisional Government (29 May 1991): the EPLF\'s administration, the demobilisation, until '
      'the referendum (23–25 April 1993) and independence (24 May 1993).',
      '自解放阿斯马拉（1991年5月24日）与临时政府成立（1991年5月29日）起：厄人阵之行政，复员，至公投（1993年4月23—25日）与独立（1993年5月24日）止。',
      short=('the two years of de facto independence before the referendum', '公投前两年之事实独立')),
    P(1993, 1998, 'The State of Eritrea', '厄立特里亚国',
      'From independence (24 May 1993): Isaias Afwerki elected president by the National Assembly, the EPLF renamed the PFDJ (February 1994), the '
      'clashes with Yemen over the Hanish Islands (1995) and with Sudan, the constitution ratified (23 May 1997) and the nakfa (November 1997), until '
      'the war with Ethiopia (May 1998).',
      '自独立（1993年5月24日）起：伊萨亚斯·阿费沃尔基由国民议会选为总统，厄人阵改名为人民民主正义阵线（1994年2月），与也门争夺哈尼什群岛之冲突（1995年）及与苏丹之冲突，宪法通过（1997年5月23日）与纳克法（1997年11月），'
      '至与埃塞俄比亚之战（1998年5月）止。',
      short=('five years of the new state before the border war', '边界战争前五年之新国家')),
    P(1998, 2000, 'The war with Ethiopia', '与埃塞俄比亚之战',
      'From the fighting at Badme (6 May 1998): the trench war and the Ethiopian offensive of May 2000, the cessation of hostilities (June 2000), until '
      'the Algiers agreement (12 December 2000).',
      '自巴德梅之战（1998年5月6日）起：堑壕战与2000年5月埃塞俄比亚之攻势，停止敌对（2000年6月），至阿尔及尔协议（2000年12月12日）止。',
      short=('the two years of the border war', '两年边界战争')),
    P(2000, 2018, 'No war, no peace', '不战不和',
      'From the Algiers agreement (December 2000): the arrest of the G-15 and the closure of the private press (September 2001), the Assembly '
      'unconvened after January 2002, indefinite national service and mass emigration, the boundary ruling of 2002 unimplemented, UN sanctions '
      '(2009–2018), until the peace with Ethiopia (July 2018).',
      '自阿尔及尔协议（2000年12月）起：逮捕“十五人集团”并关闭私营报刊（2001年9月），2002年1月后国民议会不再召开，无限期国民服役与大规模出走，2002年边界裁决未执行，联合国制裁（2009—2018年），'
      '至与埃塞俄比亚和平（2018年7月）止。'),
    P(2018, '', 'Peace, the Tigray war and the new confrontation', '和平、提格雷战争与新对峙',
      'From the joint declaration of peace with Ethiopia (9 July 2018): the lifting of sanctions, the intervention in the Tigray war (2020–2022) and the '
      'occupation of border districts, the confrontation with Ethiopia over the Red Sea coast (2025) and the deployment into Tigray of September – '
      'October 2026.',
      '自与埃塞俄比亚之和平联合宣言（2018年7月9日）起：解除制裁，介入提格雷战争（2020—2022年）并占领边境诸区，与埃塞俄比亚就红海海岸之对峙（2025年）及2026年9—10月进入提格雷。',
      short=('eight years since the peace with Ethiopia', '与埃塞俄比亚和平以来八年'))],
    source=SRC[ERI], reason='S331: re-cut by government type and wars (A.3; D3 a)')
PH[DJI] = d.rephase(DJI, [
    P(1977, 1981, 'Gouled\'s first years', '古莱德执政初年',
      'From independence (27 June 1977): Hassan Gouled Aptidon\'s presidency and the Afar prime ministers Ahmed Dini, Abdallah Mohamed Kamil and Barkat '
      'Gourad Hamadou, the French garrison and the Ogaden War on the border, the LPAI merged into the RPP (March 1979), until the one-party law '
      '(October 1981) (D4 a).',
      '自独立（1977年6月27日）起：哈桑·古莱德·阿普蒂敦任总统与阿法尔人总理艾哈迈德·迪尼、阿卜杜拉·穆罕默德·卡米勒及巴尔卡特·古拉德·哈马杜，法国驻军与边境之欧加登战争，争取独立非洲人民联盟并入争取进步人民联盟（1979年3月），'
      '至一党法（1981年10月）止（D4 a）。',
      short=('four years before the one-party law', '一党法前之四年')),
    P(1981, 1992, 'The one-party state', '一党制国家',
      'From the RPP\'s monopoly (October 1981): the nine constitutional articles, Gouled re-elected unopposed (1981, 1987), the founding of IGAD in '
      'Djibouti (1986), the refugees from Ethiopia and Somalia, the FRUD insurgency from November 1991, until the constitution of 4 September 1992 (D4 a).',
      '自争取进步人民联盟垄断（1981年10月）起：九条宪法条款，古莱德无对手连任（1981、1987年），伊加特于吉布提成立（1986年），来自埃塞俄比亚与索马里之难民，1991年11月起恢复团结与民主阵线叛乱，至1992年9月4日宪法止（D4 a）。'),
    P(1992, 1999, 'The constitution of 1992 and the civil war', '1992年宪法与内战',
      'From the constitution of 4 September 1992: the four legal parties and the RPP\'s clean sweep (December 1992), the civil war in the north and the '
      'accord of December 1994 with the FRUD\'s moderate wing, Gouled\'s third term (1993), until Guelleh took office (8 May 1999).',
      '自1992年9月4日宪法起：四个合法政党与争取进步人民联盟囊括全部议席（1992年12月），北方内战与1994年12月与恢复团结与民主阵线温和派之协定，古莱德第三任期（1993年），至盖莱就职（1999年5月8日）止。',
      short=('seven years under the new constitution before Guelleh', '盖莱之前新宪法下之七年')),
    P(1999, '', 'Guelleh\'s presidency', '盖莱之总统任期',
      'From Ismaïl Omar Guelleh\'s inauguration (8 May 1999): the final peace with the FRUD (2001), full multiparty politics (2002), the ports, the '
      'railway to Addis Ababa and the foreign bases, the term limits removed (2010) and the age limit (2025), his sixth term (10 April 2026).',
      '自伊斯梅尔·奥马尔·盖莱就职（1999年5月8日）起：与恢复团结与民主阵线最终和平（2001年），完全多党（2002年），港口、通往亚的斯亚贝巴之铁路与外国基地，取消任期限制（2010年）与年龄限制（2025年），第六任期（2026年4月10日）。')],
    source=SRC[DJI], reason='S331: re-cut by government type (A.3; D4 a)')
PH[SR] = d.rephase(SR, [
    P(1960, 1967, 'Aden Adde\'s republic', '亚丁·阿卜杜拉之共和国',
      'From the union (1 July 1960): Aden Adde as president with Shermarke and then Abdirizak Haji Hussein as prime ministers, the constitution of 1961 '
      'and the northern officers\' revolt (December 1961), the pan-Somali claims and the wars with Ethiopia (1964) and the Shifta war in Kenya, until '
      'Shermarke\'s election as president (10 June 1967).',
      '自合并（1960年7月1日）起：亚丁·阿卜杜拉任总统，舍马克与阿卜迪里扎克·哈吉·侯赛因相继任总理，1961年宪法与北方军官起事（1961年12月），大索马里主张与对埃塞俄比亚之战（1964年）及肯尼亚之希夫塔战争，'
      '至舍马克当选总统（1967年6月10日）止。',
      short=('seven years of the first presidency', '首任总统之七年')),
    P(1967, 1969, 'Shermarke and Egal', '舍马克与埃加勒',
      'From Shermarke\'s presidency and Egal\'s government (June–July 1967): the détente with Ethiopia and Kenya, the election of March 1969 with over '
      'sixty parties, until Shermarke\'s assassination (15 October 1969) and the coup (21 October 1969).',
      '自舍马克任总统与埃加勒组阁（1967年6—7月）起：与埃塞俄比亚及肯尼亚之缓和，1969年3月逾六十党参加之选举，至舍马克遇刺（1969年10月15日）与政变（1969年10月21日）止。',
      short=('two years before the coup', '政变前之两年'))],
    source=SRC[SR], reason='S331: re-cut by presidencies (A.3)')
PH[SDR] = d.rephase(SDR, [
    P(1969, 1976, 'The Supreme Revolutionary Council', '最高革命委员会',
      'From the coup (21 October 1969): scientific socialism (1970), nationalisations, the Latin script for Somali (1972) and the literacy campaigns, the '
      'Soviet treaty (1974), the drought of 1974–1975, until the SRC gave way to the SRSP (1 July 1976) (D5 a).',
      '自政变（1969年10月21日）起：科学社会主义（1970年），国有化，索马里语拉丁字母（1972年）与扫盲运动，对苏条约（1974年），1974—1975年旱灾，至最高革命委员会让位于索马里革命社会主义党（1976年7月1日）止（D5 a）。',
      short=('seven years of military rule by the council', '委员会军政之七年')),
    P(1976, 1988, 'The Somali Revolutionary Socialist Party', '索马里革命社会主义党',
      'From the SRSP\'s founding congress (June–July 1976): the invasion of the Ogaden and its defeat (1977–1978), the break with Moscow and the refugees, '
      'the coup attempt of 1978, the constitution of 1979, the SRC revived (October 1980), the SNM and SSDF insurgencies, until the SNM offensive on '
      'Burao and Hargeisa (May 1988) (D5 a).',
      '自索马里革命社会主义党成立大会（1976年6—7月）起：入侵欧加登及其失败（1977—1978年），与莫斯科决裂与难民，1978年政变未遂，1979年宪法，恢复最高革命委员会（1980年10月），索马里民族运动与索马里救国民主阵线叛乱，'
      '至索马里民族运动攻布劳与哈尔格萨（1988年5月）止（D5 a）。'),
    P(1988, 1991, 'The civil war', '内战',
      'From the SNM offensive (May 1988): the bombing of Hargeisa and the killings of the Isaaq, the peace with Ethiopia (1988), the USC and SPM risings in '
      'the south, the Manifesto (1990), until Barre fled Mogadishu (26 January 1991).',
      '自索马里民族运动之攻势（1988年5月）起：轰炸哈尔格萨与屠杀伊萨克人，与埃塞俄比亚和平（1988年），南方索马里联合大会与索马里爱国运动起事，《宣言》（1990年），至巴雷逃离摩加迪沙（1991年1月26日）止。',
      short=('the three years of civil war that ended the state', '终结国家之三年内战'))],
    source=SRC[SDR], reason='S331: re-cut by government type (A.3; D5 a)')
PH[SLD] = d.rephase(SLD, [
    P(1991, 1993, 'The SNM government', '索马里民族运动政府',
      'From the Burao conference and the declaration of 18 May 1991: Tuur\'s SNM government, the fighting between SNM factions at Burao and Berbera '
      '(1992), the Sheikh conference, until the Borama conference elected Egal (May 1993) (D6 a).',
      '自布劳会议与1991年5月18日宣言起：图尔之索马里民族运动政府，索马里民族运动各派于布劳与柏培拉之战（1992年），谢赫会议，至博拉马会议选举埃加勒（1993年5月）止（D6 a）。',
      short=('two years of factional rule before the Borama charter', '博拉马宪章前两年之派系统治')),
    P(1993, 2003, 'The Borama charter and Egal', '博拉马宪章与埃加勒',
      'From the national charter of Borama (May 1993): Egal\'s presidency with the guurti and the clan-allocated House, the civil wars of 1994–1996, Egal\'s '
      're-election at Hargeisa (1997), the constitution approved on 31 May 2001 with three parties, Egal\'s death and Riyale\'s succession (3 May 2002), '
      'until the first presidential election (14 April 2003) (D6 a).',
      '自博拉马《国家宪章》（1993年5月）起：埃加勒任总统，设长老院与按氏族分配之众议院，1994—1996年内战，埃加勒于哈尔格萨连任（1997年），2001年5月31日通过三党制宪法，埃加勒卒与里亚莱继任（2002年5月3日），'
      '至首次总统选举（2003年4月14日）止（D6 a）。'),
    P(2003, 2017, 'The elected presidencies of Riyale and Silanyo', '里亚莱与西拉尼奥之民选总统任期',
      'From the presidential election of 14 April 2003: Riyale\'s narrow victory, the parliamentary election of 2005, the delayed election and Silanyo\'s '
      'victory (2010), Berbera port and the agreements with Ethiopia and the UAE, until Bihi took office (13 December 2017).',
      '自2003年4月14日总统选举起：里亚莱险胜，2005年议会选举，推迟之选举与西拉尼奥获胜（2010年），柏培拉港及与埃塞俄比亚及阿联酋之协定，至比希就职（2017年12月13日）止。'),
    P(2017, '', 'Bihi, Irro and the first recognition', '比希、伊罗与首次承认',
      'From Bihi\'s inauguration (13 December 2017): the parliamentary election of 2021, the Las Anod conflict and the loss of the east to SSC-Khatumo '
      '(2023), the memorandum with Ethiopia (January 2024), Irro\'s election (November 2024), the Israeli recognition (26 December 2025) and the '
      'exchange of ambassadors (2026).',
      '自比希就职（2017年12月13日）起：2021年议会选举，拉斯阿诺德冲突与东部失于SSC—哈图莫（2023年），与埃塞俄比亚之备忘录（2024年1月），伊罗当选（2024年11月），以色列承认（2025年12月26日）与互派大使（2026年）。',
      short=('nine years of the present presidencies', '现任诸总统之九年'))],
    source=SRC[SLD], reason='S331: re-cut by government type and elections (A.3; D6 a)')
PH[FRS] = d.rephase(FRS, [
    P(2000, 2004, 'The Transitional National Government', '过渡全国政府',
      'From the Arta conference and Abdiqasim Salad Hassan\'s election (August 2000): the TNG in parts of Mogadishu, the rival SRRC at Baidoa (2001), the '
      'Eldoret and Mbagathi talks (from 2002), until the TFG was formed in Nairobi (October 2004).',
      '自阿尔塔会议与阿卜迪卡西姆·萨拉德·哈桑当选（2000年8月）起：过渡全国政府据摩加迪沙部分地区，拜多阿之对立“索马里和解与重建委员会”（2001年），埃尔多雷特与姆巴加西谈判（2002年起），至过渡联邦政府于内罗毕组成（2004年10月）止。',
      short=('the four years of the first transitional government', '首届过渡政府之四年')),
    P(2004, 2006, 'The TFG at Jowhar and Baidoa', '驻乔哈尔与拜多阿之过渡联邦政府',
      'From Abdullahi Yusuf\'s election (14 October 2004): the Transitional Federal Charter, the government in Nairobi until June 2005, at Jowhar and '
      'then Baidoa (February 2006), the Islamic Courts\' capture of Mogadishu (June 2006), until the Ethiopian intervention (December 2006).',
      '自阿卜杜拉希·优素福当选（2004年10月14日）起：《过渡联邦宪章》，政府居内罗毕至2005年6月，后驻乔哈尔、再驻拜多阿（2006年2月），伊斯兰法院攻占摩加迪沙（2006年6月），至埃塞俄比亚干预（2006年12月）止。',
      short=('two years of the transitional government outside the capital', '过渡政府居首都之外之两年')),
    P(2006, 2009, 'The Ethiopian intervention', '埃塞俄比亚干预',
      'From the Ethiopian offensive against the Islamic Courts (December 2006): the TFG in Mogadishu (January 2007), AMISOM (March 2007), the '
      'insurgency of al-Shabaab and the Islamic Courts\' remnant, the Djibouti agreement with the ARS (2008), Yusuf\'s resignation (December 2008), until '
      'the Ethiopian withdrawal and Sharif\'s election (January 2009).',
      '自埃塞俄比亚对伊斯兰法院之攻势（2006年12月）起：过渡联邦政府入摩加迪沙（2007年1月），非盟驻索马里特派团（2007年3月），青年党与伊斯兰法院残部之叛乱，与“索马里再解放联盟”之吉布提协议（2008年），优素福辞职（2008年12月），'
      '至埃塞俄比亚撤军与谢里夫当选（2009年1月）止。',
      short=('two years of the Ethiopian intervention', '埃塞俄比亚干预之两年')),
    P(2009, 2012, 'Sharif\'s transitional government', '谢里夫之过渡政府',
      'From Sharif Sheikh Ahmed\'s election at Djibouti (31 January 2009): the expanded parliament, al-Shabaab\'s hold on most of the south, the famine of '
      '2011, the AMISOM offensive and al-Shabaab\'s withdrawal from Mogadishu (August 2011), the Kampala accord and the road map, until the provisional '
      'constitution and the Federal Government (August 2012).',
      '自谢里夫·谢赫·艾哈迈德于吉布提当选（2009年1月31日）起：扩大之议会，青年党据南方大部，2011年饥荒，非盟特派团之攻势与青年党撤出摩加迪沙（2011年8月），坎帕拉协议与路线图，至临时宪法与联邦政府（2012年8月）止。',
      short=('three years before the provisional constitution', '临时宪法前之三年')),
    P(2012, 2017, 'The Federal Government', '联邦政府',
      'From the provisional constitution and the Federal Parliament (August 2012): Hassan Sheikh Mohamud elected by parliament (10 September 2012) with '
      'three prime ministers, the federal member states formed (Jubaland 2013, South West 2014, Galmudug 2015, Hirshabelle 2016), the indirect election of '
      '2016–2017, until Farmajo took office (February 2017).',
      '自临时宪法与联邦议会（2012年8月）起：哈桑·谢赫·马哈茂德由议会选出（2012年9月10日）并历三任总理，组建联邦成员州（朱巴兰2013年、西南州2014年、加尔穆杜格2015年、希尔谢贝利2016年），2016—2017年间接选举，'
      '至法马约就职（2017年2月）止。',
      short=('the first federal presidency', '首个联邦总统任期')),
    P(2017, 2022, 'Farmajo\'s presidency', '法马约之总统任期',
      'From Mohamed Abdullahi Mohamed\'s inauguration (February 2017): Khaire and Roble as prime ministers, the conflicts with Puntland and Jubaland, the '
      'mandate extension and the clashes in Mogadishu (April 2021), the delayed indirect election, until Hassan Sheikh Mohamud\'s return (23 May 2022).',
      '自穆罕默德·阿卜杜拉希·穆罕默德就职（2017年2月）起：海尔与罗布莱任总理，与邦特兰及朱巴兰之冲突，任期延长与摩加迪沙冲突（2021年4月），推迟之间接选举，至哈桑·谢赫·马哈茂德复任（2022年5月23日）止。',
      short=('five years of the second federal presidency', '第二个联邦总统任期之五年')),
    P(2022, '', 'Hassan Sheikh\'s second presidency', '哈桑·谢赫之第二任期',
      'From Hassan Sheikh Mohamud\'s return (23 May 2022): Hamza Abdi Barre\'s government, the central offensive against al-Shabaab (2022–2023) and the '
      'Shabelle reverses (2025), the amendments of 30 March 2024 and the break with Puntland and Jubaland, the end of the House\'s mandate (14 April 2026) '
      'and of the president\'s (15 May 2026) without an election, the fighting in Mogadishu and Baidoa, and the Supreme Court\'s ruling of 5 November 2026 '
      '(D7 a).',
      '自哈桑·谢赫·马哈茂德复任（2022年5月23日）起：哈姆扎·阿卜迪·巴雷政府，对青年党之中部攻势（2022—2023年）与谢贝利之挫败（2025年），2024年3月30日修宪及与邦特兰、朱巴兰决裂，众议院任期（2026年4月14日）与总统任期'
      '（2026年5月15日）届满而未选举，摩加迪沙与拜多阿之战斗，以及最高法院2026年11月5日之裁决（D7 a）。',
      short=('four years of the present presidency and its disputed extension', '现任总统任期及其有争议之延长四年'))],
    source=SRC[FRS], reason='S331: re-cut by government type and presidencies (A.3; D7 a)')
SRC[TDJ] = TDSRC

# ------------------------------------------------------------------ 4. RULERS: legacy rows checked; rows added (a source on every row)
N_SET = N_ADD = N_DEL = 0
def chk(pid_, rid, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role=None, acting=F, **f):
    global N_SET
    r_ = next(x for x in d.t['rulers'] if x['ruler_id'] == rid)
    assert r_['polity_id'] == pid_, (rid, pid_)
    if role:
        f['role'] = role
    d.set_ruler(rid, source=SRC[pid_], start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_acting=acting, certainty=cert, title_id=title,
                note_en=nen, note_zh=nzh, **f)
    N_SET += 1
def add(pid_, en, zh, s, e, cert, nen, nzh, title, sp=XA, ep=XA, role='head_of_state', acting=F, **f):
    global N_ADD
    d.add_ruler(pid_, source=SRC[pid_], role=role, title_id=title, name_en=en, name_zh=zh, start=str(s), end=str(e), start_precision=sp,
                end_precision=ep, is_acting=acting, certainty=cert, note_en=nen, note_zh=nzh, **f)
    N_ADD += 1
PRES, PM, SUL = 'title.president', 'title.prime_minister', 'title.sultan'
HG, PL = 'head_of_government', 'party_leader'

# --- the Derg: enwiki's rendered lists against WorldStatesmen; the junta chief (A.3 military), then party leader, head of state and government
PMAC = 'title.chairman_of_the_pmac_ethiopia'
chk(DRG, 'R022180', 1974, 1974, CT, 'Lieutenant general; Chairman of the PMAC and acting head of state from the takeover (12 September; the council so named on 15 '
    'September 1974) to 23 November 1974, when he was killed; Mengistu, first deputy chairman, acted for eleven days (23–28 November) and is not entered',
    '中将；自接管（9月12日；委员会于1974年9月15日定名）起任临时军事行政委员会主席兼代理国家元首，至1974年11月23日被杀；第一副主席门格斯图代理十一日（11月23—28日），不录', PMAC)
chk(DRG, 'R022181', 1974, 1977, CT, 'Brigadier general; Chairman of the PMAC and head of state 28 November 1974 – 3 February 1977, killed in the shootout at the Grand '
    'Palace; the vice-chairmen Mengistu and Atnafu Abate held much of the power, but enwiki: "Mengistu did not emerge as the leader of the Derg until after the 3 '
    'February 1977 shootout", so no effective-ruler row (D1 a)', '准将；临时军事行政委员会主席兼国家元首，1974年11月28日—1977年2月3日，死于大皇宫枪战；副主席门格斯图与阿特纳富·阿巴特握有大权，'
    '惟英文维基称“门格斯图直至1977年2月3日枪战后方成为德尔格领袖”，故不另列实际领导人（D1 a）', PMAC)
chk(DRG, 'R022182', 1977, 1987, CT, 'Lieutenant colonel; first deputy chairman acting from 3 February, Chairman of the PMAC 11 February 1977 – 10 September 1987 (the '
    'council dissolved into the PDRE); chairman of COPWE from December 1979 and General Secretary of the WPE from 12 September 1984 under military rule, so no '
    'party-leader row before the PDRE (A.3 military; D1 a)', '中校；自2月3日以第一副主席代理，1977年2月11日—1987年9月10日任临时军事行政委员会主席（委员会并入人民民主共和国）；1979年12月起任埃塞俄比亚劳动人民党组织委员会主席，'
    '1984年9月12日起任工人党总书记，均在军政之下，故人民民主共和国之前不列党领导人（A.3军政；D1 a）', PMAC)
chk(DRG, 'R022735', 1987, 1991, CT, 'General Secretary of the Workers\' Party of Ethiopia (from 12 September 1984), entered from the PDRE (10 September 1987), when the '
    'WPE became the only legal party under the constitution, to his flight (21 May 1991); the party renounced Marxism–Leninism on 10 March 1990',
    '埃塞俄比亚工人党总书记（1984年9月12日起），自人民民主共和国成立（1987年9月10日）、工人党依宪法成为唯一合法政党时录入，至其出逃（1991年5月21日）；该党于1990年3月10日放弃马克思列宁主义',
    'title.general_secretary_of_wpe', role=PL)
chk(DRG, 'R022736', 1987, 1991, CT, 'President of the PDRE elected by the National Shengo, 10 September 1987 – 21 May 1991, when he fled to Zimbabwe; Tesfaye Gebre '
    'Kidan, acting for six days (21–27 May 1991), is not entered', '人民民主共和国总统，由全国议会选出，1987年9月10日—1991年5月21日出逃津巴布韦；代理六日（1991年5月21—27日）之特斯法耶·格布雷·基丹不录', PRES)
OPE = ('WPE; head of government of the one-party state (A.3)', '工人党；一党制国家之政府首脑（A.3）')
add(DRG, 'Fikre Selassie Wogderess', '菲克雷·塞拉西·沃格德雷斯', 1987, 1989, CT, OPE[0] + '; 10 September 1987 – 8 November 1989, dismissed',
    OPE[1] + '；1987年9月10日—1989年11月8日，被免职', PM, role=HG)
add(DRG, 'Hailu Yimenu', '海卢·伊梅努', 1989, 1991, CT, OPE[0] + '; acting prime minister 8 November 1989 – 26 April 1991', OPE[1] + '；代理总理，1989年11月8日—1991年4月26日',
    PM, role=HG, acting=T)
add(DRG, 'Tesfaye Dinka', '特斯法耶·丁卡', 1991, 1991, CT, OPE[0] + '; acting prime minister 26 April 1991 to the fall of the regime (28 May 1991; enwiki 32 days to then); he '
    'stayed acting under the Transitional Government to 6 June (nine days, not entered there)', OPE[1] + '；代理总理，1991年4月26日至政权覆亡（1991年5月28日；英文维基计至此32日）；'
    '过渡政府下续代理至6月6日（九日，于彼不录）', PM, role=HG, acting=T)

# --- the FDRE: enwiki's rendered lists against WorldStatesmen; head of state and government (provisional and parliamentary, A.3)
chk(FDR, 'R022918', 1991, 1995, CT, 'TPLF (EPRDF); chairman of the EPRDF Supreme Council exercising state authority from 28 May 1991 (WorldStatesmen 27 May), President of '
    'the Transitional Government 23 July 1991 – 22 August 1995 (gov.provisional: head of the provisional government, A.3)', '提格雷人民解放阵线（埃革阵）；1991年5月28日（WorldStatesmen作27日）起任行使国家权力之埃革阵最高委员会主席，'
    '1991年7月23日—1995年8月22日任过渡政府总统（临时政府：临时政府首脑，A.3）', 'title.president_of_the_transitional_government_ethiopia')
chk(FDR, 'R022919', 1991, 1995, CT, 'ANDM (EPRDF); prime minister of the Transitional Government 6 June 1991 (acting to 29 July) – 22 August 1995; entered as for the '
    'transitional prime ministers of Madagascar (S330); Tesfaye Dinka\'s nine days before him are not entered', '阿姆哈拉民族民主运动（埃革阵）；过渡政府总理，1991年6月6日（至7月29日为代理）—1995年8月22日；'
    '比照马达加斯加之过渡期总理录入（S330）；其前特斯法耶·丁卡之九日不录', PM, role=HG)
PRL = ('head of state of the parliamentary federal republic (A.3), elected by both houses', '议会制联邦共和国之国家元首（A.3），由两院选出')
chk(FDR, 'R022920', 1995, 2001, CT, 'OPDO (EPRDF), independent from 2001; ' + PRL[0] + ', 22 August 1995 – 8 October 2001', '奥罗莫人民民主组织（埃革阵），2001年起无党派；' + PRL[1] +
    '，1995年8月22日—2001年10月8日', PRES)
chk(FDR, 'R022922', 2001, 2013, CT, 'Independent; ' + PRL[0] + ', 8 October 2001 – 7 October 2013 (re-elected 2007)', '无党派；' + PRL[1] + '，2001年10月8日—2013年10月7日（2007年连任）', PRES)
chk(FDR, 'R022924', 2013, 2018, CT, 'OPDO (EPRDF); ' + PRL[0] + ', 7 October 2013 – 25 October 2018 (resigned)', '奥罗莫人民民主组织（埃革阵）；' + PRL[1] + '，2013年10月7日—2018年10月25日（辞职）', PRES)
chk(FDR, 'R022925', 2018, 2024, CT, 'Independent; ' + PRL[0] + ', 25 October 2018 – 7 October 2024, the first woman in the office', '无党派；' + PRL[1] + '，2018年10月25日—2024年10月7日，首位女性担任此职', PRES)
chk(FDR, 'R022927', 2024, '', CT, 'Independent; ' + PRL[0] + ', from 7 October 2024; he opened the seventh House on 5 October 2026', '无党派；' + PRL[1] + '，2024年10月7日起；2026年10月5日主持第七届人民代表院开幕', PRES, ep=YR)
PRG = ('prime minister responsible to the House of Peoples\' Representatives (parliamentary, A.3)', '对人民代表院负责之总理（议会制，A.3）')
chk(FDR, 'R022921', 1995, 2012, CT, 'TPLF (EPRDF); ' + PRG[0] + ', 23 August 1995 (WorldStatesmen; enwiki 22 August) – 20 August 2012, died in office', '提格雷人民解放阵线（埃革阵）；' + PRG[1] +
    '，1995年8月23日（WorldStatesmen；英文维基作22日）—2012年8月20日，卒于任上', PM, role=HG)
chk(FDR, 'R022923', 2012, 2018, CT, 'SEPDM (EPRDF); ' + PRG[0] + ', 20 August 2012 (acting to 21 September) – 2 April 2018 (resigned 15 February)', '南方各族人民民主运动（埃革阵）；' + PRG[1] +
    '，2012年8月20日（至9月21日为代理）—2018年4月2日（2月15日辞职）', PM, role=HG)
chk(FDR, 'R022926', 2018, '', CT, 'ODP (EPRDF), Prosperity Party from December 2019; ' + PRG[0] + ', from 2 April 2018; re-appointed after the elections of 2021 and of 1 June 2026 '
    '(sworn in for a new five-year term on 5 October 2026)', '奥罗莫民主党（埃革阵），2019年12月起繁荣党；' + PRG[1] + '，2018年4月2日起；2021年与2026年6月1日选举后续任（2026年10月5日宣誓开始新五年任期）',
    PM, role=HG, ep=YR)

# --- Eritrea: enwiki against WorldStatesmen; the single party (A.3): the president leads the PFDJ and the government, so no separate rows
chk(ERI, 'R023305', 1991, 1993, CT, 'EPLF; Secretary-General of the Provisional Government of Eritrea 24 May 1991 (WorldStatesmen 29 May) – 24 May 1993 (gov.provisional, A.3); '
    'President from independence (next row)', '厄立特里亚人民解放阵线；厄立特里亚临时政府秘书长，1991年5月24日（WorldStatesmen作29日）—1993年5月24日（临时政府，A.3）；独立后任总统（见下行）',
    'title.secretary_general_of_the_provisional_government_eritrea')
add(ERI, 'Isaias Afwerki', '伊萨亚斯·阿费沃尔基', 1993, '', CT, 'EPLF, PFDJ (chairman) from 16 February 1994; President from 24 May 1993, elected by the National Assembly, '
    'head of state and government; as chairman of the only legal party he is also its leader, so no separate party-leader or head-of-government row (A.3; D3 a)',
    '厄立特里亚人民解放阵线，1994年2月16日起人民民主正义阵线（主席）；1993年5月24日起任总统，由国民议会选出，兼国家元首与政府首脑；作为唯一合法政党之主席亦为其领导人，故不另列党领导人或政府首脑（A.3；D3 a）',
    PRES, ep=YR)

# --- Djibouti: enwiki against WorldStatesmen; presidential (president only) and one-party (+ head of government) by A.3 (D4 a)
chk(DJI, 'R022436', 1977, 1999, CT, 'LPAI, RPP from March 1979 (its president); president 27 June 1977 – 8 May 1999 (re-elected 1981, 1987, 1993), head of the government; as '
    'president of the only legal party 1981–1992 he is also the party leader, so no separate row (A.3); the prime ministers of 1977–1981 and 1992–1999 are not entered '
    '(presidential), Barkat Gourad Hamadou is entered for the one-party years', '争取独立非洲人民联盟，1979年3月起争取进步人民联盟（任主席）；1977年6月27日—1999年5月8日任总统（1981、1987、1993年连任），领导政府；'
    '1981—1992年为唯一合法政党之主席亦为党领导人，故不另列（A.3）；1977—1981年与1992—1999年之总理不录（总统制），巴尔卡特·古拉德·哈马杜于一党制年间录入', PRES)
chk(DJI, 'R022437', 1999, '', CT, 'RPP (UMP); president from 8 May 1999, re-elected 2005, 2011, 2016, 2021 and 10 April 2026 (sworn in 9 May 2026); the prime ministers Dileita '
    'and Abdoulkader Kamil Mohamed (from 1 April 2013) are not entered (presidential: "The president serves as both the head of state and head of government")',
    '争取进步人民联盟（总统多数派联盟）；1999年5月8日起任总统，2005、2011、2016、2021年及2026年4月10日连任（2026年5月9日宣誓）；总理迪莱塔与阿卜杜勒卡迪尔·卡米勒·穆罕默德（2013年4月1日起）不录'
    '（总统制：“总统兼任国家元首与政府首脑”）', PRES, ep=YR)
add(DJI, 'Barkat Gourad Hamadou', '巴尔卡特·古拉德·哈马杜', 1981, 1992, CT, 'RPI, RPP from 1979; prime minister 2 October 1978 – 7 March 2001, entered as head of '
    'government for the one-party years only (October 1981 – September 1992; A.3; D4 a)', '人民争取独立联盟，1979年起争取进步人民联盟；1978年10月2日—2001年3月7日任总理，仅于一党制年间'
    '（1981年10月—1992年9月）作为政府首脑录入（A.3；D4 a）', PM, sp=YR, ep=YR, role=HG)

# --- the Somali Republic: enwiki against WorldStatesmen; head of state and government (parliamentary, A.3)
chk(SR, 'R021449', 1960, 1967, CT, 'SYL; president 1 July 1960 (provisional to 6 July 1961) – 10 June 1967; Egal\'s eleven days as prime minister (1–12 July 1960) are not entered',
    '索马里青年联盟；1960年7月1日（至1961年7月6日为临时）—1967年6月10日任总统；埃加勒任总理之十一日（1960年7月1—12日）不录', PRES, alt_name_en='Aden Abdullah Osman Daar', alt_name_zh='亚丁·阿卜杜拉·奥斯曼·达尔')
chk(SR, 'R021451', 1967, 1969, CT, 'SYL; president 10 June 1967 – 15 October 1969, assassinated at Las Anod; Mukhtar Mohamed Hussein, acting for six days, is not entered',
    '索马里青年联盟；1967年6月10日—1969年10月15日任总统，于拉斯阿诺德遇刺；代理六日之穆赫塔尔·穆罕默德·侯赛因不录', PRES, name_en='Abdirashid Ali Shermarke')
chk(SR, 'R021448', 1960, 1964, CT, 'SYL; prime minister 12 July 1960 (WorldStatesmen 13 July) – 14 June 1964', '索马里青年联盟；1960年7月12日（WorldStatesmen作13日）—1964年6月14日任总理', PM)
chk(SR, 'R021450', 1964, 1967, CT, 'SYL; prime minister 14 June 1964 (acting to 27 September) – 15 July 1967', '索马里青年联盟；1964年6月14日（至9月27日为代理）—1967年7月15日任总理', PM)
chk(SR, 'R021452', 1967, 1969, CT, 'SYL; prime minister 15 July 1967 to the coup of 21 October 1969 (WorldStatesmen 1 November)', '索马里青年联盟；1967年7月15日至1969年10月21日政变（WorldStatesmen作11月1日）任总理', PM)

# --- the Somali Democratic Republic: enwiki against WorldStatesmen; junta chief (A.3 military), then party leader, head of state and government (D5 a)
chk(SDR, 'R022003', 1969, 1976, CT, 'Major general; head of the Supreme Revolutionary Council ("President of the SRC", WorldStatesmen) and head of state 21 October 1969 – 1 July '
    '1976, when the SRC dissolved itself into the SRSP (A.3 military)', '少将；最高革命委员会首脑（WorldStatesmen作“最高革命委员会主席”）兼国家元首，1969年10月21日—1976年7月1日，委员会解散并入索马里革命社会主义党（A.3军政）',
    'title.chairman_of_the_supreme_revolutionary_council', alt_name_en='Mohamed Siad Barre', alt_name_zh='穆罕默德·西亚德·巴雷')
chk(SDR, 'R022004', 1976, 1991, CT, 'President 1 July 1976 – 26 January 1991 (WorldStatesmen 27 January), elected under the constitution of 1979 (1980, 1986); the revived SRC '
    '(October 1980) was headed by him beside the party (D5 a)', '1976年7月1日—1991年1月26日（WorldStatesmen作27日）任总统，依1979年宪法当选（1980、1986年）；1980年10月恢复之最高革命委员会由其于党外领导（D5 a）',
    PRES, alt_name_en='Mohamed Siad Barre', alt_name_zh='穆罕默德·西亚德·巴雷')
chk(SDR, 'R022005', 1976, 1991, CT, 'Secretary-General of the Somali Revolutionary Socialist Party, the only legal party, from its founding congress (26 June – 1 July 1976) to his '
    'flight (26 January 1991)', '索马里革命社会主义党（唯一合法政党）总书记，自成立大会（1976年6月26日—7月1日）至其出逃（1991年1月26日）', 'title.general_secretary_of_srsp', role=PL,
    alt_name_en='Mohamed Siad Barre', alt_name_zh='穆罕默德·西亚德·巴雷')
OPS = ('SRSP; head of government of the one-party state (A.3); the post had been abolished in 1969', '索马里革命社会主义党；一党制国家之政府首脑（A.3）；该职1969年废除')
add(SDR, 'Mohammad Ali Samatar', '穆罕默德·阿里·萨马塔尔', 1987, 1990, CT, 'Lieutenant general; ' + OPS[0] + '; prime minister 1 February 1987 – 3 September 1990',
    '中将；' + OPS[1] + '；1987年2月1日—1990年9月3日任总理', PM, role=HG)
add(SDR, 'Muhammad Hawadle Madar', '穆罕默德·哈瓦德勒·马达尔', 1990, 1991, CT, OPS[0] + '; prime minister 3 September 1990 – 24 January 1991; Umar Arteh Ghalib, appointed two '
    'days before Barre fled, is not entered (X1469)', OPS[1] + '；1990年9月3日—1991年1月24日任总理；巴雷出逃前两日任命之奥马尔·阿尔泰·加利卜不录（X1469）', PM, role=HG)

# --- Somaliland: enwiki against WorldStatesmen; the president heads state and government (A.3; D6 a)
chk(SLD, 'R023153', 1991, 1993, CT, 'SNM; president 28 May 1991 – 16 May 1993, head of the SNM government (gov.provisional, A.3)', '索马里民族运动；1991年5月28日—1993年5月16日任总统，索马里民族运动政府首脑（临时政府，A.3）',
    PRES, name_en='Abdirahman Ahmed Ali Tuur')
chk(SLD, 'R023154', 1993, 2002, CT, 'Independent, UDUB from 2001; president elected by the Borama conference, 16 May 1993 (elected 5 May) – 3 May 2002, died in office; re-elected '
    'by the Hargeisa conference (1997)', '无党派，2001年起联合人民民主党；由博拉马会议选为总统，1993年5月16日（5月5日当选）—2002年5月3日，卒于任上；1997年哈尔格萨会议连选', PRES)
chk(SLD, 'R023155', 2002, 2010, CT, 'UDUB; vice-president, president from Egal\'s death (3 May 2002), elected 14 April 2003, to 27 July 2010', '联合人民民主党；副总统，自埃加勒卒（2002年5月3日）起任总统，'
    '2003年4月14日当选，至2010年7月27日', PRES)
chk(SLD, 'R023156', 2010, 2017, CT, 'Kulmiye; president 27 July 2010 – 13 December 2017 (WorldStatesmen 14 December)', '团结党；2010年7月27日—2017年12月13日（WorldStatesmen作14日）任总统', PRES,
    alt_name_en='Silanyo', alt_name_zh='西拉尼奥')
chk(SLD, 'R023157', 2017, 2024, CT, 'Kulmiye; president 13 December 2017 – 12 December 2024 (enwiki 13 December)', '团结党；2017年12月13日—2024年12月12日（英文维基作13日）任总统', PRES)
chk(SLD, 'R023158', 2024, '', CT, 'Waddani; elected 13 November 2024, president from 12 December 2024 (enwiki 13 December)', '瓦达尼党；2024年11月13日当选，2024年12月12日（英文维基作13日）起任总统', PRES,
    ep=YR, alt_name_en='Irro', alt_name_zh='伊罗')

# --- the Federal Republic of Somalia: enwiki against WorldStatesmen; transitional presidents and prime ministers (provisional, as S330), then parliamentary (A.3)
TRP = ('transitional prime minister (gov.provisional, A.3; entered as for Madagascar, S330)', '过渡期总理（临时政府，A.3；比照马达加斯加录入，S330）')
chk(FRS, 'R023372', 2000, 2004, CT, 'Independent; President of the TNG elected at Arta on 27 August 2000, in Mogadishu from 14 October 2000, to 14 October 2004 (head of the '
    'provisional government, A.3)', '无党派；2000年8月27日于阿尔塔当选过渡全国政府总统，2000年10月14日起驻摩加迪沙，至2004年10月14日（临时政府首脑，A.3）', PRES)
chk(FRS, 'R023371', 2000, 2001, CT, TRP[0] + '; 8 October 2000 – 28 October 2001 (no-confidence vote); Osman Jama Ali\'s fifteen days are not entered', TRP[1] +
    '；2000年10月8日—2001年10月28日（不信任投票）；奥斯曼·贾马·阿里之十五日不录', PM, role=HG)
chk(FRS, 'R023373', 2001, 2003, CT, TRP[0] + '; 12 November 2001 – 8 November 2003 (WorldStatesmen 8 December)', TRP[1] + '；2001年11月12日—2003年11月8日（WorldStatesmen作12月8日）', PM, role=HG)
chk(FRS, 'R023374', 2003, 2004, CT, TRP[0] + '; 8 November 2003 (WorldStatesmen 8 December) – 1 November 2004 (WorldStatesmen 23 December)', TRP[1] +
    '；2003年11月8日（WorldStatesmen作12月8日）—2004年11月1日（WorldStatesmen作12月23日）', PM, role=HG)
chk(FRS, 'R023390', 2004, 2008, CT, 'SSDF, former president of Puntland; President of the TFG 14 October 2004 – 29 December 2008 (resigned); in Nairobi to June 2005, at Jowhar, '
    'Baidoa (February 2006) and Mogadishu (January 2007)', '索马里救国民主阵线，前邦特兰总统；2004年10月14日—2008年12月29日任过渡联邦政府总统（辞职）；居内罗毕至2005年6月，后驻乔哈尔、拜多阿（2006年2月）与摩加迪沙（2007年1月）', PRES)
chk(FRS, 'R023389', 2004, 2007, CT, TRP[0] + '; 1 November 2004 (WorldStatesmen 23 December) – 29 October 2007 (resigned); Salim Aliyow Ibrow\'s 26 days are not entered', TRP[1] +
    '；2004年11月1日（WorldStatesmen作12月23日）—2007年10月29日（辞职）；萨利姆·阿利约·伊布罗之26日不录', PM, role=HG)
chk(FRS, 'R023391', 2007, 2009, CT, TRP[0] + '; 24 November 2007 – 14 February 2009', TRP[1] + '；2007年11月24日—2009年2月14日', PM, role=HG, alt_name_en='Nur Adde', alt_name_zh='努尔·阿德')
chk(FRS, 'R023392', 2008, 2009, CT, 'Speaker of the Transitional Federal Parliament; acting president 29 December 2008 – 31 January 2009 (33 days)', '过渡联邦议会议长；代理总统，2008年12月29日—2009年1月31日（33日）',
    PRES, acting=T)
chk(FRS, 'R023394', 2009, 2012, CT, 'ARS; President of the TFG elected at Djibouti 31 January 2009 to 20 August 2012; earlier chairman of the Islamic Courts (X1411)',
    '索马里再解放联盟；2009年1月31日于吉布提当选过渡联邦政府总统，至2012年8月20日；此前为伊斯兰法院主席（X1411）', PRES)
chk(FRS, 'R023393', 2009, 2010, CT, TRP[0] + '; 14 February 2009 – 24 September 2010 (resigned)', TRP[1] + '；2009年2月14日—2010年9月24日（辞职）', PM, role=HG, name_en='Omar Abdirashid Ali Sharmarke')
chk(FRS, 'R023395', 2010, 2010, CT, TRP[0] + '; acting 24 September – 1 November 2010 (38 days)', TRP[1] + '；代理，2010年9月24日—11月1日（38日）', PM, role=HG, acting=T,
    name_en='Abdiwahid Elmi Gonjeh')
chk(FRS, 'R023396', 2010, 2011, CT, TRP[0] + '; 1 November 2010 – 19 June 2011 (resigned under the Kampala accord)', TRP[1] + '；2010年11月1日—2011年6月19日（依坎帕拉协议辞职）', PM, role=HG,
    name_en='Mohamed Abdullahi Mohamed', alt_name_en='Farmajo', alt_name_zh='法马约')
chk(FRS, 'R023397', 2011, 2012, CT, TRP[0] + '; 19 June 2011 (acting to 28 June) to the end of the TFG (20 August 2012), then acting prime minister of the Federal Government to '
    '17 October 2012', TRP[1] + '；2011年6月19日（至6月28日为代理）至过渡联邦政府结束（2012年8月20日），此后任联邦政府代理总理至2012年10月17日', PM, role=HG, alt_name_en='Abdiweli Gaas', alt_name_zh='阿卜迪韦利·加斯')
PFR = ('prime minister responsible to the House of the People (parliamentary, A.3; D7 a)', '对人民院负责之总理（议会制，A.3；D7 a）')
PFH = ('head of state elected by the Federal Parliament (parliamentary, A.3)', '由联邦议会选出之国家元首（议会制，A.3）')
chk(FRS, 'R023483', 2012, 2017, CT, 'PDP; ' + PFH[0] + ', 16 September 2012 – 16 February 2017 (WorldStatesmen 8 February, the election); the acting presidents of August–September '
    '2012 (Muse Hassan Abdulle, Mohamed Osman Jawari) served under a month and are not entered', '和平与发展党；' + PFH[1] + '，2012年9月16日—2017年2月16日（WorldStatesmen作2月8日，即选举日）；'
    '2012年8—9月之代理总统（穆塞·哈桑·阿卜杜勒、穆罕默德·奥斯曼·贾瓦里）任期不足一月，不录', PRES)
chk(FRS, 'R023482', 2012, 2013, CT, PFR[0] + '; 17 October 2012 – 21 December 2013 (no-confidence vote)', PFR[1] + '；2012年10月17日—2013年12月21日（不信任投票）', PM, role=HG)
chk(FRS, 'R023484', 2013, 2014, CT, PFR[0] + '; 21 December 2013 – 24 December 2014 (no-confidence vote)', PFR[1] + '；2013年12月21日—2014年12月24日（不信任投票）', PM, role=HG)
chk(FRS, 'R023485', 2014, 2017, CT, PFR[0] + '; 24 December 2014 – 1 March 2017 (second time)', PFR[1] + '；2014年12月24日—2017年3月1日（第二次）', PM, role=HG, name_en='Omar Abdirashid Ali Sharmarke')
chk(FRS, 'R023487', 2017, 2022, CT, 'TPP; ' + PFH[0] + ', 16 February 2017 (elected 8 February) – 23 May 2022; his mandate, extended in April 2021, was disputed until the indirect '
    'election of 2022', '塔约党；' + PFH[1] + '，2017年2月16日（2月8日当选）—2022年5月23日；其任期于2021年4月延长，争议至2022年间接选举', PRES, name_en='Mohamed Abdullahi Mohamed', alt_name_en='Farmajo', alt_name_zh='法马约')
chk(FRS, 'R023486', 2017, 2020, CT, PFR[0] + '; 1 March 2017 – 25 July 2020 (no-confidence vote)', PFR[1] + '；2017年3月1日—2020年7月25日（不信任投票）', PM, role=HG)
chk(FRS, 'R023488', 2020, 2020, CT, PFR[0] + '; acting 25 July – 23 September 2020 (60 days)', PFR[1] + '；代理，2020年7月25日—9月23日（60日）', PM, role=HG, acting=T)
chk(FRS, 'R023489', 2020, 2022, CT, PFR[0] + '; 23 September 2020 (WorldStatesmen 27 September) – 25 June 2022; the president\'s suspension of him (27 December 2021 – 10 January '
    '2022) was not recognised', PFR[1] + '；2020年9月23日（WorldStatesmen作27日）—2022年6月25日；总统对其之停职（2021年12月27日—2022年1月10日）未被承认', PM, role=HG)
chk(FRS, 'R023490', 2022, '', DP, 'UPD; ' + PFH[0] + ', from 23 May 2022 (second time); the amendments of 30 March 2024 let him appoint the prime minister without the House\'s '
    'approval and extended the terms to five years; his four-year term ended on 15 May 2026 without an election and the opposition no longer recognises him; the '
    'Supreme Court ruled on 5 November 2026 that the extension was unlawful and ordered elections within 90 days, which the government rejected; he remains in office '
    '(disputed from 15 May 2026; no rival president holds office)', '联合进步党；' + PFH[1] + '，2022年5月23日起（第二次）；2024年3月30日修宪使其可不经众议院批准任命总理并将任期延为五年；其四年任期于2026年5月15日届满而未选举，'
    '反对派不再承认之；最高法院于2026年11月5日裁定延长违法并令90日内选举，政府拒绝；其仍在任（2026年5月15日起有争议；无对立总统在任）', PRES, ep=YR)
chk(FRS, 'R023491', 2022, '', CT, 'UPD; ' + PFR[0] + ', from 25 June 2022; from 30 March 2024 appointed by the president without the House\'s approval (D7 a: the confidence vote stays)',
    '联合进步党；' + PFR[1] + '，2022年6月25日起；2024年3月30日起总理由总统任命，无须众议院批准（D7 a：信任投票仍存）', PM, role=HG, ep=YR)

# --- Tadjoura: WorldStatesmen ("Tadjoura", Dardar) against enwiki and the Aden treaty of 1840 (D8 a)
add(TDJ, 'Mandaytu bin Hamad', '曼代图·本·哈马德', 1810, 1820, DP, 'Sultan (Dardar); WorldStatesmen c. 1800–1820, cut to the start of the span (the sultan\'s seat at Tadjoura from '
    'about 1810)', '苏丹（达尔达尔）；WorldStatesmen作约1800—1820年，截至本时段之起始（约1810年起苏丹驻塔朱拉）', SUL, sp=CA, ep=CA, role='monarch')
add(TDJ, 'Muhammad bin Hummad', '穆罕默德·本·胡迈德', 1821, 1859, PB, 'Sultan (Dardar), called Ad\'allom ("the black"), 1821–1859 (WorldStatesmen); the "Sultan Mahomed bin Mohummed '
    'of Tadjoura" of the treaty of 1840 with the Aden authorities (QDL)', '苏丹（达尔达尔），号阿达洛姆（“黑者”），1821—1859年（WorldStatesmen）；即1840年与亚丁当局订约之“塔朱拉苏丹穆罕默德·本·穆罕默德”（QDL）',
    SUL, sp=YR, ep=YR, role='monarch', alt_name_en='Ad\'allom Muhammad', alt_name_zh='阿达洛姆·穆罕默德')
add(TDJ, 'Muhammad bin Mandaytu', '穆罕默德·本·曼代图', 1860, 1862, PB, 'Sultan (Dardar), 1860 – 9 March 1862 (WorldStatesmen), two days before the French treaty of 11 March 1862',
    '苏丹（达尔达尔），1860年—1862年3月9日（WorldStatesmen），在1862年3月11日法国条约前两日', SUL, sp=YR, ep=XA, role='monarch')
add(TDJ, 'Hummad bin Muhammad', '胡迈德·本·穆罕默德', 1863, 1875, PB, 'Sultan (Dardar), son of Ad\'allom Muhammad, 1863–1879 (WorldStatesmen), cut at the Egyptian garrison (1875; '
    'D8 a); his successor Hummad bin Muhammad (1880–1912) signed the French treaty of 1884', '苏丹（达尔达尔），阿达洛姆·穆罕默德之子，1863—1879年（WorldStatesmen），截至埃及驻军（1875年；D8 a）；'
    '其继任者胡迈德·本·穆罕默德（1880—1912年）签1884年法国条约', SUL, sp=YR, ep=YR, role='monarch', alt_name_en='Hummad bin Ad\'allom Muhammad', alt_name_zh='胡迈德·本·阿达洛姆·穆罕默德')

# ------------------------------------------------------------------ 5. attributes (§7): dated rows
def A(pid_, attr, val, role, s, e, nen, nzh, cert=PB, primary=None, sp=YR, ep=YR):
    if primary is None:
        primary = T if not any(x['polity_id'] == pid_ and x['attribute'] == attr and x['is_primary'] == T for x in d.t['polity_attributes']) else F
    d.add_attribute(pid_, attr, val, role, start=str(s), end=str(e), start_precision=sp, end_precision=ep, is_primary=primary, certainty=cert,
                    note_en=nen, note_zh=nzh, source=SRC[pid_])
SPANS = {DRG: (1974, 1991, XA, XA), FDR: (1991, '', XA, ''), ERI: (1991, '', XA, ''), DJI: (1977, '', XA, ''), SR: (1960, 1969, XA, XA),
         SDR: (1969, 1991, XA, XA), SLD: (1991, '', XA, ''), FRS: (2000, '', XA, ''), TDJ: (1810, 1875, CA, XA)}
def AS(pid_, attr, val, role, nen, nzh, cert=PB):
    s, e, sp, ep = SPANS[pid_]
    A(pid_, attr, val, role, s, e, nen, nzh, cert=cert, sp=sp, ep=ep)
# Ethiopia
for pid_ in (DRG, FDR):
    AS(pid_, 'language', 'lang.amharic', 'official', 'Amharic, the language of the state (the federal working language from 1995)', '阿姆哈拉语，国家语言（1995年起为联邦工作语言）', CT)
    AS(pid_, 'language', 'lang.oromo', 'major', 'Afaan Oromo, the largest mother tongue (33.8% in 2007); an additional federal working language from 2020',
       '奥罗莫语，最大之母语（2007年占33.8%）；2020年起增为联邦工作语言', PB)
    AS(pid_, 'ethnic_group', 'eth.oromo', 'major', 'Oromo (34.4%, census of 2007)', '奥罗莫人（34.4%，2007年人口普查）', PB)
    AS(pid_, 'ethnic_group', 'eth.amhara', 'major', 'Amhara (27%, census of 2007)', '阿姆哈拉人（27%，2007年人口普查）', PB)
    AS(pid_, 'ethnic_group', 'eth.somali', 'small', 'Somali (6.2%, census of 2007)', '索马里人（6.2%，2007年人口普查）', PB)
    AS(pid_, 'ethnic_group', 'eth.tigrinya', 'small', 'Tigrayans (6.1%, census of 2007); the TPLF led the EPRDF to 2018', '提格雷人（6.1%，2007年人口普查）；提人阵至2018年领导埃革阵', PB)
    AS(pid_, 'religion', 'rel.oriental_orthodoxy', 'major', 'The Ethiopian Orthodox Tewahedo Church (43.5% in 2007), disestablished in 1974', '埃塞俄比亚正教会（2007年占43.5%），1974年失去国教地位', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'major', 'Sunni Muslims (33.9% in 2007)', '逊尼派穆斯林（2007年占33.9%）', PB)
    AS(pid_, 'religion', 'rel.protestantism', 'minor', 'The P\'ent\'ay churches and the Mekane Yesus (18.6% in 2007)', '五旬节派诸教会与梅卡内·耶苏斯教会（2007年占18.6%）', PB)
    AS(pid_, 'capital', 'place.addis_ababa', 'seat', 'Addis Ababa', '亚的斯亚贝巴', CT)
A(DRG, 'government_type', 'gov.military', '', 1974, 1987, 'The Provisional Military Administrative Council (Derg) ruling as an institution, Marxist–Leninist from 1975 '
  '(D1 a)', '临时军事行政委员会（德尔格）作为机构执政，1975年起奉行马克思列宁主义（D1 a）', cert=CT, sp=XA)
A(DRG, 'government_type', 'gov.party.communist', '', 1987, 1991, 'The People\'s Democratic Republic with the Workers\' Party of Ethiopia as the only legal party (constitution '
  'of 1987)', '人民民主共和国，以埃塞俄比亚工人党为唯一合法政党（1987年宪法）', cert=CT, ep=XA)
A(FDR, 'government_type', 'gov.provisional', '', 1991, 1995, 'The Transitional Government under the Transitional Period Charter (July 1991)', '依《过渡时期宪章》（1991年7月）之过渡政府',
  cert=CT, sp=XA)
A(FDR, 'government_type', 'gov.rep.parliamentary', '', 1995, '', 'A parliamentary federal republic: the prime minister answers to the House of Peoples\' Representatives, '
  'the president is elected by both houses; the EPRDF (to 2019) and the Prosperity Party dominant with legal opposition parties (D2 a)', '议会制联邦共和国：总理对人民代表院负责，总统由两院选出；'
  '埃革阵（至2019年）与繁荣党居主导，另有合法反对党（D2 a）', cert=PB)
# Eritrea
AS(ERI, 'language', 'lang.tigrinya', 'official', 'Tigrinya, a working language of the state and the largest mother tongue', '提格雷尼亚语，国家工作语言及最大之母语', PB)
AS(ERI, 'language', 'lang.arabic', 'official', 'Arabic, a working language of the state', '阿拉伯语，国家工作语言', PB)
AS(ERI, 'language', 'lang.english', 'official', 'English, a working language of government and higher education', '英语，政府与高等教育之工作语言', PB)
AS(ERI, 'ethnic_group', 'eth.tigrinya', 'majority', 'Tigrinya (about 55%), with the Tigre about 30% and seven smaller nationalities', '提格雷尼亚人（约55%），提格雷人约30%，另有七个较小民族', PB)
AS(ERI, 'religion', 'rel.oriental_orthodoxy', 'major', 'The Eritrean Orthodox Tewahedo Church, one of four recognised denominations (estimates vary: Christians and Muslims about '
   'half each)', '厄立特里亚正教会，四个获承认教派之一（估计不一：基督徒与穆斯林约各半）', PB)
AS(ERI, 'religion', 'rel.sunni_islam', 'major', 'Sunni Muslims (about half the population)', '逊尼派穆斯林（约占人口之半）', PB)
AS(ERI, 'capital', 'place.asmara', 'seat', 'Asmara', '阿斯马拉', CT)
A(ERI, 'government_type', 'gov.provisional', '', 1991, 1993, 'The Provisional Government of the EPLF', '厄人阵之临时政府', cert=CT, sp=XA)
A(ERI, 'government_type', 'gov.party', '', 1993, '', 'A single-party state: the EPLF, renamed the PFDJ (February 1994), the only legal party; the constitution of 1997 never '
  'applied (D3 a)', '一党制国家：厄人阵（1994年2月改名人民民主正义阵线）为唯一合法政党；1997年宪法从未施行（D3 a）', cert=CT)
# Djibouti
AS(DJI, 'language', 'lang.french', 'official', 'French, official', '法语，官方语言', CT)
AS(DJI, 'language', 'lang.arabic', 'official', 'Arabic, official', '阿拉伯语，官方语言', CT)
AS(DJI, 'language', 'lang.somali', 'majority', 'Somali, the language of the Issa and other Somali (about 60%)', '索马里语，伊萨人及其他索马里人之语（约60%）', PB)
AS(DJI, 'language', 'lang.afar', 'major', 'Afar (about 35%)', '阿法尔语（约35%）', PB)
AS(DJI, 'ethnic_group', 'eth.somali', 'majority', 'Somali, chiefly Issa (about 60%); presidents and most office-holders Issa', '索马里人，主要为伊萨人（约60%）；历任总统与多数官员为伊萨人', PB)
AS(DJI, 'ethnic_group', 'eth.afar', 'major', 'Afar (about 35%); the prime ministers Afar', '阿法尔人（约35%）；历任总理为阿法尔人', PB)
AS(DJI, 'religion', 'rel.sunni_islam', 'official', 'Islam, the state religion (Sunni, about 94%)', '伊斯兰教，国教（逊尼派，约94%）', CT)
AS(DJI, 'capital', 'place.djibouti_city', 'seat', 'Djibouti', '吉布提市', CT)
A(DJI, 'government_type', 'gov.rep.presidential', '', 1977, 1981, 'The president heads the state and the government under the constitutional laws of 1977, with the LPAI and '
  'then the RPP dominant (D4 a)', '依1977年诸宪法性法律，总统领导国家与政府，争取独立非洲人民联盟、后为争取进步人民联盟居主导（D4 a）', cert=PB, sp=XA)
A(DJI, 'government_type', 'gov.party', '', 1981, 1992, 'The one-party state of the RPP (October 1981 – September 1992)', '争取进步人民联盟之一党制国家（1981年10月—1992年9月）', cert=CT)
A(DJI, 'government_type', 'gov.rep.presidential', '', 1992, '', 'The constitution of 1992: the president heads the state and the government; four parties to 2002, then '
  'several, the RPP and the UMP dominant', '1992年宪法：总统领导国家与政府；至2002年为四党，其后多党，争取进步人民联盟与总统多数派联盟居主导', cert=CT)
# Somalia
for pid_ in (SR, SDR, FRS):
    AS(pid_, 'language', 'lang.somali', 'official', 'Somali, written in Latin script from 1972 and the official language from then (the national language before)',
       '索马里语，1972年起以拉丁字母书写并自此为官方语言（此前为国语）', CT)
    AS(pid_, 'ethnic_group', 'eth.somali', 'predominant', 'Somali (about 85%), with the Bantu and Benadiri minorities', '索马里人（约85%），另有班图与贝纳迪尔少数族群', PB)
    AS(pid_, 'religion', 'rel.sunni_islam', 'official', 'Islam, the state religion (Sunni, almost all)', '伊斯兰教，国教（逊尼派，几乎全体）', CT)
    AS(pid_, 'capital', 'place.mogadishu', 'seat', 'Mogadishu', '摩加迪沙', CT)
AS(SR, 'language', 'lang.italian', 'official', 'Italian, a language of administration with English before the Somali script (1972)', '意大利语，索马里文字（1972年）之前与英语同为行政语言', PB)
AS(SR, 'language', 'lang.english', 'official', 'English, a language of administration with Italian, especially in the north', '英语，与意大利语同为行政语言，尤用于北方', PB)
A(SDR, 'language', 'lang.arabic', 'official', 1979, 1991, 'Arabic, official from the constitution of 1979 (art. 3.2; WorldStatesmen 16 September 1979)', '阿拉伯语，自1979年宪法起为官方语言（第3.2条；WorldStatesmen作1979年9月16日）',
  cert=CT, ep=XA)
AS(FRS, 'language', 'lang.arabic', 'official', 'Arabic, official with Somali (provisional constitution of 2012)', '阿拉伯语，与索马里语同为官方语言（2012年临时宪法）', CT)
A(FRS, 'capital', 'place.jowhar', 'seat', 2005, 2006, 'Jowhar, the seat of the president and government from July 2005 (in Nairobi in exile before)', '乔哈尔，2005年7月起总统与政府驻地（此前流亡内罗毕）', cert=PB, primary=F)
A(FRS, 'capital', 'place.baidoa', 'seat', 2006, 2007, 'Baidoa, the seat of the Transitional Federal Parliament and government from February 2006 to January 2007', '拜多阿，2006年2月至2007年1月过渡联邦议会与政府驻地',
  cert=CT, primary=F)
A(SR, 'government_type', 'gov.rep.parliamentary', '', 1960, 1969, 'A parliamentary republic: the president elected by the National Assembly, the prime minister answerable to it',
  '议会制共和国：总统由国民议会选出，总理对其负责', cert=CT, sp=XA, ep=XA)
A(SDR, 'government_type', 'gov.military', '', 1969, 1976, 'The Supreme Revolutionary Council of officers', '军官组成之最高革命委员会', cert=CT, sp=XA)
A(SDR, 'government_type', 'gov.party.communist', '', 1976, 1991, 'The SRSP, Marxist–Leninist, the only legal party (constitution of 1979); the SRC revived beside it in '
  'October 1980 (D5 a)', '索马里革命社会主义党，马克思列宁主义，唯一合法政党（1979年宪法）；1980年10月于其外恢复最高革命委员会（D5 a）', cert=PB, ep=XA)
A(FRS, 'government_type', 'gov.provisional', '', 2000, 2012, 'The Transitional National Government (Transitional National Charter, 2000) and the Transitional Federal '
  'Government (Transitional Federal Charter, 2004)', '过渡全国政府（《过渡全国宪章》，2000年）与过渡联邦政府（《过渡联邦宪章》，2004年）', cert=CT, sp=XA)
A(FRS, 'government_type', 'gov.rep.parliamentary', '', 2012, '', 'The provisional constitution of 2012: the president elected by the Federal Parliament, the prime minister '
  'answerable to the House of the People; appointed by the president alone from the amendments of 30 March 2024 (D7 a)', '2012年临时宪法：总统由联邦议会选出，总理对人民院负责；'
  '自2024年3月30日修宪起由总统单独任命（D7 a）', cert=PB)
# Somaliland
AS(SLD, 'language', 'lang.somali', 'official', 'Somali, official (constitution of 2001, art. 6)', '索马里语，官方语言（2001年宪法第6条）', CT)
AS(SLD, 'language', 'lang.arabic', 'official', 'Arabic, the second official language', '阿拉伯语，第二官方语言', PB)
AS(SLD, 'ethnic_group', 'eth.somali', 'predominant', 'Somali, chiefly Isaaq, with Dir (Gadabuursi, Issa) and Harti (Dhulbahante, Warsangali) clans', '索马里人，主要为伊萨克，另有迪尔（加达布尔西、伊萨）与哈尔蒂（杜尔巴罕特、瓦尔桑加利）诸氏族',
   PB)
AS(SLD, 'religion', 'rel.sunni_islam', 'official', 'Islam, the state religion (art. 5)', '伊斯兰教，国教（第5条）', CT)
AS(SLD, 'capital', 'place.hargeisa', 'seat', 'Hargeisa', '哈尔格萨', CT)
A(SLD, 'government_type', 'gov.provisional', '', 1991, 1993, 'The SNM government chosen by the Burao conference (D6 a)', '布劳会议所立之索马里民族运动政府（D6 a）', cert=CT, sp=XA)
A(SLD, 'government_type', 'gov.rep.presidential', '', 1993, '', 'An executive president with a bicameral legislature (the Borama charter, 1993; the constitution of 2001, '
  'with three parties); presidents elected by the people from 2003 (D6 a)', '行政总统与两院制议会（1993年博拉马宪章；2001年宪法，三党制）；2003年起总统由人民选出（D6 a）', cert=CT)
# Tadjoura
AS(TDJ, 'language', 'lang.afar', 'predominant', 'Afar', '阿法尔语', CT)
AS(TDJ, 'language', 'lang.arabic', 'liturgical', 'Arabic of the mosque and of the treaties', '清真寺与条约所用之阿拉伯语', PB)
AS(TDJ, 'ethnic_group', 'eth.afar', 'ruling', 'The Ad-Ali Dardar line of the Adoimara Afar', '阿多伊马拉阿法尔人之阿德阿里达尔达尔一系', CT)
AS(TDJ, 'religion', 'rel.sunni_islam', 'official', 'Sunni Islam', '逊尼派伊斯兰教', CT)
AS(TDJ, 'capital', 'place.tadjoura', 'seat', 'Tadjoura', '塔朱拉', CT)
AS(TDJ, 'government_type', 'gov.mon', '', 'The Dardar (sultan), whose rule alternated between two branches of the house, with the Afar clan chiefs', '达尔达尔（苏丹），王位于王室两支间轮替，另有阿法尔诸氏族首领',
   PB)

# ------------------------------------------------------------------ 6. names
for pid_, typ, en, zh, s, e, nen, nzh in [
                        (FDR, 'official', 'Transitional Government of Ethiopia', '埃塞俄比亚过渡政府', 1991, 1995, 'The Transitional Period Charter', '《过渡时期宪章》'),
        (FDR, 'official', 'Federal Democratic Republic of Ethiopia', '埃塞俄比亚联邦民主共和国', 1995, '', 'The constitution of 1994, from 22 August 1995', '1994年宪法，1995年8月22日起'),
        (ERI, 'official', 'Provisional Government of Eritrea', '厄立特里亚临时政府', 1991, 1993, 'enwiki', '英文维基'),
        (DJI, 'official', 'République de Djibouti', '吉布提共和国（法语）', 1977, '', 'The French official name (Arabic Jumhūriyyat Jībūtī)', '法语正式名称（阿拉伯语Jumhūriyyat Jībūtī）'),
        (SR, 'official', 'Repubblica Somala', '索马里共和国（意大利语）', 1960, 1969, 'The Italian official name (WorldStatesmen)', '意大利语正式名称（WorldStatesmen）'),
        (SDR, 'official', 'Jamhuuriyadda Dimoqraadiga Soomaaliya', '索马里民主共和国（索马里语）', 1969, 1991, 'The Somali official name (WorldStatesmen)', '索马里语正式名称（WorldStatesmen）'),
        (SLD, 'official', 'Jamhuuriyadda Soomaaliland', '索马里兰共和国（索马里语）', 1991, '', 'The Somali official name', '索马里语正式名称'),
                        (FRS, 'official', 'Jamhuuriyadda Federaalka Soomaaliya', '索马里联邦共和国（索马里语）', 2012, '', 'The Somali official name (WorldStatesmen, from 2 August 2012)', '索马里语正式名称（WorldStatesmen，2012年8月2日起）'),
        (TDJ, 'alternative', 'Tadjourah sultanate', '塔朱拉苏丹国（异写）', 1810, 1875, 'WorldStatesmen', 'WorldStatesmen'),
        (TDJ, 'alternative', 'Sultanate of the Dardar', '达尔达尔苏丹国', 1810, 1875, 'After the title of its sultan', '以其苏丹称号名之')]:
    d.add_name(pid_, typ, en, zh, start=s, end=e, source=SRC[pid_], note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 7. measures (§7b): one row per phase (areas in thousand km²)
def MS(sid, a, ay, am, asrc, ac, aen, azh, p, py, pm, psrc, pc, pen, pzh):
    d.set_measure(sid, area_kkm2=f'{a:g}', area_year=str(ay), area_method=am, area_source=asrc, area_certainty=ac,
                  population_m=f'{p:g}', population_year=str(py), population_method=pm, population_source=psrc, population_certainty=pc,
                  note_en=f'Area: about {a:g} thousand km² ({aen}). Population: about {p:g} million ({pen}).',
                  note_zh=f'面积：约{a:g}千平方公里（{azh}）。人口：约{p:g}百万（{pzh}）。', source=asrc)
UNP = lambda c, y: (f'UN estimate for {y} (enwiki "Demographics of {c}")', f'联合国{y}年估计（英文维基“{c}人口”）')
def M(a, ay, aen, azh, ac, p, py, pen, pzh, pm='published', pc=PB):
    return (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc)
ETH_D = ('enwiki "Derg": 1,221,900 km² with Eritrea (1987); Cliopatria\'s "Ethiopia" 1960–1991 layer is 1,255.3', '英文维基“Derg”：连厄立特里亚1,221,900平方公里（1987年）；Cliopatria“Ethiopia”1960—1991年图层为1,255.3')
ETH_F = ('enwiki "Ethiopia": 1,104,300 km²; Cliopatria 1,128.5 (1992–2013), 1,128.1 (2014–2024)', '英文维基“Ethiopia”：1,104,300平方公里；Cliopatria 1,128.5（1992—2013年）、1,128.1（2014—2024年）')
ERA = ('enwiki "Eritrea": about 120,000 km²; Cliopatria 126.8', '英文维基“Eritrea”：约120,000平方公里；Cliopatria 126.8')
ERP = ('rough estimate: Eritrea has held no census and the 2024 estimates range from 3.5 to 6.4 million (enwiki)', '粗略估计：厄立特里亚从未进行人口普查，2024年估计介于3.5至6.4百万（英文维基）')
DJA = ('enwiki "Djibouti": 23,200 km²; Cliopatria 22.2', '英文维基“Djibouti”：23,200平方公里；Cliopatria 22.2')
SOA = ('enwiki "Somalia": 637,657 km² with Somaliland; Cliopatria 645.8–646.5', '英文维基“Somalia”：连索马里兰637,657平方公里；Cliopatria 645.8—646.5')
SLA = ('enwiki "Somaliland": 177,125 km² claimed (the former British protectorate; much of Sool and eastern Sanaag lost to SSC-Khatumo from 2023)',
       '英文维基“Somaliland”：所主张177,125平方公里（原英国保护地；2023年起苏勒与东萨纳格大部失于SSC—哈图莫）')
FSA = ('Somalia less the area claimed by Somaliland (637,657 − 177,125 km²); the government\'s own control was far smaller (al-Shabaab, Puntland)',
       '索马里减去索马里兰所主张之面积（637,657−177,125平方公里）；政府实际控制远小于此（青年党、邦特兰）')
def FSP(tot, sl, y):
    return (f'UN estimate for Somalia in {y} ({tot:g} million, enwiki "Demographics of Somalia") less a rough {sl:g} million for Somaliland',
            f'联合国{y}年索马里估计（{tot:g}百万，英文维基“索马里人口”）减去索马里兰约{sl:g}百万之粗略估计')
MEAS = {
    DRG: [M(1221.9, 1975, *ETH_D, CT, 32.253, 1975, *UNP('Ethiopia', 1975)), M(1221.9, 1985, *ETH_D, CT, 40.286, 1985, *UNP('Ethiopia', 1985)),
          M(1221.9, 1990, *ETH_D, CT, 47.878, 1990, *UNP('Ethiopia', 1990))],
    FDR: [M(1104.3, 1993, *ETH_F, CT, 53.792, 1993, *UNP('Ethiopia', 1993)), M(1104.3, 2005, *ETH_F, CT, 77.47, 2005, *UNP('Ethiopia', 2005)),
          M(1104.3, 2015, *ETH_F, CT, 102.472, 2015, *UNP('Ethiopia', 2015)), M(1104.3, 2019, *ETH_F, CT, 114.176, 2019, *UNP('Ethiopia', 2019)),
          M(1104.3, 2021, *ETH_F, CT, 120.537, 2021, *UNP('Ethiopia', 2021)), M(1104.3, 2023, *ETH_F, CT, 127.028, 2023, *UNP('Ethiopia', 2023))],
    ERI: [M(120, 1992, *ERA, PB, 2.6, 1992, *ERP, 'estimate', DP), M(120, 1995, *ERA, PB, 2.8, 1995, *ERP, 'estimate', DP),
          M(120, 1999, *ERA, PB, 3, 1999, *ERP, 'estimate', DP), M(120, 2010, *ERA, PB, 3.2, 2010, *ERP, 'estimate', DP),
          M(120, 2024, *ERA, PB, 3.5, 2024, *ERP, 'estimate', DP)],
    DJI: [M(23.2, 1980, *DJA, CT, 0.34, 1980, *UNP('Djibouti', 1980)), M(23.2, 1985, *DJA, CT, 0.403, 1985, *UNP('Djibouti', 1985)),
          M(23.2, 1995, *DJA, CT, 0.627, 1995, *UNP('Djibouti', 1995)),
          M(23.2, 2024, *DJA, CT, 1.066809, 2024, 'census of 2024 (enwiki "Djibouti")', '2024年人口普查（英文维基“Djibouti”）', 'census', CT)],
    SR: [M(637.657, 1965, *SOA, CT, 3.268, 1965, *UNP('Somalia', 1965)), M(637.657, 1968, *SOA, CT, 3.532, 1968, *UNP('Somalia', 1968))],
    SDR: [M(637.657, 1975, *SOA, CT, 4.228, 1975, *UNP('Somalia', 1975)), M(637.657, 1985, *SOA, CT, 6.631, 1985, *UNP('Somalia', 1985)),
          M(637.657, 1990, *SOA, CT, 6.999, 1990, *UNP('Somalia', 1990))],
    SLD: [M(177.125, 1992, *SLA, PB, 1.7, 1992, 'rough estimate (no census; Somaliland\'s share of the UN Somalia figure)', '粗略估计（无人口普查；联合国索马里数字中索马里兰之份额）', 'estimate', DP),
          M(177.125, 1998, *SLA, PB, 2.2, 1998, 'rough estimate (no census)', '粗略估计（无人口普查）', 'estimate', DP),
          M(177.125, 2014, *SLA, PB, 3.5, 2014, 'rough estimate after the UNFPA population estimation survey of 2014', '据2014年联合国人口基金人口估计调查之粗略估计', 'estimate', DP),
          M(177.125, 2024, *SLA, PB, 6.2, 2024, 'the government\'s estimate for 2024 (enwiki "Somaliland")', '政府2024年估计（英文维基“Somaliland”）', 'estimate', DP)],
    FRS: [M(460.532, 2002, *FSA, PB, 7, 2002, *FSP(9.411, 2.4, 2002), 'derived', DP), M(460.532, 2005, *FSA, PB, 7.7, 2005, *FSP(10.467, 2.8, 2005), 'derived', DP),
          M(460.532, 2007, *FSA, PB, 8.1, 2007, *FSP(11.118, 3, 2007), 'derived', DP), M(460.532, 2010, *FSA, PB, 8.8, 2010, *FSP(12.027, 3.2, 2010), 'derived', DP),
          M(460.532, 2015, *FSA, PB, 10.2, 2015, *FSP(13.764, 3.6, 2015), 'derived', DP), M(460.532, 2019, *FSA, PB, 11.7, 2019, *FSP(15.981, 4.3, 2019), 'derived', DP),
          M(460.532, 2023, *FSA, PB, 12.6, 2023, *FSP(18.356, 5.8, 2023), 'derived', DP)],
    TDJ: [M(4, 1830, 'rough estimate: the coast around Tadjoura to Lake Assal; no usable Cliopatria layer', '粗略估计：塔朱拉周边至阿萨勒湖之沿岸；Cliopatria无可用图层', DP,
            0.02, 1830, 'rough estimate', '粗略估计', 'estimate', DP),
          M(4, 1860, 'rough estimate: the same; no usable Cliopatria layer', '粗略估计：疆土同前；Cliopatria无可用图层', DP, 0.02, 1860, 'rough estimate', '粗略估计', 'estimate', DP)]}
def ph_rows(pid):
    return [(x['phase_id'], int(x['start']), int(x['end'] or 2026)) for x in sorted(d.phases(pid), key=lambda p: int(p['start']))]
ALL = OLD + NEWP
OURS = set()
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(MEAS[pid_]), (pid_, len(rows_), len(MEAS[pid_]))
    for (sid, s, e), (a, ay, aen, azh, ac, p, py, pen, pzh, pm, pc) in zip(rows_, MEAS[pid_]):
        assert s <= ay <= e and s <= py <= e, (sid, s, e, ay, py)
        am = 'estimate' if ac == DP else 'published'
        MS(sid, a, ay, am, SRC[pid_], ac, aen, azh, p, py, pm, SRC[pid_], pc, pen, pzh)
        OURS.add(sid)
for m in [r for r in d.t['measures'] if r['scope_id'] in OURS]:
    k = (m['area_kkm2'], m['population_m'])
    hit = sorted(r['scope_id'] for r in d.t['measures'] if r['scope_id'] != m['scope_id'] and r['area_method'] != 'legacy' and (r['area_kkm2'], r['population_m']) == k)
    if hit:
        d.set_measure(m['scope_id'], note_en=m['note_en'] + f' V29: checked against {hit[0]} (the same estimate in another phase or polity).',
                      note_zh=m['note_zh'] + f'V29：已与{hit[0]}核对（另一阶段或政体之同一估计）。', source=m['area_source'] or W, reason='identical figures checked (V29, S249 D3 a)')

# ------------------------------------------------------------------ 8. events (§4a): starts and ends, phase boundaries
PH_, ST_, EN_ = 'phase', 'start', 'end'
OLD_NAMES = {e['name_en'] for e in d.t['events']}
EV_IDS = []
def ev(en, zh, typ, s, e, links, nen, nzh, src, **kw):
    assert en not in OLD_NAMES, ('event exists', en)
    kw.setdefault('certainty', CT)
    kw.setdefault('start_precision', XA); kw.setdefault('end_precision', XA)
    EV_IDS.append(d.add_event(name_en=en, name_zh=zh, type=typ, start=s, end=e, note_en=nen, note_zh=nzh, source=src, links=links, **kw))
    return EV_IDS[-1]
# existing events linked
d.link_event('E07111', DRG, 'party', ST_, source=SRC[DRG])
ev('Massacre of the Sixty', '六十人屠杀', 'evt.mass_atrocity', 1974, 1974, [(DRG, 'party', '')],
   'On 23 November 1974 the Derg killed General Aman Andom, its first chairman, and executed sixty officials of the imperial government and officers without trial; '
   'Tafari Benti became chairman.', '1974年11月23日，德尔格杀害其首任主席阿曼·安多姆将军，并未经审判处决帝国政府官员与军官六十人；塔费里·本蒂继任主席。', SRC[DRG])
ev('Ethiopian Red Terror', '埃塞俄比亚红色恐怖', 'evt.mass_atrocity', 1976, 1978, [(DRG, 'party', '')],
   'The Derg\'s campaign against the EPRP and other opponents, intensified after Mengistu took power in February 1977, killed tens of thousands without trial.',
   '德尔格针对埃塞俄比亚人民革命党及其他反对者之运动，于门格斯图1977年2月掌权后加剧，未经审判杀害数以万计者。', SRC[DRG], start_precision=YR, end_precision=YR)
ev('Ogaden War', '欧加登战争', 'evt.war', 1977, 1978, [(SDR, 'party', ''), (DRG, 'party', '')],
   'Somalia invaded the Ogaden in support of the WSLF (13 July 1977) and took most of it; with Soviet arms and Cuban troops Ethiopia drove the Somali army out by 15 March 1978.',
   '索马里为支持西索马里解放阵线入侵欧加登（1977年7月13日）并夺取其大部；埃塞俄比亚凭苏联军械与古巴军队，于1978年3月15日前将索马里军逐出。', X2(SRC[DRG], SRC[SDR]))
ev('1983–1985 famine in Ethiopia', '1983—1985年埃塞俄比亚饥荒', 'evt.famine', 1983, 1985, [(DRG, 'affected', '')],
   'Drought, war in Tigray and Eritrea and the Derg\'s policies brought a famine that killed several hundred thousand people; the regime answered with forced resettlement.',
   '旱灾、提格雷与厄立特里亚之战及德尔格之政策酿成饥荒，死者数十万；政权以强制移民应对。', SRC[DRG], start_precision=YR, end_precision=YR)
ev('Ethiopian constitutional referendum of 1987', '1987年埃塞俄比亚宪法公投', 'evt.election', 1987, 1987, [(DRG, 'party', PH_)],
   'The referendum of 1 February 1987 approved the constitution of the People\'s Democratic Republic, in force on 22 February; the National Shengo met and elected Mengistu '
   'president on 10 September 1987, when the PMAC was dissolved.', '1987年2月1日之公投通过人民民主共和国宪法，2月22日施行；全国议会开会并于1987年9月10日选举门格斯图为总统，临时军事行政委员会同时解散。', SRC[DRG])
ev('Fall of the Derg', '德尔格之覆亡', 'evt.revolution', 1991, 1991, [(DRG, 'affected', EN_), (FDR, 'party', ST_)],
   'After the EPRDF and EPLF offensives Mengistu fled to Zimbabwe (21 May 1991); the EPLF took Asmara (24 May) and the EPRDF Addis Ababa (28 May 1991).',
   '埃革阵与厄人阵攻势之后，门格斯图出逃津巴布韦（1991年5月21日）；厄人阵取阿斯马拉（5月24日），埃革阵取亚的斯亚贝巴（1991年5月28日）。', X2(SRC[DRG], SRC[FDR]))
ev('EPLF liberation of Asmara', '厄人阵解放阿斯马拉', 'evt.independence', 1991, 1991, [(ERI, 'party', ST_), (DRG, 'affected', '')],
   'The Eritrean People\'s Liberation Front entered Asmara on 24 May 1991 and set up the Provisional Government of Eritrea (29 May), de facto independent of Ethiopia.',
   '厄立特里亚人民解放阵线于1991年5月24日进入阿斯马拉，成立厄立特里亚临时政府（5月29日），事实独立于埃塞俄比亚。', SRC[ERI])
ev('Constitution of Ethiopia (1995)', '埃塞俄比亚宪法（1995年）', 'evt.constitution', 1995, 1995, [(FDR, 'party', PH_)],
   'The federal constitution adopted by the constituent assembly on 8 December 1994 came into force with the new parliament and government on 21–22 August 1995, '
   'proclaiming the Federal Democratic Republic of Ethiopia.', '制宪会议于1994年12月8日通过之联邦宪法，随新议会与政府于1995年8月21—22日施行，宣布成立埃塞俄比亚联邦民主共和国。', SRC[FDR])
ev('Death of Meles Zenawi', '梅莱斯·泽纳维之死', 'evt.succession', 2012, 2012, [(FDR, 'affected', PH_)],
   'Prime Minister Meles Zenawi died in Brussels on 20 August 2012 after seventeen years in office; his deputy Hailemariam Desalegn succeeded him (confirmed 21 September 2012).',
   '梅莱斯·泽纳维总理任职十七年后于2012年8月20日卒于布鲁塞尔；副总理海尔马里亚姆·德萨莱尼继任（2012年9月21日确认）。', SRC[FDR])
ev('Eritrean independence referendum', '厄立特里亚独立公投', 'evt.election', 1993, 1993, [(ERI, 'party', PH_), (FDR, 'party', '')],
   'In the UN-observed referendum of 23–25 April 1993, 99.8% voted for independence, proclaimed on 24 May 1993 and recognised by Ethiopia.',
   '在1993年4月23—25日经联合国监督之公投中，99.8%投票赞成独立，于1993年5月24日宣布并获埃塞俄比亚承认。', SRC[ERI])
ev('Eritrean–Ethiopian War', '厄立特里亚—埃塞俄比亚战争', 'evt.war', 1998, 2000, [(ERI, 'party', PH_), (FDR, 'party', '')],
   'Fighting over Badme from 6 May 1998 grew into a trench war; Ethiopia\'s offensive of May 2000 broke the Eritrean lines; the cessation of hostilities (June) and the Algiers '
   'agreement (12 December 2000) ended it.', '1998年5月6日起因巴德梅而起之战斗演为堑壕战；埃塞俄比亚2000年5月之攻势突破厄军防线；停止敌对（6月）与阿尔及尔协议（2000年12月12日）终之。', X2(SRC[ERI], SRC[FDR]))
ev('Eritrea–Ethiopia peace summit (2018)', '厄立特里亚—埃塞俄比亚和平峰会（2018年）', 'evt.treaty', 2018, 2018, [(ERI, 'party', PH_), (FDR, 'party', '')],
   'Abiy Ahmed and Isaias Afwerki signed the Joint Declaration of Peace and Friendship at Asmara on 9 July 2018, ending twenty years of "no war, no peace".',
   '阿比·艾哈迈德与伊萨亚斯·阿费沃尔基于2018年7月9日在阿斯马拉签署和平友好联合宣言，结束二十年之“不战不和”。', X2(SRC[ERI], SRC[FDR]))
ev('Tigray war', '提格雷战争', 'evt.civil_war', 2020, 2022, [(FDR, 'party', PH_), (ERI, 'party', '')],
   'After the TPLF attacked the Northern Command (4 November 2020), federal, Amhara and Eritrean forces invaded Tigray; the war, siege and famine killed hundreds of thousands '
   'until the Pretoria agreement (2 November 2022).', '提人阵袭击北方司令部（2020年11月4日）后，联邦、阿姆哈拉与厄立特里亚军队攻入提格雷；战争、围困与饥荒致数十万人死亡，至比勒陀利亚协议（2022年11月2日）止。',
   X2(SRC[FDR], SRC[ERI]))
ev('Pretoria agreement', '比勒陀利亚协议', 'evt.treaty', 2022, 2022, [(FDR, 'party', PH_)],
   'The federal government and the TPLF signed a permanent cessation of hostilities at Pretoria on 2 November 2022, followed by an interim administration in Tigray.',
   '联邦政府与提人阵于2022年11月2日在比勒陀利亚签署永久停止敌对协议，其后于提格雷设临时行政。', SRC[FDR])
ev('Ethiopian general election of 2026', '2026年埃塞俄比亚大选', 'evt.election', 2026, 2026, [(FDR, 'party', '')],
   'In the election of 1 June 2026, held nowhere in Tigray, the Prosperity Party won 438 seats; the new House reappointed Abiy Ahmed on 5 October 2026.',
   '2026年6月1日之选举（提格雷全境未举行）中繁荣党获438席；新一届人民代表院于2026年10月5日再任命阿比·艾哈迈德。', SRC[FDR])
ev('2026 Ethiopian offensive', '2026年埃塞俄比亚攻势', 'evt.civil_war', 2026, 2026, [(FDR, 'party', ''), (ERI, 'party', '')],
   'A coalition led by the TPLF launched an offensive in Tigray, Afar and Amhara on 23 September 2026; federal forces retook Mekelle and Eritrean troops entered Tigray '
   '(29 September – 6 October 2026), which Ethiopia called an invasion.', '提人阵领导之联盟于2026年9月23日在提格雷、阿法尔与阿姆哈拉发动攻势；联邦军队复取默克莱，厄立特里亚军队进入提格雷（2026年9月29日—10月6日），埃塞俄比亚称之为入侵。',
   X2(SRC[FDR], SRC[ERI]), end_precision=YR)
ev('Independence of Djibouti', '吉布提独立', 'evt.independence', 1977, 1977, [(DJI, 'party', ST_), (FR5, 'party', '')],
   'After the referendum of 8 May 1977 (99.8% for independence) the French Territory of the Afars and the Issas became independent as the Republic of Djibouti on 27 June 1977.',
   '经1977年5月8日之公投（99.8%赞成独立），法属阿法尔和伊萨领地于1977年6月27日以吉布提共和国独立。', SRC[DJI])
ev('Djiboutian one-party law (1981)', '吉布提一党法（1981年）', 'evt.reform', 1981, 1981, [(DJI, 'party', PH_)],
   'After Afar politicians founded the Djibouti People\'s Party, the National Assembly made the RPP the only legal party (19 October 1981, promulgated 24 October).',
   '阿法尔政治人物成立吉布提人民党后，国民议会定争取进步人民联盟为唯一合法政党（1981年10月19日，10月24日颁布）。', SRC[DJI])
ev('Djiboutian Civil War', '吉布提内战', 'evt.civil_war', 1991, 1994, [(DJI, 'party', '')],
   'The Afar FRUD rose in the north and west from November 1991; French troops held the lines; a FRUD faction made peace in December 1994 and the armed wing signed the final '
   'accord on 12 May 2001.', '阿法尔恢复团结与民主阵线自1991年11月于北部与西部起事；法军守住防线；该阵线一派于1994年12月媾和，武装派于2001年5月12日签署最终协定。', SRC[DJI], start_precision=XA)
ev('Djiboutian constitutional referendum of 1992', '1992年吉布提宪法公投', 'evt.election', 1992, 1992, [(DJI, 'party', PH_)],
   'The referendum of 4 September 1992 approved a constitution with up to four legal parties, ending the one-party state.', '1992年9月4日之公投通过至多四个合法政党之宪法，终结一党制国家。', SRC[DJI])
ev('Independence of Somalia and union with Somaliland', '索马里独立及与索马里兰合并', 'evt.unification', 1960, 1960, [(SR, 'party', ST_), (ITR, 'party', ''), (UK, 'party', '')],
   'British Somaliland became independent on 26 June 1960 and joined the Trust Territory, independent on 1 July 1960, to form the Somali Republic.',
   '英属索马里兰于1960年6月26日独立，并与于1960年7月1日独立之托管领土合组索马里共和国。', SRC[SR])
ev('1969 Somali coup d\'état', '1969年索马里政变', 'evt.coup', 1969, 1969, [(SR, 'affected', EN_), (SDR, 'party', ST_)],
   'Six days after President Shermarke was assassinated, the army under Siad Barre took power without bloodshed (21 October 1969) and formed the Supreme Revolutionary Council.',
   '舍马克总统遇刺六日后，西亚德·巴雷率军不流血夺权（1969年10月21日），组成最高革命委员会。', X2(SRC[SR], SRC[SDR]))
ev('Founding of the Somali Revolutionary Socialist Party', '索马里革命社会主义党成立', 'evt.reform', 1976, 1976, [(SDR, 'party', PH_)],
   'At its founding congress (26 June – 1 July 1976) the SRSP became the only legal party and the SRC dissolved itself into it.', '在成立大会（1976年6月26日—7月1日）上，索马里革命社会主义党成为唯一合法政党，最高革命委员会解散并入其中。', SRC[SDR])
ev('SNM offensive of 1988 and the destruction of Hargeisa', '1988年索马里民族运动攻势与哈尔格萨被毁', 'evt.mass_atrocity', 1988, 1989, [(SDR, 'party', PH_)],
   'The SNM attacked Burao and Hargeisa (May 1988); the army bombed and shelled the cities and killed tens of thousands of Isaaq civilians, and hundreds of thousands fled to Ethiopia.',
   '索马里民族运动攻布劳与哈尔格萨（1988年5月）；政府军轰炸炮击诸城，杀害伊萨克平民数以万计，数十万人逃往埃塞俄比亚。', X2(SRC[SDR], SRC[SLD]), end_precision=YR)
ev('Overthrow of Siad Barre', '西亚德·巴雷被推翻', 'evt.revolution', 1991, 1991, [(SDR, 'affected', EN_)],
   'The USC took Mogadishu and Siad Barre fled the capital on 26 January 1991; the state collapsed into factional war.', '索马里联合大会攻取摩加迪沙，西亚德·巴雷于1991年1月26日逃离首都；国家崩溃为派系战争。', SRC[SDR])
ev('Somaliland Declaration of Independence', '索马里兰独立宣言', 'evt.independence', 1991, 1991, [(SLD, 'party', ST_)],
   'At the Burao conference the SNM and the sultans of the northern clans declared on 18 May 1991 the restoration of the independence of the former British Somaliland.',
   '在布劳会议上，索马里民族运动与北方诸氏族苏丹于1991年5月18日宣布恢复原英属索马里兰之独立。', SRC[SLD])
ev('Borama conference', '博拉马会议', 'evt.congress', 1993, 1993, [(SLD, 'party', PH_)],
   'The national conference of clan elders at Borama (January–May 1993) adopted the National Charter, set up the executive presidency and the guurti, and elected Muhammad '
   'Haji Ibrahim Egal president (5 May 1993).', '博拉马之全国氏族长老会议（1993年1—5月）通过《国家宪章》，设行政总统与长老院，并选举穆罕默德·哈吉·易卜拉欣·埃加勒为总统（1993年5月5日）。', SRC[SLD],
   start_precision=YR)
ev('Somaliland presidential election of 2003', '2003年索马里兰总统选举', 'evt.election', 2003, 2003, [(SLD, 'party', PH_)],
   'In Somaliland\'s first direct presidential election (14 April 2003) Dahir Riyale Kahin beat the Kulmiye candidate by eighty votes; the result was accepted after the court ruling.',
   '在索马里兰首次直接总统选举（2003年4月14日）中，达希尔·里亚莱·卡欣以八十票胜团结党候选人；法院裁决后结果获接受。', SRC[SLD])
ev('Las Anod conflict', '拉斯阿诺德冲突', 'evt.civil_war', 2023, 2023, [(SLD, 'party', '')],
   'Fighting at Las Anod from February 2023 ended with the Somaliland army driven from Goojacade (August 2023) and most of Sool and eastern Sanaag held by SSC-Khatumo.',
   '2023年2月起拉斯阿诺德之战斗，以索马里兰军队被逐出古贾卡德（2023年8月）、苏勒与东萨纳格大部归SSC—哈图莫告终。', SRC[SLD])
ev('Israeli recognition of Somaliland', '以色列承认索马里兰', 'evt.treaty', 2025, 2025, [(SLD, 'party', ''), (ISR, 'party', '')],
   'Israel and Somaliland signed a mutual declaration on 26 December 2025, Israel becoming the first UN member to recognise Somaliland; ambassadors followed in 2026.',
   '以色列与索马里兰于2025年12月26日签署相互宣言，以色列成为首个承认索马里兰之联合国会员国；2026年互派大使。', SRC[SLD])
ev('Arta conference', '阿尔塔会议', 'evt.congress', 2000, 2000, [(FRS, 'party', ST_)],
   'The Somalia National Peace Conference at Arta in Djibouti (20 April – 5 May 2000) set up the Transitional National Assembly, which elected Abdiqasim Salad Hassan president '
   'on 27 August 2000.', '吉布提阿尔塔之索马里全国和平会议（2000年4月20日—5月5日）设立过渡全国议会，其于2000年8月27日选举阿卜迪卡西姆·萨拉德·哈桑为总统。', SRC[FRS])
ev('Ethiopian intervention in Somalia', '埃塞俄比亚干预索马里', 'evt.war', 2006, 2009, [(FRS, 'party', PH_), (FDR, 'party', '')],
   'Ethiopian forces attacked the Islamic Courts (December 2006), took Mogadishu for the TFG (28 December 2006) and fought the insurgency until they withdrew (January 2009).',
   '埃塞俄比亚军队进攻伊斯兰法院（2006年12月），为过渡联邦政府攻取摩加迪沙（2006年12月28日），并与叛乱作战至撤离（2009年1月）。', X2(SRC[FRS], SRC[FDR]))
ev('Provisional Constitution of Somalia', '索马里临时宪法', 'evt.constitution', 2012, 2012, [(FRS, 'party', PH_)],
   'The National Constituent Assembly adopted the provisional constitution on 1 August 2012; the Federal Parliament was sworn in and the TFG\'s mandate ended on 20 August 2012.',
   '全国制宪会议于2012年8月1日通过临时宪法；联邦议会宣誓就职，过渡联邦政府任期于2012年8月20日结束。', SRC[FRS])
ev('Somali constitutional crisis (2024–2026)', '索马里宪政危机（2024—2026年）', 'evt.constitution', 2024, 2026, [(FRS, 'affected', '')],
   'The amendments of 30 March 2024 (direct elections, five-year terms, the prime minister appointed by the president) led Puntland and Jubaland to break with the federal '
   'government; the president\'s term lapsed on 15 May 2026 without an election, fighting broke out in Mogadishu and Baidoa, and the Supreme Court ruled the extension unlawful '
   '(5 November 2026).', '2024年3月30日修宪（直接选举、五年任期、总理由总统任命）致邦特兰与朱巴兰与联邦政府决裂；总统任期于2026年5月15日届满而未选举，摩加迪沙与拜多阿爆发战斗，最高法院裁定延长违法（2026年11月5日）。',
   SRC[FRS], end_precision=YR)
ev('Adoimara victory over the Asahyamara', '阿多伊马拉战胜阿萨亚马拉', 'evt.war', 1810, 1810, [(TDJ, 'party', ST_)],
   'The Adoimara ("white house") Afar defeated the Asahyamara ("red house") about 1810, opening the caravan routes to Shewa and making Tadjoura the seat of the Dardar sultans.',
   '约1810年阿多伊马拉（“白家”）阿法尔人击败阿萨亚马拉（“红家”），打通通往绍阿之商路，塔朱拉遂为达尔达尔苏丹驻地。', TDSRC, certainty=PB, start_precision=CA, end_precision=CA)
ev('Treaty of Aden with Tadjoura (1840)', '亚丁与塔朱拉条约（1840年）', 'evt.treaty', 1840, 1840, [(TDJ, 'party', PH_), (UK, 'party', '')],
   'Sultan Muhammad bin Hummad of Tadjoura agreed with the Aden authorities to promote trade with Shewa and to make no treaty with any other power, and sold them the island of Musha.',
   '塔朱拉苏丹穆罕默德·本·胡迈德与亚丁当局约定促进与绍阿之贸易、不与他国订约，并将穆沙岛售予英方。', TDSRC, certainty=PB, start_precision=YR, end_precision=YR)
ev('French treaty of Obock (1862)', '法国奥博克条约（1862年）', 'evt.treaty', 1862, 1862, [(TDJ, 'party', ''), (FR2E, 'party', '')],
   'By the treaty of 11 March 1862 the Afar chiefs sold Obock and the coast from Ras Bir to Ras Doumeira to France for 10,000 thalers, with treaties of friendship with the sultans '
   'of Tadjoura, Rahayta and Gobaad; France did not occupy Obock until 1883.', '依1862年3月11日之约，阿法尔诸首领以一万塔勒将奥博克及拉斯比尔至拉斯杜梅拉之沿岸售予法国，并与塔朱拉、拉海塔与戈巴德苏丹订友好条约；法国至1883年始占奥博克。',
   X2(TDSRC, DJW))
ev('Egyptian occupation of Tadjoura', '埃及占领塔朱拉', 'evt.invasion', 1875, 1875, [(TDJ, 'affected', EN_)],
   'The Khedive\'s troops took and garrisoned Tadjoura in 1875 and used it with Massawa and Zeila to march inland (Munzinger\'s column was destroyed by Aussa); the port was an '
   'Egyptian district until the evacuation of 1884.', '赫迪夫军队于1875年攻取并驻守塔朱拉，与马萨瓦及泽拉同为进军内陆之港（蒙青格尔之军为奥萨所歼）；该港为埃及之区，至1884年撤离。', TDSRC, certainty=PB,
   start_precision=YR, end_precision=YR)

# ------------------------------------------------------------------ 9. records (exclusions.csv): the tests of C045 and C079 and the related candidates (D9 a)
XS = []
def X(en, zh, s, e, sp, ep, outcome, rel, src, ren, rzh, region='reg.east_africa'):
    XS.append(d.add_exclusion(name_en=en, name_zh=zh, start=s, end=e, start_precision=sp, end_precision=ep, region_id=region, outcome=outcome,
                              related_polity_id=rel, source=src, reason_en=ren + ' (S331)', reason_zh=rzh + '（S331）'))
d.set_exclusion('X1425', source=X2(W, DJW, WSD, TDX), reason='decided in B9 (S331 D8 a, D9 a): Tadjoura added as ' + TDJ + '; Gobaad and Rahayta fail I4',
    name_en='Afar sultanates of Gobaad and Rahayta (c. 1800–1885)', name_zh='戈巴德与拉海塔之阿法尔苏丹国（约1800—1885年）', start=1800, end=1885, start_precision=CA, end_precision=XA,
    outcome='i4', related_polity_id=TDJ,
    reason_en='Tested on I4 (S322 C045; deferred in S325 D5 to B9; decided in S331 D9 a). Of the three Afar sultanates of the Gulf of Tadjoura, Tadjoura passes and is added '
    f'({TDJ}, c. 1810–1875, D8 a). Gobaad (the Debne sultanate inland, "tributary to Awsa"; WorldStatesmen: … – 1801 Arbahim, 1830–1860 Looyta, 1863–1864 Husen, 1864–1902 '
    'Hummad bin Lo\'oytá) and Rahayta (the Dardar of the northern coast; WorldStatesmen schematic to c. 1839, dated from 1862) have no reign named in a record of its time '
    'before the treaties with Italy (Rahayta, 20 September 1880) and France (Rahayta 10 January 1885, Gobaad 2 February 1885); Abir describes the coastal sultanates other '
    'than Tadjoura as "small decaying villages of no political or commercial importance" (enwiki "Tadjoura"). Morin\'s Dictionnaire historique afar (2003), named in S325, '
    'was not reached; a re-test at the Stage 3 close is possible if it gives dated reigns (S331)',
    reason_zh='依I4检验（S322 C045；S325 D5暂缓至B9；S331 D9 a决定）。塔朱拉湾三个阿法尔苏丹国中，塔朱拉通过并增补（' + TDJ + '，约1810—1875年，D8 a）。戈巴德（内陆之德布内苏丹国，“向奥萨纳贡”；'
    'WorldStatesmen：……—1801年阿尔巴欣，1830—1860年卢伊塔，1863—1864年胡森，1864—1902年胡迈德·本·卢伊塔）与拉海塔（北部沿岸之达尔达尔；WorldStatesmen至约1839年为示意，1862年起有年代），'
    '在与意大利（拉海塔，1880年9月20日）及法国（拉海塔1885年1月10日，戈巴德1885年2月2日）订约之前，均无一在位见于同时代记载；阿比尔称塔朱拉以外之沿岸苏丹国为“无政治或商业意义之衰败小村”'
    '（英文维基《塔朱拉》）。S325所提莫兰《阿法尔历史辞典》（2003年）未能获阅；如其载有系年之在位，可于第三阶段收尾时重检（S331）')
X('Regional administrations of Somalia (Puntland from 1998; Jubaland 1998–1999 and from 2013; Southwestern Somalia 2002–2006 and South West State from 2014; Galmudug '
  'from 2006; Maakhir 2007–2009; Northland 2008; Himan and Heeb 2008–2015; Azania 2011–2013; Khatumo 2012–2017 and the Northeastern State from 2023; Hirshabelle from 2016)',
  '索马里地方行政（1998年起邦特兰；1998—1999年与2013年起朱巴兰；2002—2006年西南索马里与2014年起西南州；2006年起加尔穆杜格；2007—2009年马希尔；2008年北方国；2008—2015年希曼与赫卜；2011—2013年阿扎尼亚；'
  '2012—2017年哈图莫与2023年起东北州；2016年起希尔谢贝利）', 1998, 2026, XA, YR, 'i1', FRS, X2(W, SOW, WSS),
  'Recorded under R5 a (S322 C079; S331 D9 a): each of these governments claimed only to be a state of Somalia, a unit of the federal state it sought to restore or join, '
  'and none proclaimed independence (I1, I3), even while no central government existed (Puntland 1998–2000, Jubaland 1998–1999); Puntland\'s and Jubaland\'s breaks with the '
  'federal government (2024) and their self-administration "until a mutually accepted constitution" do not proclaim a state. Their territory counts to nobody in 1998–2000 '
  'and to the Federal Republic (P01343) after 2000 (§7b). Somaliland (P01320), which proclaimed independence, is a polity',
  '依R5 a记录（S322 C079；S331 D9 a）：上述各政府皆仅自称为索马里之一州，即其谋求恢复或加入之联邦国家之单位，均未宣布独立（I1、I3），即便于无中央政府之时（1998—2000年之邦特兰、1998—1999年之朱巴兰）亦然；'
  '邦特兰与朱巴兰与联邦政府决裂（2024年）并“在双方接受之宪法前”自治，亦未宣布建国。其领土1998—2000年不计入任何政体，2000年后计入联邦共和国（P01343）（§7b）。宣布独立之索马里兰（P01320）为政体')
X('Interim Government of Somalia and the rival interim presidencies (Ali Mahdi 1991–1997; the Aidids 1995–1998; the National Salvation Council 1997–2000)',
  '索马里临时政府与对立之临时总统（1991—1997年阿里·马赫迪；1995—1998年艾迪德父子；1997—2000年救国委员会）', 1991, 2000, XA, XA, 'i3', SDR, X2(W, SOW, WSS),
  'Fails I3 (S331 D9 a; S32 I3 case note): Ali Mahdi Muhammad was named interim president by the USC Manifesto group (January 1991), Mohamed Farrah Aidid and his son claimed the '
  'presidency "in opposition" (1995–1998) and the Sodere National Salvation Council (1997) had five co-chairmen; each held only its own part of Mogadishu and its clan '
  'territories, none governed the state\'s territory or was recognised, and the UN declared Somalia "without a government" (1992–2000). The Somali state is counted again from '
  'the Transitional National Government (P01343, 2000)',
  '不符I3（S331 D9 a；S32之I3案例说明）：阿里·马赫迪·穆罕默德由索马里联合大会“宣言”派推为临时总统（1991年1月），穆罕默德·法拉赫·艾迪德及其子“以反对派身份”自称总统（1995—1998年），索德雷救国委员会（1997年）设五名共同主席；'
  '各方仅据摩加迪沙之一部及其氏族领地，无一治理国家领土或获承认，联合国宣布索马里“无政府”（1992—2000年）。索马里国家自过渡全国政府（P01343，2000年）起重新计算')

# ------------------------------------------------------------------ 10. relations: none new (the successions are in the data)

# ------------------------------------------------------------------ 11. administrations (W10)
ADS = X2(W, ERW, DJW, SOW, WSR, WSD, WSS)
AD = []
for nm, nz, typ, s_, e_, sp, ep, ids, nat, cc, q, cert, nen, nzh in [
        ('Italian Eritrea (1882–1941)', '意属厄立特里亚（1882—1941年）', 'colony', 1882, 1941, XA, XA, ITA, '', 'ERI', 'Q1232988', CT,
         'W10 (S331; S322 C064): Assab, bought for the Rubattino company (1869–1870) and taken over by the Italian government (5 July 1882), Massawa (6 February 1885) and the '
         'highlands to Asmara (1889), made the colony of Eritrea (1 January 1890); the base of the wars with Ethiopia (1895–1896, 1935–1936); from 1 June 1936 the governorate of '
         'Eritrea in Italian East Africa, with Tigray; ended by the British conquest (Keren 27 March, Asmara 1 April, Massawa 8 April 1941; Assab 11 June 1941).',
         'W10（S331；S322 C064）：阿萨布，为鲁巴蒂诺公司购得（1869—1870年），1882年7月5日由意大利政府接管，马萨瓦（1885年2月6日）及至阿斯马拉之高原（1889年），1890年1月1日设厄立特里亚殖民地；'
         '对埃塞俄比亚战争之基地（1895—1896年、1935—1936年）；1936年6月1日起为意属东非之厄立特里亚总督辖区（含提格雷）；英军征服终之（克伦3月27日、阿斯马拉4月1日、马萨瓦1941年4月8日；阿萨布1941年6月11日）。'),
        ('French Somaliland (1883–1967)', '法属索马里兰（1883—1967年）', 'colony', 1883, 1967, XA, XA, f'{FR3};{VCH};{FR4};{FR5}', '', 'DJI', 'Q333126', CT,
         'W10 (S331; S322 C064): Obock, bought in 1862 and occupied on 29 December 1883, the protectorates over Tadjoura (1884), Gobaad and Rahayta (1885) and the Gadabuursi '
         'coast, the capital moved to Djibouti (1894–1896), named the French Somali Coast (20 May 1896); under Vichy (16 June 1940 – 28 December 1942) and blockaded, then Free '
         'French; an overseas territory (27 October 1946), the referendums of 1958 and 1967, until it became the French Territory of the Afars and the Issas (5 July 1967). The '
         'sultanate of Tadjoura had ended under the Egyptian garrison (1875) before the French protectorate.',
         'W10（S331；S322 C064）：1862年购得、1883年12月29日占领之奥博克，对塔朱拉（1884年）、戈巴德与拉海塔（1885年）及加达布尔西沿岸之保护，首府迁吉布提（1894—1896年），1896年5月20日定名法属索马里海岸；'
         '维希政权治下（1940年6月16日—1942年12月28日）并遭封锁，后归自由法国；1946年10月27日为海外领地，1958与1967年公投，至改为法属阿法尔和伊萨领地（1967年7月5日）。塔朱拉苏丹国已于法国保护之前终于埃及驻军（1875年）。'),
        ('French Territory of the Afars and the Issas (1967–1977)', '法属阿法尔和伊萨领地（1967—1977年）', 'colony', 1967, 1977, XA, XA, FR5, '', 'DJI', 'Q1450765', CT,
         'W10 (S331; S322 C064): French Somaliland renamed after the referendum of 19 March 1967 (5 July 1967), an overseas territory under high commissioners with Ali Aref '
         'Bourhan and Abdallah Mohamed Kamil as presidents of the government council, until independence as the Republic of Djibouti (27 June 1977).',
         'W10（S331；S322 C064）：1967年3月19日公投后由法属索马里兰改名（1967年7月5日），为高级专员治下之海外领地，阿里·阿雷夫·布尔汉与阿卜杜拉·穆罕默德·卡米勒相继任政府委员会主席，至以吉布提共和国独立（1977年6月27日）。'),
        ('British Military Administration of Eritrea (1941–1952)', '英国对厄立特里亚之军事管理（1941—1952年）', 'military_occupation', 1941, 1952, XA, XA, UK, '', 'ERI',
         'Q136498582', CT,
         'W10 (S331; S322 C064): the former Italian colony under British military administrators and chief administrators after the Italian surrender (19 May 1941), with the '
         'Italian law and officials partly kept, the UN commission and General Assembly resolution 390 (1950), the UN Transitional Administration (19 February 1951), until '
         'Eritrea was federated with Ethiopia (15 September 1952; X1410).',
         'W10（S331；S322 C064）：意大利投降（1941年5月19日）后原意大利殖民地由英国军事行政长官与首席行政长官治理，部分保留意大利法律与官员，联合国委员会与大会第390号决议（1950年），联合国过渡行政（1951年2月19日），'
         '至厄立特里亚与埃塞俄比亚联邦（1952年9月15日；X1410）。'),
        ('British Military Administration of Somalia (1941–1950)', '英国对索马里之军事管理（1941—1950年）', 'military_occupation', 1941, 1950, XA, XA, UK, '', 'SOM;ETH', '', CT,
         'W10 (S331; S322 C064): Italian Somaliland, taken in February 1941 (Mogadishu 25 February), under British chief political officers and chief administrators, with the '
         'Ogaden held from it until it was returned to Ethiopia (1948; the Haud and Reserved Areas from British Somaliland in 1955), the Somali Youth League and the Mogadishu '
         'riots of January 1948, until the UN trust territory under Italian administration (1 April 1950).',
         'W10（S331；S322 C064）：1941年2月攻取之意属索马里兰（摩加迪沙2月25日），由英国首席政治官员与首席行政长官治理，并自此管辖欧加登至其归还埃塞俄比亚（1948年；豪德与保留区于1955年由英属索马里兰移交），'
         '索马里青年联盟与1948年1月摩加迪沙骚乱，至联合国托管、由意大利管理（1950年4月1日）。'),
        ('Trust Territory of Somaliland (1950–1960)', '索马里兰托管领土（1950—1960年）', 'trust_territory', 1950, 1960, XA, XA, ITR, '', 'SOM', 'Q616221', CT,
         'W10 (S331; S322 C064): the former Italian Somaliland as a UN trust territory under Italian administration for ten years (General Assembly resolution 289, 1949; from 1 '
         'April 1950), with an elected Legislative Assembly and a Somali government under Prime Minister Abdullahi Issa (29 February 1956), until independence and union with '
         'Somaliland as the Somali Republic (1 July 1960).',
         'W10（S331；S322 C064）：原意属索马里兰作为联合国托管领土由意大利管理十年（1949年大会第289号决议；1950年4月1日起），设民选立法会议与阿卜杜拉希·伊萨总理领导之索马里政府（1956年2月29日），'
         '至独立并与索马里兰合组索马里共和国（1960年7月1日）。')]:
    AD.append(d.add_administration(name_en=nm, name_zh=nz, type=typ, start=s_, end=e_, start_precision=sp, end_precision=ep, admin_polity_ids=ids,
                                   native_polity_id=nat, present_day_codes=cc, wikidata=q, certainty=cert, source=ADS, note_en=nen, note_zh=nzh))

# ------------------------------------------------------------------ 11b. Cliopatria crosswalk (v0.21, cloned 2026-11-30)
for pid_, name, rel_, q, nen, nzh in [
        (DRG, 'Ethiopia', 'part', 'Q115', 'The 1960–1991 snapshot (1,255.3 thousand km² with Eritrea) runs through the restored empire and the Derg; this polity is 1974–1991',
         '1960—1991年快照（连厄立特里亚1,255.3千平方公里）贯穿复辟之帝国与德尔格；本政体为1974—1991年'),
        (FDR, 'Ethiopia', 'part', 'Q115', 'Snapshots 1992–2013 (1,128.5) and 2014–2024 (1,128.1); this polity is from 1991 (date_check)', '快照1992—2013年（1,128.5）与2014—2024年（1,128.1）；本政体自1991年起（date_check）'),
        (ERI, 'State of Eritrea', 'same', 'Q986', 'One snapshot 1992–2024 (126.8); the polity starts in 1991 (date_check: start −1)', '一个快照1992—2024年（126.8）；本政体始于1991年（date_check：起始−1）'),
        (DJI, 'Republic of Djibouti', 'same', 'Q977', 'Snapshots 1979–1991 (22.2) and 1992–2024 (22.1); the polity starts in 1977 (date_check: start −2)',
         '快照1979—1991年（22.2）与1992—2024年（22.1）；本政体始于1977年（date_check：起始−2）'),
        (SR, 'Federal Republic of Somalia', 'part', 'Q1045', 'Snapshots 1960–1962 (645.8) and 1963–2024 (646.5) run through all the Somali states, with Somaliland; this polity is '
         '1960–1969', '快照1960—1962年（645.8）与1963—2024年（646.5）贯穿各索马里国家，含索马里兰；本政体为1960—1969年'),
        (SDR, 'Federal Republic of Somalia', 'part', 'Q1045', 'The 1963–2024 snapshot (646.5, with Somaliland); this polity is 1969–1991', '1963—2024年快照（646.5，含索马里兰）；本政体为1969—1991年'),
        (FRS, 'Federal Republic of Somalia', 'part', 'Q1045', 'The 1963–2024 snapshot (646.5) includes Somaliland and the years 1991–2000 without a government; this polity is from 2000',
         '1963—2024年快照（646.5）含索马里兰及1991—2000年无政府之年；本政体自2000年起')]:
    d.set_crosswalk(pid_, name, relation=rel_, wikidata=q, source=CLIO, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 11c. flags (§7c): the national flags (Commons files checked through the enwiki API)
for pid_, s_, e_, f_, en, zh, cert, nen, nzh in [
        (DRG, 1975, 1987, 'Flag of Ethiopia (1975–1987).svg', 'Flag of the Provisional Military Government', '临时军政府国旗', PB,
         'The green, yellow and red tricolour with the Derg\'s emblem as the state flag (the plain tricolour in civil use); years by the Commons file and enwiki "Flag of Ethiopia"',
         '绿黄红三色旗，加德尔格国徽为国家旗（民用为素色三色旗）；年代据维基共享资源文件与英文维基“Flag of Ethiopia”'),
        (DRG, 1987, 1991, 'Flag of Ethiopia (1987–1991).svg', 'Flag of the People\'s Democratic Republic of Ethiopia', '埃塞俄比亚人民民主共和国国旗', PB,
         'The tricolour with the emblem of the PDRE (constitution of 1987)', '加人民民主共和国国徽之三色旗（1987年宪法）'),
        (FDR, 1991, 1996, 'Flag of Ethiopia (1991–1996).svg', 'Flag of the Transitional Government of Ethiopia', '埃塞俄比亚过渡政府国旗', PB,
         'The plain green, yellow and red tricolour under the Transitional Government, until the flag of 31 October 1996', '过渡政府时期之素色绿黄红三色旗，至1996年10月31日之国旗'),
        (FDR, 1996, 2009, 'Flag of Ethiopia (1996–2009).svg', 'Flag of Ethiopia', '埃塞俄比亚国旗', CT,
         'The tricolour with the blue disc and pentagram, adopted on 31 October 1996 (enwiki)', '加蓝色圆盘与五角星之三色旗，1996年10月31日采用（英文维基）'),
        (FDR, 2009, '', 'Flag of Ethiopia.svg', 'Flag of Ethiopia', '埃塞俄比亚国旗', CT,
         'The same design with the emblem\'s shades fixed by the Federal Flag Proclamation 654/2009', '同一图案，其国徽色调由2009年第654号《联邦国旗公告》确定'),
        (ERI, 1993, 1995, 'Flag of Eritrea (1993–1995).svg', 'Flag of Eritrea', '厄立特里亚国旗', CT,
         'The EPLF layout with the gold wreath in the red triangle, first officially hoisted on 24 May 1993 (enwiki)', '厄人阵旗之布局，红色三角内加金色花环，1993年5月24日首次正式升起（英文维基）'),
        (ERI, 1995, '', 'Flag of Eritrea.svg', 'Flag of Eritrea', '厄立特里亚国旗', CT,
         'The flag with the standardised wreath of thirty leaves, adopted on 5 December 1995 (enwiki)', '花环叶数定为三十之国旗，1995年12月5日采用（英文维基）'),
        (DJI, 1977, '', 'Flag of Djibouti.svg', 'Flag of Djibouti', '吉布提国旗', CT,
         'Light blue and green with a white triangle and red star, first raised on 27 June 1977 (enwiki; WorldStatesmen)', '浅蓝与绿色，加白色三角与红星，1977年6月27日首次升起（英文维基；WorldStatesmen）'),
        (SR, 1960, 1969, 'Flag of Somalia.svg', 'Flag of Somalia', '索马里国旗', CT,
         'The white star on light blue adopted in the trust territory on 12 October 1954 and kept by the republic (enwiki)', '托管领土于1954年10月12日采用之浅蓝底白星旗，共和国沿用（英文维基）'),
        (SDR, 1969, 1991, 'Flag of Somalia.svg', 'Flag of Somalia', '索马里国旗', CT, 'The flag of 1954, kept', '沿用1954年之国旗'),
        (FRS, 2000, '', 'Flag of Somalia.svg', 'Flag of Somalia', '索马里国旗', CT, 'The flag of 1954, kept', '沿用1954年之国旗'),
        (SLD, 1996, '', 'Flag of Somaliland.svg', 'Flag of Somaliland', '索马里兰国旗', CT,
         'Green, white and red with a black star and the shahada, adopted on 14–15 October 1996 and in art. 7 of the constitution of 2001; the earlier flag of 1991–1996 has no '
         'Commons file and is not entered', '绿白红三色加黑星与清真言，1996年10月14—15日采用，载于2001年宪法第7条；1991—1996年之旧旗无维基共享资源文件，不录')]:
    d.add_flag(pid_, start=s_, end=e_, commons_file=f_, evidence='official', source=SRC[pid_], name_en=en, name_zh=zh, certainty=cert, note_en=nen, note_zh=nzh)

# ------------------------------------------------------------------ 12. phase ratings (rubric v2.1, standards §9)
def g(grade_, en, zh):
    return (grade_, en, zh)
def CC(econ, mil, cult, tech, gov, soc):
    return dict(econ=econ, mil=mil, cult=cult, tech=tech, gov=gov, soc=soc)
OR = g('C', 'Ordinary for the region and period.', '本地区同期一般水平。')
POOR = g('D', 'Widespread poverty.', '普遍贫困。')
FAM = g('D', 'Famine and mass displacement.', '饥荒与大规模流离。')
REP = g('D', 'Mass repression and killings.', '大规模镇压与杀戮。')
WAR = g('D', 'Civil war and insurgencies.', '内战与叛乱。')
AID = g('D', 'Aid-dependent; collapsed public finance.', '依赖援助；公共财政崩溃。')
RT = {
  DRG: [CC(g('D', 'Nationalisations and land reform; output fell.', '国有化与土地改革；产出下降。'), g('C', 'Wars in Eritrea and the Ogaden border.', '厄立特里亚与欧加登边境之战。'), OR, OR,
           g('D', 'Collective junta purging itself.', '集体军政内部清洗。'), REP),
        CC(g('D', 'Command economy and collectivisation.', '指令经济与集体化。'), g('B', 'Soviet-armed army drove Somalia out.', '苏式装备之军队逐出索马里。'), g('C', 'Literacy campaign.', '扫盲运动。'), OR,
           g('C', 'Centralised military dictatorship.', '中央集权之军事独裁。'), FAM),
        CC(g('D', 'Collapse of the command economy.', '指令经济崩溃。'), g('D', 'Defeated by the EPRDF and the EPLF.', '为埃革阵与厄人阵所败。'), OR, OR, g('D', 'One-party state in collapse.', '濒于崩溃之一党制国家。'), WAR)],
  FDR: [CC(g('D', 'Recovery from war and famine.', '自战争与饥荒中恢复。'), OR, OR, OR, g('C', 'Transitional charter; ethnic federalism.', '过渡宪章；民族联邦制。'), POOR),
        CC(g('B', 'Developmental state; rapid growth from 2004.', '发展型国家；2004年起高速增长。'), g('B', 'Won the war with Eritrea; intervened in Somalia.', '赢得对厄战争；干预索马里。'), OR, OR,
           g('C', 'Dominant-party federal republic.', '一党独大之联邦共和国。'), POOR),
        CC(g('B', 'Double-digit growth; the Renaissance Dam.', '两位数增长；复兴大坝。'), OR, OR, OR, g('D', 'Protests and states of emergency.', '抗议与紧急状态。'), POOR),
        CC(g('B', 'Growth and liberalisation.', '增长与自由化。'), OR, g('C', 'Prisoners freed; press opened.', '释放囚犯；开放新闻。'), OR, g('C', 'Reform and the Prosperity Party.', '改革与繁荣党。'), POOR),
        CC(g('D', 'War costs and debt distress.', '战争开支与债务困境。'), g('C', 'Won back Tigray with Eritrean aid.', '借厄立特里亚之助收复提格雷。'), OR, OR, g('D', 'Civil war in the north.', '北方内战。'), FAM),
        CC(g('C', 'Growth with currency float and debt restructuring.', '增长并汇率浮动与债务重组。'), g('C', 'Insurgencies in Amhara, Oromia and Tigray.', '阿姆哈拉、奥罗米亚与提格雷之叛乱。'), OR, OR,
           g('D', 'Election without Tigray; renewed war.', '提格雷未参与之选举；战事复起。'), WAR)],
  ERI: [CC(g('D', 'Economy ruined by thirty years of war.', '三十年战争毁坏之经济。'), OR, OR, OR, g('C', 'Provisional government of the EPLF.', '厄人阵之临时政府。'), POOR),
        CC(g('C', 'Reconstruction and the nakfa.', '重建与纳克法。'), g('C', 'Clashes with Yemen and Sudan.', '与也门及苏丹之冲突。'), OR, OR, g('C', 'Single-party state; constitution unapplied.', '一党制国家；宪法未施行。'), POOR),
        CC(g('D', 'War economy; deportations.', '战争经济；驱逐。'), g('C', 'Mass army held the trenches until May 2000.', '庞大军队守堑壕至2000年5月。'), OR, OR, g('C', 'Wartime single-party rule.', '战时一党统治。'), POOR),
        CC(g('D', 'Isolated, stagnant economy.', '封闭停滞之经济。'), g('C', 'Large conscript army; national service.', '庞大征兵军队；国民服役。'), g('D', 'Press closed; religions restricted.', '关闭报刊；限制宗教。'), OR,
           g('D', 'Personal rule; no elections.', '个人统治；无选举。'), g('D', 'Indefinite conscription; mass flight.', '无限期征兵；大规模出逃。')),
        CC(g('D', 'Little opening; mining exports.', '几无开放；矿产出口。'), g('C', 'Fought in Tigray; occupied border districts.', '于提格雷作战；占领边境诸区。'), g('D', 'Press and religions restricted.', '报刊与宗教受限。'), OR,
           g('D', 'Personal rule; no elections.', '个人统治；无选举。'), g('D', 'Indefinite conscription; mass flight.', '无限期征兵；大规模出逃。'))],
  DJI: [CC(g('C', 'Port and rail to Addis Ababa.', '港口与通往亚的斯亚贝巴之铁路。'), g('D', 'French garrison for defence.', '依赖法国驻军防务。'), OR, OR, g('C', 'Presidential rule with ethnic balance.', '兼顾族群平衡之总统统治。'), POOR),
        CC(g('C', 'Port services; refugees.', '港口服务；难民。'), g('D', 'French garrison for defence.', '依赖法国驻军防务。'), OR, OR, g('C', 'One-party state.', '一党制国家。'), POOR),
        CC(g('C', 'Port economy; war costs.', '港口经济；战争开支。'), g('D', 'Held the north with French help.', '借法国之助守住北方。'), OR, OR, g('C', 'Limited multiparty system.', '有限多党制。'), WAR),
        CC(g('B', 'Ports, free zones and foreign bases.', '港口、自贸区与外国基地。'), OR, OR, OR, g('C', 'Dominant-party presidency; limits removed.', '一党独大之总统制；取消任期限制。'), POOR)],
  SR: [CC(g('D', 'Pastoral economy; foreign aid.', '游牧经济；外援。'), g('D', 'Lost the 1964 border war.', '1964年边界战争失利。'), OR, OR, g('C', 'Parliamentary democracy; clan parties.', '议会民主；氏族政党。'), POOR),
       CC(g('D', 'Pastoral economy; foreign aid.', '游牧经济；外援。'), OR, OR, OR, g('C', 'Détente; election of 1969.', '缓和；1969年选举。'), POOR)],
  SDR: [CC(g('C', 'Nationalisations; public works.', '国有化；公共工程。'), g('B', 'Soviet-armed army, the region\'s largest.', '苏式装备之军队，本地区最大。'), g('B', 'Somali script and literacy campaigns.', '索马里文字与扫盲运动。'), OR,
           g('C', 'Military council rule.', '军事委员会统治。'), g('D', 'Drought of 1974–1975.', '1974—1975年旱灾。')),
        CC(g('D', 'Debt and dependence on aid.', '债务与依赖援助。'), g('D', 'Lost the Ogaden War.', '欧加登战争失利。'), OR, OR, g('D', 'One-party clan dictatorship.', '一党制氏族独裁。'), g('D', 'Refugees; clan repression.', '难民；氏族镇压。')),
        CC(g('D', 'Economic collapse.', '经济崩溃。'), g('D', 'Lost the north and the south.', '失北方与南方。'), OR, OR, g('D', 'State collapse.', '国家崩溃。'), REP)],
  SLD: [CC(g('D', 'Ruined towns; remittances.', '城镇残破；侨汇。'), g('D', 'SNM factions fought each other.', '索马里民族运动各派相攻。'), OR, OR, g('C', 'Clan conference government.', '氏族会议政府。'), POOR),
        CC(g('C', 'Livestock exports through Berbera.', '经柏培拉之牲畜出口。'), OR, OR, OR, g('C', 'Hybrid clan and elected institutions.', '氏族与民选混合机构。'), POOR),
        CC(g('C', 'Remittances and livestock trade.', '侨汇与牲畜贸易。'), OR, OR, OR, g('B', 'Peaceful elected transfers of power.', '经选举和平移交权力。'), POOR),
        CC(g('C', 'Berbera port expansion.', '柏培拉港扩建。'), g('D', 'Lost Las Anod and the east.', '失拉斯阿诺德与东部。'), OR, OR, g('B', 'Elected government; first recognition.', '民选政府；首获承认。'), POOR)],
  FRS: [CC(g('D', 'No national economy; remittances.', '无全国经济；侨汇。'), g('D', 'No army beyond militias.', '除民兵外无军队。'), OR, OR, g('D', 'Government confined to parts of the capital.', '政府局促于首都部分地区。'), WAR),
        CC(g('D', 'No national economy; remittances.', '无全国经济；侨汇。'), g('D', 'Lost Mogadishu to the Islamic Courts.', '摩加迪沙失于伊斯兰法院。'), OR, OR, g('D', 'Government in exile and provincial towns.', '政府流亡并居外省城镇。'), WAR),
        CC(AID, g('D', 'Depended on Ethiopian troops.', '依赖埃塞俄比亚军队。'), OR, OR, g('D', 'Weak transitional government.', '虚弱之过渡政府。'), WAR),
        CC(AID, g('D', 'Depended on AMISOM.', '依赖非盟特派团。'), OR, OR, g('D', 'Weak transitional government.', '虚弱之过渡政府。'), FAM),
        CC(g('D', 'Aid-dependent recovery.', '依赖援助之恢复。'), g('D', 'Depended on AMISOM.', '依赖非盟特派团。'), OR, OR, g('C', 'Federal institutions formed.', '组建联邦机构。'), WAR),
        CC(g('D', 'Debt relief process; aid-dependent.', '债务减免进程；依赖援助。'), g('D', 'Depended on AMISOM.', '依赖非盟特派团。'), OR, OR, g('D', 'Disputed mandate extension.', '有争议之任期延长。'), WAR),
        CC(g('D', 'Debt relief (2023); drought and aid cuts.', '债务减免（2023年）；旱灾与援助削减。'), g('C', 'Offensive against al-Shabaab, then reverses.', '对青年党之攻势，后遭挫败。'), OR, OR,
           g('D', 'Mandate expired; court ruling rejected.', '任期届满；拒绝法院裁决。'), WAR)],
  TDJ: [CC(g('C', 'Caravan port for Shewa and Aussa.', '绍阿与奥萨之商队港口。'), g('D', 'Sacked by the Mudaito (1814).', '为穆代托人所劫（1814年）。'), g('C', 'Islamic port town.', '伊斯兰港城。'), OR, g('C', 'Dardar with clan chiefs.', '达尔达尔与诸氏族首领。'), OR),
        CC(g('C', 'Slave and ivory exports.', '奴隶与象牙出口。'), g('D', 'Paid tribute; taken by Egypt.', '纳贡；为埃及所取。'), g('C', 'Islamic port town.', '伊斯兰港城。'), OR, g('C', 'Treaties with Aden and France.', '与亚丁及法国订约。'),
           g('D', 'Major slave market.', '主要奴隶市场。'))]}
def rate(sid, gr, src):
    f = {}
    for dim, (grade_, en, zh) in gr.items():
        assert len(en.split()) <= 25 and len(zh) <= 50, (sid, dim, en, len(en.split()), zh, len(zh))
        assert grade_ in ('S', 'A', 'B', 'C', 'D'), (sid, dim, grade_)
        f[dim] = grade_; f[f'{dim}_why_en'] = en; f[f'{dim}_why_zh'] = zh
    d.set_rating(sid, source=src, rated_on=DATE, **f)
for pid_ in ALL:
    rows_ = ph_rows(pid_)
    assert len(rows_) == len(RT[pid_]), (pid_, len(rows_), len(RT[pid_]))
    for (sid, s, e), gr in zip(rows_, RT[pid_]):
        rate(sid, gr, SRC[pid_])
for pid_ in NEWP:
    d.delete_rating(pid_, reason='every phase graded under rubric v2.1 (standards v1.35 §9, V45)', source=W)

# ------------------------------------------------------------------ 13. nominal years asserted (V46); rulers inside spans
import nominal_labels
for pid_ in ALL:
    for sp_ in d.spans(pid_):
        bad = nominal_labels.check(sp_['note_en'], sp_['note_zh'])
        assert not bad, (pid_, sp_['span_no'], bad)
    for r in d.out_of_span_rulers(pid_):
        raise AssertionError(('ruler outside the spans', r['ruler_id'], r['name_en'], r['start'], r['end']))

d.save()
for pid_ in ALL:
    print(pid_, d.label(pid_), 'phases:', [x['phase_id'] for x in sorted(d.phases(pid_), key=lambda q: int(q['start']))],
          'labels:', [nominal_labels.labels(s['note_en'], s['note_zh']) for s in d.spans(pid_)])
print('rulers: checked', N_SET, 'added', N_ADD, 'deleted', N_DEL, '; totals', {p: len(d.rulers(p)) for p in ALL})
print('events:', EV_IDS[0], '…', EV_IDS[-1], len(EV_IDS), '| records', XS, '| administrations', AD)
