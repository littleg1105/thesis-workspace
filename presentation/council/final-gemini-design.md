# Visual, Layout & Examiner Review — SecReqGen MSc Defence Deck (30 Slides)

Reviewed artefacts: all 30 rendered 1920×1080 screenshots in [render/](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render), all 30 slide sources in [slides/](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides), slide order in [deck.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/deck.json), rules in [design_system.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/design_system.md) and [slide_templates.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/slide_templates.md), narrative intent in [script_final.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/script_final.md), and automated bounds checks in [report.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/report.json).

---

## Executive Synthesis (Cross-Deck, Rhythm, Signature Moments & Speaker Alignment)

### What already works at a high level
- **Forensic tone and epistemic discipline:** The restrained warm-paper (`#F6F4EE` / `#EFECE4`) and deep-slate (`#14202B`) palette feels calm, academic, and trustworthy from the back of a lecture theatre. Maintaining a hard `24px` type floor across all 30 slides (verified zero bounding-box overflows in [report.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/report.json)) makes even dense backup slides physically legible on a standard 1080p projector.
- **Five-act architecture and dark-slide pacing:** Using dark `#14202B` slides strictly three times—opening (`01 · cover`), the 41-character audit reveal (`07 · reveal`), and closing (`20 · close`)—creates genuine structural punctuation. Act eyebrows (`I · THE QUESTION` through `V · ACCOUNTING`, plus `BACKUP`) orient a committee member who glances up mid-sentence.

