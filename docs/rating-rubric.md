# Rating Rubric · 评分标准

**Version:** rubric **v3.2** · 2026-12-02 (S383 R5; v3.1: S379 R3, D1–D9 a; v3.0 of 2026-12-02: S377 R1; v2.3: S374 D1 a; v2.2: S368 D7 a, written in S369; v2.1 of 2026-11-08: S68 decisions, applied in S69; quantitative examples checked in S72–S73.)
- v1.0 (S01): transcription of `Dimensions.pdf` (Chinese original; English added).
- v1.1 (S04): duration examples checked against the data.
- **v2.0 (S68–S69):** frame of reference; quality and reach instead of size; attribution; per-phase rules; band rewrites; evidence rule; modern polities; justification form; new quantitative examples; 26 anchors. The scoring method is unchanged (S68 D12).
- **v2.1 (S72–S73):** quantitative examples checked under standards §7b (controlled area and population); borderline or out-of-span examples replaced; thresholds unchanged. New rating rows record `rubric_version = 2.1`.
- **v2.2 (S368 D7 a, S369):** the G1 table states B, C and D against the ordinary standard of the era **worldwide** (it said "of its time and region", against the G1 text); region is evidence, not the yardstick; a distribution check for 1800 onwards (G1); anchors no. 14 and no. 19 follow their stored phases. Grades are re-checked against v2.2 in the calibration sessions (C8–C10); rows graded from then record `rubric_version = 2.2`.
- **v2.3 (S374 D1 a, C8):** **the S test** written into G1 (the S row as written, reach across civilisations or continents, a lasting effect); anchors no. 16 (Aksum) and no. 18 (Benin) re-fixed at their stored phases P00152-07 and P00542-07, whose old phase IDs no longer existed. Rows re-graded from C8 record `rubric_version = 2.3`.
- **v3.0 (S377 R1, D1–D10 a; S376 P1–P5 a):** **Governance** is rewritten as **how effectively the rulers govern**, read through five tests (order, administration, law, succession, integration) with a grade rule (§4.5, G8); **regime form is neutral**: no grade is given or withheld for monarchy, dictatorship, single-party rule, oligarchy or democracy as such. **G6** lists the modern evidence that may decide a grade (capacity, fiscal and territorial-control indicators) and the indices that may not (rule of law, voice and accountability, democracy and freedom). **Social welfare** grades livelihoods (§4.6, G9): repression counts only through deaths, bondage or loss of livelihood. G7 asks Governance lines to name the decisive tests. Anchors no. 21 and no. 24 re-worded, grades unchanged. A major version because Governance grades under 2.x and 3.0 are not comparable: rows re-graded from R4 record `rubric_version = 3.0`; older rows keep their version until then.
- **v3.1 (S379 R3, D1–D9 a; S378 D2 a, D7 a):** **G6** adds V-Dem **fiscal capacity** and **merit appointment** (from 1789) to the evidence that may decide Governance; **G9.2** reads mass deaths by their share of the people; **§5** re-checked on G8 and G9: four modern Governance anchors added (nos. 27–30), each anchor's five tests tabled, Governance lines name the tests, phase dates and scores follow the stored phases; grade changes: Abbasid, Inca and Athens Governance to B, the Mongol Empire Social welfare to D (with the new anchors: Mali 1992–2012 Governance C and Social welfare D, Zaire 1977–1990 Governance C). Rows graded from R3 record `rubric_version = 3.1`; v3.0 and v3.1 Governance grades are comparable.
- **v3.2 (S383 R5):** **G6** adds the evidence for **Economy** from 1800: a D needs a **breakdown inside the phase** (war devastation, siege or blockade, default or state bankruptcy, hyperinflation or currency collapse, famine, output per head falling by about a fifth or more) or **income per head in about the bottom fifth** of the year's independent states (V-Dem `e_gdppc`, read as percentiles, about 25th or below); an ordinary agrarian, pastoral, peasant, raiding, export or remittance economy, and a slump, debt crisis, aid cut or inflation without such a breakdown, is C (the §4.1 C row). For Social welfare the bottom-fifth check of G9 is read on V-Dem life expectancy (`e_pelifeex`) and child mortality (`e_pechmor`). No grade rule changes for the other dimensions; v3.1 and v3.2 grades are comparable. Rows re-graded from R5 record `rubric_version = 3.2`.

`Dimensions.pdf` (in `notes/source/`) is archived as the ancestor of this rubric and is no longer kept in sync. This file is the authority. The rating prompt is `docs/prompts/rating-v1.md`.

---

## 1. Scoring (unchanged)

| Grade | S | A | B | C | D |
|---|---|---|---|---|---|
| Points | 5 | 4 | 3 | 2 | 1 |

| Dimension | Code | Weight | Kind |
|---|---|---|---|
| Duration 存续时间 | `dur` | 1 | quantitative, mechanical |
| Area 领土面积 | `area` | 2 | quantitative |
| Population 人口规模 | `pop` | 2 | quantitative |
| Economy 经济 | `econ` | 3 | qualitative |
| Military 军事 | `mil` | 3 | qualitative |
| Culture 文化 | `cult` | 3 | qualitative |
| Technology 科技 | `tech` | 3 | qualitative |
| Governance 制度与治理 | `gov` | 2 | qualitative |
| Social welfare 社会民生 | `soc` | 1 | qualitative |

**Phase score** = Σ (points × weight), range 20–100, computed from the stored grades. **Overall** = the envelope: each dimension's best grade across the polity's phases, then the formula. **Peak phase score** = the highest phase score (standards §9).

---

## 2. General rules · 通则

### G1. Frame of reference (S68 D1, D1.1) · 参照系
Grades **D to A** are judged against **the world of the polity's own time** (global, not only its region). **S** additionally requires **a defining case in all of human history**, one of the few examples of that dimension across the whole timeline; it should stay at about 1–2 % of grades per dimension.
评分D至A以**该政权所处时代的世界**为参照（全球而非仅本地区）；S还须是**整个人类历史上的典范性案例**，每个维度的S约占1–2%。

| Grade | Reference meaning | 含义 |
|---|---|---|
| S | a defining case in all of history | 全史典范 |
| A | among the leading polities of the world in its time, or dominant across a macro-region | 同时代世界领先，或称雄于一个大区域 |
| B | clearly above the ordinary standard of its era worldwide | 明显高于同时代世界一般水平 |
| C | the ordinary standard of its era worldwide (**the default**) | 同时代世界一般水平（**默认**） |
| D | clearly below the ordinary standard of its era worldwide, or collapse | 明显低于同时代世界一般水平，或崩溃 |

**Region is evidence, not the yardstick (v2.2).** A polity is compared with the world of its era; its region shows what that world looked like where it stood (a typical state of the region is often, but not always, C). **From 1800 onwards**, where §4 cites indicators (income, literacy, life expectancy, state capacity), a guide for checking the spread of grades: about the middle half of the era's states is C, about the bottom fifth D, and about the upper fifth, below the leaders, B. This is **a check on the distribution, not a quota**: a batch whose modern grades fall far from it says why.
**地区是证据而非标尺（v2.2）。**政权与其所处时代之世界相比；所在地区显示该世界在当地之面貌（地区内之典型国家常为C，但不必然）。**1800年以后**，凡§4引用指标（收入、识字率、预期寿命、国家能力）者，可据以检查等级分布：同时代国家约中间一半为C，约末五分之一为D，领先者以下约上五分之一为B。此为**分布之检查，而非配额**：现代等级明显偏离者，须说明理由。

A premodern achievement can earn S under the same all-time test (e.g. Technology: a breakthrough that transformed productivity or warfare worldwide over the long term).
前现代成就按同一全史标准亦可获S（如科技：长期改变全球生产力或战争形态的突破）。

**The S test (v2.3, S374).** An S grade needs all three: (1) the dimension's S row in §4 is met as written; (2) its **reach crosses civilisations or continents**: dominance, fame or excellence within one macro-region is A at most; (3) its **effect lasts** beyond the phase's own events. So a single campaign or battle, however famous; a famous campaign in a war that was lost; celebrated art or literature without broad diffusion; great wealth without setting the terms of others' trade; and a welfare institution copied abroad (graded under Governance) are A at most. Each S line names the reach. The 1–2 % per dimension is a ceiling, never a target.
**S的检验（v2.3，S374）。**评S须三者兼备：（1）合乎§4该维度S档之原文；（2）**影响跨越文明或大洲**：仅称雄、著名或卓越于一个大区域者至多A；（3）**影响持久**，超出该阶段本身之事件。故单一战役或会战（无论多著名）、终告失败之战争中的著名战役、影响未广泛扩散之名作、富而不主导他国贸易规则、为外国仿效之福利制度（计入治理）皆至多A。每条S理由须写明其影响范围。每维度1–2%为上限，而非目标。

### G2. Quality and reach, not size (D2) · 看质量与辐射，不看规模
Size is graded by Area and Population only. The qualitative dimensions grade **intensity, sophistication and reach**: a small, rich trading republic can have Economy A, and a small state with a dominant navy can have Military A. Reach (the distance over which trade or force is projected) still counts for Economy and Military S/A.
规模只由面积与人口体现；定性维度评**强度、水平与辐射范围**。小而富的商业共和国经济可评A；远程投射能力仍计入经济与军事的S/A。

### G3. Attribution (D3) · 成就归属
A polity is credited for what was **created, adopted or spread under it**, including the **later influence** of those creations (origin credit). It is **not** credited for:
- a predecessor's achievements (Wu Zhou is graded on its own record, not Tang's);
- an institution it hosts but did not create (Vatican City is not credited with the Catholic Church; the Papal States are credited for their own patronage, not for Christianity);
- prestige inherited from an earlier phase.

政权因其治下**创造、采纳或传播**的成就（含其后世影响）得分；不因前朝成就、所寄托而非创造的机构、或前一阶段的余荫得分。

### G4. Grading a phase (D4) · 分阶段评分
1. A phase is graded on **its own peak within its years**, as if the polity ended there (Duration already works so: age at phase end, standards §9.1).
2. An achievement is credited to **the phase in which it was made**; its later influence counts for that phase, not later ones.
3. **Decline phases are graded on their actual state**, not on inherited prestige.
4. Overall stays the envelope; a long-lived polity's best grade in a dimension appears in the phase that earned it.
5. **Open phases of current states** are graded on achievements to the rating date (`rated_on`) and reviewed in the yearly update.

1. 阶段按其自身年限内的高峰评分；2. 成就计入其产生的阶段；3. 衰落阶段按实际状况评分；4. 总分仍取各维度最佳等级；5. 现存国家的进行中阶段按评分日为止的成就评分，每年复核。

### G5. Evidence-poor polities (D6) · 证据不足
Without evidence pointing up or down, a qualitative grade is **C**, and its justification begins **"Limited evidence;"** / **「证据有限；」**.
缺乏证据时，定性维度评**C**，理由以「证据有限；」开头。

