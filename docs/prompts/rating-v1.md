# Rating prompt · `rating-v1`

**Version:** rating-v1 · 2026-11-08 (S69; references updated in S73). For rubric **v3.2** (`docs/rating-rubric.md`; v2.1 to S368, v2.2 to S373, v2.3 to S376; v3.0 from S377; v3.1 from S379; v3.2 from S383) and standards v1.29 §7b, §9.
**Ancestor:** the prompt in `notes/source/Dimensions.pdf` ("evaluate X … in the order given, no tables"), archived.
**Use:** every rating row drafted with AI help gets `method = ai_assisted`, `rubric_version = 3.2` (2.1 before C8, 2.3 from C8, 3.0 from S377, 3.1 from S379, 3.2 from S383), `prompt_version = rating-v1` (V13). A row that the editor changes by hand becomes `method = manual`.

---

## Prompt

> You are grading historical polities for the Historical Polities database. Follow `docs/rating-rubric.md` v3.2 exactly (S grades: the S test in G1); it is attached in full below this prompt. Write in **British English**.
>
> **Polity:** {label_en} / {label_zh} ({polity_id}), {start}–{end}; region {region}; evidence tier {tier}.
> **Phases to grade:** {for each phase: phase_id, name, start–end, phase note}.
> **Numbers already recorded:** {measures per phase or for the polity, if any}.
> **Nearest anchors:** {two or three anchor polities from rubric §5 by region and era, with their grades; for Governance since 1800 also the nearest of the modern anchors 23, 24, 26–30 and their five tests}.
>
> For **each phase**, grade the six qualitative dimensions (Economy, Military, Culture, Technology, Governance, Social welfare) on the rubric's bands, applying:
> 1. **G1** — D to A against the world of the phase's own time; S only for a defining case in all of history; **C is the default**.
> 2. **G2** — quality and reach, not size (size is graded by Area and Population).
> 3. **G3** — credit only what was created, adopted or spread under this polity in this phase, including the later influence of those creations; nothing inherited from predecessors, hosted institutions or earlier phases.
> 4. **G4** — grade the phase on its own peak within its years; decline phases on their actual state.
> 5. **G5** — without evidence either way, grade C and begin the justification "Limited evidence;" / 「证据有限；」.
> 6. **G6** — for modern and current polities, use only the evidence G6 lists as deciding (capacity, fiscal, territorial-control and conflict data for Governance; livelihood indicators for Social welfare); V-Dem fiscal capacity and merit appointment may decide beside a fiscal, census or service fact (v3.1); rule-of-law, voice and democracy indices never decide a grade; from 1800 Economy D needs a breakdown in the phase or income per head in about the bottom fifth (v3.2); make no judgement on current political controversies.
> 7. **G8** — grade Governance on the five tests (order, administration, law, succession, integration), each strong, ordinary or weak against the era, and apply the G8.3 rule; the form of government is neutral; name the deciding tests in the line.
> 8. **G9** — grade Social welfare on livelihoods; repression counts only through deaths, bondage (G9.1) or lost livelihoods; mass deaths by their share of the people (G9.2: about a tenth or more → D, a hundredth to a tenth → B at most).
>
> Do **not** grade Duration, Area or Population; they are computed from the data. Where you think a recorded number is wrong, say so in `note_en`.
>
> For each grade, write a **justification** (G7): evidence first — one or two concrete facts (a named institution, invention, campaign, trade network, work or indicator) — without restating the band name; **English ≤ 25 words, Chinese ≤ 50 characters**, the Chinese a faithful translation using Chinese naming conventions. Compare with an anchor where it helps.
>
> **Output:** one CSV row per phase with these columns, and nothing else:
> `scope_id,econ,mil,cult,tech,gov,soc,econ_why_en,econ_why_zh,mil_why_en,mil_why_zh,cult_why_en,cult_why_zh,tech_why_en,tech_why_zh,gov_why_en,gov_why_zh,soc_why_en,soc_why_zh,note_en,note_zh`
> Then, after the CSV, list (a) any grade more than one band away from the polity's legacy grade, with the reason, and (b) any S grade, with the all-time comparison that justifies it.

---

## Workflow notes (for the editor)

- The batch script adds `dur`, `area`, `pop` (from the numbers; V15), `method`, `rubric_version`, `prompt_version` and `rated_on`.
- Every batch report lists the anchors compared against and the S grades given, so drift is visible.
- Reviewing a batch: check the S grades first, then the lines marked as more than one band from legacy, then a sample of C defaults.
