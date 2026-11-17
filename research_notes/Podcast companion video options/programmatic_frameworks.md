# Programmatic (code-defined) video frameworks for a narrated technical explainer

State checked on 2026-11-14. Scope: Remotion, HyperFrames (HeyGen), Motion Canvas, Revideo, Manim Community Edition, HTML capture tools (timecut, Playwright, Puppeteer), and ffmpeg or MoviePy slideshows. Use case: about 15 minutes of existing mixed MP3 narration, script text and Whisper word-level timestamps per episode; 1080p output with diagrams and word-timed captions; code written mostly by Claude Code on an Apple Silicon Mac; student budget.

Notes on sources: "npm registry", "PyPI JSON" and "GitHub API" mean I queried those primary sources directly on 2026-11-14 (for example `npm view <pkg> version time.modified license` and `gh api repos/<owner>/<repo>`). "Local check" means a command run on the target Mac on 2026-11-14. Facts marked "(search snippet)" come from a search-engine summary of the page, not from a full fetch of it.

## 1. Version, release status, language, licence and maintenance (as of November 2026)

### Takeaway
Remotion (React/TypeScript, source-available licence, free for individuals) and HyperFrames (HTML plus JS, Apache-2.0, launched March 2026) are the two very active options; Manim CE (Python, MIT) is also active. Motion Canvas has had no code release since February 2025 and Revideo had a 15-month publishing gap before a July 2026 release, so both carry maintenance risk.

### Cited Findings