### Systemic visual & format defects across the deck
1. **Automated bounds checks pass, perceptual geometry fails:** Every slide reports `issues: []` in [report.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/report.json), yet rendered PNGs expose a leaked internal editorial note (`[author line: confirm with George]` on `05`), a broken table sentence split across five rows (`B10`), an empty ghost image frame on `01`, invisible `#EFECE4`-on-`#EFECE4` status pills (`B8`), and a `+12px` column-shift bug on `B1`.
2. **Single-edge thick border + `border-radius` CSS crescent artefact:** Combining `border-left: 4px solid` or `border-top: 6px solid` with `border-radius: 12px/16px` tapers the thick stroke into curved hooks at the corners (`09`, `13`, `14`, `15`). On `14 · probe`, because the panel fill (`#F6F4EE`) matches the slide paper and has no other borders, `border-left: 4px solid #2A6FC9; border-radius: 16px` renders as a giant floating curved blue parenthesis `(`.
3. **Headline baseline jitter across fades:** Content slides use `data-transition="fade"`, which rewards a locked `<h2>` top coordinate (`y = 179px`). On `06 · believed`, a wrapped 2-line exhibit note in the eyebrow row pushes `<h2>` down by ~20px; on `16 · study2-results`, the inline `PENDING` pill shifts `<h2>` down by ~10px.
4. **Status-chip and symbol drift:** `13 · regimes` invents an undocumented `HYPOTHESIS` chip using `CAVEAT`'s exact `#B0541C` border/text styling. Bonferroni survivors are marked with a faint hairline circle `◯` + unlabelled `3px` black border on `11 · f1-grid`, but with a solid star `★` on `B1 · b1-f1-table`.
5. **Format-rule violations in existing HTML:** Eight slide files (`06`, `10`, `16`, `19`, `B3`, `B4`, `B6`, `B10`) use forbidden `%` widths on `<th>` elements despite [slide_templates.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/slide_templates.md#L3) banning `%` units.

### Assessment of the signature moments & speaker/eye alignment
- **Slides 06–07 ([believed.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/believed.png) → [reveal.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/reveal.png)):** The strongest sequence in the deck. Ten identical 16-decimal floats (`0.8730224370956421`) in `#B0541C` monospace on `06` set up the fade to dark `07`, where the `44px` `#D4753A` fallback string and `168px` `41` / `1,278 / 1,278` heroes land in under two seconds. Fixing `06`'s top-right header wrap will make the transition seamless.
- **Slide 11 ([f1-grid.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/f1-grid.png)):** Honest disclosure, and `#14202B` ink on `#D9692A` orange vs `#FFFFFF` on `#2A6FC9` blue obeys the palette rules. However, the speaker spends the first 15 seconds of `<aside>` establishing the primary test (`0 / 20 per-story`), while 70% of the visual field shouts 8 saturated blue/orange per-run sensitivity cells; meanwhile `0 / 20` sits in ordinary `24px` body size, the `◯` glyph vanishes from row 8 of a lecture room, and the `3px` black cell border is never explained in the legend.
- **Slide 14 ([probe.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/probe.png)):** Strong intellectual pairing (5-run means + `run_001` specimen + candid limitations), undermined visually by three execution bugs: the floating blue `(` parenthesis on Panel 3, half-empty vertically stretched boxes on Panels 2 and 3, and a `4px` grey bar drawn for `0.0` (`qwen3` baseline), making zero look nearly identical to `0.2` (`5px`).
- **Slides 16–17 ([study2-results.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2-results.png), [human-review.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/human-review.png)):** Exemplarily honest about pending status and statistical floors, but visually broken as projected slides. `16` projects 44 dashed-underlined `[__]` placeholders across 11 cramped columns, repeats group headers (`C−B PRIMARY` ×2, `B−A` ×2, `D−B` ×2) and the `PENDING` badge twice, and keeps an un-speakable mad-libs `<aside>` script that contradicts the 25-second pending delivery plan in [script_final.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/script_final.md#L19). `17` floats a 4×3 grid of identical `[__%]` strings detached from their colour legend, alongside a jarring `64px` typewriter `κ` in `IBM Plex Mono`.
- **Backup speaker notes (`B1`–`B10`):** Unlike main slides `01`–`20`, `<aside>` blocks in `B1`–`B10` contain third-person routing cues (`"For Q6..."`, `"Whenever a committee member asks..."`) rather than first-person spoken prose as specified in [design_system.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/design_system.md#L54).

---

## (a) Per-Slide Verdicts (All 30 Slides)

| # | Slide ID & Source | Verdict | Specific Visual, Layout, Chart & Speaker-Sync Findings |
|---|---|---|---|
| **01** | `cover` ([cover.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cover.html), [cover.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/cover.png)) | **FIX** | Top-right `<div style="...width:140px;height:140px;border:1px solid #DAD6CB..."></div>` renders an empty hollow rounded square floating in dark space—reads from the back of the room like a broken image icon. `[defence date]` remains unfilled. Title hierarchy and Greek/English balance otherwise strong. |
| **02** | `two-kinds` ([two-kinds.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/two-kinds.html), [two-kinds.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/two-kinds.png)) | **OK** | Clear 3-second contrast between textbook concerns (`#EFECE4` card) and Mastodon config tokens (`2px solid #2A6FC9` card). Minor speaker note: `<aside>` names `CAS_UID_KEY` and `CAS_CA_PATH` and omits `@uid@domain` (third block on right card), though the visual stays self-explanatory. |
| **03** | `questions` ([questions.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/questions.html), [questions.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/questions.png)) | **FIX** | `justify-content:space-between` leaves a ~130px dead beige void between `ΕΕ3` and the bottom summary bar, and `ΕΕ3` lacks a closing `border-bottom` hairline so the list feels unanchored above the gap. |
| **04** | `pipeline` ([pipeline.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/pipeline.html), [pipeline.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/pipeline.png)) | **FIX** | Top row stretches all four stage cards to `Retrieval`'s 10-line height, leaving `Generation` ~40% empty at bottom while `Retrieval` and `Evaluation` pack text at `gap:2px`. Dense ingestion/matcher detail competes for eye attention while speaker briskly sets up the orange fallback branch. |
| **05** | `comparison` ([comparison.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/comparison.html), [comparison.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/comparison.png)) | **FIX** | **P0 blocker:** Line 75 renders literal internal authoring note `[author line: confirm with George]` on the slide face. Six stacked horizontal bands (`gap:12px`) crowd the layout; inline `Doc files` bars start at different horizontal x-origins so bar lengths cannot be compared visually; final 25 s of `<aside>` delivers the AI-authorship disclosure with zero visual anchor on the slide. |
| **06** | `believed` ([believed.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/believed.html), [believed.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/believed.png)) | **FIX** | Top-right `width:880px` container wraps `Pre-audit exhibit · keycloak × qwen3...` to two lines *above* `<h2>`, pushing `<h2>` ~20px below the deck's standard headline baseline. Table `<th>` uses forbidden `%` widths (`10%`, `20%`, `18%`, `52%`). |
| **07** | `reveal` ([reveal.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/reveal.html), [reveal.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/reveal.png)) | **OK** | Best slide in the deck. The `44px` `#D4753A` monospace fallback string inside its `#D4753A` frame and the `168px` `41` and `1,278 / 1,278` heroes land instantaneously from the back row and support the 2-second silence and spoken reveal word-for-word. |
| **08** | `cause` ([cause.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cause.html), [cause.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/cause.png)) | **FIX** | Chart ambiguity: the `#EFECE4` validation band (`x=256..424`, representing `0.48–0.62`) leaves the `0.451` dot (`cx=221`) outside the band on the left, while the label `Keycloak validation retrievals, 8 / 8 stories` (`left:176px`) sits directly over `0.451`, conflating the 3 reproducer dots with the 8-story band. |
| **09** | `lesson` ([lesson.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/lesson.html), [lesson.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/lesson.png)) | **FIX** | `VALID — FAILED` card combines `border-left:4px solid #D9692A` with `border-radius:16px`, producing tapered orange crescent hooks at the top-left and bottom-left corners (instead of a clean `2px solid #D9692A` or `#B0541C` full card border). Timeline and hierarchy otherwise crisp. |
| **10** | `instruments` ([instruments.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/instruments.html), [instruments.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/instruments.png)) | **FIX** | Clean visual scan and honest status chips, but `<th>` elements use forbidden `%` widths (`24%`, `32%`, `28%`, `16%`), and Row 5 (`human review`) puts `[__]` inside a dashed pill box identical in border style to the `PENDING` status chip right beside it. |
| **11** | `f1-grid` ([f1-grid.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/f1-grid.html), [f1-grid.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/f1-grid.png)) | **FIX** | Three defects on a signature slide: (1) Bonferroni marker `◯` is a thin hairline ring nearly illegible at projection distance and contradicts `B1`'s `★`; (2) the `3px solid #14202B` cell `outline` is omitted from the legend; (3) `0 / 20 per-story (primary)` is set at `24px` while the 8 coloured sensitivity cells dominate eye fixation during the speaker's primary-test opening. |
| **12** | `phrasing` ([phrasing.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/phrasing.html), [phrasing.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/phrasing.png)) | **OK** | Clear two-column anatomy: concrete Keycloak PKCE (`0.806`) and Mastodon (`0.84` / `0.82`) `PARTIAL` specimens on the left, threshold rules (`≥ 0.85`, `0.70 – 0.85`, `< 0.70`) in the doc-blue frame on the right. Paces cleanly with `<aside>`. |
| **13** | `regimes` ([regimes.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/regimes.html), [regimes.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/regimes.png)) | **FIX** | Right column (`justify-content:space-between`) creates a ~140px dead vertical void between the two regime pairs; `border-left:4px solid` + `border-radius:12px` creates crescent corner artefacts; `2px` `#DAD6CB` connectors lack arrowheads and fade out at distance; bottom-right invents an undocumented `HYPOTHESIS` status chip using `CAVEAT`'s `#B0541C` token. |
| **14** | `probe` ([probe.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/probe.html), [probe.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/probe.png)) | **FIX** | Three defects on a signature slide: (1) Panel 3 (`WITH DOCUMENTATION`) uses `background:#F6F4EE; border-left:4px solid #2A6FC9; border-radius:16px` with no other border on `#F6F4EE` paper, rendering a giant floating curved blue parenthesis `(`; (2) `align-items:stretch` leaves ~40% dead empty space at the bottom of Panels 2 and 3; (3) the mini bar chart draws `width="4"` for `0.0` (`qwen3` baseline), making zero look nearly identical to `0.2` (`width="5"`). |
| **15** | `study2` ([study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2.html), [study2.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2.png)) | **FIX** | A `2px` `#2A6FC9` horizontal rule floats under cards B and C (`left:420px`, `width:824px`), while `PRIMARY: C − B` sits far left under Card A (`x=0`), visually disconnecting the bracket from its label. `border-top:6px solid` on `border-radius:16px` cards creates curved crescent caps. |
| **16** | `study2-results` ([study2-results.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2-results.html), [study2-results.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2-results.png)) | **FIX** | 11-column table packs 44 dashed `[__]` placeholders into `1664px` with near-colliding horizontal spacing; repeats `C−B PRIMARY`, `B−A`, and `D−B` headers twice instead of spanning; uses forbidden `%` column widths; duplicates the `PENDING` chip top-left and bottom-right; `<aside>` holds an un-speakable `[__]` template instead of the 25-second pending script. |
| **17** | `human-review` ([human-review.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/human-review.html), [human-review.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/human-review.png)) | **FIX** | Twelve identical `[__%]` strings float below four empty grey bar outlines without colour or word cues on the rows, reading as bracket soup from distance. Right card sets `κ = [__]` entirely in `IBM Plex Mono` (`64px`), rendering a serifed typewriter `κ` that clashes with sans-serif `κ` two lines below. |
| **18** | `answers` ([answers.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/answers.html), [answers.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/answers.png)) | **FIX** | Strong three-card structure (`ΕΕ1` Weak, `ΕΕ2` Indirect/Pending, `ΕΕ3` Strongest), but `ΕΕ1` and `ΕΕ3` strength rows have `16×16` colour dots (`#8F8B80`, `#2A6FC9`) while `ΕΕ2` omits its `#D9692A` dot before `INDIRECT · UNCALIBRATED · PENDING`, breaking horizontal triad symmetry; `ΕΕ2`'s dashed placeholder `[pending / __% correct, κ = __]` stretches full card width instead of sizing to text. |
| **19** | `ledger` ([ledger.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/ledger.html), [ledger.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/ledger.png)) | **FIX** | Exemplary candour on `Threat modelling` (`NOT DELIVERED`) and deviations, but `<th>` uses forbidden `%` widths (`30%`, `45%`, `25%`), `threat_mappings` and `hallucination_rate` appear inline in sans-serif instead of monospace `<p>` blocks (violating [slide_templates.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/slide_templates.md#L3)), and Row 2 mixes un-styled uppercase `PARTIAL` beside a `PENDING` chip. |
| **20** | `close` ([close.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/close.html), [close.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/close.png)) | **FIX** | Blue horizontal rule (`width:1400px`) stops `264px` short of the `1664px` grid, narrower than both the authorship paragraph above it and the `52px` closing statement below it; `padding:128px` (missing `160px` bottom padding) pushes the closing serif down to `y = 915`, just `5px` above the footer safe zone. |
| **B1** | `b1-f1-table` ([b1-f1-table.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b1-f1-table.html), [b1-f1-table.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b1-f1-table.png)) | **FIX** | Adding `border:2px solid #14202B; padding:0 4px` to `width:216px` `<p>` cells on the three Bonferroni rows (`bitwarden × qwen3`, `gitlab × gemma4`, `mattermost × qwen3`) widens those cells by `12px`, shifting `lower ★` and `higher ★` visibly out of column alignment; `0px` vertical row padding causes the black boxes to touch adjacent rows. |
| **B2** | `b2-cases` ([b2-cases.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b2-cases.html), [b2-cases.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b2-cases.png)) | **OK** | Dense Q&A reference slide, but all three `528px` cards align cleanly, hierarchy holds at `24px`/`32px`, and monospace pills (`≥ 0.85`, `0.70–0.85`, `.well-known`) separate cleanly from prose. |
| **B3** | `b3-audit` ([b3-audit.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b3-audit.html), [b3-audit.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b3-audit.png)) | **FIX** | Number-line SVG draws the active `0.4` threshold as dashed (`stroke-dasharray="12 10"`), contradicting `08 · cause` (where `0.4` is solid and only withdrawn `0.7` is dashed); dots at `0.532` (`cx=396`) and `0.544 ×2` (`cx=414`) overlap and lack leader lines to their staggered labels; bottom-right `<table>` uses forbidden `%` widths (`14%`, `64%`, `22%`). |
| **B4** | `b4-ablation` ([b4-ablation.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b4-ablation.html), [b4-ablation.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b4-ablation.png)) | **FIX** | Left 10-row Phase A table has `padding:0 8px` and zero horizontal row hairlines across an `860px` span, making eye-tracking from idea names to `top-1` / `P@k` error-prone at distance; `<th>` uses forbidden `%` widths (`52%`, `12%`, `18%`, `18%`). |
| **B5** | `b5-judges` ([b5-judges.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b5-judges.html), [b5-judges.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b5-judges.png)) | **FIX** | Dumbbell plot crams 20 rows into `176px` (`8px`/row) with no horizontal group dividers between the 5 projects, making it impossible to see which 4 rows belong to `keycloak` vs `bitwarden` vs `gitlab`; on the 5 tied `1.00` cells (`cx=770`), the blue dot is drawn directly over the grey dot, completely hiding the baseline mark. |
| **B6** | `b6-stats` ([b6-stats.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b6-stats.html), [b6-stats.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b6-stats.png)) | **FIX** | Clean conceptual pairing of per-story vs per-run axes and arithmetic Wilcoxon floors, but both `<table>` headers use forbidden `%` widths (`28%`/`36%`/`36%` and `22%`/`30%`/`48%`) instead of `px`. |
| **B7** | `b7-threat` ([b7-threat.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b7-threat.html), [b7-threat.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b7-threat.png)) | **FIX** | Inline filenames (`schemas.py:86-100`, `generator.py:340-345`, `schemas.py:10-26`) sit in sans-serif prose instead of monospace blocks; Card 3's `[Demo slot: ...]` uses `background:#EFECE4` inside an `#EFECE4` card (zero fill contrast vs Card 2's `#F6F4EE` code block). |
| **B8** | `b8-pilot` ([b8-pilot.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b8-pilot.html), [b8-pilot.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b8-pilot.png)) | **FIX** | Left card's `SUPERSEDED` chip has `background:#EFECE4` on an `#EFECE4` card, so the pill shape vanishes completely into the card background (unlike `DEVIATION` on the right card); fixed `width:150px` on `leaked:` and `width:270px` on `replaced, fictitious:` leave awkward `65–80px` dead gaps before their pills. |
| **B9** | `b9-study2` ([b9-study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b9-study2.html), [b9-study2.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b9-study2.png)) | **FIX** | Card 3's block-level `<p>` placeholders (`[control: run / not run]` and `[frozen on __, by the defence]`) lack `align-self:flex-start`, stretching their `2px dashed #5F6873` bottom borders across empty space all the way to the right edge of the card. |
| **B10** | `b10-plan` ([b10-plan.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b10-plan.html), [b10-plan.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b10-plan.png)) | **FIX** | **P0 reading-order bug:** Row 3 (`15 stories and fact sheets`) ends with a dangling colon (`Keycloak, Bitwarden gated:`) whose completion (`PENDING [reviewed before freezing, by the defence]`) was placed *outside and below the entire table* after Row 5; `<th>` also uses forbidden `%` widths (`28%`, `32%`, `40%`). |

---

## (b) 15 Highest-Value Source Fixes

Every replacement below obeys all format constraints: 1920×1080 canvas, inline styles only, allowed HTML/SVG mark tags only, no `class`, `margin`, `z-index`, `em`/`rem`/`%`, or `var()`, no `<text>` in `<svg>`, `<span>` used for `color` only, no text `< 24px`, and `< 200` elements per slide.

### 1. `05 · comparison` ([comparison.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/comparison.html#L75-L80)) — Remove leaked `[author line: confirm with George]` note and add visual anchor for the spoken AI-authorship disclosure
**Current HTML:**
```html
<p style="font-size:24px;line-height:1.25;color:#4A5560">40 stories · 3–4 ground-truth requirements per story, curated from each project’s documentation [author line: confirm with George] · N = 10 repeats per cell (one project × one model); repeats are not new cases</p>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #14202B;color:#14202B">Deviation</p>
<p style="flex:1;font-size:24px;line-height:1.25;color:#5F6873">Registered: Juice Shop + synthetic stories. Used: five real projects, their documentation and source, because ΕΕ2 and ΕΕ3 ask about a project’s own knowledge.</p>
</div>
```
**Replacement HTML:**
```html
<div style="display:flex;flex-wrap:wrap;gap:8px 12px;align-items:baseline">
<p style="font-size:24px;line-height:1.25;color:#4A5560">40 stories · 3–4 ground-truth requirements per story, curated from each project’s documentation</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#5F6873;border-bottom:2px dashed #5F6873">[curated by: __]</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560">· N = 10 repeats per cell (one project × one model); repeats are not new cases</p>
</div>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #14202B;color:#14202B">Deviation</p>
<p style="flex:1;font-size:24px;line-height:1.25;color:#5F6873">Registered: Juice Shop + synthetic stories. Used: five real projects, their documentation and source, because ΕΕ2 and ΕΕ3 ask about a project’s own knowledge.</p>
</div>
<p style="font-size:24px;line-height:1.25;color:#5F6873;border-top:1px solid #DAD6CB;padding-top:8px">Authorship: code, lab notebook, qualitative reads and draft stories with Claude under my direction; every study decision and retraction mine.</p>
```

---

### 2. `B10 · b10-plan` ([b10-plan.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b10-plan.html#L7-L19)) — Reunite Row 3's dangling `gated:` colon with its orphaned `PENDING` badge inside the table and replace forbidden `%` widths with `px`
**Current HTML:**
```html
<table style="width:1664px;font-size:24px;line-height:1.35;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th style="width:28%;text-align:left;padding:2px 8px;font-weight:600">Artefact</th><th style="width:32%;text-align:left;padding:2px 8px;font-weight:600">Produced by</th><th style="width:40%;text-align:left;padding:2px 8px;font-weight:600">Verified by</th></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Code, tests, notebook, reads</td><td style="padding:2px 8px;color:#4A5560">Claude, under my direction</td><td style="padding:2px 8px;color:#4A5560">me; tests pin contracts; reads uncalibrated</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Audit diagnosis, reproducer</td><td style="padding:2px 8px;color:#4A5560">with the assistant, 19 May</td><td style="padding:2px 8px;color:#4A5560">my decisions: threshold fix, six retractions</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">15 stories and fact sheets</td><td style="padding:2px 8px;color:#4A5560">drafted with the assistant</td><td style="padding:2px 8px;color:#4A5560">approved by me; Keycloak, Bitwarden gated:</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">October pilot review</td><td style="padding:2px 8px;color:#4A5560">three AI systems, commissioned by me</td><td style="padding:2px 8px;color:#4A5560">defect verified by me; retraction my decision</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Design, stop rules, thesis text</td><td style="padding:2px 8px;color:#4A5560">me</td><td style="padding:2px 8px;color:#4A5560">the notebook records which is which</td></tr>
</table>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[reviewed before freezing, by the defence]</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[AI-use declaration filed per the university rule: confirm before the defence]</p>
</div>
```
**Replacement HTML:**
```html
<table style="width:1664px;font-size:24px;line-height:1.35;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th style="width:430px;text-align:left;padding:4px 8px;font-weight:600">Artefact</th><th style="width:484px;text-align:left;padding:4px 8px;font-weight:600">Produced by</th><th style="width:750px;text-align:left;padding:4px 8px;font-weight:600">Verified by</th></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Code, tests, notebook, reads</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">Claude, under my direction</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">me; tests pin contracts; reads uncalibrated</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Audit diagnosis, reproducer</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">with the assistant, 19 May</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">my decisions: threshold fix, six retractions</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">15 stories and fact sheets</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">drafted with the assistant</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560"><div style="display:flex;flex-wrap:wrap;gap:6px 12px;align-items:center"><p style="font-size:24px;line-height:1.35;color:#4A5560">approved by me; Keycloak, Bitwarden gated:</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:4px 14px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[reviewed before freezing]</p></div></td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">October pilot review</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">three AI systems, commissioned by me</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">defect verified by me; retraction my decision</td></tr>
<tr style="border-top:1px solid #DAD6CB;border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Design, stop rules, thesis text</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">me</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">the notebook records which is which</td></tr>
</table>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[AI-use declaration filed per the university rule: confirm before the defence]</p>
</div>
```

---

### 3. `01 · cover` ([cover.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cover.html#L1-L3)) — Remove the empty `140×140` ghost box floating in the top-right corner
**Current HTML:**
```html
<section id="cover" data-transition="fade" style="background:#14202B;color:#F6F4EE;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div style="position:absolute;right:128px;top:128px;width:140px;height:140px;border:1px solid #DAD6CB;border-radius:16px"></div>
<div style="display:flex;flex-direction:column;gap:24px;max-width:1380px">
```
**Replacement HTML:**
```html
<section id="cover" data-transition="fade" style="background:#14202B;color:#F6F4EE;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div style="display:flex;flex-direction:column;gap:24px;max-width:1480px">
```

---

### 4. `14 · probe` ([probe.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/probe.html#L6-L58)) — Fix the floating blue `(` parenthesis artefact, eliminate empty stretched specimen boxes, and fix the non-zero bar drawn for `0.0`
**Current HTML:**
```html
<div style="flex:1;display:flex;gap:48px;align-items:stretch">
<div style="width:336px;display:flex;flex-direction:column;gap:8px">
<p style="font-size:24px;line-height:1.35;color:#5F6873">per run, mean of 5 runs</p>
<div style="position:relative;width:336px;height:190px">
<svg style="position:absolute;left:0;top:0" width="336" height="190" viewBox="0 0 336 190" aria-label="Horizontal bars: qwen3 baseline 0.0 versus documented 7.2; qwen3.6 baseline 0.2 versus documented 6.6; axis 0 to 8">
<rect x="110" y="8" width="4" height="24" rx="2" fill="#8F8B80"/>
<rect x="110" y="40" width="166" height="24" rx="4" fill="#2A6FC9"/>
<rect x="110" y="80" width="5" height="24" rx="2" fill="#8F8B80"/>
<rect x="110" y="112" width="152" height="24" rx="4" fill="#2A6FC9"/>
<line x1="110" y1="150" x2="294" y2="150" stroke="#DAD6CB" stroke-width="2"/>
<line x1="110" y1="150" x2="110" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="156" y1="150" x2="156" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="202" y1="150" x2="202" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="248" y1="150" x2="248" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="294" y1="150" x2="294" y2="158" stroke="#DAD6CB" stroke-width="2"/>
</svg>
<p style="position:absolute;left:0;top:20px;width:100px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
<p style="position:absolute;left:0;top:92px;width:100px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
<p style="position:absolute;left:122px;top:4px;width:60px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">0.0</p>
<p style="position:absolute;left:284px;top:36px;width:52px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">7.2</p>
<p style="position:absolute;left:123px;top:76px;width:60px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">0.2</p>
<p style="position:absolute;left:270px;top:108px;width:52px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">6.6</p>
<p style="position:absolute;left:90px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">0</p>
<p style="position:absolute;left:136px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">2</p>
<p style="position:absolute;left:182px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">4</p>
<p style="position:absolute;left:228px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">6</p>
<p style="position:absolute;left:274px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">8</p>
</div>
<div style="display:flex;gap:12px;align-items:center">
<div style="width:16px;height:16px;border-radius:4px;background:#8F8B80"></div>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no-documentation baseline</p>
</div>
<div style="display:flex;gap:12px;align-items:center">
<div style="width:16px;height:16px;border-radius:4px;background:#2A6FC9"></div>
<p style="font-size:24px;line-height:1.35;color:#5F6873">with documentation</p>
</div>
</div>
<div style="width:280px;display:flex;flex-direction:column;gap:16px;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:16px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">no documentation</p>
<div style="display:flex;gap:24px;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
</div>
</div>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">run_001 specimen</p>
</div>
<div style="width:952px;display:flex;flex-direction:column;gap:12px;background:#F6F4EE;border-left:4px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">with documentation</p>
```
**Replacement HTML:**
```html
<div style="flex:1;display:flex;gap:48px;align-items:flex-start">
<div style="width:336px;display:flex;flex-direction:column;gap:8px">
<p style="font-size:24px;line-height:1.35;color:#5F6873">per run, mean of 5 runs</p>
<div style="position:relative;width:336px;height:190px">
<svg style="position:absolute;left:0;top:0" width="336" height="190" viewBox="0 0 336 190" aria-label="Horizontal bars: qwen3 baseline 0.0 versus documented 7.2; qwen3.6 baseline 0.2 versus documented 6.6; axis 0 to 8">
<line x1="110" y1="4" x2="110" y2="150" stroke="#DAD6CB" stroke-width="2"/>
<rect x="110" y="40" width="166" height="24" rx="4" fill="#2A6FC9"/>
<rect x="110" y="80" width="5" height="24" rx="2" fill="#8F8B80"/>
<rect x="110" y="112" width="152" height="24" rx="4" fill="#2A6FC9"/>
<line x1="110" y1="150" x2="294" y2="150" stroke="#DAD6CB" stroke-width="2"/>
<line x1="110" y1="150" x2="110" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="156" y1="150" x2="156" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="202" y1="150" x2="202" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="248" y1="150" x2="248" y2="158" stroke="#DAD6CB" stroke-width="2"/>
<line x1="294" y1="150" x2="294" y2="158" stroke="#DAD6CB" stroke-width="2"/>
</svg>
<p style="position:absolute;left:0;top:20px;width:100px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
<p style="position:absolute;left:0;top:92px;width:100px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
<p style="position:absolute;left:118px;top:4px;width:60px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">0.0</p>
<p style="position:absolute;left:284px;top:36px;width:52px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">7.2</p>
<p style="position:absolute;left:123px;top:76px;width:60px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">0.2</p>
<p style="position:absolute;left:270px;top:108px;width:52px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#14202B">6.6</p>
<p style="position:absolute;left:90px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">0</p>
<p style="position:absolute;left:136px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">2</p>
<p style="position:absolute;left:182px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">4</p>
<p style="position:absolute;left:228px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">6</p>
<p style="position:absolute;left:274px;top:158px;width:40px;text-align:center;font-size:24px;line-height:1.35;color:#5F6873">8</p>
</div>
<div style="display:flex;gap:12px;align-items:center">
<div style="width:16px;height:16px;border-radius:4px;background:#8F8B80"></div>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no-documentation baseline</p>
</div>
<div style="display:flex;gap:12px;align-items:center">
<div style="width:16px;height:16px;border-radius:4px;background:#2A6FC9"></div>
<p style="font-size:24px;line-height:1.35;color:#5F6873">with documentation</p>
</div>
</div>
<div style="width:280px;display:flex;flex-direction:column;gap:16px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">no documentation</p>
<div style="display:flex;gap:24px;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
</div>
</div>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">run_001 specimen</p>
</div>
<div style="width:952px;display:flex;flex-direction:column;gap:14px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">with documentation · run_001 specimen</p>
```

---

### 5. `11 · f1-grid` ([f1-grid.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/f1-grid.html#L27-L50)) — Unify Bonferroni marker to `★` (matching `B1`), decode the `3px` dark cell outline in the legend, and elevate `0 / 20 per-story (primary)` so eye fixation matches `<aside>`
**Current HTML:**
```html
<div style="height:68px;background:#D9692A;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−2.36</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower ◯</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.48</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.06</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.27</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">gitlab</p>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.53</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.70</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+3.55</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ◯</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.61</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">mattermost</p>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.50</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ◯</p></div>
<div style="height:68px;background:#2A6FC9;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.44</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.08</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.24</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
</div>
</div>
<div style="width:472px;display:flex;flex-direction:column;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:12px;padding:16px 24px">
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;padding-bottom:8px">Significant F1 tests</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>0 / 20</b> per-story (primary; 8 stories)</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>8 / 20</b> per-run, unadjusted · sensitivity only: repeats are not independent cases</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>3</b> under Bonferroni 0.0025 ◯: bitwarden × qwen3 · gitlab × gemma4 · mattermost × qwen3</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0">cell means 0.000 – 0.150<br>Δ means in B1</p>
<p style="font-size:24px;line-height:1.25;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:8px 0 0 0">the instrument registered for ΕΕ1, run as registered</p>
</div>
```
**Replacement HTML:**
```html
<div style="height:68px;background:#D9692A;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−2.36</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower ★</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.48</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.06</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.27</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">gitlab</p>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.53</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.70</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+3.55</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ★</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.61</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">mattermost</p>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.50</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ★</p></div>
<div style="height:68px;background:#2A6FC9;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.44</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.08</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.24</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
</div>
</div>
<div style="width:472px;display:flex;flex-direction:column;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:20px 24px">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding-bottom:8px">Significant F1 tests</p>
<p style="font-size:32px;line-height:1.2;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:10px 0 4px 0">0 / 20 per-story</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;padding-bottom:8px">primary test (8 stories per cell)</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>8 / 20</b> per-run, unadjusted · sensitivity only: repeats are not independent cases</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>3</b> under Bonferroni 0.0025 (★ + dark border): bitwarden × qwen3 · gitlab × gemma4 · mattermost × qwen3</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0">cell means 0.000 – 0.150 · Δ means in B1</p>
<p style="font-size:24px;line-height:1.25;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:8px 0 0 0">the instrument registered for ΕΕ1, run as registered</p>
</div>
```

---

### 6. `B1 · b1-f1-table` ([b1-f1-table.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b1-f1-table.html#L22-L37)) — Fix the `+12px` column-shift bug on the three boxed Bonferroni rows and prevent vertical border collisions
**Current HTML:**
```html
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.101</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.027</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.400 / 0.625</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">−2.36 / 0.00195</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower ★</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.005</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.036</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.546 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.48 / 0.125</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.104</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.048</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.330 / 0.8125</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.06 / 0.0098</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.150</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.088</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.319 / 0.578</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.27 / 0.0039</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
</div>
<div style="width:824px;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;flex-direction:column">
<div style="display:flex;gap:4px;padding:0 6px;background:#EFECE4;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Model</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Base</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">RAG</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-story d_z/p</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-run d_z/p</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">verdict</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">GitLab</p>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.024</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.336 / 0.75</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.526 / 0.004</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.022</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.053</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.348 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.696 / 0.07</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.000</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.067</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.530 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+3.553 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">higher ★</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.035</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.285 / 0.62</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.611 / 0.06</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">Mattermost</p>
<div style="display:flex;gap:4px;padding:0 6px;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.021</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.070</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.720 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+1.502 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">higher ★</p></div>
```
**Replacement HTML:**
```html
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.101</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.027</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.400 / 0.625</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">−2.36 / 0.00195</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">lower ★</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.005</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.036</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.546 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.48 / 0.125</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.104</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.048</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.330 / 0.8125</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.06 / 0.0098</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.150</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.088</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.319 / 0.578</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.27 / 0.0039</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
</div>
<div style="width:824px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;flex-direction:column;gap:2px">
<div style="display:flex;gap:4px;padding:2px 6px;background:#EFECE4;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Model</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Base</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">RAG</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-story d_z/p</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-run d_z/p</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">verdict</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">GitLab</p>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.024</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.336 / 0.75</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.526 / 0.004</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.022</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.053</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.348 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.696 / 0.07</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.000</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.067</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.530 / 0.50</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+3.553 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">higher ★</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.035</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.285 / 0.62</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.611 / 0.06</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">Mattermost</p>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.021</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.070</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.720 / 0.25</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+1.502 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">higher ★</p></div>
```

---

### 7. `13 · regimes` ([regimes.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/regimes.html#L15-L47)) — Close the 140px dead void on the right, remove crescent border hooks, add arrowheads, and replace the undocumented `HYPOTHESIS` chip with `Caveat`
**Current HTML:**
```html
<div style="width:656px;display:flex;flex-direction:column;justify-content:space-between;gap:40px">
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:1px solid #DAD6CB;border-left:4px solid #8F8B80;border-radius:12px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">generic mechanism</p>
</div>
<div style="width:48px;display:flex;align-items:center">
<div style="width:48px;height:2px;background:#DAD6CB"></div>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:12px;padding:20px">
<p style="font-size:24px;line-height:1.35;color:#4A5560">the baseline is already relevant; documentation adds little F1 or the judge can measure</p>
</div>
</div>
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:1px solid #DAD6CB;border-left:4px solid #2A6FC9;border-radius:12px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">project configuration</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">setting names, endpoints, internal classes</p>
</div>
<div style="width:48px;display:flex;align-items:center">
<div style="width:48px;height:2px;background:#DAD6CB"></div>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:12px;padding:20px">
<p style="font-size:24px;line-height:1.35;color:#14202B">documentation is where they are written down</p>
</div>
</div>
</div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">a prediction — tested by the probe (next) and by Study 2</p>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;justify-content:flex-end">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #B0541C;color:#B0541C">Hypothesis</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">training-data overlap: plausible, not established</p>
</div>
</div>
```
**Replacement HTML:**
```html
<div style="width:656px;display:flex;flex-direction:column;justify-content:center;gap:28px">
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">generic mechanism</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">OWASP-style controls</p>
</div>
<div style="width:48px;display:flex;align-items:center;justify-content:center">
<svg width="48" height="24" viewBox="0 0 48 24" aria-label="arrow"><line x1="0" y1="12" x2="36" y2="12" stroke="#8F8B80" stroke-width="2"/><polygon points="34,5 48,12 34,19" fill="#8F8B80"/></svg>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;line-height:1.35;color:#4A5560">the baseline is already relevant; documentation adds little F1 or the judge can measure</p>
</div>
</div>
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">project configuration</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">setting names, endpoints, internal classes</p>
</div>
<div style="width:48px;display:flex;align-items:center;justify-content:center">
<svg width="48" height="24" viewBox="0 0 48 24" aria-label="arrow"><line x1="0" y1="12" x2="36" y2="12" stroke="#2A6FC9" stroke-width="2"/><polygon points="34,5 48,12 34,19" fill="#2A6FC9"/></svg>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">documentation is where they are written down</p>
</div>
</div>
</div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">a prediction — tested by the probe (next) and by Study 2</p>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;justify-content:flex-end">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #B0541C;color:#B0541C">Caveat</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">hypothesis — training-data overlap: plausible, not established</p>
</div>
</div>
```

---

### 8. `15 · study2` ([study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2.html#L7-L36)) — Connect `PRIMARY: C − B` directly beneath arms B & C with an explicit SVG bracket and remove `border-top` crescent artefacts
**Current HTML:**
```html
<div style="display:flex;gap:16px;align-items:stretch">
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #8F8B80;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">A</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">no project documents</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no documentation</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">B</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">cached, identical passages (documentation + code, ≤ 8)</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">C</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">B + extracted token list + the instruction to cite it</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">D</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">whole corpus in context where it fits 98,304 tokens</p>
</div>
</div>
<div style="display:flex;flex-direction:column;gap:6px">
<div style="display:flex">
<div style="width:420px;height:2px"></div>
<div style="width:824px;height:2px;background:#2A6FC9"></div>
</div>
<div style="display:flex;gap:24px;align-items:baseline">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">PRIMARY: C − B</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">evaluates the extract-and-cite package with passages fixed</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">Secondary: B − A · D − B (no Keycloak D)</p>
</div>
</div>
```
**Replacement HTML:**
```html
<div style="display:flex;gap:16px;align-items:stretch">
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">A</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873">Baseline</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">no project documents</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no documentation</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">B</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Documented</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">cached, identical passages (documentation + code, ≤ 8)</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">C</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Extract + cite</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">B + extracted token list + the instruction to cite it</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border:1px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">D</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Full corpus</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">whole corpus in context where it fits 98,304 tokens</p>
</div>
</div>
<div style="display:flex;flex-direction:column;gap:6px">
<svg width="1664" height="22" viewBox="0 0 1664 22" style="display:block" aria-label="Primary contrast bracket joining arm B and arm C"><line x1="420" y1="2" x2="420" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="1244" y1="2" x2="1244" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="420" y1="12" x2="1244" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="832" y1="12" x2="832" y2="22" stroke="#2A6FC9" stroke-width="2"/></svg>
<div style="display:flex;align-items:baseline">
<p style="width:420px;font-size:24px;line-height:1.35;color:#5F6873">Secondary: B − A</p>
<div style="width:824px;display:flex;gap:16px;align-items:baseline">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#2A6FC9">PRIMARY: C − B</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">extract-and-cite with passages fixed</p>
</div>
<p style="width:420px;font-size:24px;line-height:1.35;color:#5F6873;text-align:right">Secondary: D − B (no Keycloak D)</p>
</div>
</div>
```

---

### 9. `16 · study2-results` ([study2-results.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2-results.html#L14-L32)) — Span repeated contrast headers, replace forbidden `%` widths with `px`, drop the duplicate `PENDING` pill, and align `<aside>` with the pending delivery plan
**Current HTML:**
```html
<table style="width:1664px;font-size:24px;line-height:1.2;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th style="width:18%;padding:4px 8px;text-align:left;vertical-align:bottom">Cell</th><th style="width:4.6%;padding:4px 8px;vertical-align:bottom">A</th><th style="width:4.6%;padding:4px 8px;vertical-align:bottom">B</th><th style="width:4.6%;padding:4px 8px;vertical-align:bottom">C</th><th style="width:4.6%;padding:4px 8px;vertical-align:bottom">D</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom;border-bottom:3px solid #2A6FC9">C−B PRIMARY<br>Δ pp · d_z</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom;border-bottom:3px solid #2A6FC9">C−B PRIMARY<br>p · n≠0</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom">B−A<br>Δ pp · d_z</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom">B−A<br>p · n≠0</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom">D−B<br>Δ pp · d_z</th><th style="width:10.6%;padding:4px 8px;vertical-align:bottom">D−B<br>p · n≠0</th></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">mastodon · qwen3.8:27b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">mastodon · gemma4:26b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">keycloak · qwen3.8:27b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;color:#5F6873">n/a</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;color:#5F6873">no arm D</td><td style="padding:4px 8px;text-align:center;color:#5F6873">—</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">keycloak · gemma4:26b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;color:#5F6873">n/a</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;color:#5F6873">no arm D</td><td style="padding:4px 8px;text-align:center;color:#5F6873">—</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">bitwarden · qwen3.8:27b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px">bitwarden · gemma4:26b</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td><td style="padding:4px 8px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;text-decoration:underline dashed #5F6873">[__] · [__]</td></tr>
</table>
<p style="font-size:24px;line-height:1.25;color:#4A5560"><b>D − B cost, four cells:</b> final-call prompt tokens [__] vs [__] · generation-stage seconds per story [__] vs [__]</p>
<div style="display:flex;justify-content:space-between;align-items:center;gap:24px">
<p style="font-size:24px;line-height:1.25;color:#4A5560">unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__]</p>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p>
</div>
<p style="font-size:24px;line-height:1.25;color:#5F6873">p: two-sided Wilcoxon signed-rank (SciPy default, sign-test fallback) · n≠0 = non-zero pairs of 5 · floor 0.0625 · cost excludes precomputed retrieval, extraction and earlier attempts</p>
</div>
<p style="position:absolute;left:128px;bottom:64px;width:900px;font-size:24px;color:#5F6873">Georgopoulos · SecReqGen defence</p>
<p style="position:absolute;right:128px;bottom:64px;width:240px;font-size:24px;color:#5F6873;text-align:right">16 / 20</p>
<aside>Six cells, three projects by two models, nothing pooled; each cell has its own estimate, d-z, p and count of non-zero pairs. With passages fixed, C minus B moved the share of citing requirements by [__] to [__] points across the six cells, in the same direction in [__] of six; so the extract-and-cite package [added / did not add] a benefit detectable at five stories. B minus A: documentation [raised / did not raise] the share in [__] of six cells, by [__] to [__] points. D minus B, in the four cells with an arm D: [__] points, at [__] times the final-call prompt tokens and [__] times the generation seconds per story. The protocol forbids tuning after the first full run; any deviation is logged with its date. A C minus B not detected here means no added benefit established under this design, not that the arms are equivalent.</aside>
```
**Replacement HTML:**
```html
<table style="width:1664px;font-size:24px;line-height:1.25;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th rowspan="2" style="width:316px;padding:6px 8px;text-align:left;vertical-align:bottom;border-bottom:1px solid #DAD6CB">Cell</th><th colspan="4" style="width:304px;padding:4px 8px;text-align:center;color:#5F6873">Arm share (%)</th><th colspan="2" style="width:348px;padding:4px 8px;text-align:center;color:#2A6FC9">C − B (PRIMARY)</th><th colspan="2" style="width:348px;padding:4px 8px;text-align:center;color:#5F6873">B − A</th><th colspan="2" style="width:348px;padding:4px 8px;text-align:center;color:#5F6873">D − B</th></tr>
<tr style="background:#EFECE4"><th style="width:76px;padding:4px 6px;border-bottom:1px solid #DAD6CB">A</th><th style="width:76px;padding:4px 6px;border-bottom:1px solid #DAD6CB">B</th><th style="width:76px;padding:4px 6px;border-bottom:1px solid #DAD6CB">C</th><th style="width:76px;padding:4px 6px;border-bottom:1px solid #DAD6CB">D</th><th style="width:174px;padding:4px 6px;border-bottom:3px solid #2A6FC9">Δ pp · d_z</th><th style="width:174px;padding:4px 6px;border-bottom:3px solid #2A6FC9">p · n≠0</th><th style="width:174px;padding:4px 6px;border-bottom:1px solid #DAD6CB">Δ pp · d_z</th><th style="width:174px;padding:4px 6px;border-bottom:1px solid #DAD6CB">p · n≠0</th><th style="width:174px;padding:4px 6px;border-bottom:1px solid #DAD6CB">Δ pp · d_z</th><th style="width:174px;padding:4px 6px;border-bottom:1px solid #DAD6CB">p · n≠0</th></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">mastodon · qwen3.8:27b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">mastodon · gemma4:26b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">keycloak · qwen3.8:27b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;color:#5F6873">n/a</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;color:#5F6873">no arm D</td><td style="padding:6px 6px;text-align:center;color:#5F6873">—</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">keycloak · gemma4:26b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;color:#5F6873">n/a</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;color:#5F6873">no arm D</td><td style="padding:6px 6px;text-align:center;color:#5F6873">—</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">bitwarden · qwen3.8:27b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td></tr>
<tr style="border-bottom:1px solid #DAD6CB"><td style="padding:6px 8px">bitwarden · gemma4:26b</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#14202B">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td><td style="padding:6px 6px;text-align:center;font-family:'IBM Plex Mono', 'Courier New', monospace;font-weight:500;color:#5F6873">[__] · [__]</td></tr>
</table>
<p style="font-size:24px;line-height:1.25;color:#4A5560"><b>D − B cost, four cells:</b> final-call prompt tokens [__] vs [__] · generation-stage seconds per story [__] vs [__]</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560">unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__]</p>
<p style="font-size:24px;line-height:1.25;color:#5F6873">p: two-sided Wilcoxon signed-rank (SciPy default, sign-test fallback) · n≠0 = non-zero pairs of 5 · floor 0.0625 · cost excludes precomputed retrieval, extraction and earlier attempts</p>
</div>
<p style="position:absolute;left:128px;bottom:64px;width:900px;font-size:24px;color:#5F6873">Georgopoulos · SecReqGen defence</p>
<p style="position:absolute;right:128px;bottom:64px;width:240px;font-size:24px;color:#5F6873;text-align:right">16 / 20</p>
<aside>This is the pre-specified reporting schema: six cells, three projects by two models, nothing pooled, with C minus B as the primary contrast and the exact five-story Wilcoxon floor at 0.0625. The runs execute under the protocol you just saw; no numbers are reported until the specified analysis is complete, and a non-significant C minus B will mean no added benefit detected at five stories, never equivalence. Until Study 2 reports, ΕΕ3 rests on the Mastodon probe.</aside>
```

---

### 10. `17 · human-review` ([human-review.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/human-review.html#L27-L49)) — Pair each floating `[__%]` slot with its category word and fix the `64px` typewriter `κ`
**Current HTML:**
```html
<p style="position:absolute;left:64px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-size:24px;line-height:1.3;color:#5F6873">rates reported per project; pooled bars only beside the stratified table</p>
<p style="font-size:24px;line-height:1.3;color:#5F6873">D: two projects (no Keycloak arm D), compared with A–C on those projects only</p>
</div>
</div>
<div style="width:600px;display:flex;flex-direction:column;gap:14px;background:#EFECE4;border-radius:16px;padding:28px 32px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;line-height:1.1;font-weight:500;color:#14202B">κ = [__]</p>
```
**Replacement HTML:**
```html
<p style="position:absolute;left:64px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-size:24px;line-height:1.3;color:#5F6873">rates reported per project; pooled bars only beside the stratified table</p>
<p style="font-size:24px;line-height:1.3;color:#5F6873">D: two projects (no Keycloak arm D), compared with A–C on those projects only</p>
</div>
</div>
<div style="width:600px;display:flex;flex-direction:column;gap:14px;background:#EFECE4;border-radius:16px;padding:28px 32px">
<div style="display:flex;gap:16px;align-items:baseline">
<p style="font-size:64px;line-height:1.1;font-weight:600;color:#14202B">κ =</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;line-height:1.1;font-weight:500;color:#14202B">[__]</p>
</div>
```

---

### 11. `06 · believed` ([believed.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/believed.html#L2-L15)) — Lock `<h2>` back onto the deck's vertical headline baseline and replace forbidden `%` widths in `<table>`
**Current HTML:**
```html
<div style="display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:40px">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#B0541C">II · 19 MAY, MORNING — BEFORE THE AUDIT</p>
<div style="width:880px;display:flex;gap:16px;align-items:flex-start">
<p style="font-size:24px;line-height:1.3;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="flex:1;font-size:24px;line-height:1.3;color:#5F6873">Pre-audit exhibit · keycloak × qwen3 · story 8, Session Management · 10 paired runs</p>
</div>
</div>
<h2 style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.1;color:#14202B">19 May, before the audit: the matrix looked significant</h2>
</div>
<div style="flex:1;display:flex;gap:48px;align-items:flex-start">
<table style="width:1000px;border-collapse:collapse;font-size:24px;line-height:1.3;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif">
<tr style="background:#EFECE4"><th style="width:10%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Run</th><th style="width:20%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Baseline F1</th><th style="width:18%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">RAG F1</th><th style="width:52%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">F1 match similarity of RAG’s first requirement (match ≥ 0.85)</th></tr>
```
**Replacement HTML:**
```html
<div style="display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#B0541C">II · 19 MAY, MORNING — BEFORE THE AUDIT</p>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:4px 16px;border-radius:999px;background:#EFECE4;border:1px solid #DAD6CB;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="font-size:24px;line-height:1.2;color:#5F6873">Pre-audit exhibit · keycloak × qwen3 · story 8</p>
</div>
</div>
<h2 style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.1;color:#14202B">19 May, before the audit: the matrix looked significant</h2>
</div>
<div style="flex:1;display:flex;gap:48px;align-items:flex-start">
<table style="width:1000px;border-collapse:collapse;font-size:24px;line-height:1.3;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif">
<tr style="background:#EFECE4"><th style="width:100px;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Run
# Visual, Layout & Examiner Review — SecReqGen MSc Defence Deck (30 Slides)

Reviewed artefacts: all 30 rendered 1920×1080 PNGs in [render/](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render), all 30 HTML sources in [slides/](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides) ordered per [deck.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/deck.json), visual rules in [design_system.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/design_system.md) and [slide_templates.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/slide_templates.md), narrative intent in [script_final.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/script_final.md), and renderer bounds checks in [report.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/report.json).

---

## Cross-Deck Rhythm, Consistency, Signature Moments & Speaker Alignment

1. **Five-act rhythm & dark-slide pacing:** The warm-paper (`#F6F4EE` / `#EFECE4`) forensic aesthetic, `24px` type floor, and three dark `#14202B` punctuation slides (`01 · cover`, `07 · reveal`, `20 · close`) establish strong academic authority from the back of a lecture hall. `07 · reveal` lands cleanly; `01 · cover` is marred by an empty `140×140` ghost border box in the top-right corner; `20 · close` cuts its `#3F82D4` rule off at `1400px` (`264px` narrower than the `1664px` grid and shorter than the text both above and below it) and crowds `y = 915` near the footer ceiling.
2. **Cross-deck consistency & renderer blind spots:** All 30 slides report `issues: []` in [report.json](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/report.json), yet visual inspection reveals:
   - **Editorial leakage & broken reading order:** `05 · comparison` prints `[author line: confirm with George]` directly on the slide; `B10 · b10-plan` ends Row 3 of its table with a dangling colon (`gated:`) whose `PENDING` continuation sits outside and below Row 5.
   - **Headline vertical jitter:** `<h2>` jumps downward by ~20px on `06 · believed` (where a 2-line exhibit subtitle wraps above `<h2>`) and ~10px on `16 · study2-results` (inline `PENDING` chip in the eyebrow row), breaking fade continuity.
   - **Single-edge border + `border-radius` crescent hooks:** Combining `border-left:4px solid` or `border-top:6px solid` with `border-radius:12px/16px` tapers thick strokes into curved corner crescents (`09`, `13`, `14`, `15`). On `14 · probe`, `background:#F6F4EE; border-left:4px solid #2A6FC9; border-radius:16px` with no other border on `#F6F4EE` paper renders as a giant floating curved blue parenthesis `(`.
   - **Chip, symbol & format-rule drift:** `13 · regimes` invents an undocumented `HYPOTHESIS` chip using `CAVEAT`'s `#B0541C` styling; `B8` puts an `#EFECE4` `SUPERSEDED` pill on an `#EFECE4` card so the pill shape vanishes; Bonferroni survivors use `◯` + unlabelled `3px` dark outline on `11` vs `★` on `B1`; eight slides (`06`, `10`, `16`, `19`, `B3`, `B4`, `B6`, `B10`) violate [slide_templates.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/slide_templates.md#L3) by using `%` widths on `<th>`.
3. **Signature moments (`06–07`, `11`, `14`, `16–17`) & `<aside>` alignment:**
   - **`06–07` ([believed.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/believed.png) → [reveal.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/reveal.png)):** Excellent staging—ten identical 16-decimal floats (`0.8730224370956421`) in `#B0541C` mono set up the dark reveal (`41` and `1,278 / 1,278`). Fix `06`'s top-right wrap so `<h2>` stays locked across the fade.
   - **`11` ([f1-grid.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/f1-grid.png)):** Honest disclosure, and `#14202B`-on-`#D9692A` vs `#FFFFFF`-on-`#2A6FC9` obeys the palette. However, while the speaker spends the first 15 s of `<aside>` establishing `0 / 20 per-story (primary)`, 70% of the visual field shouts 8 bright per-run sensitivity cells; `0 / 20` sits at `24px`, `◯` vanishes at projection distance, and the `3px` black border is unlabelled.
   - **`14` ([probe.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/probe.png)):** Strong intellectual framing (`identifier use, not correctness`), spoiled visually by the floating blue `(` parenthesis, empty bottom stretch on Panels 2–3, and a `4px` grey bar drawn for `0.0` (`qwen3` baseline) that looks nearly identical to `0.2` (`5px`).
   - **`16–17` ([study2-results.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2-results.png), [human-review.png](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/human-review.png)):** Honest pending disclosures, but neither reads in 3 seconds. `16` projects 44 dashed `[__]` cells across 11 crowded columns, duplicates `PENDING`, and keeps an un-speakable `[__]` mad-libs `<aside>` instead of the 25 s pending script in [script_final.md](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/script_final.md#L19). `17` floats 12 identical `[__%]` strings detached from their colour legend alongside a `64px` typewriter `κ` in `IBM Plex Mono`.
   - **Speaker/eye divergences elsewhere:** `05` has no visual cue for its 25 s spoken AI-authorship closing; `02` omits `@uid@domain` in speech while displaying it prominently; `B1`–`B10` store third-person Q&A routing notes in `<aside>` rather than first-person spoken prose.

---

## (a) Per-Slide Verdicts (All 30 Slides)

| # | Slide | Verdict | Specific Defect (or Why OK) |
|---|---|---|---|
| **01** | [cover.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cover.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/cover.png)) | **FIX** | Empty `140×140` `#DAD6CB` rounded box in top-right reads like a broken missing-image icon; `[defence date]` unfilled. |
| **02** | [two-kinds.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/two-kinds.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/two-kinds.png)) | **OK** | Clear 3-second contrast between generic concerns (`#EFECE4`) and Mastodon config tokens (`2px solid #2A6FC9`). Minor: `<aside>` skips `@uid@domain`. |
| **03** | [questions.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/questions.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/questions.png)) | **FIX** | `justify-content:space-between` leaves a ~130px dead beige void between `ΕΕ3` and the bottom summary bar; `ΕΕ3` lacks a closing `border-bottom` hairline. |
| **04** | [pipeline.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/pipeline.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/pipeline.png)) | **FIX** | `Generation` card is ~40% empty at bottom while `Retrieval` and `Evaluation` pack 9–10 lines at `gap:2px`, pulling eyes into micro-details during speech. |
| **05** | [comparison.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/comparison.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/comparison.png)) | **FIX** | **P0:** Line 75 leaks `[author line: confirm with George]` onto the slide; 6 cramped horizontal bands; inline `Doc files` bars lack a shared x-origin; no visual anchor for the 25 s spoken AI-authorship statement. |
| **06** | [believed.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/believed.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/believed.png)) | **FIX** | Top-right `width:880px` block wraps to 2 lines above `<h2>`, pushing `<h2>` ~20px below the deck's headline grid; `<th>` uses forbidden `%` widths. |
| **07** | [reveal.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/reveal.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/reveal.png)) | **OK** | Strongest slide in the deck: `44px` `#D4753A` fallback string and `168px` `41` / `1,278 / 1,278` heroes read in under 2 seconds from the back row. |
| **08** | [cause.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cause.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/cause.png)) | **FIX** | `#EFECE4` band (`0.48–0.62`, `x=256..424`) leaves the `0.451` dot (`cx=221`) outside the band while `Keycloak validation retrievals, 8 / 8 stories` (`left:176px`) hovers over `0.451`, conflating the 3 reproducer hits with the 8-story band. |
| **09** | [lesson.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/lesson.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/lesson.png)) | **FIX** | `VALID — FAILED` card combines `border-left:4px solid #D9692A` with `border-radius:16px`, creating tapered orange crescent hooks at the left corners. |
| **10** | [instruments.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/instruments.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/instruments.png)) | **FIX** | Table headers use forbidden `%` widths (`24%`, `32%`, `28%`, `16%`); Row 5 `[__]` box mimics the `2px dashed #5F6873` border of the adjacent `PENDING` chip. |
| **11** | [f1-grid.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/f1-grid.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/f1-grid.png)) | **FIX** | Hairline `◯` Bonferroni symbol is nearly invisible at distance and clashes with `B1`'s `★`; `3px` black cell `outline` is omitted from the legend; `0 / 20` primary result (`24px`) is visually overpowered by the 8 coloured sensitivity cells. |
| **12** | [phrasing.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/phrasing.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/phrasing.png)) | **OK** | Clean left/right split pairing PKCE (`0.806`) and Mastodon (`0.84`/`0.82`) `PARTIAL` specimens with the matcher's `≥ 0.85` / `0.70–0.85` / `< 0.70` rules. |
| **13** | [regimes.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/regimes.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/regimes.png)) | **FIX** | ~140px dead vertical void in right column; `border-left:4px` crescent hooks; faint `2px` `#DAD6CB` connectors lack arrowheads; undocumented `HYPOTHESIS` chip hijacks `CAVEAT` styling. |
| **14** | [probe.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/probe.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/probe.png)) | **FIX** | Panel 3 (`border-left:4px solid #2A6FC9; border-radius:16px` on `#F6F4EE` paper) renders a giant floating blue parenthesis `(`; `align-items:stretch` leaves empty bottom boxes on Panels 2–3; `0.0` draws a false `width="4"` bar next to `0.2`'s `width="5"`. |
| **15** | [study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2.png)) | **FIX** | Flat `2px` blue line under B & C (`left:420px`) is visually disconnected from `PRIMARY: C − B` (`left:0px` under Card A); `border-top:6px` creates curved corner crescents. |
| **16** | [study2-results.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2-results.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/study2-results.png)) | **FIX** | 11-column wall of 44 dashed `[__]` cells; repeated headers (`C−B PRIMARY` ×2, `B−A` ×2, `D−B` ×2); forbidden `%` widths; duplicate `PENDING` pill; `<aside>` holds an un-speakable `[__]` template instead of the 25 s pending script. |
| **17** | [human-review.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/human-review.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/human-review.png)) | **FIX** | 4×3 grid of bare `[__%]` strings detached from legend swatches; `κ = [__]` in `64px` `IBM Plex Mono` renders a serifed typewriter `κ` clashing with sans `κ` below. |
| **18** | [answers.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/answers.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/answers.png)) | **FIX** | `ΕΕ1` and `ΕΕ3` carry `16×16` strength dots (`#8F8B80`, `#2A6FC9`) while `ΕΕ2` omits its `#D9692A` dot; `ΕΕ2`'s dashed placeholder stretches full card width. |
| **19** | [ledger.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/ledger.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/ledger.png)) | **FIX** | Forbidden `%` widths on `<th>`; inline code identifiers (`threat_mappings`, `hallucination_rate`) set in sans-serif instead of monospace `<p>` blocks; raw uppercase `PARTIAL` beside `PENDING` chip in Row 2. |
| **20** | [close.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/close.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/close.png)) | **FIX** | `#3F82D4` divider (`width:1400px`) stops `264px` short of the `1664px` content width; `52px` closing statement reaches `y = 915` (`5px` from footer ceiling). |
| **B1** | [b1-f1-table.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b1-f1-table.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b1-f1-table.png)) | **FIX** | `border:2px solid #14202B; padding:0 4px` on `width:216px` `<p>`s adds `+12px`, shifting `lower ★` and `higher ★` right out of column alignment; `0px` vertical row padding causes border collisions. |
| **B2** | [b2-cases.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b2-cases.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b2-cases.png)) | **OK** | Dense Q&A reference slide, but all three `528px` cards align cleanly and keep clear typographic hierarchy. |
| **B3** | [b3-audit.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b3-audit.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b3-audit.png)) | **FIX** | Active `0.4` threshold drawn dashed (contradicting solid `0.4` on `08 · cause`); dots `0.532` and `0.544 ×2` touch and lack leader ticks; bottom-right `<table>` uses `%` widths. |
| **B4** | [b4-ablation.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b4-ablation.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b4-ablation.png)) | **FIX** | Left 10-row table has `padding:0 8px` and zero horizontal row hairlines across `860px`; `<th>` uses forbidden `%` widths (`52%`, `12%`, `18%`, `18%`). |
| **B5** | [b5-judges.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b5-judges.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b5-judges.png)) | **FIX** | 20-row dumbbell plot (`8px`/row) has no horizontal separators between the 5 projects; on all 5 tied `1.00` rows (`cx=770`), the blue dot completely covers the grey baseline dot. |
| **B6** | [b6-stats.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b6-stats.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b6-stats.png)) | **FIX** | Clear layout, but both `<table>` header rows use forbidden `%` widths (`28%`/`36%`/`36%` and `22%`/`30%`/`48%`) instead of `px`. |
| **B7** | [b7-threat.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b7-threat.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b7-threat.png)) | **FIX** | File paths (`schemas.py:86-100`, `generator.py:340-345`) sit inline in sans-serif instead of mono `<p>` blocks; `[Demo slot]` uses `#EFECE4` fill inside an `#EFECE4` card. |
| **B8** | [b8-pilot.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b8-pilot.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b8-pilot.png)) | **FIX** | `SUPERSEDED` pill (`background:#EFECE4`) vanishes into the `#EFECE4` left card; `width:150px` (`leaked:`) and `width:270px` (`replaced, fictitious:`) create `65–80px` dead gaps. |
| **B9** | [b9-study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b9-study2.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b9-study2.png)) | **FIX** | Card 3's dashed-underline `<p>` slots (`[control: run / not run]`, `[frozen on __, by the defence]`) stretch full card width across empty space instead of `align-self:flex-start`. |
| **B10** | [b10-plan.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b10-plan.html) ([PNG](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/render/b10-plan.png)) | **FIX** | **P0:** Row 3 ends with dangling `Keycloak, Bitwarden gated:` while its `PENDING [reviewed before freezing...]` badge sits outside the table after Row 5; `<th>` uses `%` widths. |