### G6. Modern and current polities (D8; v3.0) · 近现代政权
Modern and current polities use the same bands (G1). **Do not judge current political controversies**: the justification states the indicator or the fact, not an opinion.
近现代政权适用同一标准。**不评判当下政治争议**，理由只陈述指标或事实。

**Evidence that may decide a grade (v3.0):**
- **Governance** (capacity, not form): the World Bank WGI **Government Effectiveness** (public services, civil service, policy implementation) and **Political Stability and Absence of Violence** (order); the Hanson–Sigman **State Capacity Index** (extractive, coercive and administrative capacity, 1960–2015); V-Dem **territory under state control** (1789 onwards); V-Dem **fiscal capacity** (`v2stfisccap`, what the state lives on) and **merit appointment in the administration** (`v2stcritrecadm`) (1789 onwards; v3.1), read as percentiles among the year's independent states (about the top fifth suggests Administration strong, the bottom fifth weak); **tax revenue as a share of GDP**; census and civil-registration coverage; conflict data (battle deaths, rival governments, insurgent-held territory). No single index decides: WGI Government Effectiveness also rates civil-service independence from political pressure, so it is read beside fiscal and territorial facts. V-Dem codings before about 1900 are coarse, and merit appointment partly overlaps with political pluralism: it decides Administration only beside a fiscal, census or service fact (v3.1). V-Dem's regime class (`v2x_regime`) and democracy indices never decide (below).
- **Social welfare:** literacy and schooling, life expectancy, child mortality, undernourishment and famine, HDI, and mortality from war, massacre or deportation.
- **Economy (v3.2, from 1800):** income per head as a percentile of the year's independent states (V-Dem `e_gdppc`, after Fariss et al.; Maddison where V-Dem has no series), the fall of output per head within the phase, inflation, default and famine. **D** needs a breakdown inside the phase (war devastation, siege or blockade, default or state bankruptcy, hyperinflation or currency collapse, famine, output per head falling by about a fifth or more) or income per head in **about the bottom fifth** (about the 25th percentile or below). An ordinary agrarian, pastoral, peasant, raiding, export or remittance economy, and a slump, debt crisis, aid cut or inflation without such a breakdown, is **C** (§4.1 C row). Above the bottom fifth, a measured percentile is a check on B and A, not a rule.

**Evidence that may not decide a grade:** the WGI **Voice and Accountability** and **Rule of Law** indicators, V-Dem democracy indices, Freedom House, Polity, the EIU Democracy Index, and the legitimacy and human-rights parts of fragility indices. They measure limits on rulers and political rights, not the capacity to govern; they may be named in a note as facts, never as the reason for a grade.

**经济（v3.2，1800年后）：**以人均收入在当年独立国家中之百分位（V-Dem `e_gdppc`；无数据者用麦迪森数据）、本阶段人均产出降幅、通胀、违约与饥荒为据。评**D**须本阶段内崩坏（战争破坏、围困或封锁、违约或国家破产、恶性通胀或币制崩溃、饥荒、人均产出下降约五分之一以上），或人均收入约居**末五分之一**（约第25百分位以下）；一般农业、游牧、小农、劫掠、出口或侨汇经济，以及未至崩坏之衰退、债务危机、援助中断或通胀，评**C**（§4.1 C档）。末五分之一以上，百分位仅为评B、A之参考，非规则。
**可据以评分之证据（v3.0）：**治理（能力而非政体）用世界银行全球治理指标之"政府效能"与"政治稳定与无暴力"、Hanson–Sigman国家能力指数（1960—2015年）、V-Dem国家实际控制领土比例（1789年起）、V-Dem财政能力与行政任用择优程度（1789年起，按当年独立国家之百分位读取；v3.1；1900年前编码较粗，择优程度须与财政、户籍或公共服务事实并读）、税收占GDP比重、人口普查与户籍登记覆盖、冲突数据；单一指数不得独断，"政府效能"须与财政及领土事实并读。民生用识字与入学、预期寿命、儿童死亡率、营养不良与饥荒、人类发展指数，以及战争、屠杀、强迫迁徙致死数据。**不得据以评分：**"话语权与问责"、"法治"指标、V-Dem民主指数、自由之家、Polity、经济学人民主指数及脆弱国家指数中合法性与人权部分——此类指标衡量对统治者之约束与政治权利，而非治理能力；可在备注中作为事实提及，不得作为评分理由。

### G7. Justifications (D9) · 评分理由
- **Qualitative dimensions:** one line each, **evidence first**: one or two concrete facts (a named institution, invention, campaign, trade network, work or indicator), optionally compared with an anchor. No restating of the band name. **English ≤ 25 words; Chinese ≤ 50 characters**, written in the same batch.
- **Duration, Area, Population:** left empty in `ratings.csv`; `build.py` generates the line from the age at phase end and the phase's `measures.csv` row ("Peak c. 6.1 million km² (50 BCE)." / 「高峰约609万平方公里（前50年）。」). Where no figure is recorded, the generated line says the grade is estimated.
- The validator warns (V22) when a v2 rating row lacks a qualitative justification.
- **Governance (v3.0):** the line names the tests that decide, with a fact for each (e.g. "Order: no revolt after 1850; Succession: three orderly transfers; Integration: Mindanao outside control."). A regime label (dictatorship, one-party, absolute, democratic) may appear only beside a capacity fact, **never as the reason**. **Social welfare:** the line names the livelihood fact (famine, mortality, literacy, bondage share), not the regime's politics.
- **治理（v3.0）：**理由写明起决定作用之检验及其事实；政体标签（独裁、一党、专制、民主）只可与能力事实并列，**不得作为评分理由**。**民生：**理由写生计事实（饥荒、死亡率、识字率、依附人口比例），不写政权之政治性质。

定性维度各一行，先列证据（具体制度、发明、战役、贸易网络、作品或指标），不复述等级名称；英文≤25词，中文≤50字，同批完成。存续、面积、人口的理由由`build.py`自动生成。

### G8. Governance: the five tests (v3.0) · 治理五项检验
Governance grades **how effectively the rulers govern**: how far and how reliably their decisions reach and hold across the polity's territory and people, against the world of the era (G1). **Regime form is neutral** (S376 P2): a monarchy, dictatorship, single party, military government, oligarchy, theocracy, tribal confederation or democracy can reach any grade. **Repression is not graded as such**; it counts only where its effects show in a test (purges that wreck the administration, terror that drives insurgency, confiscation that makes law unpredictable). Likewise elections and constitutional limits earn nothing as such; they count only through the tests (chiefly succession).
治理评**统治者治理之有效程度**：其决策在疆域与人口中所及之广与所行之稳，以同时代世界为参照（G1）。**政体形式中立**：君主制、独裁、一党制、军政府、寡头、神权、部落联盟或民主制皆可达任一等级。**镇压本身不评分**，仅以其对各项检验之影响计入（清洗致行政瘫痪、恐怖统治激起叛乱、任意没收致法律不可预期）。同理，选举与宪制约束本身不加分，仅通过各项检验（主要为权力更替）计入。

Each test is read as **strong**, **ordinary** or **weak** against the era's ordinary state (G8.2):
每项检验按同时代一般水平判为**强**、**一般**或**弱**：

| Test | Strong | Weak |
|---|---|---|
| **T1 Order** 秩序 | Internal peace; the state holds the use of force across nearly all its territory for most of the phase | Civil war, rival governments, warlords or banditry beyond control over much of the territory; repeated violent seizures of power |
| **T2 Administration** 行政 | Appointed officials reach local level; regular census, cadastre or registers; regular revenue collected and spent on the state's functions | Offices in name only; revenue by plunder or irregular levy; the ruler's household the only administration, below what the era ordinarily had; revenue diverted so that basic functions lapse |
| **T3 Law** 法令 | Rules made, made known and enforced predictably: written codes or well-attested customary law, working courts, property and contracts secure from arbitrary seizure | Decree by whim; confiscations or purges that make outcomes unpredictable for subjects and officials; courts not working |
| **T4 Succession** 更替 | Every transfer of power in the phase passes by a known rule (hereditary, elective, party or constitutional) without breaking the state | Succession wars, repeated coups or rival claimants that split or paralyse the state |
| **T5 Integration** 整合 | Distant and diverse regions (provinces, peoples, faiths) held under common administration and loyalty over the long term | Secession, provinces lost to governors or lords, large regions outside effective control |

| 检验 | 强 | 弱 |
|---|---|---|
| **T1 秩序** | 境内和平；本阶段大部分时间国家于几乎全境垄断武力 | 内战、对立政府、军阀或盗匪失控于大片领土；暴力夺权反复 |
| **T2 行政** | 委任官员达于基层；定期户口、地籍或名册；赋税常规征收并用于国家职能 | 官署名存实亡；以掠夺或临时征派取财；行政仅赖君主家臣且低于同时代一般水平；财政被侵吞致基本职能废弛 |
| **T3 法令** | 法令有制、有布、执行可预期：成文法典或有据可考之习惯法，法庭运作，财产与契约免于任意剥夺 | 随意颁令；没收或清洗使臣民与官员无从预期；法庭失灵 |
| **T4 更替** | 本阶段每次权力交接均循既定规则（世袭、推举、党内或宪制）且国家未裂 | 继承战争、反复政变或对立继承人致国家分裂或瘫痪 |
| **T5 整合** | 远方与多元地区（行省、民族、宗教）长期处于共同行政与效忠之下 | 分离、行省落入总督或领主之手、大片地区脱离有效控制 |

**G8.1 Reading the tests.**
- Law asks whether rules are known and enforced predictably; it does **not** ask whether the law binds the ruler or protects political rights (G6).
- Succession: a transfer **untested** in the phase is ordinary; a contested transfer settled without breaking the state (the Mughal wars of succession, the Roman Year of the Four Emperors, the USSR in 1953) is ordinary; the coup, revolution or conquest that **opens** a phase is its boundary, not a test inside it; repeated coups inside the phase are weak.
- Order and Integration are judged on the territory the polity claims as its own (standards §7b), not on vassals or paper claims.
- A short phase (under about ten years) is read on what it shows; an untested test stays ordinary.

**G8.1 读法。**法令只问规则是否明确并可预期地执行，不问法律是否约束统治者或保护政治权利（G6）。更替：本阶段未经检验者为一般；有争议而国家未裂者（莫卧儿继承战争、罗马四帝之年、1953年苏联）为一般；开启本阶段之政变、革命或征服为阶段边界，不计为阶段内检验；阶段内反复政变为弱。秩序与整合按政权自有领土（标准§7b）判断，不计附庸与名义主张。短阶段（约十年以下）就其所见判断，未经检验者仍为一般。