**Remotion**
- Latest npm version is `remotion` 4.0.543, registry entry modified 2026-11-11T19:15:43Z. `@remotion/renderer` and `@remotion/captions` are also at 4.0.543. [npm: remotion](https://www.npmjs.com/package/remotion)
- `remotion` and `@remotion/renderer` declare licence "SEE LICENSE IN LICENSE.md"; `@remotion/captions` is MIT. [npm: @remotion/captions](https://www.npmjs.com/package/@remotion/captions)
- GitHub repo: 73,141 stars, last push 2026-11-14, not archived, 195 open issues (GitHub's count includes PRs). Description "Make videos programmatically with React". [GitHub: remotion-dev/remotion](https://github.com/remotion-dev/remotion)
- Licence text: "Individuals and small companies are allowed to use Remotion to create videos for free (even commercial), while a company license is required for for-profit organizations of a certain size." Free Licence eligibility: "an individual", "a for-profit organization with up to 3 employees", "a non-profit or not-for-profit organization", or "evaluating whether Remotion is a good fit". [Remotion LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)
- Licence disallows copying or modifying Remotion code "for the purpose of selling, renting, licensing, relicensing, or sublicensing your own derivate of Remotion". [Remotion LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)
- FAQ: free for "an individual, whether for personal or commercial use" and "an organization or team of individuals with up to 3 people". "There is no difference in functionality between the Free License and Company License." [Remotion licence FAQ](https://www.remotion.dev/docs/license/faq)
- FAQ: "educational institutions" and "government entities and public-sector bodies" need written permission from Remotion to use the Free Licence as an organisation. [Remotion licence FAQ](https://www.remotion.dev/docs/license/faq)
- Company Licence prices: "Remotion for Creators" costs "$25/month per person who makes videos with Remotion"; "Remotion for Automators" costs "$0.01 per render, with a minimum spend of $100/month"; combined minimum $100 per month; Enterprise has "a minimum spend of $500". [Remotion licence FAQ](https://www.remotion.dev/docs/license/faq); [Remotion pricing](https://www.remotion.dev/docs/license/pricing)
- Pricing page: "Remotion is completely free to use for any individual or small company - no catch." [Remotion pricing](https://www.remotion.dev/docs/license/pricing)
- A licence change is planned for Remotion 5.0: "Contractors also count towards team size", and the company licence becomes bound to new terms. The PR "Prepare Remotion 5.0" was opened 2024-04-22 and is still open. Remotion 5.0 is not released (npm latest is 4.0.543). [PR #3750](https://github.com/remotion-dev/remotion/pull/3750); [npm: remotion](https://www.npmjs.com/package/remotion)

**HyperFrames (HeyGen)** (it exists)
- npm package `hyperframes` 0.9.46, licence Apache-2.0, description "Make videos with code and AI agents: write HTML, render MP4. Open source." First published 2026-03-23; 633 versions published. Maintainers include a heygen.com address. [npm: hyperframes](https://www.npmjs.com/package/hyperframes)
- GitHub releases v0.9.44, v0.9.45 and v0.9.46 were all published on 2026-11-14 (06:50, 10:14 and 14:10 UTC). [GitHub releases](https://github.com/heygen-com/hyperframes/releases)
- GitHub repo: 84,215 stars, last push 2026-11-14, 281 open issues, tagline "Write HTML. Render video. Built for agents." [GitHub: heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- README: "a free, open-source framework for turning HTML, CSS, media, and seekable animations into deterministic MP4 videos"; "Apache 2.0 license, with no per-render fees or commercial-use thresholds". Requirements: "Node.js 22+, FFmpeg". [HyperFrames README](https://github.com/heygen-com/hyperframes)
- The Studio desktop app is free; "its Pro plan adds HeyGen's top video, image, voice and music models". Two of the core skills (`/reverse-any-video`, `/style-sampling`) are marked "HyperFrames Pro". [HyperFrames README](https://github.com/heygen-com/hyperframes)
- Language: compositions are HTML files with data attributes plus any seekable animation runtime (GSAP, CSS, Lottie, Three.js, Anime.js, WAAPI). "No React requirement, no proprietary timeline format." [HyperFrames README](https://github.com/heygen-com/hyperframes)

**Motion Canvas**
- npm `@motion-canvas/core` and `@motion-canvas/ffmpeg` latest are 3.17.2, MIT; registry entry modified 2025-02-16. [npm: @motion-canvas/core](https://www.npmjs.com/package/@motion-canvas/core)
- GitHub releases: v3.17.2 on 2024-12-14 and v3.18.0-alpha.0 on 2025-02-16; no later release. [Motion Canvas releases](https://github.com/motion-canvas/motion-canvas/releases)
- Commit history: the last feature and fix commits are dated 2025-02-16 (for example "feat(ui): bring back audio offset editing (#1166)"); the only later commit is "refactor(docs): update domain (#1231)" on 2026-07-02. [Motion Canvas commits](https://github.com/motion-canvas/motion-canvas/commits/main)
- GitHub repo: 19,826 stars, 178 open issues, not archived, MIT. [GitHub: motion-canvas/motion-canvas](https://github.com/motion-canvas/motion-canvas)
- Language: TypeScript, scenes are generator functions with JSX nodes (see the `makeScene2D(function* (view) {...})` examples). [Motion Canvas docs: Latex](https://motioncanvas.io/docs/latex)

**Revideo**
- npm `@revideo/core` and `@revideo/renderer` latest are 0.11.0, MIT, published 2026-07-10. Before that, the alpha line stopped at 0.10.5-alpha.1129 on 2025-04-20 and resumed with 0.10.5-alpha.1137 on 2026-07-09. [npm: @revideo/core](https://www.npmjs.com/package/@revideo/core)
- The repo `redotvideo/revideo` now resolves to `midrender/revideo`. 4,210 stars, 63 open issues. Last commit 2026-07-15 ("docs: add RELEASING.md (#397)"). A 2026-07-09 commit fixed package URLs "(havenhq → midrender)". [GitHub: midrender/revideo](https://github.com/midrender/revideo); [Revideo commits](https://github.com/midrender/revideo/commits/main)
- README: "Revideo is a rendering engine for creating videos in code. You describe a scene in TypeScript"; "Revideo borrows concepts from Remotion and Rive, but is, in its core, zero dep."; "It's the engine behind Midrender." Licence MIT. [Revideo README](https://github.com/midrender/revideo)
- Revideo "anonymously counts how many videos are rendered, via PostHog"; disable with `DISABLE_TELEMETRY=true`. [Revideo README](https://github.com/midrender/revideo)

**Manim Community Edition**
- PyPI `manim` latest is 0.22.1 (uploaded 2026-10-27); earlier: 0.22.0 (2026-10-08), 0.21.0 (2026-08-10), 0.20.1 (2026-02-27), 0.20.0 (2026-02-20), 0.19.2 (2026-01-17). `requires_python` is ">=3.11". [PyPI: manim](https://pypi.org/project/manim/)
- GitHub repo: 42,491 stars, 402 open issues, last push 2026-11-14, MIT. [GitHub: ManimCommunity/manim](https://github.com/ManimCommunity/manim)

**HTML capture and slideshow tools**
- `timecut` and `timesnap` are both at 0.3.3, BSD-3-Clause, registry entries last modified 2022-06-27. [npm: timecut](https://www.npmjs.com/package/timecut); [npm: timesnap](https://www.npmjs.com/package/timesnap)
- MoviePy latest is 2.2.1 (2025-05-21), MIT. [PyPI: moviepy](https://pypi.org/project/moviepy/)

### Inferences
- For this user (an individual student making a thesis companion video), the Remotion Free Licence applies at no cost. The "educational institutions need permission" clause targets the institution as licensee, not a student working as an individual. If the university itself were to own or commission the video, that clause could apply.
- HyperFrames is pre-1.0 and ships several releases per day. That means fast fixes, but also a higher chance that skills, flags or behaviour change between episodes. Pinning the CLI version per project is advisable.
- Motion Canvas is effectively dormant (about 21 months without a code change). Revideo has a single small maintainer team with a history of long gaps and an ownership or branding change (redotvideo, havenhq, midrender).

Summary table (all facts from the cited findings above):

| Tool | Version (date) | Language | Licence | Activity |
| --- | --- | --- | --- | --- |
| Remotion | 4.0.543 (2026-11-11) | React + TypeScript | Remotion License, free for individuals | Very active |
| HyperFrames | 0.9.46 (2026-11-14) | HTML + CSS + JS (GSAP etc.) | Apache-2.0 | Very active, pre-1.0 |
| Motion Canvas | 3.17.2 (2024-12-14) | TypeScript generators | MIT | Dormant since 2025-02 |
| Revideo | 0.11.0 (2026-07-10) | TypeScript generators | MIT, telemetry on | Intermittent |
| Manim CE | 0.22.1 (2026-10-27) | Python 3.11+ | MIT | Active |
| timecut | 0.3.3 (2022) | Node + Puppeteer | BSD-3-Clause | Unmaintained |
| MoviePy | 2.2.1 (2025-05-21) | Python | MIT | Slow |

### Gaps
- I did not find a Remotion 5.0 release date. PR #3750 has been open since April 2024.
- I did not check whether Remotion 4.0.543 officially supports the Node.js v26.8.2 installed on this Mac.

## 2. Using an existing audio file and syncing visuals and captions to Whisper word timestamps

### Takeaway
Remotion and HyperFrames both take an existing MP3 as a track and both have first-class word-level caption support. Remotion uses a typed `Caption[]` array with `createTikTokStyleCaptions()`. HyperFrames's `transcribe` command imports whisper.cpp JSON or OpenAI-style Whisper JSON directly and patches caption HTML for you. Motion Canvas syncs through editor-dragged "time events", which is a GUI step an agent cannot do. Manim and Revideo can play the audio, but neither has a built-in word-highlight caption component.

### Cited Findings

**Remotion**
- `<Audio>` (from `@remotion/media`) takes `src={staticFile('audio.mp3')}` and supports `trimBefore`, `trimAfter`, `volume`, `from` and `durationInFrames`. "During rendering, it extracts the exact audio using Mediabunny instead of FFmpeg. This keeps the audio in sync with Remotion's timeline." [Remotion docs: Audio](https://www.remotion.dev/docs/media/audio)
- The `Caption` type (since v4.0.216) has fields `text`, `startMs`, `endMs`, `timestampMs`, `confidence`, and (since v4.0.517) `pageBreakAfter`. "The text field is whitespace sensitive. You should include spaces in it, ideally before each word." Render with `white-space: pre`. [Remotion docs: Caption](https://www.remotion.dev/docs/captions/caption)
- Built-in transcription sources: `@remotion/install-whisper-cpp`, `@remotion/whisper-webgpu`, `@remotion/openai-whisper`, `@remotion/elevenlabs`. Parsers: `parseSrt()`, `parseVtt()`; serialiser `serializeSrt()`. [Remotion docs: Caption](https://www.remotion.dev/docs/captions/caption)
- `createTikTokStyleCaptions()` segments tokens into "pages"; "A high value for `combineTokensWithinMilliseconds` will fit many words on 1 page, while a low value will lead to word-by-word animation." It runs in browser, Node.js and Bun. [Remotion docs: createTikTokStyleCaptions](https://www.remotion.dev/docs/captions/create-tiktok-style-captions)
- Remotion's agent skills include `/remotion-captions` ("Guidance for captions and subtitles"). [remotion-dev/skills README](https://github.com/remotion-dev/skills)

**HyperFrames**
- Audio is an `<audio>` element with `data-start`, `data-duration`, `data-track-index`, `data-volume` and `src`. The renderer "seeks each frame in headless Chrome and encodes the result with FFmpeg, so the same input produces the same video." [HyperFrames README](https://github.com/heygen-com/hyperframes)
- `npx hyperframes transcribe` runs locally (Parakeet if installed, otherwise whisper.cpp; default Whisper model `small.en`). "Transcript files are imported and normalized instead: whisper.cpp JSON, OpenAI Whisper API JSON with word timestamps, SRT, and VTT all land as the same `[{text, start, end}]` word array in `transcript.json`. If the project has caption HTML, it is patched automatically." Word-level transcripts are grouped into cues at sentence boundaries; `--preserve-cues` keeps your own cues. [HyperFrames CLI reference](https://hyperframes.heygen.com/packages/cli)
- "Use your own recording: Add the file and say what it is ('this is the narration', ...)." Local transcription "costs nothing"; free captions use "Local transcription with your own agent (Parakeet or Whisper)". [HyperFrames guide: Voice and audio](https://hyperframes.heygen.com/guides/voice-and-audio)
- Captions guide: "captions timed to the words", designed cards ("titles, quotes, numbers, lower thirds") "synced to what's said", and keyword highlighting: "a punch word can carry an inline `emphasis`, an accent-color or active-word pop". [HyperFrames guide: Captions](https://hyperframes.heygen.com/guides/captions-and-recuts)
- Explainer guide: "When you supply a script, the runtime follows the spoken words"; you can tell the agent to "use my wording verbatim". [HyperFrames guide: Faceless explainer](https://hyperframes.heygen.com/guides/faceless-explainer)

**Motion Canvas**
- Audio is set once in `project.ts` with the `audio` property (for example `import audio from '../audio/voice.mp3'`); the offset is edited in the Video Settings tab or by SHIFT-dragging the track in the timeline. [Motion Canvas docs: Media](https://motioncanvas.io/docs/media)
- Time events: the docs name audio sync as "One of the pain points"; `waitUntil` pauses "without specifying the actual duration", and the delay is then edited "not through code, but through the editor". [Motion Canvas docs: Time events](https://motioncanvas.io/docs/time-events)
- Audio waveforms (#1158) and audio offset editing fixes (#1160, #1166) were the last audio work, in February 2025. [Motion Canvas commits](https://github.com/motion-canvas/motion-canvas/commits/main)

**Revideo**
- "`<Video/>` and `<Audio/>` components with audio export and frame-accurate synchronization." [Revideo README](https://github.com/midrender/revideo)
- The 2D component set includes `Audio`, `Video`, `Media`, `Txt`, `SVG`, `Latex`, `Code`, `CodeBlock` and others; no caption component is in the list. [Revideo 2D components](https://github.com/midrender/revideo/tree/main/packages/2d/src/lib/components)

**Manim CE**
- `Scene.add_sound(sound_file, time_offset=0, gain=None, gain_to_background=None)` adds a sound "starting at the current scene time". "All sounds of a scene are mixed into one track." "Any format PyAV can decode is supported." `gain_to_background` lowers earlier sounds while this one plays. [Manim source: scene.py](https://github.com/ManimCommunity/manim/blob/main/manim/scene/scene.py)
- Manim 0.22.0 release notes mention that `Scene.add_subcaption` and `Scene.add_sound` now delegate to the scene's (renamed) output object. [Manim v0.22.0 release](https://github.com/ManimCommunity/manim/releases/tag/v0.22.0)

**Community pipelines built on existing narration (secondary sources)**
- "video-talkcraft" is described as a Claude Code skill: "Hand it a script and a finished audio file, and it aligns word-level timestamps, writes a shot-by-shot storyboard, and renders the final piece with kinetic captions"; alignment defaults to FireRedASR2-CTC with faster-whisper as fallback. (search snippet) [AlphaSignal](https://alphasignal.ai/news/video-talkcraft-turns-claude-code-into-a-frame-perfect-video-director)

### Inferences
- The user already has Whisper word timestamps. For HyperFrames the JSON can likely be passed straight to `npx hyperframes transcribe <file>.json` if it is whisper.cpp JSON or OpenAI-format JSON; other Whisper outputs (for example faster-whisper or the user's own podcast-machine format) need a small converter to `[{text, start, end}]`. For Remotion, a 10-line script maps each word to `{text: " " + word, startMs, endMs, timestampMs: null, confidence}`.
- Both Remotion and HyperFrames let scene timing come straight from the timestamps (frames = seconds x 30). This avoids Motion Canvas's editor-only time events, which an agent cannot drag. In Motion Canvas or Revideo an agent would have to compute `waitFor(seconds)` values from the timestamps by hand, and recompute them after any audio edit.
- Manim has no word-highlight caption feature in what I read. Captions would need custom `Text` mobjects driven by the timestamps, or a separate ffmpeg subtitle burn-in step after rendering.

### Gaps
- I did not confirm the exact Whisper JSON flavour the user's pipeline produces, so direct import into HyperFrames is unverified.
- I found no first-party statement on audio drift over a 15-minute track for any tool. The only claims are Remotion's "keeps the audio in sync" (Mediabunny), Revideo's "frame-accurate synchronization" and HyperFrames's "deterministic" rendering.
- I did not research ffmpeg `subtitles`/ASS karaoke tags or MoviePy `TextClip` caption methods in primary docs.

## 3. Local rendering on Apple Silicon: install, dependencies, and render speed for 27,000 frames

### Takeaway
Remotion, HyperFrames and Revideo all render by driving headless Chrome and encoding with FFmpeg; Manim needs Cairo, pkg-config and optionally MacTeX; Motion Canvas renders from its browser editor. The only first-party timing figure I found is HyperFrames's 300 frames at 1080p in 9.8 s (good case) or 25.0 s (heavy CSS). Scaled to 27,000 frames, that is about 15 to 38 minutes per episode. No tool publishes Apple Silicon frames-per-second numbers.

### Cited Findings

**Target machine (local check, 2026-11-14)**
- CPU "Apple M4 Max", `hw.ncpu` = 16, `hw.memsize` = 51539607552 bytes (48 GiB). Node.js v26.8.2, npm and ffmpeg are installed under `/opt/homebrew/bin`.

**Remotion**
- Local concurrency "refers to how many browser tabs are opened in parallel during a render. Each Chrome tab renders web content and then screenshots it." "too high concurrency will lead to diminishing returns and to overload of the machines, which might crash a render." [Remotion docs: Concurrency](https://www.remotion.dev/docs/terminology/concurrency)
- `renderMedia()` concurrency: "Default is half of the CPU threads available, capped at 8." [Remotion docs: renderMedia](https://www.remotion.dev/docs/renderer/render-media)
- Performance tips: `png` image format "is slower than `jpeg`"; VP8 and VP9 "are very slow at encoding"; higher resolutions are slower; use `npx remotion benchmark` to find the best concurrency; `--log=verbose` lists the slowest frames. [Remotion docs: Performance](https://www.remotion.dev/docs/performance)
- GPU-using features: WebGL, 2D canvas, and CSS such as `box-shadow`, gradients, `filter: blur()`. "Compute instances in the cloud do not have a GPU and may take a long time to render these effects." [Remotion docs: Performance](https://www.remotion.dev/docs/performance)
- `npx remotion benchmark` "Measures render time by running a render multiple times", optionally across concurrency values. [Remotion docs: benchmark](https://www.remotion.dev/docs/cli/benchmark)
- HeyGen's comparison reports that a Remotion project made by Claude Code installed "about 950 MB of `node_modules`". (vendor source, competitor) [HyperFrames vs Remotion](https://hyperframes.heygen.com/guides/hyperframes-vs-remotion)

**HyperFrames**
- Requirements "Node.js 22+, FFmpeg"; `npx hyperframes doctor` checks the setup. [HyperFrames guide: Claude Code](https://hyperframes.heygen.com/guides/with-claude-code)
- Measured example: "25.0s against 9.8s, taken as the median of three runs at 1920x1080 over 300 frames. One CSS declaration is the whole difference". The video is titled "timed on this machine"; the machine is not named. [HyperFrames guide: Performance](https://hyperframes.heygen.com/guides/performance)
- `--workers, -w`: "1–24 workers. Each is a separate Chrome, roughly 256 MB. Auto weighs cores, memory, frame count, and cost." [HyperFrames CLI reference](https://hyperframes.heygen.com/packages/cli)
- Defaults: MP4, 1920×1080, 30 fps, `looks` quality (CRF 16). `--quality draft` gives a fast review render. Lossless PNG capture: "a text and UI composition took about twice as long as the default render, and full-frame footage about three and a half times as long". [HyperFrames guide: Rendering](https://hyperframes.heygen.com/guides/rendering)
- Local rendering "can use the computer's browser GPU". AWS Lambda is recommended for renders "too long or too large for one host", naming "multi-minute videos, 4K masters, or large parallel batches". `--docker` gives a controlled Chrome, FFmpeg and font environment. [HyperFrames guide: Rendering](https://hyperframes.heygen.com/guides/rendering)

**Revideo**
- Headless rendering with `renderVideo()` "runs anywhere Node and a headless browser run"; "Parallelized rendering: split a render across workers to cut wall-clock time". [Revideo README](https://github.com/midrender/revideo)
- The parallel rendering PR (#74, merged 2024-04-29) renamed the option to `workers` and made the ffmpeg exporter default; it gives no speed numbers. [Revideo PR #74](https://github.com/redotvideo/revideo/pull/74)
- The 0.11.0 release includes "fix: decouple editor plugin injection from core so headless renders work (#392)". [Revideo commits](https://github.com/midrender/revideo/commits/main)

**Motion Canvas**
- Rendering is started from the Video Settings tab of the editor. [Motion Canvas docs: Rendering](https://motioncanvas.io/docs/rendering)
- The FFmpeg exporter "is still relatively new and may not have all the features you need"; FFmpeg "will be installed automatically together with the exporter" (`npm install --save @motion-canvas/ffmpeg`). The image-sequence exporter writes PNG, JPEG or WebP. [Motion Canvas docs: Video (FFmpeg)](https://motioncanvas.io/docs/rendering/video); [Motion Canvas docs: Image sequence](https://motioncanvas.io/docs/rendering/image-sequence)

**Manim CE**
- macOS install: `brew install cairo pkg-config`, then `uv init manimations`, `cd manimations`, `uv add manim`. LaTeX is optional; on macOS the docs recommend the MacTeX distribution. [Manim docs: Installation with uv](https://docs.manim.community/en/stable/installation/uv.html)
- v0.21.0: "Speed up Cairo renderer by 2.2x on animation-heavy scenes" (PR #4695). [Manim v0.21.0 release](https://github.com/ManimCommunity/manim/releases/tag/v0.21.0)
- v0.22.0: "the OpenGL renderer now writes files by default, just like Cairo", plus OpenGL fixes and `Mobject` add/remove speed-ups. [Manim v0.22.0 release](https://github.com/ManimCommunity/manim/releases/tag/v0.22.0)
- Searches found no controlled Cairo vs OpenGL timing benchmark. (search snippet) [Search result: slama.dev on OpenGL](https://slama.dev/manim/opengl-and-interactivity)

### Inferences
- Render-time estimate for one 15-minute episode at 1080p 30 fps (27,000 frames), scaling HyperFrames's published rate linearly: good case 300 frames per 9.8 s = 30.6 fps, so 27,000 / 30.6 = about 882 s (about 15 min); heavy-CSS case 300 frames per 25.0 s = 12 fps, so 27,000 / 12 = 2,250 s (about 38 min). The source machine and worker count are unknown, so treat this as an order of magnitude only.
- Remotion uses the same method (many Chrome tabs taking screenshots, then FFmpeg), with up to 8 tabs by default on this 16-thread M4 Max. A similar order of magnitude (tens of minutes per episode) is a reasonable working assumption, but it is not sourced; run `npx remotion benchmark` on a 1-minute test composition and multiply by 15.
- Diagram-style scenes (flat SVG, text, few blurs or shadows) are close to HyperFrames's fast case. Avoiding large `filter: blur()`, `backdrop-filter` and many shadows is the main speed lever in both Chrome-based tools.
- Memory: HyperFrames workers at about 256 MB each means 8 workers is about 2 GB, well inside 48 GiB. Long videos also need disk space for frames or segments, which the CLI reference says scales with workers times `HF_SEGMENT_FRAMES`.
- Manim render time depends on scene complexity and is not predictable from the sources. Manim renders each animation separately, so a 15-minute video is many short renders, and edits re-render only part of it (this caching behaviour is from general knowledge, not from a source fetched here).
- An ffmpeg-only slideshow (static PNG diagrams plus the MP3 plus burned-in subtitles) is the fastest option to render, because most frames are copies of a still image; it is also the least animated.

### Gaps
- No primary source gives Remotion, Revideo, Motion Canvas or Manim frames per second on any Apple Silicon Mac. A 1-minute local benchmark per candidate is the only reliable way to get this number.
- I found no GitHub issue or doc on Remotion memory use for 15-minute-plus renders.
- I did not check whether Homebrew `cairo` and `pkg-config` are already installed on this Mac.

## 4. Fit for technical diagrams (SVG, text, math, charts, transitions, reusable components)

### Takeaway
Chrome-based tools (Remotion, HyperFrames) get full web SVG, CSS typography and web fonts, plus large component libraries, but have no official LaTeX package (KaTeX or MathJax must be added). Motion Canvas and Revideo ship a MathJax `<Latex>` component and vector primitives. Manim is the strongest for math and vector geometry (cosine similarity, vectors), with LaTeX and Typst math.

### Cited Findings
- Remotion packages include `@remotion/transitions`, `@remotion/shapes`, `@remotion/paths`, `@remotion/layout-utils`, `@remotion/animation-utils`, `@remotion/lottie`, `@remotion/three`, `@remotion/skia`, `@remotion/rive` and `@remotion/google-fonts`. [Remotion packages folder](https://github.com/remotion-dev/remotion/tree/main/packages)
- Remotion docs index lists "@remotion/transitions", "Captions", "Effects", "@remotion/shapes" and "Using fonts", plus "Remotion Elements: Editable video building blocks". [Remotion llms.txt](https://www.remotion.dev/llms.txt)
- A filename search of the Remotion docs tree for latex, katex or mathjax found only `animation-math.mdx` (interpolation maths) and font pages; no official math-typesetting package. [Remotion docs tree](https://github.com/remotion-dev/remotion/tree/main/packages/docs/docs)
- HyperFrames catalog: "About 450 ready-made blocks and components installed as editable source: transitions, overlays, titles, kinetic type, captions, charts, maps, 3D, camera moves", for example `npx hyperframes add data-chart`. Animation adapters: GSAP, CSS, Lottie, Three.js, Anime.js, WAAPI. [HyperFrames README](https://github.com/heygen-com/hyperframes)
- A filename search of the HyperFrames repo found no KaTeX, MathJax or LaTeX files. [GitHub: heygen-com/hyperframes](https://github.com/heygen-com/hyperframes)
- HyperFrames `--chroma-subsampling 444` "keeps full-resolution colour for thin coloured text and UI" (slower; many players cannot decode it). [HyperFrames CLI reference](https://hyperframes.heygen.com/packages/cli)
- Motion Canvas has a `<Latex>` component that can animate between formulas (`tex().tex('...', 1)`), plus documented `Bezier`, `Code`/`CodeBlock`, `Path` and `Spline` components. [Motion Canvas docs: Latex](https://motioncanvas.io/docs/latex); [Motion Canvas components docs](https://github.com/motion-canvas/motion-canvas/tree/main/packages/docs/docs/components)
- Motion Canvas has an advanced guide on custom fonts (`custom-font.mdx`). [Motion Canvas advanced docs](https://github.com/motion-canvas/motion-canvas/tree/main/packages/docs/docs/advanced)
- Revideo's `Latex` component imports `mathjax-full`; its component set also has `SVG`, `Path`, `Grid`, `Icon`, `Code`, `CodeBlock`, `Rive`, `Img` and `Video`. [Revideo Latex.ts](https://github.com/midrender/revideo/blob/main/packages/2d/src/lib/components/Latex.ts); [Revideo 2D components](https://github.com/midrender/revideo/tree/main/packages/2d/src/lib/components)
- Manim installs LaTeX optionally (MacTeX recommended on macOS) and lists the LaTeX packages a minimal install needs. [Manim docs: Installation with uv](https://docs.manim.community/en/stable/installation/uv.html)
- Manim 0.22.0 release notes include a fix to "Preserve the layout of `MathTypst` capture groups", which shows Typst math support exists. [Manim v0.22.0 release](https://github.com/ManimCommunity/manim/releases/tag/v0.22.0)
- Manim's Cairo and OpenGL renderers can draw the same scene differently (Line3D orientation bug, open since 2025-07-21). [Manim issue #4341](https://github.com/ManimCommunity/manim/issues/4341)

### Inferences
- The diagrams in scope (pipeline boxes and arrows, a threshold bar, timelines, file and quote cards, captions) are mostly layout and typography, which HTML/CSS/SVG does best. Only the vector and cosine-similarity illustrations need maths-style geometry; these are simple enough to draw as SVG in any tool, or to pre-render as short Manim clips and embed as video.
- A hybrid is possible: Manim for one or two math clips, embedded as `<Video>` or `<video>` inside a Remotion or HyperFrames timeline.
- KaTeX can be loaded as a script or npm package in either Chrome-based tool, but I found no first-party guide for it.

### Gaps
- No primary source compared text rendering quality between Cairo/Pango (Manim), canvas (Motion Canvas, Revideo) and Chrome DOM (Remotion, HyperFrames).

## 5. How well an AI coding agent (Claude Code) can author each tool

### Takeaway
Remotion and HyperFrames both ship official Claude Code plugins and agent skills, and both state they were designed for agent use. Remotion shut down its hosted MCP server on 2026-10-26 in favour of skills. Revideo only claims that "Claude or Codex can produce" scenes; Motion Canvas has only a third-party skill; I found no official Manim agent skill.

### Cited Findings

**Remotion**
- Agent Skills install: `npx skills add remotion-dev/skills`, or `gh skill install remotion-dev/skills`, or offered by `bun create video`. Skills: `/remotion-best-practices`, `/remotion-create`, `/remotion-markup`, `/remotion-studio`, `/remotion-render`, `/remotion-maps`, `/remotion-captions`, `/remotion-saas`, `/remotion-interactivity`, `/remotion-docs`, `/remotion-license` (from v4.0.540), `/remotion-upgrade`, `/remotion-multimedia`. "These skills are useful for AI agents like Claude Code, Codex, Kimi Code or Cursor." [remotion-dev/skills README](https://github.com/remotion-dev/skills)
- The skills repo has 7,028 stars, last push 2026-11-11. [GitHub: remotion-dev/skills](https://github.com/remotion-dev/skills)
- Claude Code plugin: `claude plugin marketplace add remotion-dev/claude-code-plugin`, then `claude plugin install remotion@remotion`; usage example `/remotion:remotion-create Make a promo video for a record store`. [Remotion docs: Claude Code plugin](https://www.remotion.dev/docs/ai/claude-code-plugin)
- "The hosted Remotion MCP server was shut down on October 26, 2026"; reasons include "Remotion paid the token costs for MCP requests" and "agents did not invoke them reliably". Replacement: `npx remotion skills add` and `/remotion-docs`. [Remotion docs: MCP (shut down)](https://www.remotion.dev/docs/ai/mcp)
- Remotion publishes an `llms.txt` index that links Markdown versions of each docs page. [Remotion llms.txt](https://www.remotion.dev/llms.txt)

**HyperFrames**
- Claude Code plugin: `claude plugin marketplace add heygen-com/hyperframes`, then `claude plugin install hyperframes@hyperframes`; or standalone `npx skills add heygen-com/hyperframes` / `npx hyperframes skills update`. 9 skills; core set `/hyperframes`, `/hyperframes-cli`, `/hyperframes-registry`, `/media-use`, `/reverse-any-video`, `/style-sampling`. [HyperFrames README](https://github.com/heygen-com/hyperframes)
- "The skills teach agents the HyperFrames production loop: plan the video, write valid HTML, wire seekable animations, add media, lint, preview, and render." "Agent-friendly: agents already write HTML, and the CLI is non-interactive by default." [HyperFrames README](https://github.com/heygen-com/hyperframes)
- HeyGen ran one test with "Claude Code (Opus 5.5)", one run per tool, same 15-second prompt. Remotion: "12 min 30 s", "10 TypeScript files, 1,037 lines", "about 950 MB of `node_modules`", sound "none". HyperFrames: "11 min 50 s", "4 HTML files, 822 lines", installed "nothing", "a music bed and five sound effects it chose". Their own caveat: "a single run decides nothing about quality". (vendor source, competitor of Remotion) [HyperFrames vs Remotion](https://hyperframes.heygen.com/guides/hyperframes-vs-remotion)
- HeyGen's framing of the difference: in Remotion "You do the timing math yourself, in frames"; in HyperFrames "The markup declares when things are on screen. A GSAP timeline declares how they move." [HyperFrames vs Remotion](https://hyperframes.heygen.com/guides/hyperframes-vs-remotion)
- A `/remotion-to-hyperframes` skill exists to port Remotion (and Motion Canvas, Lottie, Three.js) projects. [HyperFrames README](https://github.com/heygen-com/hyperframes)

**Revideo, Motion Canvas, Manim**
- Revideo README: "A scene is plain TypeScript, so Claude or Codex can produce one from a prompt." No skills or plugin are mentioned. [Revideo README](https://github.com/midrender/revideo)
- A third-party "motion-canvas-agent" skill can trigger renders, seek frames and take screenshots over HTTP but needs a live editor connection. (search snippet) [skills.sh: motion-canvas-agent](https://skills.sh/videozero/skills/motion-canvas-agent)

**Community reports (secondary)**
- A guide describes Claude Code writing the video as React code in a Remotion project set up with Remotion's Agent Skills, previewing in Studio and rendering from the CLI. (search snippet) [VloggingPro: agentic Remotion videos](https://vloggingpro.com/ai/workflows/agentic-remotion-videos/)
- `digitalsamba/claude-code-video-toolkit` is an open-source Claude Code video toolkit that includes a Playwright recording skill. (search snippet) [claude-code-video-toolkit README](https://cdn.jsdelivr.net/gh/digitalsamba/claude-code-video-toolkit@main/README.md); [skillselion: playwright-recording](https://skillselion.com/skills/digitalsamba/claude-code-video-toolkit/playwright-recording)
- Video-talkcraft (Claude Code skill, script plus finished audio to kinetic-caption video): see Section 2. (search snippet) [AlphaSignal](https://alphasignal.ai/news/video-talkcraft-turns-claude-code-into-a-frame-perfect-video-director)

### Inferences
- For "Claude Code writes most of it", Remotion and HyperFrames are the clear front-runners: official skills, a CLI an agent can run without prompts, and a preview loop. HyperFrames has a small edge for this exact job (local transcript import, caption patching, catalog charts and cards, plain HTML that Claude can also check with a browser). Remotion has the edge in maturity, typed captions API and a much longer track record.
- Remotion's frame-number model maps cleanly to word timestamps (`Math.round(startMs / 1000 * 30)`), so the "timing math in frames" point from HeyGen is not a real obstacle when timestamps already exist.
- Motion Canvas's editor-driven sync and editor-only rendering fit poorly with an agent that works in a terminal.
- Manim is well known to LLMs from years of public examples, but a 15-minute narrated video in Manim is a long Python program with no caption tooling, and render-check-fix loops are slower.

### Gaps
- I found no independent (non-vendor) side-by-side test of agent success rates across these tools.
- I did not find official Manim agent skills or an official `llms.txt` for Manim, Motion Canvas or Revideo; absence is from searches, not a confirmed statement.

## 6. Weaknesses and gotchas

### Takeaway
The main risks are: Motion Canvas has no supported headless render path and is dormant; generic HTML screen capture on macOS is not frame-accurate (the deterministic Chrome API is not available on macOS); HyperFrames is pre-1.0 and changes daily; Remotion is heavy to install and its licence changes for companies in 5.0; Revideo has telemetry on by default and an unstable maintainer history.

### Cited Findings

**Motion Canvas**
- Issue "Render projects headlessly" (#415) has been open since 2023-02-25; it still received "+1" style comments on 2026-01-15 and 2026-04-14. [Motion Canvas issue #415](https://github.com/motion-canvas/motion-canvas/issues/415)
- Issue #1218 (2025-10-14, Motion Canvas 3.17.2): "No documented CLI method for headless rendering"; "`Renderer` class exists but lacks documentation for standalone usage". Only reply: "Did you ever figure this out?" [Motion Canvas issue #1218](https://github.com/motion-canvas/motion-canvas/issues/1218)
- The image-sequence exporter relies on browser capabilities: "WebP may not work on Safari or older browsers". [Motion Canvas docs: Image sequence](https://motioncanvas.io/docs/rendering/image-sequence)

**HTML capture tools (timecut, Playwright, Puppeteer)**
- `puppeteer-capture` uses `HeadlessExperimental.beginFrame` for deterministic frames; this is "exclusive to `chrome-headless-shell`" and "not available in `--headless=new`"; its platform table lists "Linux, Windows" only; the domain is "Experimental, meaning it can change without notice". [puppeteer-capture README](https://cdn.jsdelivr.net/npm/puppeteer-capture@1.58.0/README.md)
- `playwright-capture` (virtual-time recording via `beginFrame`) is described as "Not available on macOS without Docker". (search snippet) [pkgstats: playwright-capture](https://www.pkgstats.com/pkg:playwright-capture)
- Playwright's built-in `recordVideo` uses a hardcoded VP8 encoder. (search snippet) [DEV: Replacing Playwright's hardcoded VP8 encoder](https://dev.to/mutsuntsai/replacing-playwrights-hardcoded-vp8-encoder-a-deep-dive-into-pagescreencast-43ee)
- timecut and timesnap have had no release since 2022. [npm: timecut](https://www.npmjs.com/package/timecut)

**HyperFrames**
- Heavy CSS can make renders 2.5 times slower (25.0 s vs 9.8 s for the same 300 frames). [HyperFrames guide: Performance](https://hyperframes.heygen.com/guides/performance)
- The rendering guide points multi-minute videos to Lambda rather than one host, and recommends `--docker` when "a controlled Chrome, FFmpeg, and font environment matters". [HyperFrames guide: Rendering](https://hyperframes.heygen.com/guides/rendering)
- The README example loads GSAP from `cdn.jsdelivr.net`; the npm package also ships a `hyperframes-localize-fonts` binary. [HyperFrames README](https://github.com/heygen-com/hyperframes); [npm: hyperframes](https://www.npmjs.com/package/hyperframes)
- Skills from `skills add` "can lag `main` by hours"; `npx hyperframes skills update` installs skills matching the CLI version. [HyperFrames README](https://github.com/heygen-com/hyperframes)
- Some features (`/reverse-any-video`, `/style-sampling`, HeyGen voices and music) need the paid Pro plan. [HyperFrames README](https://github.com/heygen-com/hyperframes)

**Remotion**
- Older video tags `<Html5Video>` and `<OffthreadVideo>` "are not optimized"; use `<Video>` from `@remotion/media`. [Remotion docs: Performance](https://www.remotion.dev/docs/performance)
- Captions break if words lack leading spaces: "omitting them will cause the entire text to merge into a single line or page". [Remotion docs: createTikTokStyleCaptions](https://www.remotion.dev/docs/captions/create-tiktok-style-captions)
- Too high concurrency "might crash a render". [Remotion docs: Concurrency](https://www.remotion.dev/docs/terminology/concurrency)
- 5.0 licence: contractors will count towards team size. [PR #3750](https://github.com/remotion-dev/remotion/pull/3750)

**Revideo**
- Telemetry is on by default (PostHog); opt out with `DISABLE_TELEMETRY=true`. [Revideo README](https://github.com/midrender/revideo)
- Headless renders needed a fix in 0.11.0 (#392), and npm publishing paused from 2025-04-20 to 2026-07-09. [Revideo commits](https://github.com/midrender/revideo/commits/main); [npm: @revideo/core](https://www.npmjs.com/package/@revideo/core)

**Manim CE**
- Needs Python 3.11 or newer, Homebrew `cairo` and `pkg-config`, and (for LaTeX) MacTeX. [PyPI: manim](https://pypi.org/project/manim/); [Manim docs: Installation with uv](https://docs.manim.community/en/stable/installation/uv.html)
- Renderer differences between Cairo and OpenGL are a known open bug class. [Manim issue #4341](https://github.com/ManimCommunity/manim/issues/4341)
- Sounds that fall before the scene start or after its end "are cut too"; skipped sections cut the sound like the video. [Manim source: scene.py](https://github.com/ManimCommunity/manim/blob/main/manim/scene/scene.py)

### Inferences
- A hand-rolled Playwright or Puppeteer capture on macOS will either run in real time (risk of dropped frames and audio drift) or need Docker or Linux for `beginFrame`. Remotion and HyperFrames already solve frame-by-frame seeking, so writing a custom capture tool is not worth it.
- Font loading is a risk in all Chrome-based tools: a font that is not loaded before the screenshot gives a fallback font in some frames. Bundling fonts locally (HyperFrames's localize-fonts tool, Remotion's fonts APIs) avoids CDN timing problems.
- For the user's thesis podcast, security-minded hygiene suggests disabling Revideo telemetry if used, and pinning versions of fast-moving tools.

### Gaps
- I found no GitHub issues on audio drift for long renders in Remotion or HyperFrames (my issue searches returned no matches, which may reflect search limits, not absence).
- I found no reports of Remotion memory problems on 15-minute renders.
- I did not test any tool on this Mac, so no measured local render times exist yet.