---

## (b) 15 Highest-Value Source Fixes

All replacement fragments strictly obey the deck format rules (`1920×1080`, inline styles only, allowed tags only, no `class`/`margin`/`z-index`/`em`/`rem`/`%`/`var()`, no `<text>` in `<svg>`, colour-only `<span>`, text `≥ 24px`, `≤ 200` elements).

### 1. `05 · comparison` ([comparison.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/comparison.html#L75-L80)) — Remove leaked `[author line: confirm with George]` and add on-slide anchor for spoken AI authorship
**Current:**
```html
<p style="font-size:24px;line-height:1.25;color:#4A5560">40 stories · 3–4 ground-truth requirements per story, curated from each project’s documentation [author line: confirm with George] · N = 10 repeats per cell (one project × one model); repeats are not new cases</p>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #14202B;color:#14202B">Deviation</p>
<p style="flex:1;font-size:24px;line-height:1.25;color:#5F6873">Registered: Juice Shop + synthetic stories. Used: five real projects, their documentation and source, because ΕΕ2 and ΕΕ3 ask about a project’s own knowledge.</p>
</div>
```
**Replacement:**
```html
<div style="display:flex;flex-wrap:wrap;gap:8px 12px;align-items:baseline">
<p style="font-size:24px;line-height:1.25;color:#4A5560">40 stories · 3–4 ground-truth requirements per story, curated from each project’s documentation</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#5F6873;border-bottom:2px dashed #5F6873">[curated by: __]</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560">· N = 10 repeats per cell (one project × one model); repeats are not new cases</p>
</div>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #14202B;color:#14202B">Deviation</p>
<p style="flex:1;font-size:24px;line-height:1.25;color:#5F6873">Registered: Juice Shop + synthetic stories. Used: five real projects, their documentation and source, because ΕΕ2 and ΕΕ3 ask about a project’s own knowledge.</p>
</div>
<p style="font-size:24px;line-height:1.25;color:#5F6873;border-top:1px solid #DAD6CB;padding-top:8px">Authorship: code, lab notebook, qualitative reads and draft stories with Claude under my direction; every study decision and retraction mine.</p>
```

