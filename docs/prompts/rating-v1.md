# Rating prompt · `rating-v1`

**Version:** rating-v1 · 2026-11-08 (S69; references updated in S73). For rubric **v4.7** (v4.6 in S442; v4.5 from S426 to S441; v4.4 in S425; v4.3 from S415 to S424; v4.2 in S414; v4.1 from S399 to S413; v4.0 from S393 to S398; `docs/rating-rubric.md` and `docs/rating-ladder.md`; v2.1 to S368, v2.2 to S373, v2.3 to S376; v3.0 from S377; v3.1 from S379; v3.2 from S383; v4.0 from S393) and standards v1.29 §7b, §9.
**Ancestor:** the prompt in `notes/source/Dimensions.pdf` ("evaluate X … in the order given, no tables"), archived.
**Use:** every rating row drafted with AI help gets `method = ai_assisted`, `rubric_version = 4.7` (4.6 in S442; 4.5 in S426–S441; 4.4 in S425; 4.3 in S415–S424; 4.2 in S414; 4.1 in S399–S413; 4.0 in S394–S398; 2.1 before C8, 2.3 from C8, 3.0 from S377, 3.1 from S379, 3.2 from S383, 4.0 from M1c), `prompt_version = rating-v1` (V13). A row that the editor changes by hand becomes `method = manual`.

---

## Prompt

> You are grading historical polities for the Historical Polities database. Follow `docs/rating-rubric.md` v4.7 exactly (S grades: the S test in G1; A grades: the A test in G1); it is attached in full below this prompt, with the ladder of the phase's era from `docs/rating-ladder.md`. Write in **British English**.
>
> **Polity:** {label_en} / {label_zh} ({polity_id}), {start}–{end}; region {region}; evidence tier {tier}.
> **Phases to grade:** {for each phase: phase_id, name, start–end, phase note}.
> **Numbers already recorded:** {measures per phase or for the polity, if any}.
> **Ladder:** {the rungs of the phase's era from `docs/rating-ladder.md`, all regions, with their six qualitative grades}.
> **Nearest anchors:** {two or three anchor polities from rubric §5 by region and era, with their grades; for Governance since 1800 also the nearest of the modern anchors 23, 24, 26–30 and their five tests}.
>
> For **each phase**, grade the six qualitative dimensions (Economy, Military, Culture, Technology, Governance, Social welfare) on the rubric's bands, applying:
> 1. **G1** — D to A against the world of the phase's own time; S only for a defining case in all of history; **C is the default**. **A in any dimension only by the A test:** the A row as written; on the row's measures level with the era's leaders anywhere in the world (the ladder's A and S rungs), first in its region being B; more than one famous thing; held for most of the phase. Regions out of contact are graded in the same world frame. A large state is compared with the world of the phase's years, never with its own or its predecessors' best years.
> 2. **G2** — quality and reach, not size (size is graded by Area and Population).
> 3. **G3** — credit only what was created, adopted or spread under this polity in this phase, including the later influence of those creations; nothing inherited from predecessors, hosted institutions or earlier phases. **One fact, one dimension** (G3.1): a building is Culture, a scientist's work Technology, a conquest Military.
> 4. **G4** — grade the phase as it stood for most of its years (a brief or final height is named, it does not set the grade); decline phases on their actual state; say in `note_en` where a phase is too long or too mixed to grade as one (G4.6).
> 5. **G5** — without evidence either way, grade C and begin the justification "Limited evidence;" / 「证据有限；」.
> 6. **G6** — for modern and current polities, use only the evidence G6 lists as deciding (capacity, fiscal, territorial-control and conflict data for Governance; livelihood indicators for Social welfare); V-Dem fiscal capacity and merit appointment may decide beside a fiscal, census or service fact (v3.1); rule-of-law, voice and democracy indices never decide a grade; from 1800 Economy D needs a breakdown in the phase or income per head in about the bottom fifth (v3.2); make no judgement on current political controversies.
> 7. **G8** — grade Governance on the five tests (order, administration, law, succession, integration), each strong, ordinary or weak against the era, and apply the G8.3 rule; the form of government is neutral; name the deciding tests in the line.
> 8. **G9** — grade Social welfare on livelihoods; repression counts only through deaths, bondage (G9.1) or lost livelihoods; mass deaths by their share of the people (G9.2: about a tenth or more → D, a hundredth to a tenth → B at most).
>
> 9. **G10** — labels never decide: no grade for the form of government, the kind of polity or economy, a people or a faith, or a word in the phase's name; every line names this phase's own fact, never a stock phrase.
>
> Do **not** grade Duration, Area or Population; they are computed from the data. Where you think a recorded number is wrong, say so in `note_en`.
>
> For each grade, write a **justification** (G7): evidence first — one or two concrete facts (a named institution, invention, campaign, trade network, work or indicator) — without restating the band name; **English ≤ 25 words, Chinese ≤ 50 characters**, the Chinese a faithful translation using Chinese naming conventions. An A line names the comparison of the A test or the measure that shows it. Compare with a rung or an anchor where it helps.
>
> **Output:** one CSV row per phase with these columns, and nothing else:
> `scope_id,econ,mil,cult,tech,gov,soc,econ_why_en,econ_why_zh,mil_why_en,mil_why_zh,cult_why_en,cult_why_zh,tech_why_en,tech_why_zh,gov_why_en,gov_why_zh,soc_why_en,soc_why_zh,note_en,note_zh`
> Then, after the CSV, list (a) any grade more than one band away from the polity's legacy grade, with the reason, (b) any S grade, with the all-time comparison that justifies it, and (c) every A grade, with the rungs it was compared against.

---

## Workflow notes (for the editor)

- The batch script adds `dur`, `area`, `pop` (from the numbers; V15), `method`, `rubric_version`, `prompt_version` and `rated_on`.
- Every batch report lists the anchors and rungs compared against, the S grades given, and the count of A and S holders per dimension at the era's snapshot years (the count check of G1), so drift is visible.
- Reviewing a batch: check the S grades first, then the lines marked as more than one band from legacy, then a sample of C defaults.
