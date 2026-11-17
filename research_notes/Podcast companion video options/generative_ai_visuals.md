# Generative AI image and video models as visual sources for a 15-minute 1080p thesis explainer (state as of 14 November 2026)

Notes on method. Research date: 14 November 2026. Most facts come from primary pages (Google AI Studio docs, OpenAI developer docs, Runway, Recraft, BFL, Luma, YouTube Help, arXiv) that I opened. Where a fact comes only from a search-result summary (page not opened), the line says "(search summary, page not opened)". Several primary pages returned HTTP 403 (openai.com/api/pricing, help.openai.com, docs.midjourney.com); those gaps are listed. The old `ai.google.dev/gemini-api/docs/...` URLs now 301-redirect to `aistudio.google.com/docs/...`; I cite the new URLs. Model names in 2026 changed a lot since mid-2025: Veo, Imagen 4 and Sora 2 are mostly gone from the developer APIs, so many names in the original brief are now historical.

## 1. Current models, API access, clip length, resolution, prices, free tiers, and what the existing Gemini API key unlocks

### Takeaway
On the Gemini API (the same key George uses for TTS), Google's current video model is **Gemini Omni 1.2 Flash** (`gemini-omni-1.2-flash`, released 5 Nov 2026), 3-15 s clips, 360p to 4K (1080p and 4K are upscaled), about $0.10 per second at 1080p. Veo 3.1 previews and Imagen 4 are shut down on the Gemini API. Image generation is now the "Nano Banana" family, from $0.0336 per 1K image. None of these image or video models has a free tier on the Gemini API. OpenAI's Sora 2 API was shut down on 24 Sep 2026, so OpenAI now offers images only (gpt-image-2 / 2.5 / 2.6).

### Cited Findings