**G8.2 The era's ordinary state (C), as a guide.**
- **Before 1500:** rule through a court and kin, tribal or military networks; tax or tribute from the core; customary or partial written law; distant provinces under local lords (the §4.5 C row of v2.x, written for this).
- **1500–1800:** a standing court administration with regular land tax in the core; written law in literate regions; frontier and distant provinces loosely held.
- **1800–1945:** a standing bureaucracy and regular taxation over most of the territory; written codes; coups and civil wars common (S376 §2).
- **From 1945:** about the middle half of the world's states on the G6 capacity evidence. As a check, not a rule: WGI Government Effectiveness in the top fifth suggests Administration strong, the bottom fifth weak; a state controlling less than about four-fifths of its territory (V-Dem) is weak on Order or Integration.

**G8.2 同时代一般水平（C）参考。**1500年前：依朝廷及宗族、部落或军事网络统治，核心区收税或贡赋，习惯法或部分成文法，远方由地方领主治理。1500—1800年：常设朝廷行政，核心区常规田赋，文字地区有成文法，边远省份控制松弛。1800—1945年：常设官僚与常规税收覆盖大部分领土，成文法典，政变与内战常见。1945年后：G6能力证据居世界中间一半；作为检查而非规则：政府效能居前五分之一提示行政强，后五分之一提示行政弱；V-Dem实际控制领土不足约五分之四者，秩序或整合为弱。

**G8.3 From the tests to the grade.** Count strong as +1, ordinary 0, weak −1:
| Grade | Rule |
|---|---|
| S | A, and the S test (G1): institutions adopted across civilisations or continents with a lasting effect |
| A | total **+4 or +5**, and **no test weak** |
| B | total **+2 or more** (or +4/+5 with one weak test), and **Order not weak** |
| C | everything else (the default, G1); a polity weak on Order is **C at most** |
| D | **Order weak and total −2 or below**; or institutions in name only (the original D: 国家机构无法提供基本公共秩序) |

The rule guides; the justification names the tests that decide (G7). A grade that departs from the rule says why in the line.
**G8.3 由检验到等级。**强计+1、一般0、弱−1。S：达A且合乎S检验（制度为跨文明或大洲采用且影响持久）。A：合计+4或+5且无一项弱。B：合计+2以上（或+4/+5而有一项弱），且秩序不弱。C：其余（默认）；秩序弱者至多C。D：秩序弱且合计−2以下，或机构名存实亡。此规则为指引；理由须写明起决定作用之检验；偏离规则者须在理由中说明。

### G9. Social welfare: livelihoods, not repression (v3.0) · 民生：生计而非镇压
Social welfare grades **livelihoods**: food security, health and survival, education and skills, public services, and mobility (§4.6).
- **Repression is not graded as such.** Political imprisonment, censorship, the lack of political rights, harsh punishments and the exclusion of a small minority are recorded as facts where relevant, not in the grade.
- **What counts, whoever causes it:** mass deaths (famine, epidemics, war, massacre, genocide, deportation), including deaths the state inflicts; **bondage** under G9.1; the exclusion of a **large part** of the people from land, food, schooling or services (as under apartheid); measured livelihoods at the bottom of the era (about the bottom fifth from 1800, G1).
- Landlessness, emigration or company towns count only through livelihood evidence (famine, mortality, literacy, income), not as labels.

**镇压本身不计入民生等级**：政治监禁、审查、缺乏政治权利、严刑及对少数群体之排斥，可作为事实记入理由，不影响等级。**计入者（不论成因）：**大规模死亡（饥荒、瘟疫、战争、屠杀、种族灭绝、强迫迁徙），包括国家所致之死亡；G9.1所定之人身依附；大部分人口被排斥于土地、粮食、教育或公共服务之外（如种族隔离）；1800年后生计指标居同时代末位（约后五分之一）。无地、移民或公司城镇仅通过生计证据计入，不以标签评分。

**G9.1 Bondage.** Slavery, serfdom or forced labour: **from 1800**, binding about **a fifth or more** of the people → D; a smaller but substantial share (about a tenth or more) → **B at most**. **Before 1800**, when bondage was common worldwide, it counts against B and A (as for Rome and Joseon), not as D by itself.
**G9.1 人身依附。**奴隶制、农奴制或强迫劳动：**1800年后**，约束约五分之一以上人口者为D；比例较小而可观者（约十分之一以上）至多B。**1800年前**人身依附普遍，仅作为评B、A之减分项（如罗马、朝鲜），不单独构成D。

**G9.2 Mass deaths by share (v3.1).** Deaths from famine, epidemic, war, massacre or deportation inside the polity's own territory (standards §7b) during the phase, whoever causes them: about **a tenth or more** of the people → **D**; a serious but smaller loss (about a hundredth to a tenth) → **B at most**. Read with the era (G1) and the other livelihood facts; deaths of enemies outside the polity's territory count under Military, not here. Examples: the Mongol conquest of North China (over a third, D); the Irish famine in the United Kingdom 1845–1852 (about 4 % of the people, B at most); the Soviet famine of 1946–1947 (under 1 %, B at most).
**G9.2 大规模死亡按比例（v3.1）。**本阶段内政权自有领土（标准§7b）上因饥荒、瘟疫、战争、屠杀或强迫迁徙之死亡，不论成因：约**十分之一以上**人口者为**D**；严重而较小者（约百分之一至十分之一）**至多B**。须结合时代（G1）与其他生计事实；领土以外敌方之死亡计入军事，不计此处。例：蒙古征服华北（逾三分之一，D）；1845—1852年联合王国之爱尔兰大饥荒（约4%，至多B）；1946—1947年苏联饥荒（不足1%，至多B）。

---

## 3. Quantitative dimensions · 定量维度

Thresholds are unchanged. **Area and Population are measured under standards §7b** (v1.29): the polity's own territory plus colonies, protectorates, mandates and dependency gaps; not vassal polities, tributaries, occupations, client states or paper claims; land plus inland waters; population over the same territory. Every phase graded under this rubric has a `measures.csv` row, and its Area/Population grades follow the numbers (V15). The examples below were checked in S72 (v2.1) against published figures and Cliopatria; an example marked *verify* is re-checked in the first batch of its region.

### 3.1 Duration · 存续时间 (age at phase end; polity row = full duration)
| | Threshold | Examples (years in the data) 示例 |
|---|---|---|
| S | ≥ 500 years | Byzantine Empire 1,058; Kingdom of Kush 1,129; Ottoman Empire 623 · 拜占庭帝国、库施王国、奥斯曼帝国 |
| A | 200–499 | Western Han 214; Tang 274 (Wu Zhou gap excluded); Achaemenid Empire 220 · 西汉、唐、阿契美尼德帝国 |
| B | 100–199 | Northern Song 167; Timurid Empire 137; Yuan 108 · 北宋、帖木儿帝国、元 |
| C | 50–99 | Empire of Japan 77; Mongol Empire 54; Western Jin 50 · 日本帝国、蒙古帝国、西晋 |
| D | < 50 | Sui 38; Southern Ming 18; most Five Dynasties regimes · 隋、南明、五代多数政权 |

### 3.2 Area · 领土面积 (peak controlled area, km²; standards §7b)
*Graded to the whole thousand km² (standards v1.38 §7b D14: 99,720 km² counts as 100 thousand, C); reclamation or remeasurement of the same territory does not change a phase's area (D15).* 按整千平方公里评定（标准 v1.38 §7b D14：99,720平方公里计为10万，C）；同一领土之填海或重新测量不改变阶段面积（D15）。

| | Threshold | Examples 示例 |
|---|---|---|
| S | ≥ 10,000,000 | United Kingdom 35.5 M (1920, with dominions and colonies); Russian Empire 22.8 M (1895); Qing 13–15 M (1790) · 英国（含自治领与殖民地）、俄罗斯帝国、清 |
| A | 3,000,000–9,999,999 | Western Han 6.0 M (50 BCE); Tang 5.4 M (715; the 669 maps with all protectorates-general, 10–12 M, are not counted); Ottoman Empire 5.2 M (1683); Roman Empire 5.0 M (117) · 西汉、唐（不计羁縻都护府）、奥斯曼帝国、罗马帝国 |
| B | 1,000,000–2,999,999 | Inca Empire 2.0 M (c. 1527); Songhai Empire 1.4 M (c. 1500); Mali Empire 1.3 M (1312) · 印加帝国、桑海帝国、马里帝国 |
| C | 100,000–999,999 | Vijayanagara 0.57 M; Joseon 0.22 M; Wuyue 0.12 M · 毗奢耶那伽罗、朝鲜王朝、吴越 |
| D | < 100,000 | Athens c. 2,500–4,000 (Attica; Delian League allies not counted); Kingdom of Benin c. 30,000 (*verify*, G06); city-states · 雅典（阿提卡）、贝宁王国、城邦 |

### 3.3 Population · 人口规模 (peak, estimated actual population over the same territory; standards §7b)
| | Threshold | Examples 示例 |
|---|---|---|
| S | ≥ 100,000,000 | Qing c. 430 M (1850s); Mughal Empire c. 150–160 M (c. 1700); Ming c. 150–200 M (c. 1600) · 清、莫卧儿帝国、明 |
| A | 30,000,000–99,999,999 | Roman Empire 60–70 M; Western Han 57.7 M (census of 2 CE); Tang 50–80 M (7th–9th centuries) · 罗马帝国、西汉、唐 |
| B | 10,000,000–29,999,999 | Maurya Empire; Byzantine Empire; Joseon (*verify* in their batches) · 孔雀帝国、拜占庭帝国、朝鲜王朝 |
| C | 3,000,000–9,999,999 | Kamakura shogunate; Assyria; Kievan Rus' (*verify* in their batches) · 镰仓幕府、亚述、基辅罗斯 |
| D | < 3,000,000 | Xiongnu c. 1.5 M; Athens c. 0.3 M; most tribal confederations · 匈奴、雅典、多数部落联盟 |

Population thresholds stay absolute (S68 D7).

---

## 4. Qualitative dimensions · 定性维度

*D–A relative to the world of the polity's own time; S = a defining case in all of history; C is the default (G1).*

### 4.1 Economy · 经济 — productivity, surplus, sophistication, role in trade (not size, not market form)
| | Standard | 标准 |
|---|---|---|
| S | Centre of a cross-continental economic system: sets the terms of long-distance trade or currency for several civilisations | 跨文明经济体系中心：主导多个文明间的长程贸易或货币秩序 |
| A | Among the leading economies of its time: large surplus, advanced crafts and urbanisation, a major trade hub or an integrated large market | 同时代世界领先经济体：剩余丰厚、手工业与城市化发达，为重要贸易枢纽或整合的大市场 |
| B | Clearly prosperous for its region, or a notable fiscal, monetary or commercial innovation | 在本区域明显繁荣，或在财政、货币、商业制度上有显著创新 |
| C | Ordinary agrarian, pastoral or single-resource economy with modest surplus and local exchange | 一般的农业、游牧或单一资源经济，有一定剩余与地方交换 |
| D | Below the ordinary standard of its time: little surplus, frequent breakdown | 低于同时代一般水平：剩余极少，经济频繁崩坏 |

