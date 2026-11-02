# Design system — SecReqGen thesis presentation

Light, quiet, forensic. The data is the only loud thing; colour always carries a job and is never the only signal. Every slide is a 1920×1080 `<section>` in the Slides HTML subset (inline styles only; no classes, margin, z-index, em, var(); no text under 24px).

## Palette (validated with the dataviz validator: CVD ΔE 24.7, normal-vision ΔE 31.9, all text ≥ 4.5:1)

| Token | Hex | Use |
|---|---|---|
| paper | `#F6F4EE` | background of every content slide |
| card | `#EFECE4` | second background tone: cards, table header rows, panels |
| hairline | `#DAD6CB` | 1px borders and gridlines (solid, never dashed) |
| ink | `#14202B` | headings, primary text, dark-slide background |
| body | `#4A5560` | body text on paper (6.9:1) |
| muted | `#5F6873` | captions, footers, axis labels (5.1:1 on paper, 4.8:1 on card) |
| doc-blue | `#2A6FC9` | marks for "with documentation" / RAG / verified post-audit evidence; as text only ≥ 24px (4.5:1) |
| audit-orange | `#D9692A` | marks for the audit, the fallback string, the old 0.7 threshold, "RAG hurts F1" direction, superseded items |
| orange-text | `#B0541C` | orange used as text (4.6:1) |
| null-grey | `#8F8B80` | marks for "no documentation" baseline and null cells (always labelled) |
| On dark slides | paper text `#F6F4EE`, soft text `#B9C4CF`, accents `#3F82D4` / `#D4753A` | cover, closing, the 41-character reveal |

Rules: blue = documentation present / evidence that survived the audit; orange = the audit and anything withdrawn or harmful; grey = no documentation / no effect. Never red or green. A coloured mark always sits next to a word ("STRONG −", "null", "SUPERSEDED").

## Status chips (pill `<p>` 24px, 600 weight, uppercase, letter-spacing 2px, padding 6px 16px, border-radius 999px)

| Chip | Style |
|---|---|
| ESTABLISHED | background `#14202B`, text `#F6F4EE` |
| CAVEAT | background `#F6F4EE`, 2px solid border `#B0541C`, text `#B0541C` |
| PENDING | background `#EFECE4`, 2px dashed border `#5F6873`, text `#4A5560` |
| SUPERSEDED | background `#EFECE4`, text `#B0541C`, line-through |
| DEVIATION / NOT DELIVERED | background `#F6F4EE`, 2px solid border `#14202B`, text `#14202B` |

## Typography (Google Fonts; one `faces` entry each)

- Headings: **Source Serif 4**, weight 600 — `font-family:'Source Serif 4', Georgia, serif`
- Body and labels: **IBM Plex Sans**, 400/500/600 — `font-family:'IBM Plex Sans', Arial, sans-serif` (set on every section)
- Identifiers, code, the fallback string, file paths, placeholders: **IBM Plex Mono**, 500 — `font-family:'IBM Plex Mono', 'Courier New', monospace`

Type scale (only these): 168 hero number · 64 display (cover, statement slides) · 52 slide headline · 32 body · 24 small (captions, chips, footers, table cells when dense). Line-height: headlines 1.1, body 1.35. Headlines ≤ 2 lines (≤ ~100 characters at 52px).

## Layout

- Content slide: `padding:128px 128px 160px`, `display:flex; flex-direction:column; gap:40px`; headline `<h2>` at the top margin on every content slide (never centred), body spread with `justify-content:space-between` or a `flex:1` spacer.
- Eyebrow above the headline: 24px, 600, uppercase, letter-spacing 3px, doc-blue (act name, e.g. "THE AUDIT").
- Footer band (every content slide): one pinned row at `bottom:64px`, 24px muted: left "Georgopoulos · SecReqGen defence", right slide number "07 / 22". Nothing else below y = 920.
- Body text columns 800–1000px wide; display lines ≤ 1400px.
- Cards: `background:#EFECE4; border-radius:16px; padding:40px`; or hairline-bordered on paper.
- Charts: inline SVG for marks only (bars ≤ 24px thick with 4px rounded data ends, 2px lines, dots ≥ 8px with a 2px paper ring); every label is an HTML `<p>` pinned over the SVG, never `<text>`; solid hairline axes `#DAD6CB`; thresholds may be dashed and are always labelled.
- Dark slides (cover, 41-character reveal, closing): `background:#14202B`, text `#F6F4EE`.
- Transitions: `data-transition="fade"` throughout; the S08→S09 reveal may use `magic`.

## Speaker notes

Each section ends with one `<aside>`: the full spoken script for that slide, plain text, first person, natural spoken English, ≤ 4,000 characters, typographic quotes and apostrophes (’ “ ”).