### 2. `B10 · b10-plan` ([b10-plan.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b10-plan.html#L7-L19)) — Reunite Row 3's dangling `gated:` colon with its orphaned `PENDING` badge inside the table and replace `%` widths with `px`
**Current:**
```html
<table style="width:1664px;font-size:24px;line-height:1.35;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th style="width:28%;text-align:left;padding:2px 8px;font-weight:600">Artefact</th><th style="width:32%;text-align:left;padding:2px 8px;font-weight:600">Produced by</th><th style="width:40%;text-align:left;padding:2px 8px;font-weight:600">Verified by</th></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Code, tests, notebook, reads</td><td style="padding:2px 8px;color:#4A5560">Claude, under my direction</td><td style="padding:2px 8px;color:#4A5560">me; tests pin contracts; reads uncalibrated</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Audit diagnosis, reproducer</td><td style="padding:2px 8px;color:#4A5560">with the assistant, 19 May</td><td style="padding:2px 8px;color:#4A5560">my decisions: threshold fix, six retractions</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">15 stories and fact sheets</td><td style="padding:2px 8px;color:#4A5560">drafted with the assistant</td><td style="padding:2px 8px;color:#4A5560">approved by me; Keycloak, Bitwarden gated:</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">October pilot review</td><td style="padding:2px 8px;color:#4A5560">three AI systems, commissioned by me</td><td style="padding:2px 8px;color:#4A5560">defect verified by me; retraction my decision</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:2px 8px">Design, stop rules, thesis text</td><td style="padding:2px 8px;color:#4A5560">me</td><td style="padding:2px 8px;color:#4A5560">the notebook records which is which</td></tr>
</table>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[reviewed before freezing, by the defence]</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[AI-use declaration filed per the university rule: confirm before the defence]</p>
</div>
```
**Replacement:**
```html
<table style="width:1664px;font-size:24px;line-height:1.35;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;border-collapse:collapse">
<tr style="background:#EFECE4"><th style="width:430px;text-align:left;padding:4px 8px;font-weight:600">Artefact</th><th style="width:484px;text-align:left;padding:4px 8px;font-weight:600">Produced by</th><th style="width:750px;text-align:left;padding:4px 8px;font-weight:600">Verified by</th></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Code, tests, notebook, reads</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">Claude, under my direction</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">me; tests pin contracts; reads uncalibrated</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Audit diagnosis, reproducer</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">with the assistant, 19 May</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">my decisions: threshold fix, six retractions</td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">15 stories and fact sheets</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">drafted with the assistant</td><td style="padding:4px 8px;vertical-align:top"><div style="display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center"><p style="font-size:24px;line-height:1.35;color:#4A5560">approved by me; Keycloak, Bitwarden gated:</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:4px 14px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[reviewed before freezing]</p></div></td></tr>
<tr style="border-top:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">October pilot review</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">three AI systems, commissioned by me</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">defect verified by me; retraction my decision</td></tr>
<tr style="border-top:1px solid #DAD6CB;border-bottom:1px solid #DAD6CB"><td style="padding:4px 8px;vertical-align:top">Design, stop rules, thesis text</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">me</td><td style="padding:4px 8px;vertical-align:top;color:#4A5560">the notebook records which is which</td></tr>
</table>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#4A5560;border-bottom:2px dashed #5F6873">[AI-use declaration filed per the university rule: confirm before the defence]</p>
</div>
```