*Redistributive, non-market economies (the Inca) are judged by productivity and surplus.* 非市场的再分配经济（如印加）按生产力与剩余评定。

*From 1800 (v3.2, G6): D needs a breakdown inside the phase or income per head in about the bottom fifth of the era's states; an ordinary economy, or a slump or debt crisis without breakdown, is C.* 1800年后（v3.2，G6）：评D须本阶段内崩坏或人均收入约居同时代末五分之一；一般经济或未至崩坏之衰退、债务危机评C。

### 4.2 Military · 军事 — capability against rivals and range of projection
| | Standard | 标准 |
|---|---|---|
| S | Military order across continents, shaping the security of several civilisations | 跨大洲的军事秩序，影响多个文明的安全格局 |
| A | Dominance across a macro-region with sustained long-range expeditions | 称霸一个大区域，具备持续的远程远征与补给能力 |
| B | Regional hegemony: defeats its main rivals and presses its neighbours | 区域霸权：击败主要对手并压制周边 |
| C | Holds its own: defends its territory and wins local campaigns, without sustained expansion | 自保有余：守土有效、局部取胜，但无持续扩张 |
| D | Cannot defend its territory: repeatedly overrun, survives by tribute or a patron | 无力守土：屡遭侵夺，依靠纳贡或庇护存续 |

*Graded by capability, not organisation: tribal armies can reach B or S.* 按能力而非组织形式评定，部落军队亦可评B乃至S。

### 4.3 Culture · 文化 — creation and diffusion of script, religion, thought, law, literature, art
| | Standard | 标准 |
|---|---|---|
| S | Exports a complete civilisational paradigm, forming a cross-civilisational cultural sphere | 输出完整文明范式，形成跨文明文化圈 |
| A | Its values, religion, law or literature deeply shape neighbouring peoples | 其价值观、宗教、法律或文学深刻影响周边民族 |
| B | Distinctive, widely known cultural forms (monuments, art, literature) without broad diffusion | 拥有独特且广为人知的文化形式（建筑、艺术、文学），但扩散有限 |
| C | Takes part in a literate or monumental tradition with ordinary output, or has its own script with internal reach | 参与某一书面或纪念性文化传统、成就一般；或有自有文字但影响限于内部 |
| D | Mainly oral or local culture with little lasting record | 以口述或地方文化为主，少有传世记录 |

*Institutional innovation is graded under Governance or Economy, not here.* 制度创新计入治理或经济，不计入文化。

### 4.4 Technology · 科技
| | Standard | 标准 |
|---|---|---|
| S | A breakthrough that transformed productivity or warfare worldwide over the long term (industrial-revolution class; premodern cases under the same test) | 引发全球长期生产力或战争形态质变的突破（产业革命级；前现代案例按同一标准） |
| A | At the world frontier in key fields, with a lasting military or economic advantage | 关键领域处于世界前沿，长期保持军事或经济优势 |
| B | Original inventions or improvements of regional importance (metallurgy, agronomy, engineering, medicine) | 在冶金、农学、工程、医学等方面有区域意义的原创或改进 |
| C | Uses the standard technology of its time and region, adopting and adapting | 使用同时代本区域的通行技术，并能吸收改造 |
| D | Clearly behind its contemporaries; lacks technologies standard in its region | 明显落后于同时代，缺乏本区域通行技术 |

### 4.5 Governance · 制度与治理 — how effectively the rulers govern: order, administration, law, succession, integration (v3.0)
*Regime form is neutral; read with G8 (the five tests and the grade rule).* 政体形式中立；与G8（五项检验与评级规则）并读。

| | Standard | 标准 |
|---|---|---|
| S | Meets A, and its institutions were adopted across civilisations or continents with a lasting effect | 达A，且其制度为多个文明或大洲所采用，影响持久 |
| A | Among the most effectively governed polities of its era: strong on four or five tests and weak on none; keeps territorial and fiscal order over the long term despite occasional turmoil | 同时代治理最有效者之列：五项检验中四至五项为强且无一项弱；虽偶有动荡，仍能长期维持领土与财政秩序 |
| B | Clearly above the era's ordinary state: strong on two or more tests, order not failing; may lean on a strong ruler or leave regional lords wide autonomy | 明显高于同时代一般水平：两项以上为强，秩序未失；可依赖强人或地方保有较大自主 |
| C | The ordinary state of its era (G8.2): holds its core, governs distant or diverse regions loosely | 同时代一般水平（G8.2）：控制核心区，对远方或多元地区治理松弛 |
| D | No basic public order: civil war, rival governments or a dissolving state, with other tests failing; institutions in name only | 无基本公共秩序：内战、对立政府或国家瓦解，且他项亦失；机构名存实亡 |

*Changed in v3.0:* the v2.x rows tied A to "rule-bound succession" and C to "personal, kin, tribal or military networks", which batches read as grades for regime types. Under v3.0 those are facts weighed through the tests. The **original standard** (`Dimensions.pdf`: 官僚制度、法制化、权力稳定、统治整合力; A 执行力高……能长期维持大部分领土与财政秩序; D 国家机构无法提供基本公共秩序) is kept.
*v3.0修订：*v2.x以"有章可循的更替"定A、以"个人、宗族、部落或军事网络"定C，各批次遂按政体类型评分；v3.0中二者仅作为事实，经五项检验衡量。保留原始标准（官僚制度、法制化、权力稳定、统治整合力）。

### 4.6 Social welfare · 社会民生 — livelihoods: food security, health and survival, education and skills, public services, mobility (v3.0: read with G9; repression only through deaths, bondage or lost livelihoods)
| | Standard | 标准 |
|---|---|---|
| S | Broad high welfare that stands out in all of history: secure livelihoods, near-universal education, comprehensive public services, open mobility | 历史上突出的广泛高福祉：生计稳定、教育近乎普及、公共服务完备、上升通道通畅 |
| A | Among the best of its time: stable food supply and reserves, effective relief and public works, education reaching the elite and townspeople, mobility possible | 同时代领先：粮食稳定有储备，赈灾与公共工程有效，教育普及至精英与市民，社会流动可行 |
| B | Good in towns and core areas, unstable elsewhere; limited education and public works | 城镇与核心区较好，其他地区不稳；教育与公共工程有限 |
| C | Ordinary for its time: recurrent shortages, scarce education, rigid strata | 同时代一般水平：时有粮荒，教育稀缺，阶层固化 |
| D | Chronic famine or mass mortality from any cause; public provision almost absent; or bondage of a large part of the people (G9.1) | 长期饥荒或任何原因之大规模死亡，公共保障几近缺失；或大部分人口处于人身依附（G9.1） |

---

## 5. Anchors · 锚定政权 (standards §9.3)

