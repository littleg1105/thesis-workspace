# Slide templates — copy these patterns exactly

All slides: one `<section id="<id>" …>` per file, nothing before or after it. Every style inline. Allowed elements only: h1 h2 h3 p ul ol li br b i u a span(color only) div img table tr th td svg hr x-shape x-icon x-connector aside. No class, no margin, no z-index, no em/rem/%, no var(), no `<style>`. Text ≥ 24px everywhere. ≤ 200 elements per slide. `<aside>` (plain-text script, ≤ 4,000 characters) is the LAST child. Spans may only change colour, never font or size: a monospace identifier is its own `<p>` block.

## 1. Content slide skeleton (every main content slide)

```html
<section id="ID" data-transition="fade" style="background:#F6F4EE;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px 128px 160px;display:flex;flex-direction:column;gap:40px">
<div style="display:flex;flex-direction:column;gap:12px">
<p style="font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#2A6FC9">THE AUDIT</p>
<h2 style="font-family:'Source Serif 4', Georgia, serif;font-size:52px;font-weight:600;line-height:1.1;color:#14202B">Headline as an assertion, at most two lines</h2>
</div>
<div style="flex:1;display:flex;gap:48px;align-items:stretch">
  <!-- body: cards, table, chart host -->
</div>
<p style="position:absolute;left:128px;bottom:64px;width:900px;font-size:24px;color:#5F6873">Georgopoulos · SecReqGen defence</p>
<p style="position:absolute;right:128px;bottom:64px;width:240px;font-size:24px;color:#5F6873;text-align:right">07 / 21</p>
<aside>Full spoken script for this slide.</aside>
</section>
```

Eyebrows by act: I “THE QUESTION” · II “THE AUDIT” · III “WHAT DOCUMENTATION CHANGES” · IV “THE CONTROLLED TEST” · V “ACCOUNTING” · backups “BACKUP”. Backup footers read “B3” instead of “07 / 21”.

## 2. Status chips (inside a row so they size to their text)

```html
<div style="display:flex;gap:16px;align-items:center;flex-wrap:wrap">
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#14202B;color:#F6F4EE">Established</p>
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #B0541C;color:#B0541C">Caveat</p>
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;border:2px dashed #5F6873;color:#4A5560">Pending</p>
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#EFECE4;color:#B0541C;text-decoration:line-through">Superseded</p>
<p style="font-size:24px;font-weight:600;letter-spacing:2px;text-transform:uppercase;padding:6px 16px;border-radius:999px;background:#F6F4EE;border:2px solid #14202B;color:#14202B">Deviation</p>
</div>
```

## 3. Card and identifier blocks

```html
<div style="flex:1;display:flex;flex-direction:column;gap:16px;background:#EFECE4;border-radius:16px;padding:40px">
<h3 style="font-family:'IBM Plex Sans', Arial, sans-serif;font-size:32px;font-weight:600;color:#14202B">Card title</h3>
<p style="font-size:24px;line-height:1.35;color:#4A5560">One or two sentences at most.</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:24px;font-weight:500;color:#14202B;background:#F6F4EE;border:1px solid #DAD6CB;border-radius:8px;padding:6px 12px">CAS_UID_KEY</p>
</div>
```
A card in doc-blue emphasis: `background:#F6F4EE;border:2px solid #2A6FC9` (keep text ink). Size every box to its longest word (≈ 0.6 × font-size per character; mono ≈ 0.62).

## 4. Big number

```html
<div style="display:flex;flex-direction:column;gap:8px">
<p style="font-size:168px;font-weight:600;line-height:1;color:#14202B">41</p>
<p style="font-size:32px;color:#4A5560">characters in every retrieval</p>
</div>
```

## 5. Table (dense data at 24px; header row tinted)

```html
<table style="font-size:24px;color:#14202B;font-family:'IBM Plex Sans', Arial, sans-serif">
<tr style="background:#EFECE4"><th style="width:30%">Instrument</th><th style="width:45%">What it measures</th><th style="width:25%">Status</th></tr>
<tr><td>F1 vs ground truth</td><td>phrasing alignment</td><td>Established</td></tr>
</table>
```
Rows ≈ 2.1 × font-size per text line (24px → ≈ 50px). Plan the height.

## 6. Verdict grid (slide 12): one CSS grid; colour always backed by a word

```html
<div style="display:grid;grid-template-columns:240px repeat(4, 1fr);gap:8px">
<p style="font-size:24px;color:#5F6873"></p>
<p style="font-size:24px;font-weight:600;color:#14202B;text-align:center">qwen3</p> … (header row: qwen3, qwen3.6, gemma4, mistral-sm)
<p style="font-size:24px;font-weight:600;color:#14202B">mastodon</p>
<div style="background:#2A6FC9;border-radius:12px;padding:12px;display:flex;flex-direction:column;align-items:center;gap:4px"><p style="font-size:32px;font-weight:600;color:#FFFFFF">+1.81</p><p style="font-size:24px;color:#FFFFFF">STRONG +</p></div>
…
</div>
```
Cell fills: STRONG + `#2A6FC9` with `#FFFFFF` text (4.98:1) · trend + `#D6E3F5` with ink · null `#EFECE4` with `#5F6873` text · trend − `#F6DCCB` with ink · STRONG − `#D9692A` with ink `#14202B` text (4.7:1; never white on orange).

## 7. Chart host: SVG marks + pinned HTML labels

```html
<div style="position:relative;width:1664px;height:420px">
<svg style="position:absolute;left:0;top:0" width="1664" height="420" viewBox="0 0 1664 420" aria-label="Cosine similarity number line: real hits between 0.45 and 0.62, old threshold 0.7, new threshold 0.4">
  <line x1="0" y1="200" x2="1664" y2="200" stroke="#DAD6CB" stroke-width="2"/>
  <circle cx="..." cy="200" r="10" fill="#2A6FC9" stroke="#F6F4EE" stroke-width="2"/>
  <line x1="..." y1="60" x2="..." y2="340" stroke="#D9692A" stroke-width="4" stroke-dasharray="12 10"/>
</svg>
<p style="position:absolute;left:...px;top:...px;width:200px;font-size:24px;color:#14202B">0.586</p>
</div>
```
No `<text>` in SVG. ≤ 24 pinned children per host. SVG ≤ 52 KB, width/height equal to the viewBox. Bars ≤ 24px thick with 4px rounded data ends; lines 2px; dots ≥ 8px radius-4 with a 2px paper ring.

## 8. Dark slide (cover, reveal, closing)

```html
<section id="reveal" data-transition="fade" style="background:#14202B;color:#F6F4EE;font-family:'IBM Plex Sans', Arial, sans-serif;padding:128px;display:flex;flex-direction:column;justify-content:space-between;gap:40px">
<p style="font-size:24px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:#B9C4CF">THE AUDIT</p>
<p style="font-family:'IBM Plex Mono', 'Courier New', monospace;font-size:44px;font-weight:500;color:#D4753A">No relevant security documentation found.</p>
…
<aside>…</aside>
</section>
```
On dark: text `#F6F4EE` / `#B9C4CF`; accents `#3F82D4` / `#D4753A` as marks or ≥ 44px text only.
