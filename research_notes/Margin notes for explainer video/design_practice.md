# Design practice for margin notes, side notes and on-screen definitions in explainer video

Scope: a 1920x1080 explainer video with diagrams on the left (about 1,200 px wide) and a right-hand note column (about 400 px wide). Notes appear when the narrator names a term or a number. Viewing on a laptop or a TV.

Source dates: each finding gives the source date where the source shows one. Guidance older than about 2022 is marked "(older)". Research date: 14 November 2026.

Source quality legend:
- "fetched" means I read the primary page or PDF.
- "snippet only" means the fact comes from a search result summary and I did not read the full source. Treat these with care.

## 1. Print and web conventions: what makes sidenotes work (placement, numbering, length)

### Takeaway
Sidenotes work because the note sits beside the line it explains, so the eye does not jump to the page foot or the end of the book. The canonical web form (Tufte CSS) puts notes in a right margin about 50% as wide as the text block, sets them about 21% smaller than body text, and numbers them; unnumbered "margin notes" are less distracting but harder to match to their referent. Tufte himself warns against using notes for running commentary, and Gwern adds that long or many notes collide, so notes must be short and few.

### Cited Findings
Tufte CSS (the reference web implementation of Tufte's book layout; repository last commit 2026-06-24, so still maintained):
- On large viewports, sidenotes, margin notes and small figures go in the margin. On small viewports, margin content is hidden until the reader toggles it into view. Fetched. [Tufte CSS](https://edwardtufte.github.io/tufte-css/)
- Sidenotes get an inline superscript reference number. Margin notes have no number; the inline toggle is a symbol (the page uses the circled plus sign, HTML entity `&#8853;`). Fetched. [Tufte CSS](https://edwardtufte.github.io/tufte-css/)
- The page states that a margin note is a sidenote without the reference number, and that leaving out the number reduces distraction but makes it harder to match the note to its text (paraphrase of the page by the fetch tool). Fetched. [Tufte CSS](https://edwardtufte.github.io/tufte-css/)
- The page's rationale for sidenotes: the reader does not have to "jump their eye to the bottom of the page", and secondary information stays close to the text without interrupting the argument. Fetched. [Tufte CSS](https://edwardtufte.github.io/tufte-css/)
- Exact CSS values in `tufte.css`: root `font-size: 15px`; body `width: 87.5%`, `max-width: 1400px`; main paragraphs `width: 55%`, `font-size: 1.4rem`, `line-height: 2rem`; `.sidenote, .marginnote` use `float: right; clear: right; margin-right: -60%; width: 50%; margin-top: 0.3rem; font-size: 1.1rem; line-height: 1.3`; the sidenote number uses `font-size: 1rem` and is raised by `top: -0.5rem`; below `max-width: 760px` the layout switches to the narrow form. Fetched (file read from the repository). [tufte-css repository, tufte.css](https://github.com/edwardtufte/tufte-css)

Edward Tufte, own forum thread "Sidenotes or footnotes or what" (older: posts from 2003 and 2006, still the canonical statement of his view):
- 2003: the need "fundamentally arises from the 8.5 inch page width"; his books use "a narrow righthand column" for "small images, image credit lines, numbered notes, and references". Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- 2003: placement "should not be done mechanically; there needs to be worthwhile material that naturally belongs in the margin." Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- 2003: "If the marginal materials are simply references, then the standard footnotes ... are fine." Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- 2006: "Using sidenotes or footnotes to conduct a continuous running commentary underneath the main text is probably not a good idea." and "If the material is important enough to discuss, then it may well belong in the main text." Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- 2006: margin material should be "almost entirely content-driven, rather design-driven". Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- A forum contributor (Eric Howell, 2007) says sidenotes beat footnotes "because you never know what the footnote holds", and that citation sidenotes are short and recognisable by typeface and format. Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)
- The thread gives no sidenote type size and no length limit from Tufte. Fetched. [Tufte notebook](https://www.edwardtufte.com/notebook/sidenotes-or-footnotes-or-what/)

Gwern Branwen, "Sidenotes in Web Design" (created 2020-08-06, last modified 2025-04-06):
- Core argument: sidenotes put notes in the margin so readers do not flip back and forth; on the web, footnotes "wind up degrading to simply endnotes", and hover pop-up footnotes "reduce the reader's effort but don't eliminate it." Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)
- Quotes Bringhurst (The Elements of Typographic Style, 2004): "Sidenotes give more life and variety to the page and are the easiest of all to find and read." Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)
- Problems: Tufte-CSS-style notes take "no measures... to avoid collisions or overlaps", so long or many notes overlap; lengthy notes overload the margin; Tufte CSS switches to toggled pop-ins below 760 px; sites that need a click to show notes defeat the purpose. Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)
- Recommendations: render notes on the right (or both sides), show them by default, and rewrite excessive notes; left-margin notes are discouraged. Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)
- Numbering: Bringhurst notes that sidenotes can have no superscripts, or can reuse one symbol such as an asterisk. Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)
- Butterick's Practical Typography (2013) uses left-margin notes that become pop-ins on narrow screens (as reported by Gwern; I did not fetch Butterick). Fetched via Gwern. [Gwern, Sidenotes](https://gwern.net/sidenote)