*v3.1 (R3, S379):* every anchor re-checked on G8 (the five tests and the G8.3 rule) and G9; four modern Governance anchors added: no. 27 an effective autocracy (Singapore 1965–1991), no. 28 a weak democracy (Mali 1992–2012), no. 29 a predatory personal regime (Zaire 1977–1990), no. 30 a collapsed state (Somalia's Transitional National Government). The tests table below records each anchor's reading (+ strong, 0 ordinary, − weak); the Governance line names the deciding tests. Changes: Abbasid A → B (Succession: the Fourth Fitna), Inca A → B (Law ordinary), Athens S → B (Succession: the 411 coup; A not met, so not S), Mongol Social welfare C → D (G9.2). Dates and scores follow the stored phases. Each anchor row in `data/ratings.csv` carries the same reading in its note (anchor number, tests, G8.3 result and the S379 decision), so every grade can be traced from the data.

Each anchor is fixed at **one named phase** with its six qualitative grades and justifications. Batches state which anchors they compared against; the anchors are re-checked at every rubric or prompt change and at the Stage 3 close. Duration, Area and Population follow the numbers for that phase (standards §7b). **Changed** marks a grade that differs from the polity's legacy envelope grade, with the reason in the line.

Order: E M C T G S = Economy, Military, Culture, Technology, Governance, Social welfare. Sources: the English Wikipedia articles named per anchor (checked November 2026) and Britannica for the Delian League; specific facts as given in the lines.

### Summary

| # | Anchor · phase (stored dates) | Region / role | E M C T G S | Gov tests O A L S I | Score* | Changed from legacy |
|---|---|---|---|---|---|---|
| 1 | Western Han · P00124-02 Reign of Emperor Wu (141–87 BCE) | E Asia, ancient | A A S B A B | + + + 0 + | 78 | Soc A→B (this phase) |
| 2 | Tang · P00266-05 High Tang (705–755) | E Asia, medieval | A A S B A A | + + + 0 + | 79 | — |
| 3 | Northern Song · P00426-02 Zhenzong to Zhezong (997–1100) | E Asia, medieval | A C A S A A | + + + + 0 | 76 | Tech A→S (G1) |
| 4 | Joseon · P00681-01 Founding and institutional consolidation (1392–1592) | E Asia, early modern | B C B B A B | + + + 0 + | 56 | Cult A→B |
| 5 | Kamakura Shogunate · P00544-02 Hōjō regency (1221–1274) | E Asia, medieval | C B B C B C | + 0 + + 0 | 48 | — |
| 6 | Western Qin · P00188-04 Restoration to the fall (409–431) | E Asia, typical small state | C C C C C C | 0 0 0 0 0 | 37 | E, C, T D→C (G1 default) |
| 7 | Maurya Empire · P00105-02 Reign of Ashoka (268–232 BCE) | S Asia, ancient | A A A B A B | + + + 0 + | 72 | — |
| 8 | Mughal Empire · P00782-02 Akbar to Aurangzeb (1556–1707) | S Asia, early modern | A A A B A B | + + + 0 + | 77 | — |
| 9 | Achaemenid Empire · P00085-02 Darius I to Darius II (522–404 BCE) | W Asia, ancient | A A A B A B | + + + 0 + | 74 | — (kept A: Law strong, the king's dāta; S379 D3 a) |
| 10 | Abbasid Caliphate · P00313-02 Al-Amin to al-Mutawakkil (809–861) | W Asia, medieval | S B S A B A | 0 + + − + | 80 | **Gov A→B (S379 D3 a: Succession weak, Fourth Fitna)** |
| 11 | Ottoman Empire · P00621-02 From Constantinople to Vienna (1451–1683) | W Asia / Europe | A S A B A B | + + + 0 + | 77 | — |
| 12 | Rouran Khaganate · P00201-02 Yucheng to Chounu (464–520) | Steppe, low | C B D C C C | 0 − 0 0 0 | 43 | E, T D→C (G1 default) |
| 13 | Mongol Empire · P00561-02 Ögedei to Möngke (1227–1260) | Steppe | A S B C B D | + + 0 − + | 69 | Cult A→B; **Soc C→D (S379 D6 a: G9.2, North China losses)** |
| 14 | Old Kingdom of Egypt · P00002-01 The pyramid age: the Third and Fourth Dynasties (2686–2498 BCE) | N Africa, ancient | A C A A A B | + + 0 + + | 60 | Tech B→A |
| 15 | Seventh-Eighth Dynasty of Egypt · P00005-01 The Memphite kings of the Eighth Dynasty (2181–2160 BCE) | N Africa, collapse | D D C C D D | − − 0 − − | 26 | Tech D→C |
| 16 | Kingdom of Aksum · P00152-07 Christian Aksum to Kaleb (340–515) | E Africa | A B A B B B | + + 0 0 0 | 59 | — |
| 17 | Mali Empire · P00582-02 Mansa Musa and his successors (1312–1389) | W Africa | A A A B A B | + + + 0 + | 69 | — (kept A: Order and Law strong, Ibn Battuta; S379 D3 a) |
| 18 | Kingdom of Benin · P00542-07 Esigie, Orhogbua and Ehengbuda (1504–1606) | W Africa | B B B B B B | + + 0 − + | 53 | Cult A→B, Gov A→B |
| 19 | Athens · P00041-02 Delian League and the Peloponnesian War (479–404 BCE) | S Europe, ancient | A B S B B B | + + + − + | 62 | Econ B→A (G2); **Gov S→B (S379 D4 a: Succession weak, 411 coup)** |
| 20 | Roman Empire · P00142-01 Principate and Pax Romana (27 BCE–180 CE) | Mediterranean | S S S A A B | + + + 0 + | 88 | Tech B→A |
| 21 | Republic of Venice · P00297-02 The Stato da Màr and the Terraferma (1205–1508) | S Europe, small and rich | A B A B A B | + + + + 0 | 62 | — |
| 22 | Dutch Republic · P00812-02 From Münster to Utrecht (1648–1713) | NW Europe | S A A A A B | + + + 0 + | 71 | — |
| 23 | United Kingdom of Great Britain and Northern Ireland · P00859-04 Waterloo to the Second Reform Act (1815–1867) | NW Europe, modern | S S S S S B | + + + + 0 | 96 | Gov A→S; Soc A→B (this phase); S kept (S379 D5 a) |
| 24 | Union of Soviet Socialist Republics · P01087-04 Postwar reconstruction and the early Cold War (1945–1964) | E Europe, modern | A S A A B B | + + 0 0 + | 81 | Gov A→B |
| 25 | Inca Empire · P00715-02 Huayna Capac (1493–1527) | S America | A A A B B A | + + 0 0 + | 71 | **Gov A→B (S379 D3 a: Law ordinary)** |
| 26 | Republic of Ghana · P01174-04 The Fourth Republic (1993–) | W Africa, typical current state | C C B C B C | + 0 0 + 0 | 49 | — |
| 27 | Republic of Singapore · P01207-04 Lee Kuan Yew's Singapore (1965–1991) | SE Asia, effective autocracy | A C C B A A | + + + + + | 52 | new (S379 D1 a) |
| 28 | Republic of Mali · P01175-03 The Third Republic (1992–2012) | W Africa, weak democracy | C D B C C D | 0 − 0 + − | 43 | **new (S379 D1 a): Gov B→C (D1), Soc C→D (D6)** |
| 29 | Republic of Zaire · P01163-09 The Shaba wars and the debt crisis (1977–1990) | C Africa, predatory personal regime | D D B C C D | 0 − − 0 0 | 41 | **new (S379 D1 a): Gov D→C (D2 a: Order ordinary)** |
| 30 | Federal Republic of Somalia · P01343-01 The Transitional National Government (2000–2004) | E Africa, collapsed state | D D C C D D | − − − 0 − | 30 | new (S379 D1 a) |

\* *Score* = the phase score from the stored grades (Duration at phase end; Area and Population from the phase's `measures.csv` row; v3.1). Tests: O Order, A Administration, L Law, S Succession, I Integration (G8); + strong, 0 ordinary, − weak; the grade follows G8.3 (S = A plus the S test).

### Justifications

**1. Western Han · Emperor Wu (140–87 BCE)** — *Han dynasty; Emperor Wu of Han; Silk Road; Salt and iron monopoly*
- E **A** — Silk Road opened by Zhang Qian's missions; salt-iron monopolies and the wuzhu coin (118 BCE) unified a large market. / 张骞通西域开辟丝路；盐铁官营与五铢钱（前118年）整合大市场。
- M **A** — Campaigns drove the Xiongnu north and reached Ferghana (104–101 BCE), thousands of kilometres from Chang'an. / 北逐匈奴，远征大宛（前104—前101年），兵锋距长安数千公里。
- C **S** — Confucian orthodoxy and the Imperial Academy (124 BCE) fixed the classical canon of the East Asian sphere; Sima Qian's Shiji. / 独尊儒术、设太学（前124年），奠定东亚文化圈经典；司马迁著《史记》。
- T **B** — Large-scale cast iron and state ironworks; early paper (Fangmatan), but no frontier-wide advantage yet. / 大规模铸铁与官营冶铁；已有早期纸张，尚无全面领先。
- G **A** — *v3.1 (+ + + 0 +):* Order and integration: commanderies from Korea to the Hexi corridor; administration: county officials and xiaolian recruitment; law: codified Han statutes. / 秩序与整合：郡县自朝鲜至河西；行政：郡县官吏与察举孝廉；法令：汉律成文。
- S **B** — *Changed for this phase:* war taxation and the salt-iron monopolies strained peasants; relief granaries came later (54 BCE). / *本阶段调整：*战争赋税与盐铁专卖加重民负；常平仓迟至前54年设立。

**2. Tang · High Tang (705–755)** — *Tang dynasty; Kaiyuan era; Equal-field system*
- E **A** — Equal-field taxation and the Grand Canal fed a huge surplus; Chang'an and Guangzhou were hubs of Silk Road and maritime trade. / 均田租庸调与大运河支撑巨大剩余；长安、广州为丝路与海上贸易枢纽。
- M **A** — Protectorates in the Tarim Basin and beyond the Pamirs until Talas (751). / 安西、北庭都护府越葱岭，直至怛罗斯之战（751年）。
- C **S** — Tang law, script, Buddhism and poetry were adopted wholesale by Japan, Silla and Bohai. / 唐律、文字、佛教与诗歌为日本、新罗、渤海全面吸收。
- T **B** — Advanced porcelain and silk; woodblock printing emerging, its decisive spread came later. / 瓷器与丝织发达；雕版印刷兴起，广泛普及在后。
- G **A** — *v3.1 (+ + + 0 +):* Administration: Three Departments, examinations, registers; law: the Tang Code; order until 755; the palace coups of 710 and 713 left the state whole. / 行政：三省六部、科举、户籍；法令：《唐律疏议》；755年前秩序安定；710、713年政变未致国裂。
- S **A** — Ever-normal and charity granaries, examinations open to commoners, a large registered peasantry. / 常平仓、义仓赈济，科举向平民开放，编户齐民规模庞大。

**3. Northern Song · Zhenzong to Zhezong (997–1100)** — *Song dynasty; Wujing Zongyao; Bi Sheng; Jiaozi (currency)*. *Re-phased in S98 (Ph9): the legacy phase P00426-02 (998–1110) became P00426-02 (997–1100); grades unchanged; the welfare line drops Huizong's foundations (after 1100).*
- E **A** — Jiaozi, the first state paper money (1024); the most urbanised economy of its age; Song coins circulated across East Asia. / 交子（1024年）为首种官方纸币；城市化冠绝当时；宋钱通行东亚。
- M **C** — Held its frontiers but paid annual subsidies to the Liao (1005) and Western Xia. / 守土而无力开拓，向辽（1005年澶渊之盟）、西夏输纳岁币。
- C **A** — Neo-Confucianism, printed classics and Song painting shaped Korea, Japan and Vietnam. / 理学、刻本经籍与宋画深刻影响高丽、日本、越南。
- T **S** — *Changed (G1):* first gunpowder formulas (Wujing Zongyao, 1044), Bi Sheng's movable type and the mariner's compass transformed the world. / *调整：*火药配方首载《武经总要》（1044年），毕昇活字与航海罗盘改变世界。
- G **A** — *v3.1 (+ + + + 0):* Administration: examination bureaucracy under civilian control; law: the Song Xingtong; order and succession: no internal war, orderly accessions. / 行政：科举官僚、文官治国；法令：《宋刑统》；秩序与更替：无内战，皇位传承有序。
- S **A** — Ever-normal and charity granaries, public pharmacies and almshouses; prefectural schools ordered in the Qingli reforms (1044). / 常平仓、广惠仓、惠民药局与居养院；庆历诏州县立学（1044年）。

**4. Joseon · Founding and institutional consolidation (1392–1592)** — *Joseon; Sejong the Great; Hangul; Gyeongguk daejeon*. *Re-phased in S100 (Ph9): the phase now ends with the Japanese invasion (1592), the shared boundary year; ID and grades unchanged.*
- E **B** — Land survey, tax reforms and Sejong's farming manual (Nongsa jikseol) raised yields; little commerce or coinage. / 量田与税制改革、世宗《农事直说》提高产量；商业与货币薄弱。
- M **C** — Held its frontiers against the Jurchen and Japanese pirates (Tsushima, 1419) without sustained expansion. / 抵御女真与倭寇（1419年征对马岛），无持续扩张。
- C **B** — *Changed:* Hangul (1443) and white porcelain are distinctive and well known, but their influence stayed largely within Korea. / *调整：*训民正音（1443年）与白瓷独具特色、广为人知，但影响基本限于本国。
- T **B** — Rain gauge (1441), water clocks and improved metal movable type under Sejong. / 世宗朝测雨器（1441年）、自击漏与改良金属活字。
- G **A** — *v3.1 (+ + + 0 +):* Law: Gyeongguk daejeon (1485); administration: examination bureaucracy and land survey; order: no internal war before 1592; princes' strifes settled. / 法令：《经国大典》（1485年）；行政：科举官僚与量田；秩序：1592年前无内战；王子之乱得以平息。
- S **B** — Relief granaries and medical offices in the capital; yangban privilege and hereditary slavery limited mobility. / 京城有义仓与惠民署；两班特权与世袭奴婢限制流动。

**5. Kamakura shogunate · Hōjō regency (1221–1274)** — *Kamakura shogunate; Goseibai Shikimoku; Jōkyū War*. *Re-phased in S99 (Ph9): the phase now starts with the Jōkyū War (1221), its turning point; ID and grades unchanged.*
- E **C** — Ordinary rice economy; coinage imported from Song China rather than issued. / 一般稻作经济；货币依赖宋钱输入。
- M **B** — Won the Jōkyū War (1221) against the court and dominated Japan's warrior houses. / 承久之乱（1221年）击败朝廷，统御全国武家。
- C **B** — Distinctive warrior and Zen-influenced culture (Kamakura sculpture, the Hōjōki); limited diffusion. / 武家与禅宗文化独具特色（镰仓雕塑、《方丈记》），外传有限。
- T **C** — Standard East Asian technology, much of it adopted from Song China. / 东亚通行技术，多取自宋朝。
- G **B** — *v3.1 (+ 0 + + 0):* Law: the Goseibai Shikimoku (1232); order and succession: Hōjō regents in orderly line; administration shared with the court, jitō autonomous. / 法令：《御成败式目》（1232年）；秩序与更替：北条执权相承有序；行政与朝廷分治，地头自主。
- S **C** — Recurrent famines (Kangi famine, 1230–1231); a rigid estate-based society. / 饥荒频仍（宽喜饥荒，1230—1231年）；庄园制社会阶层固化。

**6. Western Qin · Restoration to the fall (409–431)** — *Western Qin; Bingling Temple* — the anchor for a typical small state. *Re-phased in S94 (Ph9): the legacy phase P00188-02 (409–418) became P00188-04 (409–431); grades and lines unchanged.*
- E **C** — *Changed (G1 default):* ordinary mixed farming and pastoral economy of the Longxi region. / *调整（默认C）：*陇西一般的农牧混合经济。
- M **C** — Conquered Southern Liang (414) but never threatened the larger regional powers. / 灭南凉（414年），但无力挑战地区强国。
- C **C** — *Changed:* part of the Chinese Buddhist tradition; Bingling Temple carries a Western Qin dated inscription (420). / *调整：*属汉地佛教传统；炳灵寺石窟存西秦纪年题记（420年）。
- T **C** — *Changed:* the standard technology of north-west China in its time. / *调整：*使用当时中国西北通行技术。
- G **C** — *v3.1 (0 0 0 0 0):* All five tests ordinary: Xianbei clan leadership with borrowed Chinese titles, a small core held, little regular administration. / 五项皆一般：鲜卑部族统治，借用汉式官号，据守小片核心，常规行政薄弱。
- S **C** — Limited evidence; ordinary for the Sixteen Kingdoms period. / 证据有限；十六国时期一般水平。

**7. Maurya Empire · Ashoka (268–232 BCE)** — *Maurya Empire; Ashoka; Edicts of Ashoka*
- E **A** — An integrated subcontinental market with state workshops, trunk roads (Uttarapatha) and punch-marked coinage. / 整合次大陆市场，官营作坊、北道等干道与打印币。
- M **A** — Conquered Kalinga (c. 261 BCE) and held nearly the whole subcontinent. / 征服羯陵伽（约前261年），据有几乎整个次大陆。
- C **A** — Ashoka's edicts and missions spread Buddhism to Sri Lanka and beyond. / 阿育王敕令与传教使团将佛教传至斯里兰卡等地。
- T **B** — Polished stone pillars and rock-cut architecture of regional importance. / 抛光石柱与石窟建筑具区域意义。
- G **A** — *v3.1 (+ + + 0 +):* Integration and administration: viceroys and dhamma officials across the subcontinent; law: edicts proclaimed in several scripts; order after Kalinga. / 整合与行政：省督与正法官遍及次大陆；法令：敕令以多种文字颁行；羯陵伽之后秩序安定。
- S **B** — The edicts record wells, rest houses and medical care for people and animals; evidence comes mainly from royal proclamations. / 敕令载修井、设驿舍、为人畜施医；证据主要来自王室宣告。

**8. Mughal Empire · Imperial apex (1556–1707)** — *Mughal Empire; Akbar; Mansabdar; Economy of the Mughal Empire*
- E **A** — Among the world's largest economies; cotton textiles exported across the Indian Ocean drew in world silver. / 居世界最大经济体之列；棉纺织品行销印度洋，吸纳全球白银。
- M **A** — Dominated the subcontinent from Kabul to the Deccan with a mansabdari army. / 依曼萨布达尔军制，自喀布尔至德干称雄次大陆。
- C **A** — Indo-Persian art and architecture (the Taj Mahal) shaped Rajput and Deccani courts. / 印度—波斯艺术与建筑（泰姬陵）深刻影响拉其普特与德干诸宫廷。
- T **B** — Advanced textile techniques and gunpowder artillery, largely adopted from Persian and Ottoman models. / 纺织技术先进；火炮多取法波斯与奥斯曼。
- G **A** — *v3.1 (+ + + 0 +):* Administration: mansabdari ranks and zabt survey; law: qazi courts, Fatawa-e-Alamgiri; succession wars settled without breaking the empire. / 行政：曼萨布达尔品级与扎布特丈量；法令：卡齐法庭、《阿拉姆吉尔法典》；继承战争未致帝国分裂。
- S **B** — Prosperous cities but recurrent famines (Deccan, 1630–1632). / 城市繁荣，但饥荒反复（1630—1632年德干大饥荒）。

**9. Achaemenid Empire · Administrative and imperial zenith (522–404 BCE)** — *Achaemenid Empire; Darius the Great; Royal Road; Satrap*
- E **A** — Standard coinage (the daric), the Royal Road and a canal to the Red Sea linked an intercontinental market. / 大流克金币、御道与通红海运河连接跨洲市场。
- M **A** — Held lands from Thrace to the Indus with sustained expeditions. / 疆域自色雷斯至印度河，具持续远征能力。
- C **A** — Imperial Aramaic and Persian court art spread across the Near East. / 帝国阿拉米语与波斯宫廷艺术遍及近东。
- T **B** — Qanat irrigation and road engineering of regional importance. / 坎儿井灌溉与道路工程具区域意义。
- G **A** — *v3.1 (+ + + 0 +):* Law: the king's data and royal judges, Egyptian law redacted; administration: satrapies, Royal Road; revolts in Ionia and Egypt suppressed. / 法令：王法（达塔）与王室法官，编订埃及法律；行政：行省与御道；伊奥尼亚、埃及叛乱均被平定。
- S **B** — Prosperity in the satrapal centres; limited evidence for the countryside. / 行省中心繁荣；乡村证据有限。

**10. Abbasid Caliphate · Classical zenith (809–861)** — *Abbasid Caliphate; House of Wisdom; Islamic Golden Age*
- E **S** — Baghdad was the centre of a trade and currency system from the Atlantic to China (dinar and dirham). / 巴格达为自大西洋至中国的贸易与货币体系中心（第纳尔、迪尔汗）。
- M **B** — Largely defensive in this phase; the Amorium campaign (838) was a raid, not a conquest. / 本阶段以守为主；阿莫里乌姆之役（838年）属袭掠而非征服。
- C **S** — The House of Wisdom translated and extended Greek, Persian and Indian learning for the Islamic world and medieval Europe. / 智慧宫翻译并发展希腊、波斯、印度学术，惠及伊斯兰世界与中世纪欧洲。
- T **A** — Paper mills, al-Khwarizmi's algebra and astronomy at the world frontier. / 造纸作坊、花拉子米代数学与天文学处于世界前沿。
- G **B** — *v3.1 (0 + + − +):* Administration: diwans and the vizierate; law: qadi courts; succession weak: the Fourth Fitna (811–813) split the caliphate. / 行政：迪万与维齐尔；法令：卡迪法庭；更替为弱：第四次内战（811—813年）致哈里发国分裂。
- S **A** — Hospitals (bimaristans), urban water supply and charitable endowments (waqf). / 医院（比马里斯坦）、城市供水与宗教慈善基金（瓦克夫）。

**11. Ottoman Empire · Classical zenith (1451–1683)** — *Ottoman Empire; Suleiman the Magnificent; Janissary*
- E **A** — Controlled the Levant and Black Sea trade routes; a large integrated market under the timar system. / 掌控黎凡特与黑海商路；蒂马尔制度下整合大市场。
- M **S** — Janissary and gunpowder armies besieged Vienna and fought in Europe, Asia and Africa. / 耶尼切里与火器军团兵临维也纳，转战欧亚非三洲。
- C **A** — Ottoman architecture (Sinan) and law shaped the Balkans, Anatolia and the Arab lands. / 锡南建筑与奥斯曼法深刻影响巴尔干、安纳托利亚与阿拉伯地区。
- T **B** — Large-scale artillery and engineering, mostly adapted from European and Persian techniques. / 大型火炮与工程，多改造自欧洲与波斯技术。
- G **A** — *v3.1 (+ + + 0 +):* Administration: devshirme-trained officials and timar registers; law: Suleiman's kanun and kadi courts; fratricide kept succession unbroken. / 行政：德夫希尔梅官员与蒂马尔册籍；法令：苏莱曼法典与卡迪法庭；手足相残而继承未断。
- S **B** — Imaret soup kitchens and waqf foundations in cities; peasants heavily taxed. / 城市有伊玛雷特施粥所与瓦克夫；农民赋税沉重。

**12. Rouran Khaganate · Apex khaganate (464–520)** — *Rouran Khaganate*
- E **C** — *Changed (G1 default):* an ordinary steppe pastoral economy supplemented by raids and tribute. / *调整（默认C）：*一般草原游牧经济，辅以掠夺与贡赋。
- M **B** — Steppe hegemony and repeated pressure on Northern Wei's frontier. / 称霸漠北，屡犯北魏边境。
- C **D** — No script or lasting record of its own survives; known from Chinese sources. / 无自有文字与传世记录，事迹见于汉文史籍。
- T **C** — *Changed:* the standard technology of steppe peoples in its time. / *调整：*使用当时草原民族通行技术。
- G **C** — *v3.1 (0 − 0 0 0):* Administration weak: a tribal confederation with little regular administration; order, law, succession and integration ordinary for the steppe. / 行政为弱：部落联盟，常规行政薄弱；秩序、法令、更替与整合属草原一般水平。
- S **C** — Limited evidence; ordinary for steppe peoples of the period. / 证据有限；同期草原民族一般水平。

**13. Mongol Empire · Ögedei to Möngke (1227–1260)** — *Mongol Empire; Pax Mongolica; Yam (route); Möngke Khan*. *Re-phased in S99 (Ph9): the legacy phase (1228–1259) became 1227–1260 (from Chinggis Khan's death to the double election of 1260; the one-year legacy phase 1260 was dropped); ID and grades unchanged.*
- E **A** — The yam relay network and paiza passes protected trade across Eurasia. / 驿站网络与牌符保障横贯欧亚的贸易。
- M **S** — Conquests from Korea to Hungary and Baghdad (1258) reshaped the security of several civilisations. / 征服自高丽至匈牙利、巴格达（1258年），重塑多个文明安全格局。
- C **B** — *Changed:* it carried other civilisations' cultures across Eurasia, but its own values and literature did not deeply shape its neighbours. / *调整：*传递欧亚各文明文化，但自身价值观与文学未深刻影响周边。
- T **C** — Adopted Chinese and Persian siege engineering. / 吸收汉地与波斯攻城技术。
- G **B** — *v3.1 (+ + 0 − +):* Administration: census, yam relays, darughachi; integration from Korea to Rus; succession weak: kurultai disputes (1241–1251) paralysed the empire. / 行政：户籍、驿站、达鲁花赤；整合自高丽至罗斯；更替为弱：1241—1251年汗位之争致帝国瘫痪。
- S **D** — Conquest losses: North China lost over a third of its people by 1234; Baghdad sacked (1258). / 征服之损：至1234年华北人口损失逾三分之一；巴格达遭洗劫（1258年）。

**14. Old Kingdom of Egypt · Pyramid age (2686–2498 BCE)** — *Old Kingdom of Egypt; Great Pyramid of Giza; Fourth Dynasty of Egypt*
- E **A** — Nile surplus organised by the state fed the pyramid-building workforce. / 国家组织的尼罗河农业剩余供养金字塔工程劳力。
- M **C** — Expeditions to Nubia and Sinai, but no sustained conquest. / 远征努比亚与西奈，但无持续征服。
- C **A** — Hieroglyphic monumental culture and royal ideology shaped Nubia and the Levant for millennia. / 象形文字纪念性文化与王权观念影响努比亚与黎凡特数千年。
- T **A** — *Changed:* the Giza pyramids put Egyptian stone engineering and surveying at the world frontier. / *调整：*吉萨金字塔代表当时世界最高的石构工程与测量水平。
- G **A** — *v3.1 (+ + 0 + +):* Administration: vizier, nomarchs and a regular cattle census over the whole valley; order and succession unbroken through two dynasties. / 行政：维齐尔、诺姆长与定期牲畜普查遍及全河谷；秩序与更替历两王朝未断。
- S **B** — Granaries and organised labour in the core; little evidence beyond the elite. / 核心区有粮仓与组织化劳作；精英之外证据较少。

**15. Seventh–Eighth Dynasty of Egypt (2181–2160 BCE)** — *Eighth Dynasty of Egypt; First Intermediate Period* — the anchor for collapse
- E **D** — Central redistribution failed; famine texts describe breakdown. / 中央再分配体系崩溃；饥荒文献描述经济崩坏。
- M **D** — Could not hold the provinces against nomarchs and incursions. / 无力控制地方诺姆长与外敌入侵。
- C **C** — Continued the Egyptian literate tradition with little new output. / 延续埃及书面传统，少有新作。
- T **C** — *Changed:* still used the standard technology of Egypt in its time. / *调整：*仍使用当时埃及通行技术。
- G **D** — *v3.1 (− − 0 − −):* Order, administration, succession and integration weak: many short reigns at Memphis, nomarchs independent, authority in name only. / 秩序、行政、更替与整合皆弱：孟菲斯诸王在位短暂，诺姆长自立，权威名存实亡。
- S **D** — Famine and disorder recorded in nomarchs' tomb inscriptions. / 诺姆长墓铭记载饥荒与动乱。

**16. Kingdom of Aksum · Aksumite apex: P00152-07 (340–515; v2.3, was P00152-02, 301–600)** — *Kingdom of Aksum; Ezana of Axum; Aksumite currency*
- E **A** — Red Sea trade hub minting its own gold coinage; Mani counted it among the four great kingdoms. / 红海贸易枢纽，自铸金币；摩尼列其为世界四大王国之一。
- M **B** — Regional hegemony, including the invasion of Himyar across the Red Sea (c. 520). / 区域霸权，约520年跨红海征服希木叶尔。
- C **A** — Ge'ez script and Christianity under Ezana shaped the Ethiopian highlands for 1,500 years. / 埃扎纳时期的吉兹文与基督教影响埃塞俄比亚高原一千五百年。
- T **B** — Monolithic stelae and terraced agriculture of regional importance. / 巨型方尖碑与梯田农业具区域意义。
- G **B** — *v3.1 (+ + 0 0 0):* Order and administration: a king of kings with coinage and tribute from sub-kings; law and integration ordinary: sub-kings kept wide autonomy. / 秩序与行政：万王之王，铸币并收诸王贡赋；法令与整合一般：附属诸王自主较大。
- S **B** — Prosperous urban core around Aksum; limited evidence elsewhere. / 阿克苏姆城区繁荣；其他地区证据有限。

**17. Mali Empire · Imperial and commercial zenith (1312–1389)** — *Mali Empire; Mansa Musa; Timbuktu*
- E **A** — Controlled the gold trade of West Africa; Mansa Musa's hajj (1324) depressed the gold price in Cairo. / 掌控西非黄金贸易；曼萨·穆萨朝觐（1324年）致开罗金价下跌。
- M **A** — Flag checked, kept: held lands from the Atlantic to Gao, about 2,000 km, for a century, with a large standing army. / 复核维持：据有自大西洋至加奥约两千公里之地达百年，常备军规模庞大。
- C **A** — Timbuktu's mosques and scholars spread Islamic learning across the Sahel. / 廷巴克图清真寺与学者将伊斯兰学术传遍萨赫勒。
- T **B** — Sudano-Sahelian earthen architecture (Djinguereber Mosque). / 苏丹—萨赫勒式土坯建筑（津加里贝尔清真寺）。
- G **A** — *v3.1 (+ + + 0 +):* Order and law: Ibn Battuta found roads safe and injustice punished (1352); administration: farba governors; the 1360 dispute settled. / 秩序与法令：伊本·白图泰见道路安全、不公必惩（1352年）；行政：法尔巴总督；1360年争位平息。
- S **B** — Prosperous trading cities; rural welfare little documented. / 商城繁荣；乡村民生记载甚少。

**18. Kingdom of Benin · Imperial, urban and artistic apex: P00542-07 (1504–1606; v2.3, was P00542-02, 1440–1600)** — *Kingdom of Benin; Benin Bronzes; Walls of Benin; Ewuare*
- E **B** — Prosperous regional economy; trade with the Portuguese from 1486 in pepper, ivory and cloth. / 区域经济繁荣；1486年起与葡萄牙交易胡椒、象牙与布匹。
- M **B** — Ewuare and Esigie expanded the kingdom into a regional hegemony. / 埃瓦雷与埃西吉扩张为区域霸权。
- C **B** — *Changed:* the Benin Bronzes are distinctive and world-famous, but Benin's culture did not deeply shape its neighbours. / *调整：*贝宁青铜器独特且举世闻名，但未深刻影响周边民族。
- T **B** — Lost-wax brass casting and the earthwork Walls of Benin. / 失蜡法铜铸与贝宁土墙工程。
- G **B** — *v3.1 (+ + 0 − +):* Administration: palace and town chiefs under the Oba; order held across the kingdom; succession weak: contested accessions. / 行政：奥巴之下宫廷与城镇酋长；全境秩序维持；更替为弱：王位常有争夺。
- S **B** — Planned capital with organised guilds; limited evidence beyond it. / 都城规划有序、行会组织完善；城外证据有限。

**19. Athens · Delian League and Peloponnesian War (479–404 BCE)** — *Classical Athens; Athenian democracy; Delian League; Laurion*
- E **A** — *Changed (G2):* Laurion silver made the Athenian owl a leading Mediterranean currency; Piraeus was a major trade hub. / *调整：*劳里昂银矿使雅典猫头鹰币通行地中海；比雷埃夫斯为重要贸易枢纽。
- M **B** — Naval hegemony over the Aegean through the Delian League; defeated in the Peloponnesian War. / 借提洛同盟称霸爱琴海；伯罗奔尼撒战争败北。
- C **S** — Drama, philosophy and the Parthenon became founding models of Western civilisation. / 戏剧、哲学与帕特农神庙成为西方文明的奠基范式。
- T **B** — Advanced shipbuilding (the trireme) and architecture of regional importance. / 三列桨战船与建筑技术具区域意义。
- G **B** — *v3.1 (+ + + − +):* Law: written laws and popular courts; administration: allotted magistrates; succession weak: the 411 coup split Athens and the fleet at Samos. / 法令：成文法与民众法庭；行政：抽签官职；更替为弱：411年政变致雅典与萨摩斯舰队分立。
- S **B** — Pay for jurors and office-holders opened politics to poor citizens; women, metics and slaves excluded. / 陪审与公职津贴使贫穷公民得以参政；妇女、外邦人与奴隶除外。

**20. Roman Empire · Principate and Pax Romana (27 BCE–180 CE)** — *Roman Empire; Pax Romana; Roman engineering; Roman concrete*
- E **S** — A Mediterranean-wide market with a single currency, trading with India and China. / 环地中海统一市场与货币，贸易远及印度与中国。
- M **S** — Legions held frontiers on three continents for two centuries. / 军团据守三大洲边疆两百年。
- C **S** — Latin, Roman law and Greco-Roman culture formed the European civilisational sphere. / 拉丁语、罗马法与希腊—罗马文化构成欧洲文明圈。
- T **A** — *Changed:* concrete, aqueducts, roads and the Pantheon dome put Roman engineering at the world frontier. / *调整：*混凝土、引水渠、道路与万神殿穹顶使罗马工程居世界前沿。
- G **A** — *v3.1 (+ + + 0 +):* Order: two centuries of Pax Romana; administration and law: provincial governors, jurists; succession contested in 69 but unbroken. / 秩序：两百年罗马和平；行政与法令：行省总督与法学家；69年继承之争而国未裂。
- S **B** — Grain dole and public baths in cities; widespread slavery and poor rural conditions. / 城市有粮食配给与公共浴场；奴隶制普遍，乡村困苦。

**21. Republic of Venice · Maritime empire and commercial apex (1205–1508)** — *Republic of Venice; Venetian Arsenal; Stato da Màr*
- E **A** — Hub of trade between Europe and the Levant, with the ducat as a standard gold coin. / 欧洲与黎凡特贸易枢纽，杜卡特金币为通行标准。
- M **B** — Naval power in the Adriatic and Aegean after leading the Fourth Crusade's capture of Constantinople (1204). / 主导第四次十字军攻陷君士坦丁堡（1204年）后，称雄亚得里亚海与爱琴海。
- C **A** — Venetian painting, architecture and the Aldine Press (1494) shaped Renaissance Europe. / 威尼斯绘画、建筑与阿尔定出版社（1494年）影响文艺复兴欧洲。
- T **B** — The Arsenal's standardised shipbuilding and Murano glass. / 兵工厂标准化造船与穆拉诺玻璃。
- G **A** — *v3.1 (+ + + + 0):* Succession: orderly doge elections for three centuries; administration and law: salaried magistracies, courts; Crete and Zara revolts. / 更替：三百年间总督选举有序；行政与法令：领薪官职与法庭；克里特、扎达尔屡叛。
- S **B** — Prosperous city with hospitals and confraternities (scuole); limited provision in the Stato da Màr. / 城市繁荣，有医院与兄弟会；海外领地保障有限。

**22. Dutch Republic · Golden Age hegemony (1648–1713)** — *Dutch Republic; Dutch Golden Age; Dutch East India Company*
- E **S** — Amsterdam's exchange bank and the VOC set the terms of global trade and finance. / 阿姆斯特丹汇兑银行与东印度公司主导全球贸易与金融。
- M **A** — A navy fighting England and France on equal terms, with bases from Brazil to Indonesia. / 海军与英法分庭抗礼，基地遍布巴西至印尼。
- C **A** — Golden Age painting, print culture and Grotius' international law shaped European thought. / 黄金时代绘画、出版文化与格劳秀斯国际法影响欧洲思想。
- T **A** — Fluyt ships, wind-powered sawmills, Huygens' pendulum clock and Leeuwenhoek's microscopes. / 福禄特帆船、风力锯木厂、惠更斯摆钟与列文虎克显微镜。
- G **A** — *v3.1 (+ + + 0 +):* Administration and law: provincial States, excise and courts; order held; 1672 crisis passed without breaking the Union. / 行政与法令：各省议会、消费税与法庭；秩序维持；1672年危机而联省未裂。
- S **B** — High urban literacy and poor relief; rural and colonial populations excluded. / 城市识字率高，济贫完善；乡村与殖民地人口受惠有限。

**23. United Kingdom · Waterloo to the Second Reform Act (1815–1867)** — *United Kingdom of Great Britain and Ireland; Industrial Revolution; Westminster system; Great Famine (Ireland)*
- E **S** — Workshop of the world: the gold standard and London's capital markets ordered world trade. / 世界工厂：金本位与伦敦资本市场主导世界贸易。
- M **S** — Royal Navy supremacy and the imperial army projected power on every continent. / 皇家海军称霸海洋，帝国陆军遍布各大洲。
- C **S** — English language, literature and liberal political thought spread worldwide. / 英语、英国文学与自由主义思想传遍世界。
- T **S** — Railways, steam power and the telegraph transformed productivity worldwide. / 铁路、蒸汽动力与电报改变全球生产力。
- G **S** — *v3.1 (+ + + + 0):* Order, law and succession strong; census, registration and inspectorates; Westminster model and common law copied across continents. / 秩序、法令与更替皆强；人口普查、登记与监察制度；威斯敏斯特模式与普通法为各大洲效仿。
- S **B** — *Changed for this phase:* Factory Acts and public-health reform, but the Irish famine (1845–1852) killed about a million. / *本阶段调整：*有工厂法与公共卫生改革，但爱尔兰大饥荒（1845—1852年）死者约百万。

**24. USSR · Postwar reconstruction and early Cold War apex (1945–1964)** — *Soviet Union; Sputnik 1; Vostok 1*
- E **A** — The world's second-largest industrial economy under central planning. / 计划经济下的世界第二大工业经济体。
- M **S** — A nuclear superpower leading the Warsaw Pact across Eurasia. / 核超级大国，领导横跨欧亚的华约。
- C **A** — Soviet ideology, literature and arts shaped the Eastern Bloc and many new states. / 苏联意识形态、文学与艺术深刻影响东方集团与众多新兴国家。
- T **A** — First artificial satellite (Sputnik, 1957) and first human in space (1961). / 首颗人造卫星（1957年）与首次载人航天（1961年）。
- G **B** — *v3.1 (+ + 0 0 +):* Planning bureaucracy and order across the Union (administration, order, integration); the 1953 struggle and late-Stalin purges kept succession and law ordinary. / 计划官僚体系与全境秩序（行政、秩序、整合）；1953年权力斗争与斯大林晚期清洗使更替与法令仅属一般。
- S **B** — Universal schooling and health care; the famine of 1946–1947 and forced-labour camps. / 普及教育与医疗；1946—1947年饥荒与劳改营。

**25. Inca Empire · Huayna Capac (1493–1527)** — *Inca Empire; Inca road system; Qullqa; Mit'a*
- E **A** — A non-market redistributive economy with vast state storehouses and labour tribute (mit'a). / 非市场再分配经济，国家仓储庞大，徭役（米塔）完善。
- M **A** — Conquered the Andes from Ecuador to central Chile, supplied along the road system. / 凭借道路系统征服自厄瓜多尔至智利中部的安第斯地区。
- C **A** — Quechua and the Inti cult were spread across the Andes. / 克丘亚语与太阳神崇拜推行于整个安第斯地区。
- T **B** — Earthquake-resistant masonry, terracing, rope bridges and quipu records. / 抗震石砌、梯田、索桥与结绳记事。
- G **B** — *v3.1 (+ + 0 0 +):* Administration and integration: decimal hierarchy, quipu census, mitma resettlement; law ordinary: customary rules under inspectors, no courts. / 行政与整合：十进制层级、结绳户籍、移民制度；法令一般：习惯法由巡察官执行，无法庭。
- S **A** — Qullqa storehouses supplied famine relief and support for the elderly and sick. / 仓储（库尔卡）用于赈灾，并供养老弱病残。

**26. Republic of Ghana · Fourth Republic (1993–)** — *Ghana; Fourth Republic of Ghana; Economy of Ghana* — the anchor for a typical current state
- E **C** — An economy based on gold, cocoa and oil exports; lower-middle income. / 依赖黄金、可可与石油出口的经济；中低收入。
- M **C** — Defends its territory and contributes to UN peacekeeping; no power projection. / 守土有余，参与联合国维和，无力量投射。
- C **B** — Highlife music and kente cloth are widely known; limited diffusion. / 海莱夫音乐与肯特布广为人知，扩散有限。
- T **C** — Adopts the standard technology of its time. / 采用当代通行技术。
- G **B** — *v3.1 (+ 0 0 + 0):* Succession: peaceful transfers in 2000, 2008, 2016 and 2024; order: no civil war; administration middling (V-Dem capacity about the median). / 更替：2000、2008、2016、2024年和平交接；秩序：无内战；行政：V-Dem能力居中。
- S **C** — Medium human development (HDI about 0.6); gains in schooling and health. / 人类发展指数中等（约0.6）；教育与卫生有所改善。

**27. Republic of Singapore · Lee Kuan Yew's Singapore (1965–1991)** — *Singapore; Lee Kuan Yew; Corrupt Practices Investigation Bureau; Housing and Development Board* — the anchor for an effective autocracy; phase P01207-04. *Added v3.1 (S379).*
- E **A** — Asian Tiger: a leading port, refinery and financial centre. / 亚洲四小龙：领先之港口、炼油与金融中心。
- M **C** — National service and a modern force for deterrence; no wars. / 国民服役与现代化威慑力量；无战事。
- C **C** — Multiracial national culture of ordinary reach. / 多元种族之国家文化，影响一般。
- T **B** — Container port and industrial estates at the regional frontier. / 集装箱港口与工业区居区域前沿。
- G **A** — *v3.1 (+ + + + +):* Order: no insurgency; administration: merit civil service (V-Dem 99th percentile); law: CPIB; orderly succession to Goh (1990). / 秩序：无叛乱；行政：择优文官（V-Dem第99百分位）；法令：贪污调查局；1990年交接予吴作栋。
- S **A** — Public housing for most citizens (HDB); the Central Provident Fund. / 多数国民住组屋（建屋局）；中央公积金。

**28. Republic of Mali · The Third Republic (1992–2012)** — *Mali; Third Republic of Mali; Tuareg rebellions* — the anchor for a weak democracy; phase P01175-03. *Added v3.1 (S379).*
- E **C** — Gold and cotton growth, deep poverty. / 黄金与棉花增长，贫困深重。
- M **D** — Lost control of the north. / 丧失北部控制。
- C **B** — Malian music's world fame. / 马里音乐享誉世界。
- T **C** — Ordinary for the region and period. / 本地区同期一般水平。
- G **C** — *v3.1 (0 − 0 + −):* Succession strong (1992, 2002 elections); administration weak (V-Dem fiscal 18th percentile); integration weak: Tuareg risings, north outside control. / 更替强：1992、2002年选举；行政弱：V-Dem财政第18百分位；整合弱：北部图阿雷格起事失控。
- S **D** — HDI 175th of 187 (2011); life expectancy about 54. / 人类发展指数居187国第175位（2011年）；预期寿命约54岁。

**29. Republic of Zaire · The Shaba wars and the debt crisis (1977–1990)** — *Zaire; Mobutu Sese Seko; Shaba I; Shaba II* — the anchor for a predatory personal regime; phase P01163-09. *Added v3.1 (S379).*
- E **D** — Kleptocracy, hyperinflation and debt. / 盗贼统治、恶性通胀与债务。
- M **D** — Needed French and Moroccan troops in Shaba. / 沙巴须法国与摩洛哥援军。
- C **B** — Congolese rumba and soukous, heard across Africa. / 刚果伦巴与苏库斯音乐，传遍非洲。
- T **C** — Ordinary for the region and period. / 本地区同期一般水平。
- G **C** — *v3.1 (0 − − 0 0):* Administration and law weak: unpaid officials extorting, revenue diverted to Mobutu; order held, Shaba invasions repelled with foreign troops. / 行政与法令为弱：官员欠薪而勒索，财政流入蒙博托私囊；秩序维持，沙巴入侵赖外军击退。
- S **D** — Food shortages and failing services (CIA assessment); civil servants' pay fell to pittances. / 粮食短缺、公共服务衰败（中情局评估）；公务员薪俸微薄难以为生。

**30. Federal Republic of Somalia · The Transitional National Government (2000–2004)** — *Transitional National Government of Somalia; Abdiqasim Salad Hassan* — the anchor for a collapsed state; phase P01343-01. *Added v3.1 (S379).*
- E **D** — No national economy; remittances. / 无全国经济；侨汇。
- M **D** — No army beyond militias. / 除民兵外无军队。
- C **C** — Ordinary for the region and period. / 本地区同期一般水平。
- T **C** — Ordinary for the region and period. / 本地区同期一般水平。
- G **D** — *v3.1 (− − − 0 −):* Order, administration, law and integration weak: warlords held most of Mogadishu; no revenue; V-Dem territory control 35 %. / 秩序、行政、法令与整合皆弱：军阀据摩加迪沙大部；无财政收入；V-Dem国家控制领土35%。
- S **D** — HDI 0.284, among the five lowest; life expectancy 47; nearly a quarter of children died before five. / 人类发展指数0.284，居末五位；预期寿命47岁；近四分之一儿童五岁前夭折。