### 3. `01 · cover` ([cover.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cover.html#L1-L3)) — Remove the empty `140×140` ghost box floating in the top-right corner
**Current:**
```html
<section id="cover" data-transition="fade" style="background:#14202B;color:#F6F4EE;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div style="position:absolute;right:128px;top:128px;width:140px;height:140px;border:1px solid #DAD6CB;border-radius:16px"></div>
<div style="display:flex;flex-direction:column;gap:24px;max-width:1380px">
```
**Replacement:**
```html
<section id="cover" data-transition="fade" style="background:#14202B;color:#F6F4EE;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:center;gap:40px">
<div style="display:flex;flex-direction:column;gap:24px;max-width:1480px">
```

### 4. `14 · probe` ([probe.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/probe.html#L43-L58)) — Eliminate the floating curved blue `(` parenthesis on Panel 3 and stop empty bottom stretching on Panels 2 & 3
**Current:**
```html
<div style="width:280px;display:flex;flex-direction:column;gap:16px;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:16px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">no documentation</p>
<div style="display:flex;gap:24px;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
</div>
</div>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">run_001 specimen</p>
</div>
<div style="width:952px;display:flex;flex-direction:column;gap:12px;background:#F6F4EE;border-left:4px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">with documentation</p>
```
**Replacement:**
```html
<div style="width:280px;align-self:flex-start;display:flex;flex-direction:column;gap:16px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">no documentation</p>
<div style="display:flex;gap:24px;align-items:flex-end">
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;font-weight:500;line-height:1;color:#14202B">0</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">qwen3.6</p>
</div>
</div>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;line-height:1.35;color:#5F6873">run_001 specimen</p>
</div>
<div style="width:952px;align-self:flex-start;display:flex;flex-direction:column;gap:14px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">with documentation · run_001 specimen</p>
```

