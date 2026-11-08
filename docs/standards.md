# Historical Polities v2 — Data Standards

**Status:** **v1.26** (amendments to frozen v1.0) · 2026-11-07
Version history: v0.1 (S01) draft → v0.2 (S02) member rule, ruler appendix → v0.3 (S03) duration and Overall, government types → v1.0 (S04) final decisions → **v1.1 (S05)** area/population stored in `measures.csv`; all nine grades stored per phase; §6.1 uncertain dates (proposed) → **v1.2 (S07)** ruler role `effective_ruler` → **v1.3 (S12)** §3.3 restoration test made explicit (five criteria, applied to every candidate pair regardless of labels); §3.4 and §2 I5 cases resolved → **v1.4 (S12)** R1 note on constitutional changes in monarchies (case by case); §8 note on names → **v1.5 (S13)** ruler alternative names (A.1, A.5) → **v1.6 (S14)** §3.3a gaps within a polity → **v1.7 (S16)** R1: renaming is not re-proclamation; §3.3a dependency gaps → **v1.8 (S18)** A.5: English alternative names for Sinosphere rulers; Chinese era-name form 明成祖（永乐） → **v1.9 (S20)** §3.3a dependency gaps require internal self-government; R1/R2 for republics (a republic continues through coups and new constitutions unless the state collapses and is re-founded). → **v1.10 (S21)** R2 title rule: a new house ruling through figurehead monarchs starts a new polity when it takes the monarch's title, not when it takes power. → **v1.11 (S25)** R2 internal/external test: an internal takeover is a phase unless historiography treats the new house as a distinct state; external conquest still splits. End notes state why a polity ends and how long it continued nominally. → **v1.12 (S26)** I5 confederations: a confederation is a polity when it has standing common institutions acting externally; its members qualify only by the vassal tests V1–V3 (plus a significance filter). → **v1.13 (S31b)** §3.3a: the note of every span after a gap opens with the gap and its cause ("After a gap (A–B: cause), …"); validator warning (V6). → **v1.14 (S38)** R1 communist party-states: the end of a communist party-state by a new constitution starts a new polity even under the same leaders (cf. Commonwealth realm → republic); so does its establishment inside an existing state, unless the regime that founded the polity built it step by step. → **v1.15 (S44)** §3.2 personal unions: a realm that shares its monarch with another state continues as its own polity while it remains a separate kingdom; it ends at formal union, incorporation, external conquest or I2. → **v1.16 (S49, Xuhui)** I4 case note on traditional and legendary starts: a traditional start is kept only on a narrative tradition about a possibly historical founder; a period known only from royal genealogy or from legend starts the polity at its first attested ruler, and the span note records the traditional (nominal) start. → **v1.17 (S50)** §3.2: the Kalmar Union is a personal union (the v1.15 text listed it as a formal union); Denmark, Norway and Sweden continue through it, and Norway ends in 1537 (made a Danish province). → **v1.18 (S51)** I5 significance filter: an entry whose start is cut by the filter (or by the year sovereignty began) records the earlier start of the same state in the first span's note as "Nominal start: YEAR (what; reason)" / "名义起始：YEAR年（……）"; Liechtenstein counted from 1806. → **v1.19 (S52, Xuhui)** R1 / v1.7: a change of the ruler's title or the state's name (emperor included) starts a new polity only together with (a) a change of state form, (b) a formal union of two polities into one state, or (c) a new constitution or fundamental law enacted with it; the R1 examples Tsardom of Russia → Russian Empire (1721) and Kingdom of Great Britain → United Kingdom (1801) are withdrawn (Great Britain and the United Kingdom one polity 1707–; Archduchy of Austria and Austrian Empire one polity 1453–1867; Russia 1721 applied in G09, the Korean Empire 1897 rechecked at 2.14). → **v1.20 (S55, Xuhui)** R1 / v1.14 (1): after the deletion of the party's leading role, the remainder is a new polity only if the state is re-founded (new name, new constitution or new head-of-state order: ČSFR, Republic of Poland, Republic of Bulgaria); a state that carries on under its old name and constitution until it dissolves or merges keeps the remainder as its final phase (GDR to 1990, USSR to 1991). This replaces the S53 working rule of "a remainder under about a year is a phase"; Mongolia 1990/1992 is left for later discussion. → **v1.21 (S60)** Mongolia 1990 under v1.20 (the May 1990 amendments created the presidency: re-founded state); armed re-foundation of a republic written into v1.9 (S42 D4); Korea 1897 under v1.19 (Joseon and the Korean Empire one polity 1392–1905); I5 clarified (V3 external action: Goryeo 1270–1356 vs the Rus model; appointed offices fail V1: Kalmyk 1724). → **v1.22 (S61–S62, Xuhui)** I2 rewritten as three tests (T1 foreign relations, T2 government, T3 states created by a patron), with agency and limits passing; dominions counted from the Statute of Westminster (1931/1942/1947); occupation-era states from the end of the occupation authority; Napoleonic and Russian-protected clients with installed rulers or governments excluded; dependency gaps Afghanistan 1879–1919 and Bhutan 1910–1971; gap Haiti 1915–1934. → **v1.23 (S63)** §3.2 composite monarchies: a composite monarchy whose crowns keep their own institutions is a personal union of the crowns, not a polity; incorporation ends the absorbed crown and continues the other (Nueva Planta: Aragon ends 1716, Castile continues as the Kingdom of Spain 1230–1873); marriage counts, a rival claim does not; the Commonwealth realms are one union from 1931 (Ireland to 1949); I5 filter adds Brandenburg 1356 and states Austria's 1453 basis; `member_of` HRE for Imperial Estates. → **v1.24 (S64)** I4 midpoint test: tier A if a contemporary written record names the polity or its ruler within the first half of its years, otherwise B (C unchanged); the first span's note records the first contemporary record; applied to the oral-tradition kingdoms of G05–G06, the Inca, five sweep cases and the Asian B tiers (Kozhikode and Kenesary's khanate → A); Lydia from Gyges, Bono from c. 1450, Mutapa ends 1884. → **v1.25 (S65–S66, Xuhui)** §8 labels: two-thirds rule with the conventional form for polities whose official name changed (Joseon, Electorate of Saxony, Archduchy of Austria, Electorate of Bavaria, Electorate of Hanover, Crown of Castile, Egypt (Muhammad Ali dynasty)); current states take their full official name; lower-case "dynasty"; enwiki word order with family consistency; Chinese sources; qualifiers; present-day codes by the core rule. → **v1.26 (S66a, Xuhui)** present-day codes list every present-day state the polity covered, core state(s) first (replaces the v1.25 core-only rule; full assignment in Stage 3). From now on, changes are made by amendment: note what changed and why in a session report, and bump the version (v1.1, …).
**Legend:** ✅ agreed · 🟡 proposed, needs confirmation · ❓ open question. In v1.0 all rules are agreed unless marked; the remaining ❓ items are optional future extensions.

This document defines what counts as a polity, where one polity ends and the next begins, and how every field is recorded. Every later step depends on it. When the standard and the data disagree, either the data is fixed or the standard is amended here, with the change noted in a session report.

---

## 1. Core concepts

| Term | Definition |
|---|---|
| **Polity** 政权 | ✅ A political regime or dynasty exercising high sovereignty and de facto independence over a territory. The unit is the *regime/dynasty*, not the long-run "country" (e.g. the French Third and Fifth Republics are separate polities). |
| **Span** 存续区间 | ✅ A continuous period during which a polity exists. Most polities have one span; a restored polity can have several, separated by gaps (§3.3). |
| **Lineage** 谱系 | ✅ An optional grouping of consecutive polities that historiography treats as successive forms of the same state tradition in the same core territory (e.g. *France*: Kingdom of France → First Republic → … → Fifth Republic). A polity belongs to at most one lineage. A lineage is a navigation aid, not a polity, and carries no ratings. |
| **Phase** 阶段 | A sub-period of a polity used for dynamic attributes and ratings. Phases tile the polity's spans without overlap. |

## 2. Inclusion criteria

A polity is included if it meets **all** of I1–I4.

**I1 — De facto independence** ✅
The regime controls its own internal administration, armed forces, revenue and, in practice, foreign relations and war. Nominal suzerainty does not disqualify (e.g. the Tahirids under the Abbasids; member states of the Holy Roman Empire that conducted their own diplomacy and wars).

**I2 — Exclusions** ✅ (v1.22, S61–S62)
Not included: colonies, protectorates, states bound by a subsidiary alliance or exclusive agreement, occupation administrations, and puppet states (e.g. Manchukuo). A polity fails I2, and **ends** or has a gap (§3.3a), in the year it fails any of these tests, even if its ruling house continues. Existing practice fits them: Hyderabad State ends 1798; the Khanate of Khiva and the Emirate of Bukhara end 1873; the Gulf sheikhdoms end at their Exclusive Agreements.