Empirical evidence on sidenotes versus footnotes:
- A search for eye-tracking or comprehension studies that compare sidenotes with footnotes found none. The nearest material was design argument (Gwern, Bringhurst) and one footnote-placement article. Snippet only. [Viget, Of Note](https://www.viget.com/articles/of-note-better-text-annotations-for-the-web/)
- The closest strong evidence comes from multimedia learning research: printed words placed near the graphic part they describe beat words placed far away (spatial contiguity). See question 4. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)

### Inferences
- Size ratio: in Tufte CSS a note is 1.1rem against 1.4rem body text, so the note is about 79% of the body size (16.5 px against 21 px at a 15 px root). A video note column can use the same idea: note text a step smaller than the diagram's main labels, but never below the legibility floor in question 3.
- Width ratio: Tufte CSS notes are 50% of the section width while paragraphs are 55%, so the note column is almost as wide as the text column. The planned 400 px column against a 1,200 px diagram (1:3) is much narrower than the print model. That favours very short notes.
- Numbering trade-off maps directly to video: a number or symbol marker on the diagram makes the link explicit but adds visual noise; an unnumbered note relies on timing and placement. Tufte CSS names exactly this trade-off.
- Tufte's "content-driven" rule and his warning against running commentary suggest a filter for each note: show a note only for a term or number that the viewer needs and that the diagram does not already show.
- Print sidenotes are placed level with their reference line. The video equivalent is to place each note at the same height as the diagram element it explains, when the layout allows.

### Gaps
- I found no controlled study comparing comprehension with sidenotes versus footnotes.
- I did not fetch Butterick's Practical Typography pages, Tufte's books or Bringhurst directly, so their own wording on note length and size is not quoted here.
- I found no source on textbook margin glossaries (format, length, typical words per entry).

## 2. Video conventions: lower thirds, explainer-channel callouts, e-learning definition cards

### Takeaway
Broadcast and streaming practice is well documented for subtitles but not for lower thirds: no official broadcast standard for lower-third duration turned up, only practitioner blogs. For explainer channels, primary making-of sources on annotation rules were not found; the only fetched source (on Vox) describes stylistic entry effects, not timing rules. E-learning research gives the most usable rules: short segments, uncluttered layout, short on-screen text that does not duplicate narration.