### 5. `11 · f1-grid` ([f1-grid.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/f1-grid.html#L27-L50)) — Unify Bonferroni marker to `★` (matching `B1`), decode the `3px` dark outline, and promote `0 / 20 per-story` to `32px` bold
**Current:**
```html
<div style="height:68px;background:#D9692A;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−2.36</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower ◯</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.48</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.06</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.27</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">gitlab</p>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.53</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.70</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+3.55</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ◯</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.61</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">mattermost</p>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.50</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ◯</p></div>
<div style="height:68px;background:#2A6FC9;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.44</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.08</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.24</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
</div>
</div>
<div style="width:472px;display:flex;flex-direction:column;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:12px;padding:16px 24px">
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;padding-bottom:8px">Significant F1 tests</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>0 / 20</b> per-story (primary; 8 stories)</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>8 / 20</b> per-run, unadjusted · sensitivity only: repeats are not independent cases</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>3</b> under Bonferroni 0.0025 ◯: bitwarden × qwen3 · gitlab × gemma4 · mattermost × qwen3</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0">cell means 0.000 – 0.150<br>Δ means in B1</p>
<p style="font-size:24px;line-height:1.25;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:8px 0 0 0">the instrument registered for ΕΕ1, run as registered</p>
</div>
```
**Replacement:**
```html
<div style="height:68px;background:#D9692A;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−2.36</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower ★</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.48</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.06</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.27</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">gitlab</p>
<div style="height:68px;background:#D9692A;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#14202B">−1.53</p><p style="font-size:24px;line-height:1.1;color:#14202B">RAG lower</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">+0.70</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+3.55</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ★</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.61</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<p style="font-size:24px;line-height:1.3;font-weight:600;color:#14202B;display:flex;align-items:center">mattermost</p>
<div style="height:68px;background:#2A6FC9;outline:3px solid #14202B;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.50</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher ★</p></div>
<div style="height:68px;background:#2A6FC9;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#FFFFFF">+1.44</p><p style="font-size:24px;line-height:1.1;color:#FFFFFF">RAG higher</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.08</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
<div style="height:68px;background:#EFECE4;border-radius:12px;padding:0 10px;display:flex;flex-direction:column;justify-content:center;align-items:center"><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:32px;line-height:1.1;font-weight:500;color:#5F6873">−0.24</p><p style="font-size:24px;line-height:1.1;color:#5F6873">not significant</p></div>
</div>
</div>
<div style="width:472px;display:flex;flex-direction:column;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:20px 24px">
<p style="font-size:24px;line-height:1.25;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding-bottom:8px">Significant F1 tests</p>
<p style="font-size:32px;line-height:1.2;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:10px 0 4px 0">0 / 20 per-story</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;padding-bottom:8px">primary test (8 stories per cell)</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>8 / 20</b> per-run, unadjusted · sensitivity only: repeats are not independent cases</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0"><b>3</b> under Bonferroni 0.0025 (★ + dark border): bitwarden × qwen3 · gitlab × gemma4 · mattermost × qwen3</p>
<p style="font-size:24px;line-height:1.25;color:#4A5560;border-top:1px solid #DAD6CB;padding:8px 0">cell means 0.000 – 0.150 · Δ means in B1</p>
<p style="font-size:24px;line-height:1.25;font-weight:600;color:#14202B;border-top:1px solid #DAD6CB;padding:8px 0 0 0">the instrument registered for ΕΕ1, run as registered</p>
</div>
```

### 6. `B1 · b1-f1-table` ([b1-f1-table.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b1-f1-table.html#L22-L36)) — Fix the `+12px` horizontal column-shift bug on all three boxed Bonferroni rows and prevent row border collisions
**Current:**
```html
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.101</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.027</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.400 / 0.625</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">−2.36 / 0.00195</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower ★</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.005</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.036</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.546 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.48 / 0.125</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.104</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.048</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.330 / 0.8125</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.06 / 0.0098</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.150</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.088</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.319 / 0.578</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.27 / 0.0039</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
</div>
<div style="width:824px;display:flex;flex-direction:column;gap:16px">
<div style="display:flex;flex-direction:column">
<div style="display:flex;gap:4px;padding:0 6px;background:#EFECE4;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Model</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Base</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">RAG</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-story d_z/p</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-run d_z/p</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">verdict</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">GitLab</p>
<div style="display:flex;gap:4px;padding:0 6px;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.024</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.336 / 0.75</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.526 / 0.004</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.022</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.053</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.348 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.696 / 0.07</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:0 6px;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.000</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.067</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.530 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+3.553 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">higher ★</p></div>
<div style="display:flex;gap:4px;padding:0 6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.035</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.285 / 0.62</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.611 / 0.06</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">Mattermost</p>
<div style="display:flex;gap:4px;padding:0 6px;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.021</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.070</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.720 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+1.502 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">higher ★</p></div>
```
**Replacement:**
```html
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.101</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.027</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.400 / 0.625</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">−2.36 / 0.00195</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">lower ★</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.005</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.036</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.546 / 0.25</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.48 / 0.125</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.104</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.048</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.330 / 0.8125</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.06 / 0.0098</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.150</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.088</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.319 / 0.578</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.27 / 0.0039</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
</div>
<div style="width:824px;display:flex;flex-direction:column;gap:14px">
<div style="display:flex;flex-direction:column;gap:2px">
<div style="display:flex;gap:4px;padding:2px 6px;background:#EFECE4;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Model</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">Base</p><p style="width:72px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">RAG</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-story d_z/p</p><p style="width:216px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">per-run d_z/p</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">verdict</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">GitLab</p>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#F6DCCB;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.024</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−0.336 / 0.75</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">−1.526 / 0.004</p><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">lower</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">qwen3.6</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.022</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.053</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.348 / 0.50</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">+0.696 / 0.07</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">gemma4</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.000</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.067</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.530 / 0.50</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+3.553 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">higher ★</p></div>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center"><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">mistral</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.059</p><p style="width:72px;font-size:24px;line-height:1.2;color:#4A5560">0.035</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.285 / 0.62</p><p style="width:216px;font-size:24px;line-height:1.2;color:#4A5560">−0.611 / 0.06</p><p style="width:104px;font-size:24px;line-height:1.2;color:#4A5560">—</p></div>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873;padding:6px 6px 0 6px">Mattermost</p>
<div style="display:flex;gap:4px;padding:2px 6px;align-items:center;background:#D6E3F5;border-radius:6px"><p style="width:104px;font-size:24px;line-height:1.2;color:#14202B">qwen3</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.021</p><p style="width:72px;font-size:24px;line-height:1.2;color:#14202B">0.070</p><p style="width:216px;font-size:24px;line-height:1.2;color:#14202B">+0.720 / 0.25</p><p style="width:204px;font-size:24px;line-height:1.2;color:#14202B;border:2px solid #14202B;border-radius:8px;padding:0 4px">+1.502 / 0.002</p><p style="width:104px;font-size:24px;line-height:1.2;font-weight:600;color:#14202B">higher ★</p></div>
```

### 7. `13 · regimes` ([regimes.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/regimes.html#L15-L47)) — Close the 140px dead void, eliminate crescent border hooks, add arrowheads, and replace the undocumented `HYPOTHESIS` chip with `Caveat`
**Current:**
```html
<div style="width:656px;display:flex;flex-direction:column;justify-content:space-between;gap:40px">
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:1px solid #DAD6CB;border-left:4px solid #8F8B80;border-radius:12px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">generic mechanism</p>
</div>
<div style="width:48px;display:flex;align-items:center">
<div style="width:48px;height:2px;background:#DAD6CB"></div>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:12px;padding:20px">
<p style="font-size:24px;line-height:1.35;color:#4A5560">the baseline is already relevant; documentation adds little F1 or the judge can measure</p>
</div>
</div>
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:1px solid #DAD6CB;border-left:4px solid #2A6FC9;border-radius:12px;padding:20px 16px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">project configuration</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">setting names, endpoints, internal classes</p>
</div>
<div style="width:48px;display:flex;align-items:center">
<div style="width:48px;height:2px;background:#DAD6CB"></div>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:12px;padding:20px">
<p style="font-size:24px;line-height:1.35;color:#14202B">documentation is where they are written down</p>
</div>
</div>
</div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">a prediction — tested by the probe (next) and by Study 2</p>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;justify-content:flex-end">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #B0541C;color:#B0541C">Hypothesis</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">training-data overlap: plausible, not established</p>
</div>
</div>
```
**Replacement:**
```html
<div style="width:656px;display:flex;flex-direction:column;justify-content:center;gap:28px">
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#5F6873">generic mechanism</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">OWASP-style controls</p>
</div>
<div style="width:48px;display:flex;align-items:center;justify-content:center">
<svg width="48" height="24" viewBox="0 0 48 24" aria-label="arrow"><line x1="0" y1="12" x2="36" y2="12" stroke="#8F8B80" stroke-width="2"/><polygon points="34,5 48,12 34,19" fill="#8F8B80"/></svg>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;line-height:1.35;color:#4A5560">the baseline is already relevant; documentation adds little F1 or the judge can measure</p>
</div>
</div>
<div style="display:flex;align-items:stretch">
<div style="width:288px;display:flex;flex-direction:column;justify-content:center;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;line-height:1.35;color:#2A6FC9">project configuration</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">setting names, endpoints, internal classes</p>
</div>
<div style="width:48px;display:flex;align-items:center;justify-content:center">
<svg width="48" height="24" viewBox="0 0 48 24" aria-label="arrow"><line x1="0" y1="12" x2="36" y2="12" stroke="#2A6FC9" stroke-width="2"/><polygon points="34,5 48,12 34,19" fill="#2A6FC9"/></svg>
</div>
<div style="width:320px;display:flex;flex-direction:column;justify-content:center;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:24px 20px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">documentation is where they are written down</p>
</div>
</div>
</div>
</div>
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#14202B">a prediction — tested by the probe (next) and by Study 2</p>
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap;justify-content:flex-end">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #B0541C;color:#B0541C">Caveat</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">hypothesis — training-data overlap: plausible, not established</p>
</div>
</div>
```