**Google, Gemini API (AI Studio key): video**
- `gemini-omni-1.2-flash` is listed as Active, released Nov 5, 2026, no shutdown date announced. `gemini-omni-1.1-flash` (released Aug 27, 2026) has a shutdown date of Dec 3, 2026 and auto-routes to 1.2. `gemini-omni-flash-preview` (Jun 30, 2026) shut down Oct 22, 2026. [Gemini API deprecations](https://aistudio.google.com/docs/deprecations)
- Veo on the Gemini API: `veo-3.1-generate-preview`, `veo-3.1-fast-generate-preview` (both released Oct 15, 2025) and `veo-3.1-lite-generate-preview` (Mar 31, 2026) shut down Oct 22, 2026; `veo-3.0-generate-001`, `veo-3.0-fast-generate-001` and `veo-2.0-generate-001` shut down Jun 30, 2026. Listed replacement: `gemini-omni-1.2-flash`, or "GA Veo models on Gemini Enterprise Agent Platform". [Gemini API deprecations](https://aistudio.google.com/docs/deprecations); the video guide confirms the Veo 3.1 previews "were shut down in the Gemini API on October 22, 2026". [Gemini API video guide](https://aistudio.google.com/docs/video)
- Omni 1.2 Flash specs: duration 3s to 15s (default 10s; over 15s returns an invalid-argument error); resolutions 360p, 720p (default), 1080p and 4K, with 1080p and 4K described as upscaled; aspect ratios 16:9 (default) and 9:16; generates "synchronized video and native audio"; image-to-video supported; first/last-frame interpolation for 3-10 s clips; extension adds 3-10 s per turn up to a 30 s total; multi-turn editing via `previous_interaction_id`. [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- Omni regional limits: extending uploaded videos and editing uploaded videos are not available in the EEA, Switzerland and the UK; images containing minors cannot be uploaded or edited in the EEA, Switzerland or the UK. [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- Omni 1.2 Flash price: "$12.00 per 1M output tokens for video", free tier "Not available". The fetched summary gives effective rates of ~$0.023/s (360p), ~$0.07/s (720p), ~$0.104/s (1080p, upsampled), ~$0.209/s (4K, upsampled); these per-second values may be derived from the token rate rather than printed on the page. Omni 1.1 Flash: $17.50 per 1M output tokens, about $0.10/s. [Gemini API pricing](https://aistudio.google.com/docs/pricing)
- Cross-check: Artificial Analysis lists Gemini Omni Flash 1.2 at $6.26 per minute (about $0.104/s). [AA text-to-video leaderboard](https://artificialanalysis.ai/video/leaderboard/text-to-video). Runway's API resells `gemini_omni_flash_1.2` at 2 / 7 / 10 / 21 credits per second for 360p / 720p / 1080p / 4K, at $0.01 per credit, plus 1 credit per reference image or keyframe. [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- Third-party note (older): the June 2026 Omni preview was described as 3-10 s, 720p, 24 FPS; ComfyUI docs say Omni Flash outputs 720p at 24 FPS with audio. Frame rate is not stated on Google's Omni page. [ComfyUI Gemini Omni node](https://docs.comfy.org/built-in-nodes/GeminiVideoOmniV2) (search summary, page not opened)

**Google, Veo 3.1 outside the Gemini API**
- Veo 3.1 GA (`veo-3.1-generate-001`, `veo-3.1-fast-generate-001`, released Nov 17, 2025) is documented on Vertex AI / Gemini Enterprise Agent Platform. [Vertex AI Veo 3.1 docs](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/veo/3-1-generate) (search summary, page not opened)
- Reported Veo 3.1 per-second prices (with audio): Standard $0.40/s at 720p and 1080p, $0.60/s at 4K; Fast $0.10 / $0.12 / $0.30; Lite $0.05 (720p) and $0.08 (1080p). [Layer3Labs Veo pricing guide, updated Sep 27, 2026](https://www.layer3labs.io/guides/veo-3-pricing); [ecorpit](https://ecorpit.com/sora-2-videos-api-shutdown-migration-cost-2026/) (both third-party, search summary). Runway resells `veo3.1` at 40 credits/s with audio or 20 without, and `veo3.1_fast` at 15 / 10 credits/s ($0.01/credit). [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- Conflict: one aggregator and a fal endpoint notice say GA Vertex Veo shuts down "on or after November 17, 2026"; another search found no such notice. Not verified on a Google page. [usagepricing.com fal notice](https://www.usagepricing.com/blueprint/activity/fal-ai-2026-10-15-veo-31-deprecation-date) (search summary)

**Google, Gemini API: images**
- Active image models and prices (standard tier): `gemini-nano-banana-2.1` (Nano Banana 2.1, released Oct 6, 2026): $30.00 per 1M image output tokens; 1K $0.0336, 2K $0.0504, 4K $0.113; Batch half price ($0.0168 / $0.0252 / $0.0567). `gemini-3.1-flash-image` (Nano Banana 2): $60.00 per 1M; 0.5K $0.045, 1K $0.067, 2K $0.101, 4K $0.151. `gemini-3.1-flash-lite-image` (Nano Banana 2 Lite): 1K $0.0336. `gemini-3-pro-image` (Nano Banana Pro): $120.00 per 1M; 1K/2K $0.134, 4K $0.24. `gemini-2.5-flash-image` (original Nano Banana, marked deprecated): $0.039 per image up to 1024x1024. Free tier: "Not available" for all of them. [Gemini API pricing](https://aistudio.google.com/docs/pricing)
- `gemini-2.5-flash-image` has a shutdown date of Mar 15, 2027. All Imagen 4 models (`imagen-4.0-generate-001`, `-ultra-`, `-fast-`) shut down Aug 17, 2026; replacement `gemini-nano-banana-2.1`. [Gemini API deprecations](https://aistudio.google.com/docs/deprecations)
- "Thinking is enabled by default for Gemini 3 image models and cannot be disabled in the API. Thinking tokens are billed by default." [Gemini API image generation guide](https://aistudio.google.com/docs/image-generation)
- Paid-tier data use: under the Gemini API terms, for Paid Services "Google doesn't use your prompts ... or responses to improve our products"; for Unpaid Services Google uses submitted content and responses "to provide, improve, and develop" its products, and human reviewers may read them. Age requirement: 18+. Terms "Effective March 23, 2026". [Gemini API Additional Terms](https://aistudio.google.com/docs/terms)

**OpenAI**
- OpenAI deprecations page: the Videos API, `sora-2`, `sora-2-pro` and dated snapshots were shut down Sep 24, 2026 (notice Mar 24, 2026), with "No one-to-one replacement". `dall-e-2` and `dall-e-3` shut down May 12, 2026. `gpt-image-1` shut down Oct 23, 2026 (replacement `gpt-image-2.5-sunburst` or `gpt-image-2.5-flare`). `gpt-image-1-mini` is scheduled for Dec 1, 2026 and `gpt-image-2` for Feb 10, 2027. [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)
- Historical Sora 2 API prices (now unusable): sora-2 720p $0.10/s; sora-2-pro 720p $0.30/s, 1792x1024 $0.50/s; sources disagree on 1080p ($0.70/s vs $0.50/s). [benchlm Sora pricing](https://benchlm.ai/media-pricing/sora); [eesel, final rates after shutdown](https://eesel.ai/blog/sora-2-in-the-api-pricing) (search summary)
- Image token prices (per 1M tokens, standard): gpt-image-2.6-sunburst / -flare, gpt-image-2.5-sunburst / -flare and gpt-image-2: image input $8.00, image output $30.00; gpt-image-1.5: output $32.00; gpt-image-1-mini: output $8.00. Batch is half. [OpenAI pricing](https://developers.openai.com/api/docs/pricing)
- Per-image estimates for GPT-Image-2: Low $0.006 (1024x1024) / $0.005 (1024x1536 or 1536x1024); Medium $0.053 / $0.041; High $0.211 / $0.165. GPT Image 1.5 High: $0.133 / $0.2. GPT Image 1 mini High: $0.036 / $0.052. GPT-Image-2.6 costs are given only via a calculator. Max size for 2.5/2.6: no edge over 3840 px, total 655,360 to 8,294,400 pixels; above 2560x1440 is "experimental". [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- Free tier for OpenAI image API: not found on the pages I opened (see Gaps).

**Runway, Kling, Luma, Pika, FLUX and others (video)**
- Runway API: "$0.01 per credit". Credits per second include: `gen4.5` 12, `gen4_turbo` 5, `aleph2` 28; `kling3.0_standard` 9 (no audio) / 13 (audio); `kling3.0_pro` 12 / 17; `kling_4` 720p 12.56 (list 15.7) and 1080p 18.8 (list 23.5), "20% off through Nov 30, 2026 UTC"; `wan3` 5 / 10 / 20 at 480p / 720p / 1080p; `seedance2_5` 20 / 30 / 68 / 110 at 480p / 720p / 1080p / 4K (80-credit minimum); `hailuo3` 10 / 15 at 768p / 2K. [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- Kling direct API: no official Kuaishou price page found. One source cites Kling's VIDEO 3.0 guide (Feb 6, 2026) at 6 and 8 credits/s (720p / 1080p, no audio), 9 and 12 with native audio. Resellers quote about $0.084/s (standard) and $0.112/s (pro, no sound). [aireiter Kling 3 pricing](https://aireiter.com/blog/kling-3-api-pricing-guide-2026); [302.ai Kling V3](https://302.ai/product/detail/wavespeed-kwaivgi-kling-video-v3-text-to-video) (search summary)
- Luma Ray 3.2 (Luma Agents API), credits per generation, SDR text/image-to-video: 360p draft 20 (5 s) / 60 (10 s); 540p 50 / 150; 720p 100 / 300; 1080p 400 / 1200. Rates are "subject to change ahead of general availability". The page does not state the dollar value of a credit. [Luma API pricing](https://docs.agents.lumalabs.ai/guides/pricing/). A reseller lists Ray 3.2 at $0.033/s (540p), $0.066/s (720p), $0.264/s (1080p). [LLM Gateway, Luma Ray 3.2](https://llmgateway.io/models/luma-ray-3-2) (search summary)
- FLUX 3 Video (BFL), per video second, text/image-to-video: HD $0.15, FHD $0.24, QHD $0.28, UHD $0.41; Draft (HD only) $0.06. Failed or moderation-withheld generations are not charged. No free tier listed. [BFL pricing](https://bfl.ai/pricing)
- Pika: Artificial Analysis lists Pika H3 Flex (Oct 2026) at $2.10 per minute. No primary Pika API page opened. [AA text-to-video leaderboard](https://artificialanalysis.ai/video/leaderboard/text-to-video)

**Leaderboards (Artificial Analysis, v2.1, Nov 2026)**
- Text-to-video with audio (Elo, price per minute at 1080p where offered): 1 Wan 3.0 (Alibaba) 1175, $12.00; 2 Utopai X 1172, no API; 3 MiniMax H3 (768p) 1161, $4.80; 4 Dreamina Seedance 2.5 (ByteDance) 1157, $34.12; 5 Gemini Omni Flash 1.2 (Google) 1152, $6.26; 6 FLUX 3 Max 1152, $8.70; 7 HeyGen Video 1 1151, $2.40; 14 Pika H3 Flex 1125, $2.10. Silent variant top: HeyGen Video 1 (1146). [AA text-to-video](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- Image-to-video: 1 Dreamina Seedance 2.5 1161 ($34.12/min); 2 Utopai X 1151; 3 Seedance 2.0 1141; 4 MiniMax H3 (768p) 1134 ($4.80); 6 HeyGen Video 1 1124 ($2.40); 10 Pika H3 Flex 1114 ($2.10); 11 Wan 3.0 1109 ($12.00). Gemini Omni is not in the top 12. [AA image-to-video](https://artificialanalysis.ai/video/leaderboard/image-to-video)
- Text-to-image (price per 1k images at 1024x1024): 1 GPT Image 2.6 Sunburst (max) 1261, $210.72; 5 GPT Image 2 (high) 1192, $211.00; 6 Kling Image 4.0 (preview) 1180; 7 Nano Banana 2.1 1176, $33.60; 11 Nano Banana 2 (Gemini 3.1 Flash Image) 1143, $67.00; 12 Seedream 5.5 1134, $20.00; 14 GPT Image 1.5 (high) 1125, $133.00. [AA text-to-image](https://artificialanalysis.ai/image/leaderboard/text-to-image). Older snapshots (pre-v2.1, around June 2026) showed GPT Image 2 (high) at 1339; the Elo scale changed between versions, so do not compare across versions. [AA text-to-image (search summary)](https://artificialanalysis.ai/image/leaderboard/text-to-image)
- Video-generation Elo is a general human-preference score; it does not measure text or diagram accuracy. [AA text-to-video](https://artificialanalysis.ai/video/leaderboard/text-to-video)

### Inferences
- The existing Gemini API key should give access to `gemini-omni-1.2-flash` and all Nano Banana models, because they are listed on the same Gemini API pricing page under paid tiers. Since no free tier exists for these models, the key's project must have billing enabled (it already does for TTS). Rate limits per tier were not checked.
- Veo is no longer a practical option through the Gemini API key. Veo 3.1 is still reachable through Vertex AI (a separate Google Cloud setup) or resellers such as Runway, at about 4x the per-second price of Omni Flash at 1080p ($0.40 vs about $0.10 with audio).
- For a 1080p deliverable, Omni's 1080p is upscaled; generating at 720p (about $0.07/s) and upscaling in the editor may give similar quality for less money. This is untested.
- Native audio is always generated by Omni (no off switch was documented). For this project the audio is discarded, so part of the price buys sound that is not used. Runway lists cheaper "no audio" rates for some models (Veo 3.1, Kling 3.0).

### Gaps
- Exact Gemini API rate limits for Omni and Nano Banana on George's billing tier: not checked.
- Whether Omni audio can be disabled to cut cost: not documented on the Omni page.
- Official Kling, Pika, HeyGen, Wan and MiniMax direct API price pages: not opened; figures come from Runway resale, Artificial Analysis or aggregators.
- Luma credit-to-dollar rate: not stated on Luma's page.
- Midjourney: no official API was found; V8.1 is reachable only via third-party resellers (EvoLink, CometAPI) that state they are unofficial. [EvoLink Midjourney V8.1](https://evolink.ai/midjourney-v8-1); [CometAPI Midjourney V8](https://www.cometapi.com/da/midjourney-v8/) (search summary). Midjourney's own docs returned 403.
- OpenAI per-image prices for gpt-image-2.5 / 2.6 and any free tier: the main openai.com pricing page returned 403; the developer guide points to a calculator.

## 2. Accuracy of on-screen text, numbers and technical diagrams; which models output SVG or editable vectors

### Takeaway
No model reliably renders exact technical text. The best independent 2026 benchmark found (WeGenBench, 18 Jun 2026) gives sentence-level text accuracy of only 0.57 for GPT-Image-2, 0.55 for Nano Banana 2 and 0.59 for Seedream 4.5, and says small, dense Latin text "remains an unsolved challenge across the entire field." OpenAI itself says its model "can still struggle with precise text placement and clarity." For labelled boxes, numbers like 0.7 or 0.4 and chart axes, exact text should come from code (SVG, matplotlib, draw.io) or a compositor, not from a generator. Native SVG output exists in Recraft (vector endpoints), Ideogram (vector, via Runway) and GPT-Image-2.6.

### Cited Findings
- WeGenBench (arXiv:2606.20100v1, 18 June 2026), text subset scores (Edit Sim. / Sentence Acc. / Quality / Char F1): GPT-Image-2 0.50 / 0.57 / 0.88 / 0.56; Nano-banana-2 0.38 / 0.55 / 0.86 / 0.49; Seedream-4.5 0.74 / 0.59 / 0.93 / 0.79; FLUX.2-dev 0.51 / 0.38 / 0.76 / 0.58; Qwen-Image 0.45 / 0.33 / 0.61 / 0.46. Ideogram was not evaluated. [WeGenBench](https://arxiv.org/html/2606.20100v1)
- WeGenBench conclusions: "models excel at generating visually clear, text-like features but struggle with character-level spelling accuracy"; "small-font, densely packed Latin typography in compact layouts remains an unsolved challenge across the entire field"; even top models do not exceed a character-level F1 of 0.55 on English UI interfaces; automatic prompt enhancement "may introduce unprompted text elements", especially for GPT-Image-2, Seedream-4.5 and Nano-banana-2. [WeGenBench](https://arxiv.org/html/2606.20100v1)
- A search summary of the same benchmark reported a "Complex Layouts" result of 0.42 (Qwen-Image) and 0.61 (Nano-banana-2); the fetched section did not show this table, so treat as unconfirmed. [WeGenBench (search summary)](https://arxiv.org/html/2606.20100v1)
- OpenAI's image guide lists as limitations: "Although significantly improved, the model can still struggle with precise text placement and clarity." It also offers "complexity control" with dense text as a use case, and notes "Higher complexity can increase latency and introduce unwanted changes". [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- Google's vendor claim for Nano Banana: "Advanced text rendering: Capable of generating legible, stylized text for infographics, menus, diagrams, and marketing assets." No numeric accuracy is given. [Gemini API image generation guide](https://aistudio.google.com/docs/image-generation)
- Ideogram's claimed "98%" text rendering accuracy is a vendor claim reported in a blog; not independently verified. [vibedex text rendering 2026](https://vibedex.ai/blog/best-ai-text-rendering-2026) (search summary)
- Informal tests disagree: one blog found Seedream 4.5 best on a 20-prompt test; another found GPT Image 2 the only model that rendered all four text blocks in a packaging test. Both are small samples. [vibedex](https://vibedex.ai/blog/best-ai-text-rendering-2026); [aireiter](https://aireiter.com/blog/best-ai-image-model-text-rendering-2026) (search summary)
- A June 2026 arXiv benchmark on natural-science illustration generation exists (closest to diagrams), but I did not read its scores. [Natural-science illustration benchmark](https://arxiv.org/pdf/2606.05949)
- Practitioner guide: on-screen text in AI video (signs, labels, UI buttons) "frequently" comes out garbled; "the safer default is generating text separately and compositing it." [FluxNote B-roll guide](https://fluxnote.io/guides/ai-b-roll-generator-for-talking-head-videos) (search summary)
- Google's Omni video page does not mention text rendering at all. [Gemini Omni docs](https://aistudio.google.com/docs/omni)

**Vector / SVG output**
- Recraft API per image: V4.1 raster $0.035, vector $0.08, Pro raster (2K) $0.21, Pro vector $0.30; V4 raster $0.04, vector $0.08; V4.1 Flash V2 raster $0.007 (no vector); V3 raster $0.04, vector $0.08. Tools: "Vectorize image" $0.01, "Vectorize image v1_pro" $0.04, "Create style" $0.005. "$1 buys 1,000 API units". [Recraft API pricing](https://www.recraft.ai/docs/api-reference/pricing)
- Ideogram vector: Runway's API lists `ideogram_vector` at "11-35 per SVG by endpoint and quality" credits ($0.01/credit); `ideogram_4_5` raster 1-25 credits by quality. [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/). Ideogram's own pricing page did not load its per-model numbers; it says 1 cent per credit and free accounts get weekly credits ("the amount may vary"). [Ideogram pricing](https://ideogram.ai/pricing/?pricing_tab=api)
- OpenAI: GPT-Image-2.6 Sunburst and Flare "support complexity control, markup-guided edits, SVG output, and animated GIF output through the Image API." [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation). Runway notes GPT Image 2.6 "GIF and SVG priced separately". [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- Transparent PNG/WebP backgrounds are supported for GPT-Image-2.5 and 2.6 (`background: "transparent"`). [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)

### Inferences
- With sentence accuracy near 0.55-0.59 on the best models, a pipeline diagram with five labelled boxes plus numbers would often contain at least one wrong word or digit per image. Each generated frame with text would need a human check, and wrong numbers (for example 0.7 vs 0.4, the thesis's key threshold values) are a real risk in a thesis-defence context.
- A safer split: use generators for text-free mood images, title backgrounds and metaphors; draw the pipeline diagram, cosine-similarity chart and threshold line as code (matplotlib, SVG, draw.io) so every label and number is exact and matches the thesis data; then composite.
- Generated SVGs (Recraft, Ideogram, GPT-Image-2.6) are useful because the text in them can be edited after generation, so a wrong label can be fixed by hand. This was not tested.

### Gaps
- No benchmark found that measures diagram or chart accuracy (correct axis values, correct box labels) for image models.
- No benchmark found for text rendering inside generated video.
- Recraft and Ideogram SVG quality (layer structure, whether text stays as text or becomes paths) was not checked.

## 3. Consistency across many shots (same style, same characters) for a 15-minute video

### Takeaway
All main tools now take reference images, which is the main consistency lever: Omni 1.2 Flash takes up to 6 reference images (up to 3 per character, 2 characters), Nano Banana 2.1 takes up to 14 (10 object, 4 character), and Nano Banana Pro adds up to 3 style references. Recraft sells saved "styles". Seeds are not documented for Omni. Vendors still warn about drift (OpenAI: "may occasionally struggle to maintain visual consistency for recurring characters"). A still-image pipeline (one style reference reused for 20-40 images, then image-to-video only where motion matters) is easier to keep consistent than 90+ separate video prompts.

### Cited Findings
- Omni 1.2 Flash: "Up to 6" reference images "across all durations, with up to 3 per character for up to 2 characters"; reference videos up to 3 s (1 for 11-15 s clips, up to 3 for 3-10 s clips); image-to-video and first/last-frame interpolation supported. Temperature, `top_p`, stop sequences, system instructions and negative prompts are not supported. Seeds are not mentioned. [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- The video guide summarises Omni as offering "character consistency across up to 6 reference images". [Gemini API video guide](https://aistudio.google.com/docs/video)
- Nano Banana 2.1 and `gemini-3.1-flash-image`: up to 14 reference images (up to 10 object images, up to 4 character images), no style references listed. `gemini-3-pro-image`: up to 14 total (up to 6 object, 5 character, 3 style references). `gemini-3.1-flash-lite-image` is "Not optimized for multiple reference inputs or multi-turn sequential editing." [Gemini API image generation guide](https://aistudio.google.com/docs/image-generation)
- Recraft: generating with style references "also creates a style, adding $0.005 per request"; "Create style" costs $0.005. [Recraft API pricing](https://www.recraft.ai/docs/api-reference/pricing)
- Luma uni-1 image models accept up to 9 reference images; each extra reference adds 1 credit. Ray 3.2 offers single-keyframe extend per 5 s block. [Luma API pricing](https://docs.agents.lumalabs.ai/guides/pricing/)
- Midjourney V8.1 supports Omni Reference (`--oref`), Style Reference (`--sref`) and style weight (`--sw`), but only via unofficial third-party APIs. [EvoLink Midjourney V8.1](https://evolink.ai/midjourney-v8-1) (search summary); Midjourney docs list Omni Reference as a model feature. [Midjourney models](https://docs.midjourney.com/docs/models) (search summary, page returned 403)
- OpenAI: "the model may occasionally struggle to maintain visual consistency for recurring characters". [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- Practitioner advice: without a style reference or character-lock feature, B-roll "can look disjointed" [FluxNote](https://fluxnote.io/guides/ai-b-roll-generator-for-talking-head-videos); reuse one written "visual style block" in every prompt in a project. [Genra](https://genra.ai/blog/why-ai-videos-look-fake-how-to-fix) (both vendor blogs, search summary)

### Inferences
- A 15-minute video at 10 s per clip needs about 90 clips. Omni's reference cap (6 images) and the 30 s extension limit mean consistency must be held by reusing the same reference set and style text in every request, not by one long generation.
- For an explainer about a pipeline, "characters" are less important than a consistent visual language (palette, line style, icon set). A Recraft saved style or a Nano Banana Pro style reference fits this better than character references.
- The absence of documented seed control in Omni means a clip cannot be regenerated exactly; keep every accepted output file.

### Gaps
- Seed support for Nano Banana, Recraft, FLUX 3 and Omni: not found in the pages read.
- No independent test found of style drift across dozens of shots for any 2026 model.

## 4. Cost estimate: a fully generated 15-minute video versus 20-40 generated stills with pan and zoom

### Takeaway
At list prices, one pass of 900 s of generated 1080p video costs about $32 to $612 depending on the model (about $90-94 with Gemini Omni 1.2 Flash on the existing key), before retakes. Retakes typically multiply this. Twenty to forty stills with pan and zoom cost about $1 to $25 even with four candidates per scene. The stills route is one to two orders of magnitude cheaper and also easier to check for text errors.

### Cited Findings (unit prices; totals are in Inferences)
- Gemini Omni 1.2 Flash on the Gemini API: about $0.07/s (720p), about $0.104/s (1080p upsampled), about $0.023/s (360p). [Gemini API pricing](https://aistudio.google.com/docs/pricing); $6.26 per minute. [AA text-to-video](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- Runway API ($0.01/credit): Omni 1.2 1080p 10 credits/s; Veo 3.1 40 (audio) / 20 (no audio) credits/s; Veo 3.1 Fast 15 / 10; Gen-4.5 12; Gen-4 Turbo 5; Kling 3.0 standard 9 (no audio); Kling 4 1080p 18.8 promo / 23.5 list; Wan 3 1080p 20; Seedance 2.5 1080p 68. [Runway API pricing](https://docs.dev.runwayml.com/guides/pricing/)
- Per-minute list prices from Artificial Analysis: Wan 3.0 $12.00; MiniMax H3 (768p) $4.80; Seedance 2.5 $34.12; HeyGen Video 1 $2.40; Pika H3 Flex $2.10. [AA text-to-video](https://artificialanalysis.ai/video/leaderboard/text-to-video)
- FLUX 3 Video: $0.15/s HD, $0.24/s FHD, $0.06/s Draft HD. [BFL pricing](https://bfl.ai/pricing)
- Stills: Nano Banana 2.1 $0.0336 (1K), $0.0504 (2K), $0.113 (4K); Nano Banana Pro $0.134 (1K/2K), $0.24 (4K); `gemini-3.1-flash-image` $0.101 (2K). [Gemini API pricing](https://aistudio.google.com/docs/pricing). Gemini 3 image models also bill thinking tokens by default. [Gemini API image generation guide](https://aistudio.google.com/docs/image-generation)
- GPT-Image-2: Medium $0.041, High $0.165 (1536x1024). [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- FLUX 3 Image: $0.048 (1K), $0.10 (2K), $0.607 (4K); FLUX 3 Image Klein $0.009 (1K). [BFL pricing](https://bfl.ai/pricing)
- Recraft V4.1: raster $0.035, vector $0.08. [Recraft API pricing](https://www.recraft.ai/docs/api-reference/pricing)
- Practitioner guidance recommends keeping AI B-roll under 30% of total runtime. [FluxNote](https://fluxnote.io/guides/ai-b-roll-generator-for-talking-head-videos) (vendor blog, search summary)

### Inferences
Arithmetic on the list prices above (900 s = 15 min; one accepted pass, no retakes, no failed generations):

| Option | Unit price | 900 s, one pass |
|---|---|---|
| Pika H3 Flex | $2.10/min | $31.50 |
| HeyGen Video 1 | $2.40/min | $36.00 |
| Runway Gen-4 Turbo | $0.05/s | $45.00 |
| Gemini Omni 1.2 Flash, 720p (Gemini API) | ~$0.07/s | ~$63 |
| MiniMax H3 (768p) | $4.80/min | $72.00 |
| Kling 3.0 standard, no audio (via Runway) | $0.09/s | $81.00 |
| Gemini Omni 1.2 Flash, 1080p (Gemini API / Runway) | ~$0.104/s / $0.10/s | ~$94 / $90 |
| Runway Gen-4.5 | $0.12/s | $108.00 |
| Wan 3.0, 1080p | $12.00/min | $180.00 |
| Veo 3.1, no audio (via Runway) | $0.20/s | $180.00 |
| FLUX 3 Video FHD | $0.24/s | $216.00 |
| Veo 3.1 with audio (via Runway) | $0.40/s | $360.00 |
| Seedance 2.5, 1080p (AA / Runway) | $34.12/min / $0.68/s | $511.80 / $612.00 |

- Retakes: no source gave a typical keep rate. If 2-3 generations are needed per usable clip (an assumption), Omni 1080p would cost about $180-280 for full coverage. Cutting coverage to 30% of runtime (270 s), as one guide suggests, brings Omni 1080p to about $27 per pass.
- Stills, 20-40 scenes: with Nano Banana 2.1 at 2K ($0.0504), 40 images = about $2.02; with 4 candidates per scene (160 images) = about $8.06. Nano Banana Pro at 2K: 40 = $5.36, 160 = $21.44. GPT-Image-2 High (1536x1024): 40 = $6.60, 160 = $26.40. Recraft vector: 40 = $3.20. Thinking-token charges on Gemini 3 image models add an unknown amount on top.
- A hybrid (stills for most scenes plus 5-10 short Omni image-to-video clips at 1080p for key moments, 10 s each) would cost roughly $5-25 for stills plus $5-10 per pass for clips.
- 2K stills (about 2048 px wide) give room for slow pan and zoom inside a 1920x1080 frame; 4K stills allow deeper zoom at about 2x the 2K price.

### Gaps
- No source gave typical rejection or retake rates for explainer B-roll.
- The token count for Nano Banana thinking tokens per image was not found.

## 5. Licence and terms of use, watermarks (SynthID, C2PA, visible marks) and YouTube disclosure

### Takeaway
Google "won't claim ownership" of generated content, and paid-tier prompts and outputs are not used to improve Google's products. All Gemini API images and Omni videos carry an invisible SynthID watermark; no visible watermark is documented. YouTube requires disclosure only for realistic content that a viewer could mistake for real (real people, real events, realistic scenes); "fully animated" and clearly unrealistic content and production help (script, thumbnail) do not need it. YouTube auto-labels content that carries C2PA metadata, and such a label cannot be removed by the creator. In the EU, Article 50 deep-fake disclosure duties for deployers apply from 2 August 2026.

### Cited Findings
**Ownership and use**
- Gemini API: "Google won't claim ownership over that content", and "Google may generate the same or similar content for others"; "You're responsible for your use of generated content, and for the use of that content by anyone you share it with"; you must follow applicable law and may need to provide attribution when outputs are returned through an API call. Terms "Effective March 23, 2026". [Gemini API Additional Terms](https://aistudio.google.com/docs/terms). A newer "preview" version of the terms also exists. [Gemini API terms preview](https://ai.google.dev/gemini-api/terms_preview) (search summary)
- OpenAI: secondary sources say OpenAI's Terms of Use assign to the user whatever rights OpenAI has in outputs, subject to usage policies. [ConductAtlas, OpenAI ToU output ownership](https://conductatlas.com/platform/openai/openai-terms-of-use/output-ownership-assignment/) (search summary, primary terms not fetched)
- Midjourney terms: not retrieved (403). See Gaps.

**Watermarks and provenance**
- Gemini images: "All generated images include a SynthID watermark" (all Nano Banana models). C2PA is not mentioned. [Gemini API image generation guide](https://aistudio.google.com/docs/image-generation)
- Omni video: "All generated videos include SynthID watermarking." C2PA is not mentioned. [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- OpenAI: its help centre reportedly says images from ChatGPT, Codex and the API carry C2PA Content Credentials and SynthID watermarks, that metadata can be stripped, and that a visible watermark is optional (requested by prompt). One version reportedly excludes models slated for deprecation (gpt-image-1, gpt-image-1.5). [OpenAI Help: C2PA in ChatGPT images](https://help.openai.com/en/articles/8912793) (search summary; the page returned 403 so this is unverified)
- Sora's former visible watermark is moot for the API because the Sora 2 API shut down on Sep 24, 2026. [OpenAI deprecations](https://developers.openai.com/api/docs/deprecations)

**YouTube disclosure (primary help page)**
- Creators must disclose content that "Makes a real person appear to say or do something they didn't do", "Alters footage of a real event or place", "Generates a realistic scene that didn't actually occur", or "Creates music that's the main focus of the video." [YouTube Help: Disclosing altered or synthetic content](https://support.google.com/youtube/answer/14328491)
- No disclosure needed for: unrealistic content ("Someone riding a unicorn through a fantastical world"); animation ("Using an AI-generated or altered animation of a missile in a fully animated video"); minor edits ("Applying beauty filters"); "Production assistance, like using generative AI tools to create or improve a video outline, script, thumbnail". [YouTube Help](https://support.google.com/youtube/answer/14328491)
- Example that needs disclosure: "AI generated extra footage of a real place, like a video of a surfer in Maui for a promotional travel video". [YouTube Help](https://support.google.com/youtube/answer/14328491)
- Label placement: "For AI-generated music or content that is photorealistic, a label in the video player may also appear"; other labels appear in the expanded description. [YouTube Help](https://support.google.com/youtube/answer/14328491). A May 2026 update moved the label for long-form realistic content to directly below the player. [ppc.land](https://ppc.land/youtube-shifts-generative-ai-labels-to-spots-viewers-will-actually-see/); [TechWyse](https://www.techwyse.com/news/platform-updates/youtube-automatic-ai-labels-disclosure-may-2026) (search summary)
- Automatic labels: YouTube may apply an AI label for content made with YouTube's GenAI tools, "Content that contains C2PA metadata", and content "its internal systems detect as AI generated or altered". Labels from YouTube AI tools, C2PA metadata, or manual review "can't be adjusted". SynthID is not mentioned. [YouTube Help](https://support.google.com/youtube/answer/14328491)
- Penalties for not disclosing reportedly include content removal or suspension (2025 report). [AIR Media-Tech](https://air.io/en/youtube-hacks/youtube-ai-disclosure-in-2026-label-it-yourself-or-youtube-will) (search summary)

**EU AI Act (relevant because the author is in the EU)**
- Deployer deep-fake disclosure duties under Article 50 apply from 2 August 2026 and were not delayed by the Digital Omnibus; the provider-side machine-readable marking duty (Art. 50(2)) for systems already on the market moved to 2 December 2026. Sources differ on paragraph numbering (50(3) vs 50(4)). [Jones Walker](https://www.joneswalker.com/en/insights/blogs/ai-law-blog/yes-august-2-still-matters-the-eu-approved-a-high-risk-ai-delay-but-most-trans.html); [Cooley](https://cdp.cooley.com/digital-ai-omnibus-delays-key-deadlines-introduces-new-rules/); [CSA research note](https://labs.cloudsecurityalliance.org/research/csa-research-note-eu-ai-act-article-50-transparency-20260729/) (search summary)

### Inferences
- Illustrative, stylised or animated visuals for a thesis explainer (diagrams, abstract "data flowing" scenes, title art) fall into YouTube's "animation" or "unrealistic" categories and do not need the disclosure toggle. Photorealistic scenes (for example a realistic office of security engineers that never existed) would count as "a realistic scene that didn't actually occur" and need disclosure.
- If C2PA metadata survives into the uploaded file, YouTube may add a label the creator cannot remove. Re-encoding stills into a video with ffmpeg or an editor will usually drop image-level C2PA, but SynthID stays in the pixels and YouTube's "internal systems" might still detect it. This is not confirmed by any source.
- A short on-screen or description note ("Some visuals generated with Gemini") costs nothing and fits both YouTube and EU transparency expectations for an academic work. The thesis itself may also need to state AI use; that is outside this note.
- For a non-commercial thesis video, the Google terms place no extra restriction on publishing outputs, beyond responsibility for lawful use and the 18+ age rule.

### Gaps
- Midjourney terms (ownership, plan requirements, stealth mode) and OpenAI's primary Terms of Use: both returned 403; not verified.
- Whether YouTube detects SynthID: not stated on the YouTube page.
- Whether the EU AI Act "deep fake" definition covers stylised explainer visuals: no source found that addresses this case directly.

## 6. Typical failure modes reported for explainer use

### Takeaway
The documented failure modes are: garbled or misspelled text (the best-documented), wrong or invented numbers and labels, style drift between shots, physics and hand errors, prompt "enhancement" that adds unrequested text, and safety-filter refusals. Both vendors and practitioners advise rendering text separately and checking every frame by hand.

### Cited Findings
- Text: models produce "visually clear, text-like features but struggle with character-level spelling accuracy"; auto prompt enhancement "may introduce unprompted text elements". [WeGenBench](https://arxiv.org/html/2606.20100v1)
- OpenAI: the model "can still struggle with precise text placement and clarity"; "may occasionally struggle to maintain visual consistency for recurring characters"; "Complex prompts may take up to 2 minutes to process"; prompt-based masks "may not follow its exact shape with complete precision". [OpenAI image generation guide](https://developers.openai.com/api/docs/guides/image-generation)
- Refusals: closed models failed some benchmark prompts due to safety filters and copyright restrictions (GPT-Image-2 produced 1,982 valid images from 2,000 prompts). [WeGenBench](https://arxiv.org/html/2606.20100v1). Omni blocks prompts that violate usage policies and does not support editing images of certain recognisable people. [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- Omni: "Multi-video prompting may degrade results"; English is fully supported, other languages "unevaluated". [Gemini Omni docs](https://aistudio.google.com/docs/omni)
- Practitioner reports: signs, labels, UI buttons and on-screen text "frequently appear garbled or illegible"; a 30-40% difference in text legibility by model and prompt complexity; early frames look different from later frames; hands and complex physics are weak areas. [FluxNote](https://fluxnote.io/guides/ai-b-roll-generator-for-talking-head-videos); [CapCut, AI video limitations 2026](https://capcut.com/create/ai-video-limitations-2026); [Genra](https://genra.ai/blog/why-ai-videos-look-fake-how-to-fix) (vendor blogs, search summary)
- Review cost: AI-generated procedural content "requires subject matter expert review to catch errors, often taking longer than creating content manually". [Guidde](https://www.guidde.com/knowledge-hub/challenges-of-ai-in-training-video-creation-guide) (vendor blog, search summary)

### Inferences
- For this thesis video, the most damaging failure would be a wrong number on screen (for example the 0.7 threshold that caused the retrieval audit bug, or the 0.4 fix). Any frame that shows a thesis number should be built from code, not generated.
- Uncanny motion matters less here because the narration carries the content; slow pan and zoom over stills avoids most motion artefacts.
- A practical quality gate: generate text-free images only, add all labels in the editor, and run a frame-by-frame check against the script before upload.

### Gaps
- No independent 2026 study was found that tests explainer B-roll across several tools with measured error rates.
- No source was found on how often 2026 video models distort numbers or diagram text inside motion clips.