### Cited Findings
Lower thirds and documentary on-screen text:
- A documentary-practice guide (published 4 Jan 2021, listed as updated 9 Nov 2026) gives no numeric rules for duration, word count, size or animation timing. It advises "a two, three, or four line layout", a simple readable sans-serif font, a small area near the bottom that is still easy to read, and "a discreet animation style" that does not pull attention from the footage. Fetched. [Soundstripe, A Documentarian's Guide to Lower Thirds](https://www.soundstripe.com/blogs/a-documentarians-guide-to-lower-thirds)
- Search results summarised practitioner blogs as giving about 3 to 7 seconds for a lower third, with one station spec listing 10 seconds. I did not read these pages, so I cannot tie a number to a source. Snippet only, unverified. Leads: [School of Motion](https://www.schoolofmotion.com/blog/sports-lower-thirds), [Keep The Score](https://keepthescore.com/blog/posts/lower-thirds/), [YES TV specs](https://yestv.com/advertise-with-yes-tv-staging)

Explainer channels:
- Vox style (older, March 2021, a third-party breakdown, not a Vox source): graphics animated at 12 fps placed in a 24 fps edit so they look stuttered; lower-third backgrounds revealed with a jagged, frame-skipping mask; the text layer is offset "so it comes in later", a few frames after its background; rough textured backgrounds instead of clean shapes. Fetched. [PremiumBeat, 5 Breakdowns on Replicating the VOX Motion Graphic Look](https://www.premiumbeat.com/blog/replicating-vox-motion-graphic/)
- Freelance listings describe a "Vox/Johnny Harris-inspired" look as clean motion graphics, maps, a "highlighter effect", charts and typography. Snippet only, a marketplace listing, low authority. [Contra listing](https://contra.com/s/WZggPY3k-vox-style-motion-graphics-modern-journalism)

E-learning and MOOC video (Guo, Kim and Rubin, ACM Learning at Scale 2014; older, but still the most cited large-scale study):
- Data: 6.9 million video watching sessions in four edX courses, plus interviews with six edX production staff. Fetched. [Guo, Kim and Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)
- "median engagement time is at most 6 minutes, regardless of total video length", and students "often make it less than halfway through videos longer than 9 minutes". Recommendation: "segment videos into chunks shorter than 6 minutes." Fetched. [Guo, Kim and Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)
- Speaking rates ranged "from 48 to 254 words per minute (mean = 156 wpm, sd = 31 wpm)"; students generally engaged more where instructors spoke faster. The authors had no trouble understanding the fastest videos (254 wpm) "since the same information was also presented visually in PowerPoint slides". Fetched. [Guo, Kim and Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)
- Khan-style tablet drawings were more engaging; the most effective ones came from instructors with clear handwriting, good drawing skills, and "careful layout planning so as not to overcrowd the canvas." Fetched. [Guo, Kim and Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)

Multimedia learning principles (Mayer 2023 chapter, numbers from the Mayer 2021 meta-analysis):
- Redundancy principle: people do not learn more deeply when on-screen text is added to narrated graphics; supported in 8 of 12 tests, median effect size 0.10 "favoring no onscreen text". The example (Moreno and Mayer 2002) used concurrent on-screen text "inserted at the bottom of the screen". Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Redundancy boundary conditions: the effect "can be diminished or even reversed when the lesson is slow-paced or under learner control, the on-screen text is short or in a reworded form, the words are in the learner's second language, or the material lacks graphics." Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Coherence principle: exclude extraneous material; supported in 18 of 19 tests, median effect size 0.86. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Temporal contiguity: present corresponding graphics and narration at the same time, not one after the other; supported in 8 of 8 tests, median effect size 1.31; strongest for long, system-paced lessons. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)

### Inferences
- A margin note that repeats the narrator's sentence is "redundant" text in Mayer's sense and is unlikely to help. A note that is short, reworded, or adds a definition or a number the narrator does not spell out falls inside the boundary conditions where redundancy harm shrinks or reverses.
- Temporal contiguity supports showing the note at the moment the narrator names the term, not before or after.
- The thesis audience reads English as a second language in many cases (a Greek MSc thesis). Mayer lists second-language learners as a boundary condition where on-screen text helps. This is an argument for notes, if they stay short.
- Guo's "careful layout planning so as not to overcrowd the canvas" and Mayer's coherence result both argue for few notes on screen at once.
- The Vox "offset text" technique (background first, text a few frames later) is a style choice, not a rule. A plain, short fade or slide fits the "discreet animation" advice better for a teaching video.

### Gaps
- I found no primary making-of material (talks, interviews, style guides) from 3Blue1Brown, Kurzgesagt, Vox, Johnny Harris, Veritasium, Primer, Computerphile or Fireship that states rules for on-screen notes, durations or word counts. The Vox source above is a third-party breakdown.
- I found no Khan Academy, Coursera or edX style guide that specifies pop-up definition cards (duration, word count, position).
- I found no official broadcast standard for lower-third duration; the 3 to 7 second figure is unverified practitioner lore.
- I found no source on entry and exit animation durations (milliseconds) for informational overlays.

## 3. Rules of thumb: reading time, words per note, notes visible at once, text size for viewing distance

### Takeaway
Subtitle guidance gives the best-sourced reading-time numbers: BBC 160 to 180 words per minute, or 0.33 to 0.375 seconds per word, with a minimum of about 0.3 seconds per word; Netflix 20 characters per second for adults, at least 5/6 of a second and at most 7 seconds per subtitle, 2 lines of 42 characters. For size, the BBC sets subtitle line height at 7% to 8% of video height, scaled to about 0.6 to 0.8 of that on most devices, with 0.5 degrees of visual angle as a fallback default. Broadcast safe areas (EBU R95) keep graphics 5% in from every edge. No source gives a maximum number of notes on screen at once.

### Cited Findings
Reading speed and duration:
- BBC Subtitle Guidelines, Version 1.2.5, March 2026 (current): "The recommended subtitle speed is 160-180 words-per-minute (WPM) or 0.33 to 0.375 second per word." Viewers tend to prefer verbatim subtitles, so the rate may be adjusted to the programme's pace. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: aim for "a minimum period of around 0.3 seconds per word (e.g. 1.2 seconds for a 4-word subtitle)", but timing is "ultimately an editorial decision", and counting words alone is "an unacceptably crude approach." Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC change history: the live-subtitle word rate was "adjusted to 160-180wpm from 130-150wpm". Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: around 10% of broadcast viewers use subtitles regularly, "increasing to 35% for some online content". Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- Ofcom (2024 plain-English summary of its best-practice consultation): existing guidelines recommend a maximum subtitle speed of 160 to 180 words per minute for programmes that are not live. Snippet only. [Ofcom Plain English Summary](https://www.ofcom.org.uk/__data/assets/pdf_file/0029/282809/Plain-English-Summary-Best-Practice-Guidelines.pdf)
- BBC R&D blog (older, 11 September 2015): "Ofcom say that subtitles should not exceed 160 to 180WPM ... and advise that subtitles over 200WPM would be difficult for many viewers to follow." An earlier study found a preferred rate of 145 WPM, with 9% of viewers finding 170 WPM too fast, rising to 28% at 200 WPM. In the BBC's own test, about 230 WPM was "too fast", 115 WPM "too slow" and 175 WPM "about right"; news is normally about 175 WPM. Conclusion: "The best speed for subtitles is the speed of the speech." Fetched. [BBC R&D, How fast should subtitles be?](https://www.bbc.co.uk/rd/blog/2015-09-how-fast-should-subtitles-be)
- Netflix Timed Text Style Guide, General Requirements (latest change-log entry 2022-10-07): "Minimum duration: 5/6 (five-sixths) of a second per subtitle event (e.g. 20 frames for 24fps)"; "Maximum duration: 7 seconds per subtitle event"; "2 lines maximum". Fetched. [Netflix General Requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
- Netflix English (USA) Timed Text Style Guide (latest change-log entry 2025-12-19): "42 characters per line"; reading speed "Adult programs: Up to 20 characters per second", "Children's programs: Up to 17 characters per second". Fetched. [Netflix English (USA) Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide)
- MOOC narration speed for comparison: mean 156 wpm (range 48 to 254). Fetched. [Guo, Kim and Rubin 2014](https://up.csail.mit.edu/other-pubs/las2014-pguo-engagement.pdf)

Line length and lines:
- BBC: online subtitle lines are limited to "68% of the width of a landscape 16:9 video"; broadcast Teletext is limited to 37 characters; maximum two lines for 16:9 video. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: each subtitle "should comprise a single complete sentence"; break lines at natural points such as punctuation. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)

Text size and viewing distance:
- BBC authoring size: "Font size should be set to fit within a line height in the range 7% to 8% of the active video height for 16:9, 4:3 and 1:1 aspect ratio videos, for example a computed line height of 7.5% would be acceptable." Use a wide font such as Reith Sans. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: the 8% value comes from a Teletext double-height line, used "for readability when commonly used television sizes were much smaller than today's median sizes". Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC presentation size: a player may reduce, but not increase, the authored size; "For most screen sizes, the preferred font size is between 0.6 and 0.8 times the required authoring font size." Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC device table: "Laptop and desktop computers, 16:9 monitor, 187mm-300mm" screen height, multiplier x0.6, range x0.5 to x1; "TVs (32"-42"), 16:9 or 21:9 display, 398mm-523mm", multiplier x0.67, range x0.5 to x1; unknown device x1. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: "In the absence of other information, a default size of 0.5° subtended at the eye may be used to derive the default line height ... however this may be too small for some devices." Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- Android TV design guidance (current): "Prioritize using larger typography" on TV; text "needs to have a legible font width, as thinner lines are not instantly recognisable"; avoid decorative fonts; use sans-serif for body text and labels. The page shows its type scale only as images, so I have no numbers from it. Fetched. [Android TV Typography](https://developer.android.com/design/ui/tv/guides/styles/typography)

Safe areas:
- EBU R95, "Safe areas for 16:9 television production", Version 1.1, June 2017 (older date, but the current version): "The action safe area is 3.5% and the graphics safe area is 5%, at the top, bottom and lateral parts of the image." All graphics should be framed inside the graphics safe area. The document's errata confirm that 3.5% of the 1920 px width is 67 pixels. Fetched. [EBU R95](https://tech.ebu.ch/docs/r/r095.pdf)

Contrast and timing (W3C WCAG 2.2):
- SC 1.4.3 Contrast (Minimum), Level AA: at least 4.5:1 for text and images of text; at least 3:1 for large-scale text, defined as 18 point or 14 point bold ("approximately 18.5px and 24px"). Ratios are not rounded (4.499:1 fails). The contrast rules "also apply to images of text". The Understanding page does not mention video or captions. Fetched. [WCAG 2.2 Understanding 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- SC 1.4.6 (Level AAA) uses 7:1. Fetched (as referenced on the 1.4.3 page). [WCAG 2.2 Understanding 1.4.3](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html)
- SC 2.2.2 Pause, Stop, Hide: moving, blinking or scrolling information that starts automatically, lasts more than five seconds and is presented in parallel with other content needs a way to pause, stop or hide it. The Understanding page lists "motion pictures, synchronized media presentations, animations" as examples of moving content, and gives no reading-speed figure. Fetched. [WCAG 2.2 Understanding 2.2.2](https://www.w3.org/WAI/WCAG22/Understanding/pause-stop-hide.html)

Maximum notes at once:
- Mayer: signalling works best "when visual and verbal signals are used sparingly". Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Gwern: many or long sidenotes collide; the fix is to rewrite excessive notes. Fetched. [Gwern, Sidenotes](https://gwern.net/sidenote)

### Inferences
All numbers below are my calculations from the cited sources, not quotes.

Reading time per note:
- 160 to 180 wpm equals 2.7 to 3.0 words per second. At the slower BBC end (0.375 s per word), a 12-word note needs 4.5 s; a 4-word note needs 1.5 s.
- Netflix 20 characters per second: an 84-character note (2 lines of 42) needs 4.2 s.
- These figures assume the viewer does nothing but read. A margin-note viewer must also listen to narration (about 156 wpm in MOOC video) and look at the diagram. A safe rule: hold each note for at least its BBC reading time at 0.375 s per word plus about 1 s for the eye to travel from the diagram to the column and back, and with a floor of 2 s. In practice, keep the note up for as long as the narrator stays on that term. The "plus 1 s" and "floor of 2 s" values are my judgement, not sourced.
- Netflix caps a subtitle at 7 s because subtitles follow speech. Margin notes are reference material, so they do not need that cap; they can stay (dimmed) until the topic changes.

Words per note:
- Netflix's 2 lines of 42 characters is about 84 characters, about 12 to 15 English words. Mayer's boundary condition favours "short" text. A practical cap: a bold term of 1 to 3 words plus a body of at most about 12 words. One sentence per note, as the BBC asks for subtitles.

Text size at 1080 lines:
- BBC authoring line height 7% to 8% of 1080 = 76 to 86 px. With the TV multiplier (x0.67) that is about 51 to 58 px; with the laptop multiplier (x0.6) about 45 to 52 px.
- 0.5 degrees of visual angle at 3 m is about 26 mm. On a 42" TV (523 mm picture height, BBC table) that is about 5.0% of height, or 54 px at 1080. On a 55" TV (about 685 mm picture height) it is about 3.8%, or 41 px. On a 32" TV (398 mm) it is about 6.6%, or 71 px. On a laptop with 187 mm picture height at 0.6 m it is about 2.8%, or 30 px. So the hardest case is a small TV seen from far away, not a laptop.
- Suggested floor for note body text: line height of at least about 50 px (about 4.6% of height), which means a font size of about 40 to 42 px at line-height 1.2. This sits near the BBC TV presentation size for subtitles. Term headings one step larger; numbers can be larger still.
- Width check: a 400 px column with about 24 px inner padding each side leaves about 352 px. At a 40 px sans-serif font, with an assumed average character width of about 0.5 em (20 px), that is about 17 to 18 characters per line, roughly 3 words. A 12-word note then takes about 4 to 5 lines (about 200 to 250 px of height). If notes must be longer, widen the column (for example to about 480 px) rather than shrink the text. The 0.5 em average is an assumption; measure with the real font.
- Contrast: aim for at least 4.5:1 for all note text (the WCAG AA value for normal text), and 7:1 where possible, because video compression and TV picture modes reduce effective contrast. Do not rely on the 3:1 "large text" allowance: the WCAG pixel thresholds are CSS pixels on the web, which do not map to a 1080p frame on a TV.
- Typeface: a wide, plain sans-serif without thin strokes (BBC: a wide font such as Reith Sans; Android TV: avoid thin and decorative fonts).

Safe areas for a 1920x1080 frame:
- Graphics safe (5%): 96 px in from left and right, 54 px in from top and bottom, so the graphics rectangle is x 96 to 1824, y 54 to 1026 (1728 x 972 px).
- Action safe (3.5%): about 67 px from left and right, about 38 px from top and bottom.
- Planned layout check: 96 (margin) + 1200 (diagram) + gutter + 400 (notes) + 96 (margin) = 1920 leaves a 128 px gutter. The note column would then span x 1424 to 1824. This fits inside the graphics safe area. Overscan matters little on modern laptops and many TVs, but keeping notes inside the safe area costs nothing in this layout.

Notes visible at once:
- No source gives a number. Based on "use sparingly" (Mayer), the overlap problem (Gwern) and Guo's "not overcrowd the canvas", a reasonable rule is: one active note at a time, with at most two earlier notes kept on screen in a dimmed state, and the column cleared when the diagram changes scene. This is my inference.

### Gaps
- No source gives a maximum number of notes or overlays visible at once.
- No source gives reading-time rules for text that competes with narration and a diagram (all subtitle rules assume subtitles carry the speech).
- I could not read Apple's tvOS typography table (the page renders by script), and the Android TV page shows its type scale only as images. I have no platform pixel sizes for 10-foot TV text.
- I did not fetch WCAG 2.3.1 (three flashes) or WCAG guidance specific to text burnt into video.
- I found no ITU or SMPTE source on design viewing distance for HD (often quoted as about 3 picture heights); I did not cite it.
- The Ofcom figure is from a search summary of Ofcom's 2024 document, not a fetched copy.

## 4. Linking a note to its referent: numbered markers, leader lines, colour coding, highlighting

### Takeaway
The strongest evidence says printed words work best right next to the graphic part they describe (spatial contiguity, 9 of 9 tests, median d = 0.82), and a caption strip far from the part works worse. A separate right-hand column is therefore the weaker position, so it needs explicit signalling to link note and referent: highlighting, arrows or pointing (visual signalling, 11 of 12 tests, d = 0.71), or matching colour (colour coding improved retention and transfer in an eye-tracking study). I found no study that compares numbered markers, leader lines and colour coding head to head.

### Cited Findings
- Spatial contiguity: "People learn more deeply from a multimedia message when corresponding printed words and graphics are presented near rather than far from each other on the page or screen." Supported in 9 of 9 tests, median effect size 0.82. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- The key example (Moreno and Mayer 1999): students did better "after viewing an animation about lightning in which printed words were placed next to the part of the lightning system they described than when printed words were placed at the bottom of the screen as a caption." Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Spatial contiguity may be strongest for low prior-knowledge learners, non-redundant text and pictures, complex lessons and interactive formats (preliminary evidence). Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- A spatial contiguity meta-analysis (Schroeder and Cenkci 2018) reported 58 independent comparisons (n = 2426) with an overall effect size of g = 0.63. Snippet only; the abstract was truncated. Mayer 2023 cites the same meta-analysis. [Schroeder and Cenkci record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi...........04cb527aa23bcab8284e6ebdd56359d5)
- Signalling: cues that highlight the organisation of essential material; supported in 26 of 28 tests, median effect size 0.70. Visual signalling "includes arrows, flashing, spotlighting, and pointing" and was effective in 11 of 12 tests, median effect size 0.71. Verbal signalling (outline, headings, highlighting, pointer words, vocal stress) was effective in 15 of 16 tests, median 0.69. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- Signalling boundary: it may help most for low-knowledge learners, complex material, and "when visual and verbal signals are used sparingly". Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)
- An independent signalling meta-analysis (Alpizar, Adesope and Wong 2020) found a small-to-moderate average effect, d = .38, with effects ranging from small to large. Snippet only. [Alpizar et al. 2020 record](https://rex.libraries.wsu.edu/esploro/outputs/journalArticle/A-meta-analysis-of-signaling-principle-in/99900601052901842)
- Colour coding (Ozcelik, Karakus, Kursun and Cagiltay 2009, Computers and Education 53(2), 445-453): 52 participants; colour coding increased retention and transfer; eye movements suggested the gain came from more efficient location of corresponding information between illustration and text, and colour coding also drew attention to salient information. Snippet only (abstract level). [Ozcelik et al. 2009 record](https://ada.atilim.edu.tr/entities/publication/0ce25437-c4c2-44cf-ac64-4556480bafa4)
- Signalling by temporary colour change (Ozcelik, Arslan-Ari and Cagiltay 2010, Computers in Human Behavior 26(1), 110-117): 40 undergraduates; labels in the illustration were signalled "by temporarily changing the color of the items"; the signalled group did better on transfer and matching tests; eye movements showed signalling guided attention to relevant information. Snippet only (abstract level). [Ozcelik et al. 2010 record](https://ada.atilim.edu.tr/entities/publication/d5afcf81-dea9-449d-85e8-b65df9e039c3)
- Print convention: Tufte CSS numbers sidenotes with superscripts and leaves margin notes unnumbered; the number helps matching and the missing number reduces distraction. Fetched. [Tufte CSS](https://edwardtufte.github.io/tufte-css/)

### Inferences
- The right-hand column is a "far" placement in Mayer's terms, close to the "caption at the bottom" condition that lost in Moreno and Mayer 1999. So the column needs a link cue every time a note appears.
- The cue with the most direct evidence for this exact case is the Ozcelik 2010 method: when the note appears, briefly change the colour of (or highlight) the matching element in the diagram, and use the same colour for the note's term or marker. This combines colour coding and temporal signalling.
- Leader lines are a form of "pointing" (Mayer's visual signalling). A thin line from note to referent across the 128 px gutter can work for one note at a time; with several notes, lines cross and add clutter, which conflicts with "use sparingly".
- Small numbered or lettered markers on the diagram are the print-sidenote solution. They help when several notes stay on screen, because colour alone runs out of distinct, colour-blind-safe hues quickly. They add visual noise, so use them only when more than one note is visible.
- Place each note at the same height as its referent where the layout allows. This reduces eye travel, in line with spatial contiguity.
- For definitions that matter most, consider putting a short label on the diagram itself (full spatial contiguity) and keeping the column for the longer definition.
- Do not rely on colour alone: pair colour with position, a marker, or a highlight, because some viewers cannot tell some hues apart (general accessibility practice; I did not fetch WCAG 1.4.1 for this).

### Gaps
- I found no study that compares numbered markers, leader lines and colour coding directly.
- The Cenkci and Schroeder, Alpizar et al. and both Ozcelik findings come from abstracts in search results, not full papers.
- I found no source on how long a referent highlight should last, or whether it should fade in or flash.

## 5. Coexistence with closed captions (bottom of screen) and a persistent header band

### Takeaway
Broadcast rules put captions at the bottom and require them not to cover on-screen text; when they clash, captions move up (vertical displacement) or sideways. So the note column should stay out of the bottom caption zone, and should not end where a raised caption would land. BBC online captions may span 68% of the frame width, centred, which on a 1920 px frame reaches x = 1613 and overlaps the planned note column (x 1424 to 1824). Netflix rules mean that any note with new content becomes on-screen text that translated subtitles must cover, and a subtitle cannot show narration and that text at once.

### Cited Findings
- BBC: "The normally accepted position for subtitles is towards the bottom of the screen". "In obeying this convention it is most important to avoid obscuring 'on-screen' captions, any part of a speaker's mouth or any other important activity." Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: "Generally, vertical displacement should be used to avoid obscuring important information (such as captions) while horizontal displacement should be reserved for indicating speakers". When vertical displacement is not enough, horizontal positioning may be used. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: for programme types with much information in the lower part of the screen, "top screen positioning will be a more acceptable standard." Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: "Do not subtitle over existing video captions where avoidable". Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: online subtitle lines may be up to 68% of the width of a 16:9 video; two lines at most; line height 7% to 8% of video height at authoring size; a player may shrink but never enlarge the authored size, so the subtitler can be sure important parts of the video are not covered. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: when player controls or other overlays are visible, the system should avoid covering subtitles, for example by scaling the root container, moving subtitles, or pausing. Some online players can show subtitles under the image instead of over it. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- BBC: subtitles are white text on a black background; the background extends by 0.5 em on both sides of each line. Fetched. [BBC Subtitle Guidelines](https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/)
- Netflix: subtitles are centre-justified at the top or bottom of the screen and must be "positioned accordingly to avoid overlap with onscreen text"; where overlap cannot be avoided, put the subtitle where it is "easier to read". Fetched. [Netflix General Requirements](https://partnerhelp.netflixstudios.com/hc/en-us/articles/215758617-Timed-Text-Style-Guide-General-Requirements)
- Netflix forced narratives (translated on-screen text): include only if plot-pertinent; "The duration of the FN subtitle should as much as possible mimic the duration of the on-screen text"; "Forced narratives that are redundant (e.g. identical to onscreen text or covered in the dialogue) must be deleted"; "Never combine a forced narrative with dialogue in the same subtitle"; when on-screen text and dialogue overlap, "precedence should be given to the most plot-pertinent message." Fetched. [Netflix English (USA) Style Guide](https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide)
- EBU R95: all graphics belong inside the graphics safe area (5% from each edge). Fetched. [EBU R95](https://tech.ebu.ch/docs/r/r095.pdf)
- Redundancy research example used on-screen text "inserted at the bottom of the screen" alongside narration, and this condition did worse. Fetched. [Mayer 2023](https://www.unh.edu/teaching-learning-resource-hub/sites/default/files/media/2023-06/itow-research-based-principles-for-designing-multimedia-instruction-mayer.pdf)

### Inferences
Caption zone on a 1920x1080 frame (my calculation from BBC and EBU values):
- Two caption lines at the BBC authoring line height of 8% take about 173 px. If the caption block sits on the bottom graphics-safe line (y = 1026), its top is at about y = 853. Players may draw captions smaller (x0.6 to x0.8) but never larger than authored, so 173 px is the worst case for burnt-in or authored captions.
- Horizontally, a centred caption up to 68% wide spans about x 307 to 1613. The planned note column (x 1424 to 1824) overlaps that span by about 190 px.
- Rule: keep the bottom of the note column at or above about y = 840 (about 78% of frame height). Keep the bottom 20% to 22% of the frame free of notes and of important diagram content, so captions never need to move up over a note.
- The viewer's player (for example YouTube) draws closed captions itself and may let viewers change size and position. I did not find a source for YouTube's default caption position or size, so test the real player with captions on.
- If the video ships with burnt-in (open) captions, the builder controls their exact position and can size them to the BBC range; with closed captions, the player decides.

Header band:
- No source covers a persistent header band. By the same logic (keep graphics inside the 5% safe area and avoid stacking text layers), the note column should start a clear gap below the header's bottom edge, and the header should sit inside the top safe line (y of at least 54). The column then runs from just under the header to about y = 840.
- Because the BBC allows top placement of subtitles when the bottom is busy, a top header band also limits where a player can move captions. Keep the header thin.

Translations and forced narratives:
- Under Netflix rules, a note that only repeats the narration is "redundant" and would be deleted from translated subtitles; a note with new content needs its own translated subtitle, timed to the note, and that subtitle cannot share a frame with narration subtitles. Practical rule: let each new note appear in, or stay up through, a short pause in narration, so a translated version can show it.

#### Derived starting spec for the builder (all values are my inferences from the findings above)
- Frame 1920x1080; graphics safe rectangle x 96 to 1824, y 54 to 1026.
- Diagram x 96 to 1296; gutter 128 px; note column x 1424 to 1824 (400 px).
- Note column vertical range: from header bottom plus a gap, down to about y = 840. Nothing important below about y = 853 (caption zone).
- Note text: plain, wide sans-serif; body line height of at least about 50 px (font about 40 to 42 px); term one step larger; contrast at least 4.5:1, aim for 7:1, on a solid or near-solid panel.
- Note content: a 1 to 3 word term plus at most about 12 words of body, one sentence, reworded rather than copied from the narration.
- Timing: appear when the narrator names the term; stay at least 2 s and at least 0.375 s per word plus about 1 s; preferably stay (dimmed) until the topic changes.
- Density: one active note; at most two older notes shown dimmed; clear on scene change.
- Link cue: when a note appears, briefly change the colour of or highlight the referent in the diagram, matching the note's accent colour; add small numbered markers only when more than one note is visible; align the note with the referent's height where possible.
- Motion: short, plain fade or slide in and out; no flashing (signals should be sparse).

### Gaps
- I found no source on how notes should coexist with a persistent header band.
- I found no source on YouTube or other web players' default closed-caption position and size at 1080p.
- I found no broadcast or streaming guidance written for side-column notes specifically; all caption-coexistence rules above are written for subtitles meeting burnt-in on-screen text.