### 8. `15 · study2` ([study2.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2.html#L7-L36)) — Tie `PRIMARY: C − B` directly under arms B & C with an SVG bracket and remove `border-top` crescent caps
**Current:**
```html
<div style="display:flex;gap:16px;align-items:stretch">
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #8F8B80;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">A</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">no project documents</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no documentation</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">B</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">cached, identical passages (documentation + code, ≤ 8)</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">C</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">B + extracted token list + the instruction to cite it</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border-top:6px solid #2A6FC9;border-radius:16px;padding:20px 20px">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">D</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">whole corpus in context where it fits 98,304 tokens</p>
</div>
</div>
<div style="display:flex;flex-direction:column;gap:6px">
<div style="display:flex">
<div style="width:420px;height:2px"></div>
<div style="width:824px;height:2px;background:#2A6FC9"></div>
</div>
<div style="display:flex;gap:24px;align-items:baseline">
<p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">PRIMARY: C − B</p>
<p style="font-size:24px;line-height:1.35;color:#4A5560">evaluates the extract-and-cite package with passages fixed</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">Secondary: B − A · D − B (no Keycloak D)</p>
</div>
</div>
```
**Replacement:**
```html
<div style="display:flex;gap:16px;align-items:stretch">
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border:1px solid #DAD6CB;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">A</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#5F6873">Baseline</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">no project documents</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">no documentation</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">B</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Documented</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">cached, identical passages (documentation + code, ≤ 8)</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#F6F4EE;border:2px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">C</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Extract + cite</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">B + extracted token list + the instruction to cite it</p>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:8px;background:#EFECE4;border:1px solid #2A6FC9;border-radius:16px;padding:20px">
<div style="display:flex;justify-content:space-between;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#14202B">D</p><p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;color:#2A6FC9">Full corpus</p></div>
<p style="font-size:24px;line-height:1.35;color:#14202B">whole corpus in context where it fits 98,304 tokens</p>
</div>
</div>
<div style="display:flex;flex-direction:column;gap:6px">
<svg width="1664" height="22" viewBox="0 0 1664 22" style="display:block" aria-label="Primary contrast bracket joining arm B and arm C"><line x1="420" y1="2" x2="420" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="1244" y1="2" x2="1244" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="420" y1="12" x2="1244" y2="12" stroke="#2A6FC9" stroke-width="2"/><line x1="832" y1="12" x2="832" y2="22" stroke="#2A6FC9" stroke-width="2"/></svg>
<div style="display:flex;align-items:baseline">
<p style="width:420px;font-size:24px;line-height:1.35;color:#5F6873">Secondary: B − A</p>
<div style="width:824px;display:flex;gap:16px;align-items:baseline"><p style="font-size:32px;font-weight:600;line-height:1.2;color:#2A6FC9">PRIMARY: C − B</p><p style="font-size:24px;line-height:1.35;color:#14202B">extract-and-cite with passages fixed</p></div>
<p style="width:420px;font-size:24px;line-height:1.35;color:#5F6873;text-align:right">Secondary: D − B (no Keycloak D)</p>
</div>
</div>
```

### 9. `16 · study2-results` ([study2-results.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2-results.html#L24-L32)) — Drop the duplicate `Pending` badge and replace the un-speakable `[__]` `<aside>` with the pending delivery script
**Current:**
```html
<div style="display:flex;justify-content:space-between;align-items:center;gap:24px">
<p style="font-size:24px;line-height:1.25;color:#4A5560">unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__]</p>
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p>
</div>
<p style="font-size:24px;line-height:1.25;color:#5F6873">p: two-sided Wilcoxon signed-rank (SciPy default, sign-test fallback) · n≠0 = non-zero pairs of 5 · floor 0.0625 · cost excludes precomputed retrieval, extraction and earlier attempts</p>
</div>
<p style="position:absolute;left:128px;bottom:64px;width:900px;font-size:24px;color:#5F6873">Georgopoulos · SecReqGen defence</p>
<p style="position:absolute;right:128px;bottom:64px;width:240px;font-size:24px;color:#5F6873;text-align:right">16 / 20</p>
<aside>Six cells, three projects by two models, nothing pooled; each cell has its own estimate, d-z, p and count of non-zero pairs. With passages fixed, C minus B moved the share of citing requirements by [__] to [__] points across the six cells, in the same direction in [__] of six; so the extract-and-cite package [added / did not add] a benefit detectable at five stories. B minus A: documentation [raised / did not raise] the share in [__] of six cells, by [__] to [__] points. D minus B, in the four cells with an arm D: [__] points, at [__] times the final-call prompt tokens and [__] times the generation seconds per story. The protocol forbids tuning after the first full run; any deviation is logged with its date. A C minus B not detected here means no added benefit established under this design, not that the arms are equivalent.</aside>
```
**Replacement:**
```html
<p style="font-size:24px;line-height:1.25;color:#4A5560">unsupported identifiers per arm: B [__] · C [__] · D [__] · errored records [__] · successful runs [__] of [__]</p>
<p style="font-size:24px;line-height:1.25;color:#5F6873">p: two-sided Wilcoxon signed-rank (SciPy default, sign-test fallback) · n≠0 = non-zero pairs of 5 · floor 0.0625 · cost excludes precomputed retrieval, extraction and earlier attempts</p>
</div>
<p style="position:absolute;left:128px;bottom:64px;width:900px;font-size:24px;color:#5F6873">Georgopoulos · SecReqGen defence</p>
<p style="position:absolute;right:128px;bottom:64px;width:240px;font-size:24px;color:#5F6873;text-align:right">16 / 20</p>
<aside>This is the pre-specified reporting schema: six cells, three projects by two models, nothing pooled, with C minus B primary and the five-story Wilcoxon floor at 0.0625. The runs execute under the protocol you just saw; results are not reported until the specified analysis is available, and a non-significant C minus B means no added benefit detected at five stories, never equivalence. Until Study 2 reports, ΕΕ3 rests on the Mastodon probe.</aside>
```

### 10. `17 · human-review` ([human-review.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/human-review.html#L27-L47)) — Label each of the 12 floating `[__%]` slots with its category word and fix the `64px` typewriter `κ`
**Current:**
```html
<p style="position:absolute;left:64px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:108px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:168px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:228px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:64px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:382px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
<p style="position:absolute;left:700px;top:288px;width:120px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#14202B;text-decoration:underline dashed #5F6873">[__%]</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-size:24px;line-height:1.3;color:#5F6873">rates reported per project; pooled bars only beside the stratified table</p>
<p style="font-size:24px;line-height:1.3;color:#5F6873">D: two projects (no Keycloak arm D), compared with A–C on those projects only</p>
</div>
</div>
<div style="width:600px;display:flex;flex-direction:column;gap:14px;background:#EFECE4;border-radius:16px;padding:28px 32px">
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;line-height:1.1;font-weight:500;color:#14202B">κ = [__]</p>
```
**Replacement:**
```html
<p style="position:absolute;left:64px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:108px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:168px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:228px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
<p style="position:absolute;left:64px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#2A6FC9">specific [__%]</p>
<p style="position:absolute;left:382px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#5F6873">generic [__%]</p>
<p style="position:absolute;left:700px;top:288px;width:260px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.2;font-weight:500;color:#B0541C">wrong [__%]</p>
</div>
<div style="display:flex;flex-direction:column;gap:4px">
<p style="font-size:24px;line-height:1.3;color:#5F6873">rates reported per project; pooled bars only beside the stratified table</p>
<p style="font-size:24px;line-height:1.3;color:#5F6873">D: two projects (no Keycloak arm D), compared with A–C on those projects only</p>
</div>
</div>
<div style="width:600px;display:flex;flex-direction:column;gap:14px;background:#EFECE4;border-radius:16px;padding:28px 32px">
<div style="display:flex;gap:16px;align-items:baseline"><p style="font-size:64px;line-height:1.1;font-weight:600;color:#14202B">κ =</p><p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:64px;line-height:1.1;font-weight:500;color:#14202B">[__]</p></div>
```

### 11. `06 · believed` ([believed.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/believed.html#L2-L14)) — Lock `<h2>` onto the deck's vertical headline baseline and replace forbidden `%` widths on `<th>`
**Current:**
```html
<div style="display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:flex-start;gap:40px">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#B0541C">II · 19 MAY, MORNING — BEFORE THE AUDIT</p>
<div style="width:880px;display:flex;gap:16px;align-items:flex-start">
<p style="font-size:24px;line-height:1.3;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="flex:1;font-size:24px;line-height:1.3;color:#5F6873">Pre-audit exhibit · keycloak × qwen3 · story 8, Session Management · 10 paired runs</p>
</div>
</div>
<h2 style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.1;color:#14202B">19 May, before the audit: the matrix looked significant</h2>
</div>
<div style="flex:1;display:flex;gap:48px;align-items:flex-start">
<table style="width:1000px;border-collapse:collapse;font-size:24px;line-height:1.3;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif">
<tr style="background:#EFECE4"><th style="width:10%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Run</th><th style="width:20%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Baseline F1</th><th style="width:18%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">RAG F1</th><th style="width:52%;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">F1 match similarity of RAG’s first requirement (match ≥ 0.85)</th></tr>
```
**Replacement:**
```html
<div style="display:flex;flex-direction:column;gap:12px">
<div style="display:flex;justify-content:space-between;align-items:center;gap:40px">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#B0541C">II · 19 MAY, MORNING — BEFORE THE AUDIT</p>
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;line-height:1.2;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:4px 16px;border-radius:999px;background:#EFECE4;border:1px solid #DAD6CB;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="font-size:24px;line-height:1.2;color:#5F6873">Pre-audit exhibit · keycloak × qwen3 · story 8, Session Management</p>
</div>
</div>
<h2 style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.1;color:#14202B">19 May, before the audit: the matrix looked significant</h2>
</div>
<div style="flex:1;display:flex;gap:48px;align-items:flex-start">
<table style="width:1000px;border-collapse:collapse;font-size:24px;line-height:1.3;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif">
<tr style="background:#EFECE4"><th style="width:100px;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Run</th><th style="width:200px;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">Baseline F1</th><th style="width:180px;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">RAG F1</th><th style="width:520px;padding:4px 12px;text-align:left;border-bottom:1px solid #DAD6CB">F1 match similarity of RAG’s first requirement (match ≥ 0.85)</th></tr>
```

### 12. `08 · cause` ([cause.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/cause.html#L30-L35)) — Align the `0.48–0.62` validation-band label over its shaded rectangle and distinguish the 3 reproducer dots
**Current:**
```html
<p style="position:absolute;left:532px;top:52px;width:240px;font-size:24px;line-height:1.25;font-weight:600;color:#B0541C">old default 0.7</p>
<p style="position:absolute;left:176px;top:92px;width:340px;font-size:24px;line-height:1.25;color:#5F6873">Keycloak validation retrievals,<br>8 / 8 stories</p>
<p style="position:absolute;left:181px;top:212px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.451</p>
<p style="position:absolute;left:343px;top:212px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.586</p>
<p style="position:absolute;left:227px;top:248px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.489</p>
```
**Replacement:**
```html
<p style="position:absolute;left:532px;top:52px;width:240px;font-size:24px;line-height:1.25;font-weight:600;color:#B0541C">old default 0.7</p>
<p style="position:absolute;left:256px;top:92px;width:260px;font-size:24px;line-height:1.25;color:#5F6873">8 / 8 validation band<br>(0.48 – 0.62)</p>
<p style="position:absolute;left:181px;top:212px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.451</p>
<p style="position:absolute;left:343px;top:212px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.586</p>
<p style="position:absolute;left:227px;top:248px;width:80px;font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;line-height:1.25;font-weight:500;color:#14202B;text-align:center">0.489</p>
<p style="position:absolute;left:324px;top:248px;width:190px;font-size:24px;line-height:1.25;color:#5F6873">3 reproducer hits</p>
```