- **T1 — Foreign relations.** Another state conducts its foreign relations or war, or decides them, by treaty or in fact: a protectorate, subsidiary alliance or exclusive agreement; a clause that it will conduct its external relations by another state's advice (Gandamak 1879, Punakha 1910); **dominion status before the Statute of Westminster took effect for that dominion** (Canada, the Irish Free State and South Africa 1931; Australia 1942, the year of its Adoption Act, although the Act was backdated to 1939; New Zealand 1947). Dominion autonomy grew without a clean break in practice, so for dominions alone I2 uses this legal date; earlier steps go into the span note (S62, Xuhui). *Not T1:* **agency**, where another state represents it abroad at its request or on its behalf without power to bind it (Iceland and Denmark 1918, Act of Union art. 7; Liechtenstein and Switzerland since 1919; New Zealand for the Cook Islands from 1973 and for Niue; Andorra's French co-prince, who acts as Andorra's own head of state); and **limits**, meaning a veto over treaties that the polity negotiates and concludes itself, a ban on ceding territory or granting bases to third powers, neutrality, reserved points, and alliances or defence arrangements it accepted by treaty (London Convention 1884 art. IV, Oman 1891, Egypt 1922, Monaco 1918, the Platt Amendment, the Compacts of Free Association).
- **T2 — Government.** A foreign state or occupation authority holds supreme authority over its government: a military government; an occupation statute or control machinery with reserved powers over its legislation or foreign affairs (Japan 1945–1952, the FRG to 1955, the GDR to 1954, Austria to 1955); a resident or adviser whose advice binds it (Haiti 1915–1934); or the power to appoint and dismiss its rulers at will. *Not T2:* treaty rights of intervention that are not in use; financial controls such as customs receiverships that leave the government in office; foreign troops present by agreement; an internationally mandated authority enforcing a peace settlement in a state that conducts its own foreign relations (Bosnia and Herzegovina's High Representative; Kosovo's supervised independence 2008–2012). An intervention that replaces the government is a gap (Cuba 1906–1909).
- **T3 — States created by a patron.** A state that a foreign power created or re-made is a polity only while it passes T1 and T2 by itself. It fails when the patron installed its ruler from outside (I5 v1.21: an outsider installed by the overlord fails V1 — Napoleon's brothers and marshals, Maximilian of Mexico), or when the patron installs and replaces its governments and constitutions by fiat or by coups backed by its army (the Batavian Republic from 1798, the Helvetic and Ligurian republics). A head of state shared with the patron under the client's own institutions is a personal union (§3.2 v1.15; Napoleon as President of the Italian Republic and King of Italy). A state that existed before and allied itself with the patron, keeping its own succession and diplomacy, passes (the members of the Confederation of the Rhine; the Swiss Confederation of the Mediation, whose cantons chose their own governments).
- **Text and practice.** The treaty text sets the presumption; practice decides only where it departed clearly from the text for the whole period (for example, a clause the protecting power never applied). The span note records the reason.
- **Consequences.** A polity that fails I2 and later regains independence under the same house or republic has a dependency gap if its internal self-government survived (§3.3a v1.9: Afghanistan 1879–1919, Bhutan 1910–1971, as Goryeo 1270–1356 and Kuwait 1899–1961), and otherwise an interruption (§3.3, 25-year limit: Haiti 1915–1934). A start that moves because of I2 keeps the earlier date as "Nominal start" (v1.18). I2 decides only whether a polity counts; it does not add the territory to the controlling power's measures (a Stage 3 rule: controlled area and population count sovereign territory and long-held colonies and protectorates, not military occupations or client states).

*Decided (S62):* dominions as above; Cook Islands from 1973; FRG 1955, GDR 1954, Austria (Second Republic) 1955; Monaco from 1861 (Sardinian protectorate 1815–1860); South African Republic second span from 1884 (Pretoria Convention 1881–1884 = T1); excluded under T3: the Ligurian, Helvetic and Valais republics, the Kingdom of Etruria, the Kingdom of Holland, Joseph Bonaparte's Spain, Napoleonic Naples, the Duchy of Warsaw, the Septinsular Republic and the Second Mexican Empire; the Batavian Republic ends 1798 and the Italian Republic counts from 1802; Iceland 1918, Cuba under the Platt Amendment, Panama, the Dominican receivership, Nicaragua 1912–1933, Bosnia and Herzegovina (disputed) and Venezuela 2026 (re-checked yearly) pass.

**I3 — Effective territorial control** ✅
The regime proclaimed or was recognised as a state and held a defined territory for at least about one year. Short-lived regimes count (Ran Wei 350–352, Great Shun 1643–1646). There is **no minimum size or duration**. For reference, Cliopatria's thresholds (≥ 5,000 km², ≥ 50 years) would exclude 75 and 417 of the current 1,360 polities respectively, which is not consistent with this project's aims.

*Case note (S32, Xuhui):* a state proclaimed without territory is counted from the first government that actually holds territory; the earlier proclamation is recorded in the span note as nominal. The **State of Palestine** starts in 1994 (the Palestinian Authority under the Oslo Accords), not 1988 (proclaimed in Algiers while the PLO held no territory). I1 is only partly met (Israeli control of borders, airspace and Area C); this is stated in the note. Similar cases (Sahrawi Arab Democratic Republic, Somaliland, Kosovo) are to be judged on territorial control in the same way.

**I4 — Evidence tier** ✅ (v1.24, S64: assignment by the midpoint test below)
Every polity carries an evidence tier, shown as a badge on the site:

| Tier | Meaning | Example |
|---|---|---|
| **A — Documented** | Contemporary written records of rulers or administration | Akkadian Empire, Western Han |
| **B — Tradition-attested** | Known mainly from later written tradition, with some archaeological support | Xia |
| **C — Archaeologically inferred** | State-level organisation inferred without readable records. Requires all of: a settlement hierarchy of ≥ 3 levels, monumental public architecture, and evidence of central administration (seals, standard weights, storage) | candidate early civilisations (Step 7) |

Tier C lets early civilisations that loosely match the definition of a polity be included under one consistent bar.

*Case note (S64, v1.24): assigning tiers — the midpoint test.* A polity is **tier A** when a contemporary written record names the polity or its ruler within the first half of its years. The record may be the polity's own (inscriptions, coins with legends, letters, chronicles kept at the time) or an outsider's (a neighbouring state's records, travellers, traders, missionaries, maps). Otherwise it is **tier B**: known mainly from traditions recorded later (oral traditions, king lists, chronicles compiled later), with some support from archaeology or from the records of its last period. **Tier C** is unchanged.
1. "Half of its years" is counted over its spans (gaps excluded).
2. Later copies of contemporary records count (Chinese annals; the Aztec pictorial year-count annals and tribute register, S64). A later compilation from tradition does not: the Kano Chronicle, the Chronicle of Zaria, the Spanish chronicles of the Inca reigns.
3. A record within 25 years of the midpoint is *borderline*: decide it by whether the ruler list before the record is a contemporary record or tradition, and say so in the note.
4. The first span's note records "Evidence tier X (I4 v1.24): first contemporary record YEAR (what)." / "证据等级X（I4 v1.24）：最早同时代记载为YEAR年（……）。"; without any: "no contemporary written record; …".
5. The tier is decided at polity level; for a long polity the note shows how much of it is documented. The tier does not decide whether the start is kept: that follows the case note below (v1.16).
Applied in S64 to the oral-tradition kingdoms of G05–G06 (18 → B, among them Rwanda, Buganda, Bunyoro, Kano, Zazzau, Ife, Kuba, Luba, Lunda), the Inca (B, as Chimor, Toltec and Mayapan), Sosso, Purépecha, Lozi, Kénédougou and the Geledi (B), and Kozhikode and Kenesary's khanate (A). Examples kept A: Maravi (1608), Mandara (Leo Africanus 1526), Ardra (1553), Zamfara (1526), Mutapa (1512), the Aztec Empire.

*Case note (S49, Xuhui; consolidates S14, S15, S19, S33, S34, S36, S39, S40 and S43):* **traditional and legendary starts.**
1. **Keep the traditional start** only when it rests on a *narrative* tradition about the founder (annals, chronicles, a historian's account such as Bede, the Anglo-Saxon Chronicle or Herodotus) and the references treat the founder as possibly historical, or other evidence shows the polity existed then. The start is marked *circa* or *century* and *disputed*. Examples: Sparta (Agis I), Carthage (c. 814 BCE), Silla, Goguryeo, Baekje, Kent (Hengest), Wessex (Cerdic), Gwynedd (Cunedda).
2. **Start at the first attested ruler** when the period before that ruler is known only from royal genealogies (names without events) or from legend that the references treat as fictional or mythologised. The first attested ruler is one recorded in a contemporary source, a narrative source or a reliable king list. Examples: Wu (Shoumeng, 585 BCE) and Yue (Yunchang, c. 538 BCE) (S49a, reversing S14), Athens (683 BCE), Venice (726), Tagaung, Thaton, Ghana, Takrur, Gao, Lunda (c. 1665), Wolaita, Kedah (c. 1474, S64a; the Hindu line from 330 and the sultans from 1136 rest on the 1928 genealogy), Lydia (Gyges, c. 680 BCE, S64), Bono (c. 1450, S64).
3. Rulers known only from genealogies or legend are not entered (Bunyoro, S36), and the first span's note records the **traditional (nominal) start**: "Traditional (nominal) start: …" / "传统（名义）起始：……". A structured `nominal_start` field is planned with `nominal_end` for Stage 4.

*Case note (S34, Xuhui):* a polity whose early history is known only from legend is dated from its documented period; the legendary period goes into the span note and does not count towards tier B, which needs some supporting evidence (compare Xia: later texts plus the Erlitou culture). Applied to the **Kingdom of Simien**: the Beta Israel kingdom of 960–1329 rests on tradition alone, so in S34 it was re-dated to the documented Beta Israel self-rule in Semien; in S35 (Xuhui) it was **removed**, because the evidence for a unified, de facto independent state is too thin even for the 16th–17th centuries (before then, local governors within Ethiopia).

**I5 — Member and vassal states** ✅
This applies well beyond the HRE. The current data contains member or vassal states in at least six systems: the HRE, Zhou China, the Abbasid caliphate, Rus under the Golden Horde, Ottoman tributaries, and Mughal successor states. One general test applies to all of them, plus a significance filter for systems with very many members.

*General test.* A member or vassal state qualifies while it meets **all** of:
- **V1 — Internal succession:** rulers succeed by the state's own dynastic or constitutional process. Investiture or confirmation by the overlord is fine as a formality; appointment or removal at will is not.
- **V2 — Own means:** it keeps its own army and revenue. Tribute payments are fine.
- **V3 — Own external action:** in practice it makes war and treaties on its own account, at least within its region.

The state **ends** in the year it fails any of these (the overlord appoints its rulers, takes over its foreign relations, or garrisons it as a protectorate).

*Confederations (v1.12, S26).* A horizontal union of states is treated in two steps.
1. **The confederation is itself a polity** when it has standing common institutions that act externally for its members — a council or diet, joint war and treaties — and outsiders deal with it as a unit (e.g. the Haudenosaunee Grand Council, the Old Swiss Confederacy, the Fante Confederacy, the League of Mayapan, the Sikh Confederacy). Temporary military alliances and single-war leagues are not polities. Federations (one state with a federal constitution) and tribal confederations under one supreme ruler (khaganates, `gov.confed.tribal`) are single polities as before.
2. **A member is a polity of its own** only while it passes V1–V3 above on its own account (own succession, own army and revenue, its own war and treaties in practice), with the significance filter where members are many. By default only the confederation is recorded and members are linked with `member_of`; a member that clearly acts as a state is included from the year it does so (e.g. the Maratha confederates after 1761).
Decided in S27: the Sikh Confederacy 1748–1799 (misls not separate); Gwalior c. 1761–1817, Indore c. 1761–1818 and Nagpur 1739–1818 as members of the Maratha Empire (`member_of`); Baroda not included (a Peshwa tributary until its 1802 subsidiary treaty, so it never passes V3); retrospectively the Gaya confederacy (42–562), Negeri Sembilan (1773–1876) and the Xianbei of Tanshihuai (c. 156–189, tribal confederation). Decided in S30 (Xuhui), Mongol-era vassals: the Ilkhanid vassals follow the Golden Horde/Rus pattern — a vassal that keeps succession in its own house (the khan choosing among its princes counts as investiture) and its own administration continues; it ends when the overlord takes over the administration (Sultanate of Rum ends 1277; the Kingdom of Georgia is continuous). *Clarified (v1.21, S60):* the Rus model applies while the vassal keeps its own external action (V3); where the overlord also takes over its foreign relations and war, the vassal fails V3 — a dependency gap if its internal self-government survives (§3.3a v1.9), otherwise an end. Goryeo 1270–1356 is such a gap (the Yuan conducted its foreign relations and deposed its kings seven times); the Rus principalities and Georgia continue. An overlord's choice among members of the ruling house is investiture (Crimea, Wallachia and Moldavia before the Phanariots); installing a ruler in a lower, appointed office, or an outsider, fails V1 (Kalmyk 1724; the Phanariot regimes). Pending cases (to be checked one by one): the Haudenosaunee and its member nations (G09); the Swiss cantons (G08, expected not to qualify individually).
*Holy Roman Empire memberships (v1.23, S63).* Included members of the Empire are linked to it by `member_of` while they were Imperial Estates (seat and vote in the Imperial Diet): Bohemia 1002–1749, Austria 1453–1806, Saxony 1356–1806, Bavaria, Hanover, Hesse, Baden, Württemberg, Savoy 1416–1796, Brandenburg 1356–1701 and Prussia 1701–1806 through it, the Old Swiss Confederacy and the Dutch Republic to 1648. Italian imperial fiefs without a Diet seat (Milan, Modena, Tuscany, Parma, Lucca, Genoa) are not linked.

*Significance filter*, for systems with hundreds of members. It is derived from your existing entries:

| System | Filter | Fit with current data |
|---|---|---|
| HRE, German lands (before 1806) | Holds an **electoral vote** or a royal title | Exact. The included electorates start in the year of their electoral dignity: Saxony and Brandenburg 1356 (Golden Bull; Brandenburg added in S63), Bavaria 1623, Brunswick-Lüneburg 1692, Hesse 1803; Bohemia (royal title); Austria (dominant power), counted from the archducal dignity of 1453 (Privilegium Maius), the counterpart of an electoral vote, with nominal start 1156 (v1.23). Liechtenstein (an Imperial principality from 1719) was an exception and is counted from its sovereignty in 1806 (S51). |

*Nominal starts (v1.18, S51):* when the filter (or the year sovereignty began) cuts the start of a state that already existed, the first span's note records the earlier start of the same state: "Nominal start: YEAR (what; reason)." / "名义起始：YEAR年（……）。" — e.g. Saxony 1296, Bavaria 1180, Brunswick-Lüneburg 1235, Liechtenstein 1719. Legendary and genealogical starts keep the I4 label "Traditional (nominal) start". Both feed the planned `nominal_start` field (Stage 4).
| HRE, Imperial Italy | Sovereign duchies, grand duchies and republics where imperial authority was nominal | Matches Milan, Savoy, Modena, Parma, Ferrara, Urbino, Florence/Tuscany |
| Zhou China | States in the *Shiji* tables 十二诸侯年表 and 六国年表, plus Yue and **Zhongshan** 中山 ✅ | Matches all 17 current 诸侯国 entries (verify). Zhongshan is to be added in Stage 7: a Warring States power that claimed kingship (323 BCE) and fought Yan and Zhao until Zhao conquered it (296 BCE). Ba 巴 and Shu 蜀 were not Zhou members; they are assessed as independent polities under I1–I4 in Stage 7. |
| Other systems | No extra filter: the general test is enough | — |

*What the filters would add (gap candidates for Stage 7):* the Electorate of the Palatinate; the Electorate of Brandenburg before 1618; ✅ the three ecclesiastical electorates (Mainz, Cologne, Trier); Zhongshan.

*Current entries that conflict with the general test* (✅ deferred to Stage 2):

| Entry | Current end | Issue |
|---|---|---|
| Principality of Wallachia | 1417 | Ends at Ottoman tribute, but under V1–V3 tribute alone doesn't end a polity. The Crimean Khanate (Ottoman vassal from 1475) and Republic of Ragusa (Ottoman tributary) continue, as do the Rus principalities under the Golden Horde. **S12:** extend to **1716** (Porte appoints princes directly: Phanariot regime); done in the G09 pass with the new rulers and phases |
| Principality of Moldavia | 1498 | Same as Wallachia. **S12:** extend to **1711** (first Phanariot reign); G09 pass |
| Kingdom of Mysore | 1831 | Subsidiary status from 1799 (I2). **S12:** ends 1799 ✔ |
| Thanjavur Maratha Kingdom | 1855 | British control from about 1799 (I2). **S12:** ends 1799 (treaty of 25 Oct 1799) ✔ |
| Carnatic Sultanate | 1801 | Check the date of British dependence (I2). **S12:** keeps 1801 (Carnatic Treaty), certainty *disputed* (1792 garrison treaty); revisit in G03 |

## 3. Polity boundaries — where one polity ends and the next begins

### 3.1 A new polity begins when any of these occurs ✅
These rules are derived from how the current data is already split.

- **R1 — State form or title re-proclaimed:** a change of constitutional form, a formal new state title that comes with a new state form or legal order (v1.7, v1.19), or a formal union of two polities into a new state. Examples: Roman Kingdom → Republic → Empire; England + Scotland → Kingdom of Great Britain (1707); French First Republic → First Empire (1804); successive numbered republics.
- **R2 — Ruling house replaced by force:** conquest, usurpation, or a coup installing a different house. Examples: England 1066; Sicily under Savoy (1713).

**Internal and external takeovers (v1.11, S25).** R2 distinguishes who takes the throne:
- **External:** a foreign conqueror or a house from outside the state (England 1066, Savoy in Sicily 1713) — a new polity.
- **Internal:** a minister, general, regent, guard commander, governor or rival branch seizes the existing state with its capital, institutions and name — **a phase of the same polity**, *unless historiography treats the new house's period as a distinct state or regime* (the same test R3 uses). The working check is the standard references: a separate state article for the new house's period (Maurya / Shunga / Kanva; Đinh / Early Lê / Lý / Trần; Khanate / Emirate of Bukhara) means a new polity; coverage as a dynasty within one state (Vijayanagara, the Bengal Sultanate, the Delhi Sultanate, the Byzantine Empire, Johor, Khiva, Qi) means one polity, with the dynasties as phases and historiographic names.
- Where a split does apply and the new house first ruled through figureheads, it is dated by the title rule below.
Decided (S25): Vijayanagara, Bengal (1352–1538), Malwa (1401–1531), Kashmir (1339–1586), Mysore (to 1799), the Delhi Sultanate (1206–1526), Johor (1528–1824), Khiva (1511–1873) and Qi (−1046 to −221) are one polity each; Bukhara stays split at 1785. This partly supersedes S12 (Qi), S20 (Johor) and S21 (Khiva).

**Title rule (v1.10, S21).** R2 needs a *different* house; a usurpation or civil war within the same house (e.g. the Yongle Emperor, Ming 1402) is not a split. When a new house holds power through figurehead monarchs of the old house (ataliqs, inaqs, mayors of the palace), R2 applies when the new house takes the monarch's title for good, not when it takes power; the years of control are recorded with `effective_ruler` rows and the figureheads keep their monarch rows with a note. A brief assumption of the title that is reversed (Muhammad Rahim of Bukhara, khan 1756–1758, after whom Janid khans were restored) is recorded but does not split. Decided (S21): Khiva splits at 1804 (Eltuzer, Qongrat), not 1770; Bukhara splits at 1785 (Shah Murad, Manghit), not 1747. Exception recorded (S21): Kuchlug's usurpation of Qara Khitai (1211, Naiman house) is kept inside Qara Khitai, following convention.

**Republics (v1.9, S20).** A republic continues through coups, juntas, emergency rule, one-party periods and new constitutions as long as the state itself continues; these are recorded as phases, `government_type` rows and official names, not as new polities. A republic ends (R1/R3) only when the republic itself collapses and a new state order is founded — defeat or occupation, a revolution that overthrows the state, dissolution, union or partition — or when the state form changes (monarchy ↔ republic). Numbered republics are separate polities where the numbering marks such a collapse and re-founding (France 1792, 1848, 1870, 1946, 1958). Decided (S20): the Republic of Korea (1948–) and the Republic of the Philippines (1946–) are one polity each; Myanmar 1948– is one polity (coups of 1962 and 1988, constitutions of 1974 and 2008 inside it). *Armed re-foundation (v1.21, S60; decided in S42 D4):* an armed overthrow by a movement that abolishes the state's constitution and institutions and re-founds the state under a new name or constitutional order ends the republic (Zaire → Democratic Republic of the Congo 1997, Ethiopia 1991, Libya 2011); a coup or civil-war victory that keeps the state's name and order is a phase (Uganda 1979, Chad 1982, Central African Republic 2013).
**Communist party-states (v1.14, S38, Xuhui).** A communist party-state is a state whose constitution makes a Marxist–Leninist party the leading force of state and society, or that formally proclaims itself a Marxist–Leninist ("scientific socialist") state ruled by a vanguard party. Its beginning or end is a change of state form under R1, even when it is peaceful and the territory, institutions or leaders carry on, in the same way that a Commonwealth realm becoming a republic splits. (1) **End:** the polity ends with the new constitution or formal redefinition of the state that removes the party's leading role or the Marxist–Leninist definition (Mozambique 1990, Afghanistan 1987, Madagascar 1992, Mongolia 1990). Earlier liberalising amendments under the old constitution are phases. (2) **Establishment inside an existing state:** a new constitution or formal redefinition that creates a communist party-state starts a new polity (Madagascar 1975). (3) **Built by the founding regime:** where the regime that founded the polity, by revolution, coup or independence, built the communist party-state step by step, the polity starts with that regime, and the later steps (vanguard party, new constitution, new name) are phases: Derg and PDRE 1974–1991, Somali Democratic Republic 1969–1991, People's Republic of Mozambique 1975–1990, PDR Yemen 1967–1990, Democratic Republic of Vietnam 1945–1976. *Post-communist remainder (v1.20, S55, Xuhui):* after the deletion that ends the communist party-state, what follows is a **new polity only if the state is re-founded** — a new name, a new constitution or a new head-of-state order (Czech and Slovak Federative Republic 1989, Republic of Poland 1989, Republic of Bulgaria 1990). When the same state carries on under its old name and constitution until it dissolves or merges, the remainder is its **final phase**, whatever its length: the GDR (1 December 1989 – 3 October 1990) and the USSR (14 March 1990 – 26 December 1991). This replaces the S53 working rule that a remainder under about a year is a phase. *Mongolia (v1.21, S60):* the amendments of May 1990 deleted the leading role and in the same act created the presidency and the State Little Khural (a new head-of-state order), so the Mongolian People's Republic ends in 1990 and Mongolia begins in 1990; the constitution of 1992 and the name Mongolia are a phase (v1.9). Changes within a communist party-state (new constitutions, leaders, renamings) and other one-party, socialist-oriented, Ba'athist or military regimes stay under the republic rule (v1.9). The test is the state's constitutional self-definition, not the ideology of its leaders; borderline cases are judged one by one and the reasons recorded.
- **R3 — Collapse and re-foundation:** the state loses its core or capital and is re-established elsewhere or after an interregnum, where historiography treats the result as a distinct regime. Examples: Western/Eastern Han, Northern/Southern Song, Western/Eastern Jin, Western/Eastern Zhou.

**Renaming is not re-proclamation (v1.7, S16).** A change of the official name or of the ruler's title by the same regime, without a new state form or legal order, is recorded in `polity_names` (and the ruler's title); it does not start a new polity. Examples: Liao (Great Khitan ↔ Great Liao), T'aebong (Goryeo → Majin → T'aebong), Guiyi (Jinshan and Dunhuang Kingdom 909–914). R1 applies when a new title comes with a new state form or legal order (Japan 701, the ritsuryō state under the Taihō Code with the name Nihon; Thailand 1932).

**Elevations of title (v1.19, S52, Xuhui).** A new title for the ruler or a new name for the state — duke → king, elector → king, king → emperor, principality → kingdom, whatever the rank — starts a new polity only if one of these happens with it: (a) the state form changes (republic ↔ monarchy, e.g. France 1804); (b) two polities in the data are formally united into one state (England and Scotland 1707); (c) a new constitution or fundamental law is enacted with it (Japan 701). Otherwise it is a phase, recorded in `polity_names` and the ruler's title. Ireland was not a polity of its own before 1801, so the Acts of Union 1800 are growth and renaming: Great Britain and the United Kingdom are one polity from 1707 (S52 D9). The patent of 1804 left the Habsburg realms' constitutions unchanged: the Archduchy of Austria and the Austrian Empire are one polity 1453–1867 (S52 D11). Consistent with Qin 221 BCE (S47 D14), Prussia 1701 (S51), Bavaria and Saxony 1806 (S52). To apply: Russia 1721 (G09; expected merge, since the Senate and colleges of 1711–1718 preceded the title); Korea 1897 (v1.21, S60): Joseon and the Korean Empire are one polity 1392–1905; the fundamental law (Daehan Gukje) followed only in 1899.

**Changes of government type within a monarchy (v1.4, S12).** A change from absolute to constitutional monarchy (or back) does not by itself start a new polity; it is recorded as a `government_type` row and usually a phase boundary. When it comes together with other breaks, such as a revolution, a change of the official state name, or a new constitutional order that historiography treats as a new regime, R1 can apply. These cases are judged one by one and the reasons recorded. Decided: **Thailand 1932** (Siamese Revolution, end of absolute monarchy, followed by the change of name from Siam to Thailand) **stays a new polity**; other cases are discussed as they come up in the regional passes.

### 3.2 These do NOT start a new polity ✅
- Legal succession within a house, including cadet branches (Kingdom of France 987–1792 across Capetian, Valois and Bourbon).
- A new house installed through the state's own constitutional process, such as election or invitation (Greece 1863, if confirmed — see §3.4).
- A capital move without collapse; a change of conventional name (recorded in `polity_names`); territorial growth or loss.
- **Personal unions (v1.15, S44, Xuhui).** A realm that comes to share its monarch with another state through inheritance, marriage or election continues as its own polity while it remains a separate kingdom with its own laws, institutions and succession, even when the monarch lives elsewhere and governs it through a viceroy. It ends at a formal union or incorporation (England and Scotland 1707, the Union of Lublin 1569), at a conquest that installs a house from outside (R2), or when it fails I2. Decided (S44): the Kingdom of Portugal is one polity 1128–1910 (the Iberian Union 1580–1640 is a phase); the Kingdom of Sicily continues to 1713; the Crown of Aragon continues to the Nueva Planta decrees (1716) and Castile continues as the Kingdom of Spain (v1.23, S63, replacing the S44 convention that ended both in 1516). Consistent with earlier practice: León–Castile 1072–1157, Navarre–France 1284–1328 (S43), England–Scotland 1603–1707, Poland–Lithuania 1386–1569. The union itself is recorded as a named group with time-ranged members in `unions.csv` and `union_members.csv` (schema v1.5, S45), and is shown on each member's page; a union is not a polity and carries no ratings. *The Kalmar Union (1397–1523) is a personal union (v1.17, S50): Denmark, Norway and Sweden kept their own councils, laws and administration and continue as polities; it is recorded in `unions.csv`. By the same rule Sweden is one polity across Gustav Vasa's election (1523), Denmark across Frederick I's (1523), and Norway ends in 1537, when it was made a Danish province. Also decided in S50: Hungary continues under the Habsburgs until its constitution was suspended (1849); Bohemia until its Court Chancellery was merged with Austria's (1749).*
- **Composite monarchies (v1.23, S63, Xuhui).** A composite monarchy whose crowns keep their own laws, assemblies and councils is a personal union of those crowns, not a polity of its own (the Habsburg Monarchy; the Monarchy of Spain 1516–1716; Brandenburg-Prussia 1618–1701). When one crown's institutions are abolished and the other's extended to it, the abolished crown ends and the other continues (incorporation: Aragon into Castile by the Nueva Planta decrees 1707–1716, so Castile, the Monarchy of Spain and Bourbon Spain are one polity 1230–1873; Bohemia into Austria 1749; Brandenburg treated as part of the Prussian kingdom from 1701). A treaty that makes one new state of both is a formal union and both end (England and Scotland 1707). A change of house by inheritance stays inside (R2: Spain 1700). Marriage is a ground of union (*jure uxoris*: Navarre–France 1284; England and the Spanish crowns 1554–1558); a rival claim to another kingdom is not (the Lancastrian dual monarchy 1422–1453, a note only). The Commonwealth realms are one personal union with time-ranged members from 1931: each realm is a member while it shares the monarch (Cook Islands and Niue through the Realm of New Zealand; Ireland to the Republic of Ireland Act, 1949); Rhodesia (1965–1970) is excluded because the Queen did not accept its title.

### 3.3 Interruptions and restorations ✅ (v1.3, S12)
A later regime **continues an earlier polity** (same ID, new span) only if **all** of these hold:
1. **Continuity of legitimacy:** in a monarchy, the same ruling house or its legal heir returns; in a republic, the same republic is re-established (its earlier office-holders or institutions return), not founded anew.
2. **Same state title.**
3. **Prior order reinstated at the restoration:** the constitution in force just before the interruption is put back into force (even provisionally), or, where none was in force, the previous form of government returns. A constitution adopted *after* the restoration is judged under R1 like any other.
4. **Not counted as a new regime by historiography:** a restored state that historiography numbers as a new republic (Second, Third Republic …) is a new polity even if an old constitution returns (Austria and Czechoslovakia 1945, Mexico 1846).
5. **Interruption ≤ 25 years** (about one generation), during which the polity did not exist: another regime or foreign rule held its core.

Otherwise, the restored regime is a **new polity** linked by `restoration_of`. The regime that fills a gap (e.g. the Kingdom of Etruria) is always its own polity if it meets §2.

**Labels never decide (S12).** The test is applied to every candidate pair found in the data (same core territory, the same or an equivalent name, gap ≤ 25 years), whatever the polities are called. Names such as "(Restored)" or "Restoration" are display labels only: the Kenmu Restoration continues nothing, while the Central African Republic before and after the Central African Empire is one polity.

*Decided (S28, Xuhui):* criterion 1 needs the returning ruler to belong to the earlier house by established descent; a claimed or disputed link to a collateral branch is not enough. The length of the gap is weighed together with the other criteria, so even a gap well under 25 years (here 11) does not by itself support continuity. Accordingly the Orontid Kingdom of Armenia (c. 321–200 BCE) and the Artaxiad Kingdom of Armenia (189 BCE–c. 1 CE) are separate polities: Artaxias I took power as a Seleucid governor after 11 years of Seleucid rule, and his Orontid descent is disputed. Arsacid Armenia (52–428) is separate again: about 50 years of Roman and Parthian appointees (I5 V1), then an external house installed by Parthia (R2).

### 3.3a Gaps within a polity ✅ (v1.6, S14)
The legacy data could hold only one period per polity, so interruptions were not recorded. From Stage 2 they are:
- A span **breaks** when the polity ceases to exist for at least about one year: no government of its own exercises authority in any of its territory (conquest, annexation, occupation, another regime ruling in its place). Shorter interruptions are ignored, in line with I3.
- **Not a gap:** a government in exile alone does not continue the span; but losing the capital while holding territory (e.g. the Southern Ming), or nominal submission that keeps the polity's own army, revenue and succession (I1/I5), is not a gap.
- The restored regime **continues the polity** (same ID, new span) only if §3.3 holds; otherwise it is a new polity linked by `restoration_of`.
- Officials appointed by a conqueror during a gap (e.g. Chu's governors of Chen and Cai) are not rulers of the polity (A.3).
- **Dependency gaps (v1.7, S16; narrowed v1.9, S20).** When a polity fails I2 (any of T1–T3, v1.22) or I5 but its own ruling house and government stay in place, and it later regains independence under the same house and title, the dependency period is a gap in its span and the polity continues; criterion 5's 25-year limit does not apply, because the polity's institutions never ceased. **v1.9:** this holds only if the polity kept **internal self-government** during the gap: the overlord controlled foreign relations, investiture or tribute, but not the administration. Where the overlord took over the administration (a resident whose advice was binding, colonial officials running the government), the throne alone survived; the period is an interruption under §3.3, the 25-year limit applies, and a state restored after more than 25 years is a new polity linked by `restoration_of`. Decided (S20): Brunei 1888–1984 (British Resident from 1906) and Cambodia 1863–1953 (French administration from 1884) are not dependency gaps; Goryeo under the Yuan remains one. Rulers during the gap are not listed. The later span's note says "dependency gap" (the validator checks for it). Example: Goryeo 918–1270 / 1356–1392 (Yuan dependency).
- **End notes (v1.11, S25).** When a polity ends at a protectorate, a cession of sovereignty or a puppet installation (I2, V1), the last span's note says why it ends there and, where the ruling house or state lived on nominally, "Nominally continued until …" with what followed (e.g. Mughal Empire: ends 1803; nominally continued until 1857). A structured `nominal_end` field for the website timeline is planned for Stage 4.
- **Gap explanations (v1.13, S31b).** The note of every span after a gap opens with the gap and its cause, so the polity page explains the interruption: "After a gap (A–B: cause), …" / "经中断（A—B年：原因）后，…"; for dependency gaps "After a dependency gap (A–B: …), …" / "经依附中断（A—B年：……）后，…". A and B are the last year of the earlier span and the first year of the later span, as shown on the page. The rest of the note says who restored the polity and why it continues (§3.3). The validator warns (V6) when a later span's note does not open this way.
- Regional passes look for gaps using stretches without recorded rulers (review sheet column `ruler_gaps`) and known histories of occupation or deposition.

### 3.4 Test cases ✅
The proposed outcomes are agreed. Rows marked *verify* need a factual check, done when the case is applied in Stage 2.

| Case | Current | Proposed outcome | Rule |
|---|---|---|---|
| Grand Duchy of Tuscany 1569–1801 / 1814–1860 | 2 polities | **1 polity, 2 spans** (Ferdinand III himself returned; same title and order; 13-year gap). ✔ applied S12 | 3.3 |
| Kingdom of Etruria 1801–1807 | separate | separate ✅ | R1, R2 |
| Duchy of Modena and Reggio 1452–1796 / 1814–1859 | 2 polities | **1 polity, 2 spans**: Francis IV was recognised as Ercole III's heir through his mother Maria Beatrice d'Este. ✔ applied S12 | 3.3 |
| Duchy of Parma and Piacenza 1545–1802 / 1814–1859 | 2 polities | **stays 2**: in 1814 it went to Marie Louise, not the Bourbon-Parma heir (verified S12; Bourbon-Parma returned only in 1847) | 3.3 (1) fails |
| Kingdom of Spain (Bourbon) 1700–1808 + (First Bourbon Restoration) 1813–1873 | 2 polities | **1 polity, 2 spans** (Ferdinand VII returned; absolutism restored). 1868–1873 stays inside: Isabella II was deposed by revolution and Amadeo elected by the Cortes, a constitutional monarchy before and after (§3.2), the same treatment as Greece 1862–1864. ✔ applied S12 | 3.3, 3.2 |
| Kingdom of Spain (Second Bourbon Restoration) 1874–1931 | separate | stays separate (new constitution of 1876) | R1 |
| Kingdom of Spain 1975– | separate | stays separate (new constitutional order) | R1 |
| Kingdom of France (Bourbon Restoration) 1815–1830 | separate | stays separate (Charter of 1814 = new constitutional form) | R1 |
| Kingdom of Greece 1832–1924 | 1 polity across Otto (Wittelsbach) → George I (Glücksburg) | stays 1: George I was elected by the National Assembly (§3.2) | 3.2 |
| Kingdom of Greece (Restored) 1935–1973 | separate | **merged** as span 2: the 1911 constitution was put back into force in October 1935. ✔ applied S12 | 3.3 |
| Kingdom of England (Wessex) / Kingdom of England, 1066 | split | stays split (conquest) | R2 |
| Qi 齐（诸侯国）−1046 to −221 | 1 polity | ✅ S12 split at 386 BCE (田氏代齐); **v1.11 (S25): one polity again** — the Tian were Qi's own ministers and the state continued; Jiang Qi and Tian Qi kept as historiographic names | R2 v1.11 |
| Kingdom of Mysore 1399–1831 | — | **ends 1799** (subsidiary alliance), like Hyderabad in 1798. ✔ applied S12 | I2 |
| Tahirid Dynasty 821–873 | included | included (nominal vassalage only) | I1 |

*Further restorations resolved in S12 by the v1.3 test (all 31 candidate pairs; full table in session report S12):* merged — Republic of Haiti 1806–1849 + 1859–, United Mexican States 1846–1863 + 1867–, Central African Republic 1960–1976 + 1979–, Bogd Khanate 1911–1919 + 1921–1924; separate — Peru 1839 (new constitution), Cambodia 1993, Sudan 1985, Congo 1992, numbered republics (France, Dominican Republic, Costa Rica, Czechoslovakia, Austria, Mexico 1824/1846), Burundi 1962 (72-year gap), Kenmu Restoration (no candidate).

## 4. Relations between polities ✅

Stored in `relations.csv` as `from_id, to_id, type, start, end`. Relation types:

| Type | Meaning |
|---|---|
| `succeeded_by` | direct successor in the same core territory |
| `restoration_of` | restored regime that did not qualify for §3.3 continuation |
| `split_from` / `merged_into` | partition or union |
| `vassal_of` | nominal or real suzerainty that did not breach I1 (time-ranged) |
| `member_of` | member of a composite empire (HRE) |
| `claims_succession_of` | claimed legitimacy without territorial continuity (Shu Han → Han; HRE → Rome) |

## 5. Identifiers ✅

| Entity | Format | Notes |
|---|---|---|
| Polity | `P00001` | Opaque and never reused or renamed. Names can change; IDs never do. |
| Lineage | `L0001` | |
| Phase | `P00001-03` | polity ID + sequence number |
| Ruler row | `R000001` | One row per reign. ❓ Optional `person_id` later, to link one person across polities. |
| Vocabulary terms | readable slugs, e.g. `rel.islam.sunni`, `place.changan` | Slugs are stable because terms do not change name. |

## 6. Dates ✅

- **Era:** historical numbering. BCE years are negative, and there is **no year 0** (−1 = 1 BCE; the year after −1 is 1). Four current phase rows use year 0 and need fixing (Chera, Mahameghavahana, Satavahana, Indo-Scythian).
- **Duration across the era boundary:** subtract one extra year (−27 to 395 = 421 years).
- **Start / end:** the year of the founding event (proclamation, coronation, capture of the capital) and of the dissolution event. A successor may start in the same year its predecessor ends.
- **Precision:** `exact | circa | decade | century`. Non-exact dates display as "c.".
- **Ongoing:** an empty `end` means *present*. No modern polity is stored as ending in 2025 or 2026.
- **Time-ranged facts** (attributes, rulers, phases) follow the same rules, inclusive of both years.

### 6.1 Uncertain dates 🟡 (recorded S05; settle when building the validator and the website)
The stored year is always the best single estimate. Precision adds an **uncertainty window** around it:

| Precision | Display | Window (proposed) |
|---|---|---|
| exact (empty) | 1066 | the year itself |
| circa | c. 1066 | ± 10 years |
| decade | 1060s | the decade (1060–1069) |
| century | 11th century | the century (1001–1100) |

- **Legacy dates are unverified.** Many legacy years are approximate without being marked. Migrated rows carry no `source`, which marks them as unchecked; Stage 2 checks them and sets precision and certainty.
- **Duration rating:** computed from the stored years. When a window could push the duration across a band threshold (e.g. c. −150 to 350 sits on the 500-year S/A line), the validator warns (V16) and the grade is reviewed by hand. The grade is not changed automatically.
- **Query by Year:** a polity matches when the year falls between its stored start and end. If the year also falls inside an uncertainty window of the start or end, the result is shown with a "c." / uncertain marker rather than being hidden. Phases and rulers follow the same rule.

## 7. Attributes

Each time-varying fact is one row in `polity_attributes.csv`:
`polity_id, attribute, value_id, role, start, end, is_primary, certainty, source, note_en, note_zh`

- **`is_primary`:** one value per attribute per polity. It is what the overview table and filters show, preserving today's "one value per column" view. All other rows appear on the polity page timeline.
- **Migration rule:** in Step 1, each current single value becomes one row covering the whole polity, with `is_primary = true`. Detail is added later, wherever history warrants it.

| Attribute | Roles | Definition |
|---|---|---|
| `ethnic_group` | `ruling`, `majority` | Current values = `ruling` (the ruling elite's group) |
| `language` | `official`, `majority` | Official = court and administration |
| `religion` (incl. state ideology) | `official`, `ruling`, `majority` | e.g. Tang: Daoism `official` for given years; Mughal: Islam `ruling`, Hinduism `majority` |
| `capital` | `seat`, `secondary`, `symbolic` | Several may be active at once (Tang Chang'an + Luoyang). The current "most symbolic capital" = `is_primary` |
| `government_type` | — | Controlled vocabulary (draft list in Step 1): absolute monarchy, constitutional monarchy, elective monarchy, feudal monarchy, theocracy, khaganate/tribal confederation, oligarchic republic, parliamentary republic, presidential republic, one-party state, military regime, … |
| `area`, `population` | — | Numeric; at minimum the peak value per phase (feeds the ratings). *v1.1:* stored in `data/measures.csv` (one row per polity or phase), not in `polity_attributes.csv`; see `schema.md` §2.7 |

These fields stay polity-level and do not vary over time: `founder` (first span's founder), `region` (core region; optional secondary), `present_day_codes` (one or more ISO 3166 alpha-3 codes, replacing the single `Code`), and `evidence_tier`.

**Vocabularies** (`vocab/*.csv`: `id, en, zh, parent, …`) define every term once, in both languages. `parent` allows hierarchy (Sunni Islam → Islam), so a filter for "Islam" catches all branches. `places.csv` adds latitude and longitude, which give map pins for capitals.

## 8. Bilingual conventions ✅

- ✅ Every human-readable field is stored in **two columns** (`_en`, `_zh`), never as one `"English / 中文"` string. The website toggles EN/中文.
- **Names:** `name_en`, `name_zh`, plus an optional disambiguating `qualifier_en/_zh` (e.g. "state" / 诸侯国, "Ten Kingdoms" / 十国). The displayed label is name + qualifier, and the validator requires labels to be unique (this fixes `Song / 宋` vs `Song / 宋（诸侯国）`).
- **Names carry weight (v1.4, S12).** The official name matters most, but common names and supplementary historiographic names (e.g. "Third Republic", "Restored Republic", "Democratic Sexennium") are recorded too, never dropped. When a merge, split or relabelling removes a qualifier from the display label, the information moves to `polity_names` (time-ranged) rather than being lost. Each regional pass checks every polity's official, conventional and historiographic names.
- **Labels (v1.25, S65–S66, Xuhui).** The display label (name + qualifier) follows these rules:
  1. **Current states** (open span) take their **full official name**: English as in UNTERM, Chinese as in the PRC Foreign Ministry's list (State of Kuwait / 科威特国, Lebanese Republic, Ireland / 爱尔兰). The short name is kept as an `alternative` name where it was the label before.
  2. **Ended polities whose official name changed during the span** (mostly merged polities) take the name of the period that covers **at least two-thirds of their years**; if no name does, the latest name (the S47 convention). The label uses that period's **conventional English form** where the formal name is unusual (Electorate of Hanover rather than Electorate of Brunswick-Lüneburg; Egypt (Muhammad Ali dynasty) rather than Eyalet of Egypt). Other ended polities keep their conventional name (Qing, Lý dynasty, Middle Kingdom of Egypt); where a dynasty or period label covers a different span from the conventional period, the span note says so. **Query by Year** (Stage 4) shows the name valid in the queried year from `polity_names`, not only the label.
  3. **Style:** "X dynasty" in lower case (Tang dynasty); numbered dynasties keep English Wikipedia's capital ("Eighteenth Dynasty of Egypt", "Third Dynasty of Ur"). Word order ("Kingdom of X" or "X Kingdom", likewise Sultanate, Empire) follows the English Wikipedia article title, **but families of comparable polities use one pattern** (e.g. the pre-Ottoman Anatolian beyliks, the Rus principalities, the Malay sultanates). Where English or Chinese Wikipedia is inconsistent or poorly organised, the editor decides for the family and says so in the session report.
  4. **Chinese:** current states use the Foreign Ministry name; historical polities use the zh-wiki article title, within the same family rule; otherwise Xinhua transliteration plus the type word. English and Chinese type words need not match (Maurya Empire / 孔雀王朝). 酋长国/埃米尔国 and 公国/亲王国 follow these sources per polity (Liechtenstein: 列支敦士登公国).
  5. **Qualifiers** are added only to tell identical labels apart: a house or period first, then an ordinal regime ("First Republic"), year ranges last.
- **Present-day codes (v1.26, S66a, Xuhui; replaces the v1.25 core-only rule).** `present_day_codes` lists **every present-day state whose territory the polity held** (a significant part of its territory or one of its capitals, at any time), **core state(s) first**. The core is its capitals over time and the heartland that defines it, not conquests, provinces or dependencies; a union or federation whose member states or realms became present-day states puts those states first (USSR, Yugoslavia, Czechoslovakia, Austria-Hungary → AUT;HUN…, the Polish-Lithuanian Commonwealth → POL;LTU…). The website can then filter by any code and show the first code(s) as the core. The threshold for "significant part" and the assignment for all polities are a Stage 3 task; detailed extent belongs to the Stage 6 maps.
- **Name types** in `polity_names.csv`: `official`, `conventional` (the default display name), `historiographic` (e.g. "Third Republic"), `alternative`. Each is time-ranged where relevant.
- **Translation sources:** English uses the prevailing name in English-language scholarship. Chinese follows this order of precedence: (1) an established Chinese historiographic name (成吉思汗, 拜占庭帝国); (2) the domain conventions in Appendix A (Sanskrit-style for ancient South and Southeast Asia, simplified kanji for Japanese, PRC scholarly transliteration for Tibetan and Mongolian); (3) Xinhua transliteration conventions.
- Existing English-only text (3,590 phase notes) is translated in Step 3 or 4, with review.

## 9. Ratings

The full rubric is in [`rating-rubric.md`](rating-rubric.md). The v2 changes:

- **Dynamic ratings** ✅: all nine dimensions are graded **per phase**.
  - *Duration*, *Area* and *Population* grades are stored per phase like the others (v1.1). Duration = age at phase end (§9.1). Where a phase's peak area or population is recorded, its grade must match the existing thresholds (checked by the validator); where no value is recorded, the grade is estimated.
  - The six qualitative dimensions are graded S–D per phase, each with a one-line bilingual justification (this is the "fair description of each rating" feature).
- **Phase score** ✅ = the existing weighted formula (D×1 + A×2 + P×2 + E×3 + M×3 + C×3 + T×3 + G×2 + S×1, range 20–100), **computed from the stored grades, not typed**.

### 9.1 Duration in dynamic ratings ✅ Option B
Duration is awkward per phase, because it describes the polity's whole life, not a moment. Options tested on the current data:

| Option | Duration grade in each phase | Effect on current scores | Assessment |
|---|---|---|---|
| A. Polity-level | The whole polity's duration grade, the same in every phase | None: existing scores stay comparable | An early phase "knows" the polity's future longevity. But Duration's weight is 1 of 20, so this affects at most 4 of 100 points |
| **B. Age at phase end** (adopted) | Years from founding to the end of the phase | Changes 1,221 of 3,585 phase scores (mostly −1; up to −4); lowers Overall for 343 polities by 1–3 | Historically honest for a given year, but penalises young phases and breaks comparability with today's scores |
| C. Leave Duration out of phase scores | — | Numerically identical to A if D is added back for Overall | Only a presentational difference from A |

**Adopted: B.** A phase's Duration grade is based on the polity's age at the end of that phase.
- **Age** counts only years inside the polity's spans, so the gap in a restored polity is excluded.
- **Interaction with the envelope Overall (§9.2):** the best Duration grade across phases is always the final phase's, and the polity's age at its final phase equals its full duration. So **Overall keeps the full-lifetime Duration grade**: option B changes phase scores, never Overall.

### 9.2 Overall score ✅ Envelope
v0.1 proposed Overall = the highest phase score. Once phase scores are *computed*, that will generally come out **lower** than today's Overall. Today's grades judge each dimension at its best over the whole polity, and peak area, peak culture and peak governance often fall in different phases. Two definitions:

- **Envelope (adopted):** take each dimension's best grade across all phases, then apply the weighted formula. This reproduces the current methodology and matches the rubric, which scores area and population at their **peak** (高峰时期). Overall means "the polity's best achievements across its lifetime".
- **Peak phase:** the highest single phase score, meaning "the best single moment". Shown on the polity page as a second figure, *peak phase score*.

Note: the current Overall equals the peak phase score for 1,327 of 1,360 polities, because phase scores were typed to match. The other 33 differ by a few points (e.g. Sui: Overall 63, peak phase 56), and Nazi Germany's Overall differs between `polities.csv` (59) and `phases.csv` (56). In Stage 1, the current phase scores are kept as *legacy* values until per-phase grading in Stage 3 replaces them.

### 9.3 Traceability ✅ (adopted with v1.0)
Each rating row stores `rubric_version`, and if AI-assisted, the prompt version used. Prompt templates live in `docs/prompts/`. A small set of **anchor polities** with fixed grades (the rubric's own examples: Western Han, Tang, Qing, Byzantium, Mongol Empire…) is re-checked whenever the rubric or prompt changes, so grades stay calibrated across 20,000+ phase-dimension cells.

## 10. Sources and certainty ✅

- `certainty`: `certain | probable | disputed`. Disputed facts display with a marker.
- `source`: a short key into `sources.csv` (`id, citation, url`). Not required for migrated legacy data. Required for every new or changed fact from Step 2 onward.

## 11. Editing workflow ✅

**Adopted:** keep an Excel workbook as the editing surface, with one sheet per table and dropdowns driven by the vocabulary sheets, which prevents typos. A local Python script exports it to CSV, and both are committed: the CSVs are the canonical, readable record in git (clean diffs); the workbook is the convenient editor. GitHub Actions runs the validator on every push.


## 12. Open decisions

Decided in S02: puppet states excluded; R1–R3 and non-triggers; 25-year restoration limit; §3.4 test-case outcomes; evidence tiers (provisional); Xinhua as the transliteration fallback; workbook + CSV workflow with local Python scripts.
Decided in S03: member/vassal rule V1–V3 with filters; ecclesiastical electors included; I5 conflicts deferred to Stage 2; Duration option B; envelope Overall; `role` / `is_acting` / clipping in Appendix A; 万王之王 kept for both titles.

Decided in S14 (v1.6): §3.3a gaps within a polity.
Decided in S16 (v1.7): R1 renaming clarification; §3.3a dependency gaps.
Decided in S20 (v1.9): dependency gaps need internal self-government; republics continue through coups and new constitutions.
Decided in S21 (v1.10): R2 title rule (figurehead monarchs; split when the new house takes the title).
Decided in S25 (v1.11): R2 internal/external test; end notes for protectorate and puppet ends.
Decided in S26 (v1.12): I5 confederations and their members.
Decided in S27 (cases under v1.12, no rule change): South Asian confederates and the G01/G02 retrospective (see the I5 paragraph).

Decided in S49 (v1.16): I4 case note on traditional and legendary starts; Wu and Yue moved to their first recorded rulers (S49a).

Decided in S64 (v1.24): I4 midpoint test for evidence tiers; Lydia from Gyges, Bono from c. 1450, Mutapa ends 1884; Aztec Empire kept A (pictorial annals count as copies of contemporary records); Kedah from c. 1474 (S64a).

Decided in S65–S66 (v1.25): §8 labels and present-day codes (codes revised in S66a, v1.26: coverage, core first) (Xuhui approved N1–N9; edge cases by conventional name: Crown of Castile, Egypt (Muhammad Ali dynasty), Electorate of Hanover).

Decided in S51 (v1.18): nominal-start label for filter-cut starts (I5 significance filter); Liechtenstein from 1806.

Decided in S52 (v1.19): elevations of title split only with a new state form, a formal union of two polities, or a new constitution; Great Britain and the United Kingdom one polity 1707–; Archduchy of Austria and Austrian Empire one polity 1453–1867; territorial loss does not split (Denmark 1814, Netherlands 1839, United Kingdom 1922; §3.2).

Decided in S13 (v1.5): ruler alternative names; personal name stays the main name for Sinosphere monarchs.

Decided in S12 (v1.4): absolute ↔ constitutional monarchy alone doesn't start a new polity, combined breaks judged case by case (Thailand 1932 stays split); names: official, common and historiographic names all recorded.

Decided in S12 (v1.3): §3.3 five-criterion restoration test, applied to all candidate pairs regardless of labels; outcomes of the §3.4 cases and I5 conflicts as marked above; Wallachia and Moldavia extended in the G09 pass.

Decided in S07 (v1.2): ruler role `effective_ruler`; Kampaku = regent (Hideyoshi = effective leader); Iran's presidents = head of government; stand-in Vice/Delegate Presidents = President + acting; interim titles kept as titles.

Decided in S05 (v1.1): area and population stored in `measures.csv`; all nine grades stored per phase, with the quantitative ones checked against the numbers.

Decided in S04: Zhongshan added; Qi split at 386 BCE; rubric duration examples replaced (rubric v1.1); `gov.party` renamed "One-party state" with "Communist state" as its child type. **Standards frozen at v1.0.**

No blocking decisions remain. Optional future extensions: `person_id` for rulers (§5), a state-structure attribute (Appendix B).

---

## Appendix A — Ruler standards

Source: the ruler-list master prompt (preserved verbatim in [`prompts/ruler-list-v1.md`](prompts/ruler-list-v1.md)). Its rules carry over unchanged unless noted. Only the storage format changes for v2. AI output can keep the prompt's 5-column `English / 中文` TSV format, and the import script splits and links it.

### A.1 Storage (`data/rulers.csv`) ✅
`ruler_id, polity_id, role, title_id, name_en, name_zh, alt_name_en, alt_name_zh, start, end, start_precision, end_precision, is_acting, certainty, source, note_en, note_zh`

- `alt_name_en`, `alt_name_zh` *(v1.5, S13)*: another name the ruler is known by (temple, posthumous or regnal name, regnal number, personal or baptismal name, epithet, peerage title held in office). Names never contain brackets; circumstances such as "restored" or "usurper" go in the notes. *(v1.8, S18)* One exception: for emperors known by an era name, `alt_name_zh` is written temple name（era name）, e.g. 明成祖（永乐）, with `alt_name_en` the era form (Yongle Emperor). English alternative names follow English Wikipedia's pattern, with the dynasty named as in the Chinese alternative name: 宋武帝 → Emperor Wu of Song, 齐桓公 → Duke Huan of Qi, 朝鲜世宗 → Sejong of Joseon (卫 is spelled Wey).

- `role` (new): `monarch | head_of_state | head_of_government | party_leader | governor_general | regent | rival_claimant | effective_ruler`. *v1.2:* `effective_ruler` (Effective leader / 实际领导人) is the person who actually held power while the nominal sovereign or formal office lay elsewhere: shōguns, the Oda/Tokugawa heads and Hideyoshi, Goryeo's military rulers (武臣), the Druk Desi and Tibetan Desi, and paramount leaders without the top formal office (Deng Xiaoping). This replaces the "(rival)" suffix in names and lets the site group rows by role.
- `title_id` points to `vocab/titles.csv` (`id, en, zh, gender, rank_note`). Titles are gendered entries (King / Queen are separate IDs), so a gender column isn't needed and the female-ruler flag can be generated.
- `is_acting` (new): records acting or interim status **without** changing the title. This matches the prompt's rule (no "acting" label on the title) while keeping the information.
- Optional later: `person_id`, to link one person across polities (e.g. a monarch of several realms).

### A.2 Row rules ✅
- One row = one continuous tenure of one person in one role. Non-consecutive tenures and different titles over time get separate rows.
- Year-only integers with historical numbering: BCE negative, no year 0 (§6).
- Don't infer or fill gaps. Omit rulers whose start and end are both unknown. Include partially dated rulers, with `start_precision` / `end_precision` set.

### A.3 Roles included, by government type ✅
The roles follow the polity's `government_type` **in force at the time** (a v2 addition: government type can change within a polity).

| Government type | Roles |
|---|---|
| Absolute monarchy (ancient/medieval) | Monarch; powerful de facto regents who were the effective ruler; rival claimants if listed in sources |
| Presidential republic | President |
| Executive presidential / semi-presidential (PM constitutionally subordinate) | President only |
| Parliamentary republic | Head of state + head of government |
| Constitutional monarchy | Monarch + head of government |
| Commonwealth realm | Monarch + Governor-General + Prime Minister |
| Communist / one-party state | Party leader (shown first when start years overlap) + head of state + head of government |
| Dual rule (shogunate type) *(v1.2)* | Effective leader + nominal monarch |
| Any type *(v1.2)* | Effective leader, when power lay outside the formal offices (e.g. Deng Xiaoping) |

All types: include acting or interim leaders only if listed in a reliable source **and** in office ≥ 1 month. Omit interregna with no named ruler. Omit sub-rulers, vassals and regional governors unless they are the polity's primary ruler.

### A.4 Titles ✅
- Use the most accurate, specific title for the role and period. The Chinese title must match the English in meaning.
- Gender-correct titles for monarchs. Gender-neutral offices are never gendered (总理, never 女总理). Regent forms: Queen Regent / 摄政女王, King Regent / 摄政国王, Regent / 摄政.
- **Title preservation rule:** where Anglophone historiography keeps a culture-specific title untranslated, use the transliteration, and the standard PRC scholarly transliteration in Chinese. When in doubt, follow the English Wikipedia infobox. The prompt's list (Pharaoh / 法老, Basileus / 巴西琉斯, Lugal / 卢伽尔 vs Ensi / 恩西, Chanyu / 单于, Khagan / 可汗 vs Khan / 汗, Chakravartin / 转轮王, Deva Raja / 神王, Padishah / 帕迪沙, Shahanshah / 万王之王, Amir al-Mu'minin / 信士的长官, Negus Nagast / Negus, Mansa / 曼萨, Asantehene / 阿散蒂赫内, Oba / 奥巴, Huey Tlatoani / 大特拉托阿尼 vs Tlatoani / 特拉托阿尼, Sapa Inca / 萨帕印卡, Maharaja / 摩诃罗阇) seeds `vocab/titles.csv`. Distinct ranks stay distinct IDs.
- ✅ Shahanshah and Negus Nagast both keep 万王之王 for now (different IDs, same Chinese label). Revisit if it causes confusion on the site.

### A.5 Names ✅
- English: the most common historiographical name, without titles. Remove administrative prefixes unless they are inseparable from the historiographical name.
- Chinese: simplified, PRC convention, following the precedence in §8: established historical names (成吉思汗, 努尔哈赤); Japanese kanji converted to simplified (後→后, 國→国); PRC scholarly transliteration for Tibetan and Mongolian; Sanskrit-style for ancient Indian names (-varman → 跋摩, -deva → 提婆, -gupta → 笈多); otherwise Xinhua transliteration.

- *(v1.5, S13)* **Sinosphere monarchs:** the personal name is the main name (赵顼, Zhao Xu) and the temple, posthumous or conventional designation is the alternative name (宋神宗); the site shows both. Elsewhere the main name is the most common historiographical name (e.g. Rakai Pikatan rather than Dyah Saladu), with other names as alternatives.

### A.6 Sources ✅
English Wikipedia and Britannica (and other reputable references) are primary. Chinese Wikipedia is used for Chinese names and titles and to cross-check dates; English Wikipedia wins when they conflict. Prefer a source's chronology or list section over its prose. Recorded as `source` keys (`enwiki`, `zhwiki`, `britannica`, …) per §10.

### A.7 Relation to polity spans ✅
The polity's spans are the verified period of sovereignty. Ruler rows are **clipped** to the spans (e.g. Victoria for the Commonwealth of Australia: 1901–1901). The validator flags any row outside the spans. The 39 current out-of-span rows are reviewed in Stage 1.

### A.8 Display order ✅
Group by role (title), with groups ordered by their first holder's start year, then chronological within each group. In v2 this is a **display rule** applied by the site, not a storage requirement.

### A.9 Flags ✅
The prompt's FLAGS section maps to v2 fields and reports: female rulers (generated from title gender), date discrepancies and uncertainties (`certainty` + `note`), omissions (session report), and polity-type and title-convention notes (`government_type` and the title vocabulary).

---

## Appendix B — Government types (`vocab/government_types.csv`) ✅

`government_type` is a time-ranged attribute (§7): one row per period, with `is_primary` on the most characteristic one. The ruler roles to record follow the type in force (A.3). Types marked **new** had no role rule in the ruler prompt; their roles were agreed in S04. The `parent` column lets a general type contain specific ones: a filter for "one-party state" also returns communist states.

| ID | English | 中文 | Definition | Ruler roles |
|---|---|---|---|---|
| `gov.mon.absolute` | Absolute monarchy | 君主专制 | Hereditary monarch with unchecked supreme authority | Monarch (+ effective regents, rival claimants) |
| `gov.mon.feudal` | Feudal monarchy | 封建君主制 | Monarch whose authority runs through hereditary vassal lords | Monarch |
| `gov.mon.elective` | Elective monarchy | 选举君主制 | Monarch chosen by a body of electors (HRE, Poland–Lithuania) | Monarch |
| `gov.mon.constitutional` | Constitutional monarchy | 君主立宪制 | Monarch bound by a constitution, with a separate head of government | Monarch + head of government |
| `gov.mon.realm` | Commonwealth realm | 英联邦王国 | Shares the British monarch; represented locally by a Governor-General | Monarch + Governor-General + Prime Minister |
| `gov.mon.dual` | Dual rule (shogunate type) **new** | 二元统治（幕府型） | A nominal sovereign alongside an effective military ruler (Kamakura shogunate) | Effective leader (`effective_ruler`) + nominal monarch |
| `gov.theocracy` | Theocracy | 神权政体 | Supreme authority held by a religious office (Papal States, Ganden Phodrang) | Religious head (Pope, Dalai Lama…) (+ effective regents) |
| `gov.confed.tribal` | Tribal confederation / khaganate | 部落联盟 / 汗国 | Nomadic or tribal peoples united under a supreme ruler (Xiongnu, Göktürks) | Supreme ruler (Chanyu, Khagan…) |
| `gov.rep.oligarchic` | Oligarchic republic | 寡头共和制 | Rule by elected magistrates drawn from a narrow elite (Roman Republic, Venice, Genoa) | Chief magistrate(s) (Consuls, Doge…) **new** |
| `gov.rep.classical_democracy` | Classical democracy **new** | 古典民主制 | Citizen assembly as the sovereign body (Athens) | Leading magistrates as listed in sources |
| `gov.rep.parliamentary` | Parliamentary republic | 议会共和制 | Head of government responsible to parliament; separate head of state | Head of state + head of government |
| `gov.rep.presidential` | Presidential republic | 总统共和制 | President is both head of state and head of government | President |
| `gov.rep.semi_presidential` | Semi-presidential republic | 半总统共和制 | Executive president with a constitutionally subordinate PM (France, Fifth Republic) | President only |
| `gov.rep.directorial` | Directorial republic **new** | 委员会制共和国 | A collective executive council (Switzerland) | Presiding officer (e.g. President of the Confederation) |
| `gov.party` | One-party state **new** | 一党制国家 | A single legal ruling party holds a monopoly on power. Used directly for non-communist cases (e.g. fascist or nationalist regimes) | Party leader + head of state + head of government |
| `gov.party.communist` | Communist state (parent: `gov.party`) | 共产主义国家 | A one-party state ruled by a communist party | Party leader + head of state + head of government |
| `gov.military` | Military regime **new** | 军政府 | Armed forces govern directly | Junta chief (+ head of state if separate) |
| `gov.theo_republic` | Theocratic republic **new** | 神权共和制 | A republic in which a religious leader holds supreme authority (Islamic Republic of Iran) | Supreme leader + president |
| `gov.provisional` | Provisional government **new** | 临时政府 | Interim authority pending a constitutional settlement | Head of the provisional government |

Notes:
- **State structure** (unitary / federal / confederal) is a separate attribute from government type, added later if useful.
- The list is a seed and will grow as Stage 1 maps existing polities to types. A new type needs its definition and role rule added here first.