### 13. `B5 · b5-judges` ([b5-judges.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b5-judges.html#L17-L38)) — Add horizontal project-group dividers and render the 5 tied `1.00` rows as concentric bullseyes so baseline grey dots aren't hidden
**Current:**
```html
<line x1="170" y1="176" x2="770" y2="176" stroke="#DAD6CB" stroke-width="2"/>
<circle cx="770" cy="5" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="5" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="13" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="13" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="620" y1="21" x2="770" y2="21" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="21" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="21" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="584" y1="29" x2="770" y2="29" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="29" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="29" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="584" y1="39" x2="770" y2="39" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="39" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="39" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="302" y1="47" x2="770" y2="47" stroke="#DAD6CB" stroke-width="2"/><circle cx="302" cy="47" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="47" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="470" y1="55" x2="770" y2="55" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="55" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="470" cy="55" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="398" y1="63" x2="698" y2="63" stroke="#DAD6CB" stroke-width="2"/><circle cx="698" cy="63" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="398" cy="63" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="73" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="73" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="698" y1="81" x2="770" y2="81" stroke="#DAD6CB" stroke-width="2"/><circle cx="698" cy="81" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="81" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="548" y1="89" x2="674" y2="89" stroke="#DAD6CB" stroke-width="2"/><circle cx="674" cy="89" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="548" cy="89" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="97" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="97" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="584" y1="107" x2="770" y2="107" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="107" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="107" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="620" y1="115" x2="770" y2="115" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="115" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="115" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="470" y1="123" x2="770" y2="123" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="123" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="470" cy="123" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="644" y1="131" x2="770" y2="131" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="131" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="644" cy="131" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="644" y1="141" x2="770" y2="141" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="141" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="644" cy="141" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="149" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="149" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="620" y1="157" x2="770" y2="157" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="157" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="157" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="710" y1="165" x2="770" y2="165" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="165" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="710" cy="165" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
</svg>
```
**Replacement:**
```html
<line x1="0" y1="34" x2="770" y2="34" stroke="#DAD6CB" stroke-width="1"/>
<line x1="0" y1="68" x2="770" y2="68" stroke="#DAD6CB" stroke-width="1"/>
<line x1="0" y1="102" x2="770" y2="102" stroke="#DAD6CB" stroke-width="1"/>
<line x1="0" y1="136" x2="770" y2="136" stroke="#DAD6CB" stroke-width="1"/>
<line x1="170" y1="176" x2="770" y2="176" stroke="#DAD6CB" stroke-width="2"/>
<circle cx="770" cy="5" r="7" fill="#8F8B80" stroke="#F6F4EE" stroke-width="1"/><circle cx="770" cy="5" r="3.5" fill="#2A6FC9"/>
<circle cx="770" cy="13" r="7" fill="#8F8B80" stroke="#F6F4EE" stroke-width="1"/><circle cx="770" cy="13" r="3.5" fill="#2A6FC9"/>
<line x1="620" y1="21" x2="770" y2="21" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="21" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="21" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="584" y1="29" x2="770" y2="29" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="29" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="29" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="584" y1="39" x2="770" y2="39" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="39" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="39" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="302" y1="47" x2="770" y2="47" stroke="#DAD6CB" stroke-width="2"/><circle cx="302" cy="47" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="47" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="470" y1="55" x2="770" y2="55" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="55" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="470" cy="55" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="398" y1="63" x2="698" y2="63" stroke="#DAD6CB" stroke-width="2"/><circle cx="698" cy="63" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="398" cy="63" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="73" r="7" fill="#8F8B80" stroke="#F6F4EE" stroke-width="1"/><circle cx="770" cy="73" r="3.5" fill="#2A6FC9"/>
<line x1="698" y1="81" x2="770" y2="81" stroke="#DAD6CB" stroke-width="2"/><circle cx="698" cy="81" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="770" cy="81" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="548" y1="89" x2="674" y2="89" stroke="#DAD6CB" stroke-width="2"/><circle cx="674" cy="89" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="548" cy="89" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="97" r="7" fill="#8F8B80" stroke="#F6F4EE" stroke-width="1"/><circle cx="770" cy="97" r="3.5" fill="#2A6FC9"/>
<line x1="584" y1="107" x2="770" y2="107" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="107" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="584" cy="107" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="620" y1="115" x2="770" y2="115" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="115" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="115" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="470" y1="123" x2="770" y2="123" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="123" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="470" cy="123" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="644" y1="131" x2="770" y2="131" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="131" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="644" cy="131" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="644" y1="141" x2="770" y2="141" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="141" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="644" cy="141" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<circle cx="770" cy="149" r="7" fill="#8F8B80" stroke="#F6F4EE" stroke-width="1"/><circle cx="770" cy="149" r="3.5" fill="#2A6FC9"/>
<line x1="620" y1="157" x2="770" y2="157" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="157" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="620" cy="157" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
<line x1="710" y1="165" x2="770" y2="165" stroke="#DAD6CB" stroke-width="2"/><circle cx="770" cy="165" r="4" fill="#8F8B80" stroke="#F6F4EE" stroke-width="2"/><circle cx="710" cy="165" r="4" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
</svg>
```

### 14. `B8 · b8-pilot` ([b8-pilot.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b8-pilot.html#L8-L24)) — Restore contrast to the invisible `#EFECE4`-on-`#EFECE4` `Superseded` pill and close the dead `65–80px` label gaps
**Current:**
```html
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">May pilot</p>
</div>
<h3 style="font-family:'IBM Plex Sans', Arial, sans-serif;font-size:32px;font-weight:600;line-height:1.1;color:#14202B">The May pilot (idea 21): mechanism stands, measurement withdrawn</h3>
<p style="font-size:24px;line-height:1.35;color:#4A5560"><b>Mechanism:</b> Stage A (other family) lists project tokens from the passages; Stage B cites them by name. Repaired form = Study 2 arm C, pending.</p>
<p style="font-size:24px;line-height:1.35;color:#14202B"><b>Four defects</b> (25 Oct 2026; AI review, verified by me): (1) prompt leakage, real identifiers in the templates; (2) baseline drift, 24 vs 124 lines; (3) analyzer mixed arms; (4) provenance not enforced.</p>
<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
<p style="width:150px;font-size:24px;line-height:1.35;color:#B0541C">leaked:</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">CAS_UID_KEY</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">S3_ALIAS_HOST</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">+ 6 more</p>
</div>
<div style="display:flex;gap:8px;align-items:center;flex-wrap:wrap">
<p style="width:270px;font-size:24px;line-height:1.35;color:#2A6FC9">replaced, fictitious:</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">AUTH_PROVIDER_ATTRIBUTE_KEY</p>
</div>
```
**Replacement:**
```html
<div style="display:flex;gap:16px;align-items:center">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:1px solid #DAD6CB;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="font-size:24px;line-height:1.35;color:#14202B">May pilot</p>
</div>
<h3 style="font-family:'IBM Plex Sans', Arial, sans-serif;font-size:32px;font-weight:600;line-height:1.1;color:#14202B">The May pilot (idea 21): mechanism stands, measurement withdrawn</h3>
<p style="font-size:24px;line-height:1.35;color:#4A5560"><b>Mechanism:</b> Stage A (other family) lists project tokens from the passages; Stage B cites them by name. Repaired form = Study 2 arm C, pending.</p>
<p style="font-size:24px;line-height:1.35;color:#14202B"><b>Four defects</b> (25 Oct 2026; AI review, verified by me): (1) prompt leakage, real identifiers in the templates; (2) baseline drift, 24 vs 124 lines; (3) analyzer mixed arms; (4) provenance not enforced.</p>
<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#B0541C">leaked:</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">CAS_UID_KEY</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">S3_ALIAS_HOST</p>
<p style="font-size:24px;line-height:1.35;color:#5F6873">+ 6 more</p>
</div>
<div style="display:flex;gap:12px;align-items:center;flex-wrap:wrap">
<p style="font-size:24px;font-weight:600;line-height:1.35;color:#2A6FC9">replaced, fictitious:</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:4px 10px">AUTH_PROVIDER_ATTRIBUTE_KEY</p>
</div>
```

### 15. `20 · close` ([close.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/close.html#L34-L36)) — Extend the short `1400px` blue rule across the full `1664px` grid and lift the closing statement above the footer ceiling
**Current:**
```html
<p style="font-size:24px;line-height:1.35;color:#B9C4CF">With my AI research assistant, Claude, under my direction: the code, the lab notebook, the qualitative reads, the draft stories. Mine: the raw-output request, the retractions, the threshold fix, the model roles, the corpus-equity call, the study decisions, the reviews, the thesis.</p>
<div style="width:1400px;height:2px;background:#3F82D4"></div>
<p style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.25;color:#F6F4EE">Documentation earned its place where the story needed the project; whether it makes the requirement right is the next test.</p>
```
**Replacement:**
```html
<p style="font-size:24px;line-height:1.35;color:#B9C4CF">With my AI research assistant, Claude, under my direction: the code, the lab notebook, the qualitative reads, the draft stories. Mine: the raw-output request, the retractions, the threshold fix, the model roles, the corpus-equity call, the study decisions, the reviews, the thesis.</p>
<div style="width:1664px;height:2px;background:#3F82D4"></div>
<p style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.15;color:#F6F4EE">Documentation earned its place where the story needed the project; whether it makes the requirement right is the next test.</p>
```

---

## (c) Slides to Redesign & Short Build Specs

### 1. Slide 16 — `study2-results` ([study2-results.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/study2-results.html))
- **Why redesign:** Whether Study 2 is pending (44 empty `[__]` brackets held onscreen for 25 s) or filled (66 numbers at `24px` across 11 columns), an 11-column raw table violates the 3-second rule on a main slide; the full numeric grid belongs in Backup `B9`.
- **Build spec (`1664×594` body, `≤ 85` elements):**
  - **Left (`1040×460` chart host):** Inline `<svg width="1040" height="460" viewBox="0 0 1040 460">` + `≤ 22` pinned `<p>`s showing the 6 unpooled cells vertically (`mastodon`, `keycloak`, `bitwarden` × 2 models, separated by `#DAD6CB` group hairlines) as horizontal point-delta rows around a `0 pp` solid vertical axis (`x = 420`). Plot `C − B (primary)` as `#2A6FC9` `r="8"` dots and `B − A (secondary)` as `#8F8B80` squares, with one pinned `IBM Plex Mono` `24px` `<p>` per cell (`Δ pp · p`; `[pending]` track if unfilled).
  - **Right (`576px` `#EFECE4` card, `padding:28px`, `border-radius:16px`):** Three clean `border-top:1px solid #DAD6CB` rows: (1) `D − B` 4-cell delta + token/seconds cost multiplier; (2) `Unsupported identifiers` (`B / C / D`) defined in 1 line; (3) exact 5-pair Wilcoxon floor (`p ≥ 0.0625`) + non-equivalence rule. Keep a single `PENDING` (or `ESTABLISHED`/`CAVEAT`) chip in the eyebrow row.

### 2. Slide 17 — `human-review` ([human-review.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/human-review.html))
- **Why redesign:** While pending, empty grey bar tracks over 12 identical `[__%]` placeholders convey zero information visually, wasting 45 seconds when the audience actually needs to grasp *how* the 3-label adjudication rubric separates `ΕΕ2` correctness from prompt citation.
- **Build spec (`1664×594` body, `gap:48px`, `≤ 65` elements):**
  - **Left (`980px` column, `gap:16px`):** Three stacked rubric cards (`padding:20px 24px`, `border-radius:16px`) corresponding to the three labels:
    1. `#F6F4EE` + `2px solid #2A6FC9` — `SUPPORTED & CORRECT, PROJECT-SPECIFIC` (matches canonical docs + supported in supplied context) + right-aligned mono slot `A–D: [__%]`.
    2. `#EFECE4` + `1px solid #DAD6CB` — `GENERIC BUT CORRECT` (valid security control, no project-specific constraint) + right-aligned mono slot `A–D: [__%]`.
    3. `#F6F4EE` + `2px solid #B0541C` — `UNSUPPORTED OR WRONG` (contradicts canonical docs or misuses setting, e.g. `CAS_IMAGE_KEY` as auth check) + right-aligned mono slot `A–D: [__%]`.
  - **Right (`636px` `#EFECE4` card, `padding:28px 32px`):** `60` items stratified (`15 stories × 4 arms`), blinding disclosure (`arm/model hidden; passage bundle can cue arm`), sans-serif `κ =` + mono `[__]`, reviewer disclosure, and `PENDING` chip. Swap the left column to filled 100%-stacked `24px`-tall SVG bars only once empirical percentages exist.

### 3. Slide 05 — `comparison` ([comparison.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/comparison.html))
- **Why redesign:** Six full-width horizontal bands (`gap:12px`) cram four distinct topics onto one vertical stack, and placing the 5 `Doc files` mini-bars inline end-to-end prevents visual length comparison.
- **Build spec (`1664×594` body, `display:flex; gap:48px`, `≤ 95` elements):**
  - **Left column (`780px`, `gap:20px`):** Stack `SHARED BY BOTH ARMS` (`#EFECE4`, `padding:24px 28px`, `border-radius:16px`) over `THE DOCUMENTED ARM ALSO GETS` (`#F6F4EE`, `border:2px solid #2A6FC9`, `padding:24px 28px`, `border-radius:16px`), followed by the 1-line `No-documentation baseline` definition.
  - **Right column (`836px`, `gap:20px`):** Top `Roles` card (`#F6F4EE`, `1px solid #DAD6CB`, `padding:20px 24px`) listing `Generators`, `Code search`, and `Judge` in `IBM Plex Mono` `<p>` rows; middle 5-row aligned horizontal bar chart (`svg width="836" height="160"` with all 5 `#8F8B80` bars starting at a shared `x = 180` baseline so `keycloak 70`, `gitlab 47`, `mattermost 45`, `mastodon 20`, `bitwarden 17` compare honestly at a glance); bottom `DEVIATION` chip + authorship disclosure strip spanning full width above `y = 920`.

### 4. Backup Slide B1 — `b1-f1-table` ([b1-f1-table.html](file:///Users/georgeg/Documents/Uni%20Docs/Thesis/presentation/deck/project/slides/b1-f1-table.html))
- **Why redesign:** Simulating a 20-row statistical table with 150+ nested flex `<div>`s at `line-height:1.2` and `0px` vertical padding causes cramped baselines and box-model column shifts whenever a cell carries a border.
- **Build spec (`1664×594` body, `≤ 185` elements):** Replace the flex pseudo-rows with two side-by-side semantic `<table style="width:808px;border-collapse:collapse;font-size:24px">` grids (`gap:48px`: left = Mastodon, Keycloak, Bitwarden; right = GitLab, Mattermost + summary block). Lock `<th style="width:...px">` pixel columns (`108px`, `72px`, `72px`, `212px`, `212px`, `132px`), set `padding:4px 6px` on `<td>`, separate project blocks with `border-top:1px solid #DAD6CB`, and encode Bonferroni survivors via row fill (`#D6E3F5` / `#F6DCCB`) + bold `per-run d_z/p` + `lower ★` / `higher ★` in the `verdict` column—eliminating inline cell borders altogether.
