# Turnkey and semi-automatic tools: podcast audio to companion video (state as of 14 Nov 2026)

Scope: tools that take an existing 15-minute, single-narrator podcast episode and make a video with visuals or captions. All pricing pages were fetched on 14 Nov 2026 unless the note says otherwise. Prices are in USD unless the source gives another currency. "Older" marks information dated before mid-2026. "3rd-party" marks a claim that I could not confirm on the vendor's own page.

Note on the product name: Google's help pages for NotebookLM now use the name "Gemini Notebook". The old NotebookLM help URLs still work ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16164461?hl=en)). One 3rd-party guide dates the rename to July 2026 ([AI Weekly](https://aiweekly.co/learning-ai/generative-ai/how-to-use-notebooklm)).

## Q1. Can each tool keep the existing audio exactly as it is (no re-narration)? NotebookLM Video Overviews in detail

### Takeaway
NotebookLM / Gemini Notebook Video Overviews cannot use your own narration. They always write and voice a new AI narration from your sources, so they make a separate video, not a companion to the existing episode. Audiogram tools (Headliner, Opus Clip audiogram maker, Kapwing waveforms), general editors (Descript, Kapwing, VEED, Canva, CapCut) and "upload voiceover" script-to-video tools (Pictory, HeyGen, and possibly Synthesia) can keep the original audio track. Lumen5 caps every video at 10 min, so a 15-min episode does not fit in one video.

### Cited Findings

**NotebookLM / Gemini Notebook Video Overviews**
- You make a Video Overview from the notebook's sources in the Studio panel. Google says: "Voices and visuals are AI-generated and may contain inaccuracies or audio glitches." The help page has no option to upload or keep your own narration ([Gemini Notebook Help: Video Overviews](https://support.google.com/notebooklm/answer/16454555)).
- A competitor blog (Jellypod, published 6 Jul 2026, updated 29 Sep 2026) says you cannot edit the script line by line or choose your own voice, and that it found no voice option in Google's documentation ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)). Jellypod sells a competing product.
- Audio files are allowed as sources: "Easily upload PDFs, websites, YouTube videos, audio files, Google Docs, or Google Slides" ([Learn about Gemini Notebook](https://support.google.com/notebooklm/answer/16164461?hl=en)). So the episode audio or its script can be an input, but the output still has new AI narration.
- Formats on the current help page: **Cinematic** ("An immersive experience using visuals and storytelling", 18+ only, English only), **Explainer** ("A structured, comprehensive overview that connects ideas across sources"), **Short** ("~60 second videos"). The page gives no length for Explainer or Cinematic ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)).
- **Brief** format: announced on 13 Oct 2025 (Older) as "bite-sized", together with the Nano Banana visual update ([Google blog, 13 Oct 2025](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-overviews-nano-banana/)). Brief is not in the format list on the current help page, so its status in Nov 2026 is unclear ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)).
- Visual styles now: Classic, Whiteboard, Watercolor, Retro Print, Heritage, Paper-craft, Kawaii, Anime, plus Auto-select or Custom (you describe the look). Styles are "only for 18+ users" and do not apply to Cinematic or Short ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)). In Oct 2025 there were six styles (Watercolor, Papercraft, Anime, Whiteboard, Retro Print, Heritage) (Older) ([Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-overviews-nano-banana/)).
- Dates (3rd-party): Cinematic launched 4 Mar 2026; Short announced 30 Jun 2026 ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)).
- Visuals come from "Nano Banana, Gemini's image generation model" (Older, Oct 2025) ([Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-overviews-nano-banana/)). Jellypod cites 9to5Google that the current model is "Nano Banana 2 Lite (officially Gemini 3.1 Flash-Lite Image)" (3rd-party) ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)).
- Languages: the Explainer list has about 79 languages, the Short list is a little different, and Cinematic is English only ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)). The product overall "currently supports 80+ languages" ([Learn about Gemini Notebook](https://support.google.com/notebooklm/answer/16164461?hl=en)).
- Control: an optional steering prompt, and "Review producer notes" before the final render. You can give feedback on the notes one time, then select "Proceed", and after that you cannot refine them ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)). You cannot edit a Short after it is generated. A change needs a full new generation ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)).
- Generation time: "sometimes, more than 30 minutes" ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)).
- Usage limits: 3rd-party guides say Gemini Notebook moved to compute-based limits on 2 Sep 2026. The allowance refreshes every 5 hours up to a weekly cap. Plus gets 2x and Pro 4x the standard limits. Cinematic needs Pro, Ultra or an eligible Workspace plan ([Kortex](https://www.kortex-notebooklm.com/blog/gemini-notebook-usage-limits); [Gemini Omni Prompts](https://geminiomniprompts.org/blog/notebooklm-limits/)). The older fixed counts were "3/day on Free, 6/day on AI Plus, 20/day on AI Pro" (Older, before Sep 2026, 3rd-party) ([Gemini Omni Prompts](https://geminiomniprompts.org/blog/notebooklm-limits/)). Google's help page for Video Overviews gives no limits ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)).

**Tools that keep the original audio**
- **Headliner**: made for existing podcast audio (audiograms, full-episode transcription and editing). Audio files up to "2 hours" on Free and Basic and "4 hours" on Pro ([Headliner pricing](https://www.headliner.app/pricing)).
- **Opus Clip**: the audiogram maker "accepts MP3, WAV, M4A, and most common audio formats". "Audio-only uploads have to contain speech" ([Opus Clip Audiogram Maker](https://www.opus.pro/tools/audiogram-maker)). The API takes podcast input as "URL, MP3, MP4, or RSS feed" ([Opus Clip blog](https://www.opus.pro/blog/podcast-to-shorts-api)). Opus Clip's main product makes short clips ("Post one clip every day for free") ([Opus Clip pricing](https://www.opus.pro/pricing)).
- **Pictory**: the pricing page lists "your own voice-over" and "Upload Voiceover & Auto-Sync", but gives no limits for audio uploads ([Pictory pricing](https://pictory.ai/pricing)).
- **HeyGen**: in Studio you can upload an audio file (up to 100 MB) in the script area to drive an avatar. The voice-conversion step alone does not make a lip-synced video. You generate the video in a separate step ([HeyGen Help: Voice Mirroring](https://help.heygen.com/en/articles/17756130-how-to-use-speech-to-speech-voice-mirroring-in-heygen)). The API has an audio-to-video call that takes an audio asset ID and an avatar ID ([HeyGen API docs](https://developers.heygen.com/audio-to-video)).
- **Synthesia**: the comparison table has a "Voiceover Uploads" row ("Upload your own voiceovers in place of a text script."). The plan check marks were not readable in the fetched text, so I could not confirm which paid tiers have it ([Synthesia pricing](https://www.synthesia.io/pricing)).
- **Descript**: you can paste your own transcript to replace or import the transcript of an uploaded media file ("Replace transcript", then "Sync") ([Descript Help: Use your own transcript](https://help.descript.com/hc/en-us/articles/10165786610061)). This means the uploaded audio stays as it is.
- **Lumen5**: "Music uploads" on all plans. Voiceover-file upload is not stated. Max video length is "2 min" on Free and "10 min" on every paid plan ([Lumen5 pricing](https://lumen5.com/pricing/)).
- **InVideo AI**: the pricing page does not say whether you can upload your own voiceover ([InVideo pricing](https://invideo.io/pricing)).
- **Google Vids (2026 alternative)**: since 23 Sep 2026, free 1080p AI video generation with "Gemini Omni 1.1 Flash" for any Google account (3rd-party report, cap not disclosed) ([TechRepublic](https://www.techrepublic.com/article/news-google-vids-free-ai-video-generation-limits/); [Google blog](https://blog.google/products-and-platforms/products/workspace/gemini-omni-in-google-vids/)). A script-to-voiceover feature was "coming soon". I found no source on uploading your own audio.

**Open-source / LLM projects (GitHub)**
- [markthompson-aai/explainer-videos](https://github.com/markthompson-aai/explainer-videos): "Markdown script -> slides + AssemblyAI TTS + captions". HTML slides rendered by headless Chrome and joined by ffmpeg. Also a Claude Code plugin.
- [vincentsch/explainroo](https://github.com/vincentsch/explainroo): "a local voice (Kokoro), word timing (Whisper) and a canvas renderer turn a script into a narrated MP4".
- [nemock/video-explainer-system](https://github.com/nemock/video-explainer-system): "Local-first Claude Code skill: turn a topic or document into a visually dynamic HTML explainer deck and narrated video ... using only local/free tools (Kokoro, ffmpeg)".
- [RobinSp5/lecture-video-explainer-skill](https://github.com/RobinSp5/lecture-video-explainer-skill): turns lecture slides into a narrated explainer video. AI voice via OpenRouter.
- [receptron/mulmocast-cli](https://github.com/receptron/mulmocast-cli): "AI-powered podcast & video generator", built on a JSON script format.
- [zhuyansen/awesome-claude-video-skills](https://github.com/zhuyansen/awesome-claude-video-skills): a list of "180 repos by type, each security-graded". A search summary says it lists "icytear-svg/podcast-to-video", a Codex skill that turns podcast episodes into captioned videos. I did not open that repo.

### Inferences
- NotebookLM fails the main requirement. The best use for it is as a separate, short "teaser" or as a source of draft visual ideas. You cannot sync its slides to the existing narration, because it makes its own script and timing.
- All the open-source explainer projects I found make TTS narration. To use the existing episode, you would replace the TTS step with the real MP3 and take word timings from Whisper (explainroo already uses Whisper for word timing). This is an adaptation, not a turnkey feature.
- HeyGen's 100 MB Studio upload limit fits a 15-min MP3 (about 14.4 MB at 128 kbps, my calculation) but not a 15-min uncompressed 16-bit 44.1 kHz stereo WAV (about 159 MB, my calculation).
- An avatar (HeyGen, Synthesia) adds a talking face to the real voice. For a thesis channel this can look like a deepfake of a narrator who is not the speaker. It is a presentation risk, not a technical one.

### Gaps
- No source confirms whether Riverside can import an existing audio-only file for Magic Clips or audiograms. The pricing page does not say.
- No official length for NotebookLM Explainer or Cinematic outputs. No official export file format or resolution for downloads (the help page says only "Download").
- No confirmed status of the Brief format in Nov 2026.
- InVideo AI: no confirmation of voiceover upload.

## Q2. What visuals each tool produces, and can any produce accurate technical diagrams?

### Takeaway
The visuals fall into four groups. (1) Waveform audiograms and animated captions: Headliner, Opus Clip, Kapwing. (2) Stock footage and AI images matched to the script: Pictory, InVideo, Lumen5, Descript, Opus Clip B-roll. (3) AI avatars: HeyGen, Synthesia, Descript (limited). (4) Generated illustrated slides: NotebookLM. No vendor claims accurate technical diagrams. Google itself warns of inaccuracies. For a thesis, accurate diagrams must come from your own images, placed in an editor.

### Cited Findings
- **NotebookLM**: illustrations from an image model based on the sources, in the styles listed in Q1 ([Google blog](https://blog.google/innovation-and-ai/models-and-research/google-labs/video-overviews-nano-banana/); [Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)). Google: "may contain inaccuracies" ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)). The Jellypod review does not assess whether text and diagrams on slides are rendered accurately ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)).
- **Descript**: "Generate image" and "Generate video" are "Limited" on Free and "Included" on paid plans. Avatars are "Limited" on Free. Stock search shows the "First 5" results on Free, "First 12" on Hobbyist, and "Unlimited" on Creator and Business. The pricing page does not mention audiograms ([Descript pricing](https://www.descript.com/pricing)).
- **Headliner**: audiograms (waveform plus captions) and captioned clips ([Headliner pricing](https://www.headliner.app/pricing)).
- **Opus Clip**: AI captions. AI B-roll: none on Free. Starter has "3 AI image clips/month and 3 stock clips/month". Pro has "50 AI image clips/day, unlimited stock, AI video B-roll" ([Opus Clip pricing](https://www.opus.pro/pricing)). Audiogram export in square, vertical or landscape ([Opus Clip Audiogram Maker](https://www.opus.pro/tools/audiogram-maker)).
- **Pictory**: Storyblocks and Getty footage on all plans ("5 million+" videos on Starter, "18 million+" on Professional and Teams). AI images from "Flux Schnell, Google Nano Banana Lite, Nano Banana, Nano Banana Pro, ByteDance Seedream, and Amazon Nova Canvas" ([Pictory pricing](https://pictory.ai/pricing)).
- **InVideo AI**: generative video (Seedance models), images (Nano Banana Pro, GPT Image 2.5), and premium stock footage ("100" on Starter, "200" on Plus, "500" on Max) ([InVideo pricing](https://invideo.io/pricing)).
- **Lumen5**: AI builds a first cut from "a link, script or document" with "commercially licensed stock assets" ([Lumen5 pricing](https://lumen5.com/pricing/)).
- **Kapwing**: "Audio Waveforms" (export with "a dynamic waveform layer"), a B-Roll Generator and an AI Image Generator. The page gives no plan limits for these ([Kapwing pricing](https://www.kapwing.com/pricing)).
- **Riverside**: credits pay for "AI Translation, AI B-Roll, and Animated Clips". Magic Clips does not use credits ([Riverside pricing](https://riverside.com/pricing)).
- **HeyGen / Synthesia**: avatar presenters. Synthesia's media library has Pexels and Soundstripe on Basic, and adds Getty Images and Icons8 on higher tiers ([Synthesia pricing](https://www.synthesia.io/pricing)).
- **Canva**: Magic Media AI video clips. 3rd-party sources disagree on clip length ("4 seconds" vs "eight seconds at most" for the Veo-based tool). Free gets "5 lifetime 4-second silent Magic Media clips" ([FluxNote](https://fluxnote.io/guides/canva-video-pricing-2026); [Style Factory](https://stylefactoryproductions.com/blog/canva-pricing)). 3rd-party, competitor-written.
- **Open-source**: HTML slide decks rendered to video ([markthompson-aai/explainer-videos](https://github.com/markthompson-aai/explainer-videos); [nemock/video-explainer-system](https://github.com/nemock/video-explainer-system)), and a canvas renderer ([explainroo](https://github.com/vincentsch/explainroo)). An LLM writes the HTML, so diagrams can be real SVG or HTML, not raster AI images.

### Inferences
- Stock-footage tools (Pictory, InVideo, Lumen5) match generic clips to keywords. For a talk about RAG, retrieval thresholds and security requirements, expect generic "server room" or "hacker" footage. This can look unprofessional for an MSc thesis.
- The HTML and SVG open-source route is the only one I found where diagrams are code, so they can be exactly correct (for example, the thesis pipeline: ingestion, retrieval, generation, evaluation). The trade-off is setup effort.
- In any editor (Descript, Kapwing, Canva, CapCut), you can place your own exported figures (for example from draw.io or the defence deck) on the timeline over the original audio. This is the most reliable way to get accurate technical visuals with a low-code tool.

### Gaps
- No independent, dated (2026) test of how accurate NotebookLM slide text or diagrams are for technical content.
- No source tested any tool's AI images on technical diagram accuracy.

## Q3. Caption quality, word-level timing, and transcript or SRT/VTT import

### Takeaway
All main editors auto-caption. Descript can take your own corrected transcript (by pasting, not as an SRT upload) and sync it to the audio. Pictory and Kapwing export SRT/VTT. I found no official page that confirms SRT import for the tools I checked. Because the podcast was made from a script, a pasted script in Descript is the closest turnkey path to exact captions.

### Cited Findings
- **Descript**: "Dynamic captions" are "Unlimited" on all four plans. "Translate captions" is "Limited" on Free ([Descript pricing](https://www.descript.com/pricing)). Own transcript: Project panel, "•••", "Replace", "Replace transcript", paste, "Sync". For untranscribed files, use "Import transcript". The transcript "should closely match the underlying audio" ([Descript Help](https://help.descript.com/hc/en-us/articles/10165786610061); [Descript Help (md)](https://help.descript.com/script-editing/import-transcript.md)). A user feature request reports that "Replace Transcript" was "Not Syncing Properly - Timing Issues" ([Descript feedback board](https://descript.canny.io/feature-requests/p/replace-transcript-function-not-syncing-properly-timing-issues)).
- **Kapwing**: auto-subtitling "10 min" on Free, "1,000 min/month" on Pro, "4,000 min/month" on Business. The page lists "Download SRT/VTT files" and "Download video transcript". It mentions only export, not SRT import ([Kapwing pricing](https://www.kapwing.com/pricing)).
- **Pictory**: "Automatic subtitles and export as .srt, .vtt, or txt" on all plans ([Pictory pricing](https://pictory.ai/pricing)).
- **VEED**: "All paid plans include unlimited subtitle generation, subject to a fair use limit of 50 hours per month" ([VEED pricing FAQ](https://www.veed.io/pricing)).
- **Headliner**: "unlimited captioned clips" on Free. Basic: "Unlimited, 10 min per project". Pro: "Unlimited" ([Headliner pricing](https://www.headliner.app/pricing)).
- **Opus Clip**: AI captions on all plans. On Free, animated caption templates come "With watermark" ([Opus Clip pricing](https://www.opus.pro/pricing)).
- **Lumen5**: "Automated captions" on every plan ([Lumen5 pricing](https://lumen5.com/pricing/)).
- **Canva**: one 3rd-party source says Canva "has basic caption tools but they are not on par with dedicated caption AI" ([FluxNote](https://fluxnote.io/guides/canva-ai-video-generator-review)). 3rd-party, competitor-written.
- **Open-source**: explainroo uses Whisper to note "when each word is spoken" ([explainroo](https://github.com/vincentsch/explainroo)).

### Inferences
- Word-level timing is built into transcript-based editors (Descript) and into word-highlight caption styles (Opus Clip, Headliner). But no vendor page I fetched states word-level timing accuracy as a number.
- Because the episode has a written script, the best caption source is the script itself, aligned to the audio. Descript's paste-and-sync does this. A local Whisper or forced-alignment step gives the same result with no upload.

### Gaps
- No official confirmation of SRT/VTT import for Descript, Kapwing, VEED, Canva, CapCut, Headliner or Opus Clip.
- No independent 2026 caption-accuracy benchmark across these tools.

## Q4. Pricing as of November 2026, free tier limits, watermarks, export limits, and licence terms

### Takeaway
For one 15-min, 1080p, watermark-free, 16:9 video that keeps the original audio, the cheapest checked paid options for one month are Kapwing Pro ($16/mo), Descript Hobbyist ($16 or $24/mo, the page does not label which is monthly), Headliner Pro ($25.99/mo monthly, the only Headliner tier above 10 min at 1080p), Pictory Starter ($29/mo) and HeyGen Creator ($29/mo). Most free tiers fail on watermark, 720p, or a length cap below 15 min. NotebookLM is free but does not keep the audio. CapCut and Canva may work for free, but their prices and terms are only confirmed by 3rd-party sources.

### Cited Findings

**Descript** ([Descript pricing](https://www.descript.com/pricing))
- Free $0: "60 minutes (1 hr) / month" media, "100 (one-time)" AI credits, 720p export, watermark.
- Hobbyist "$16 / $24 per month": 600 min/month, 1080p, no watermark, 400 AI credits/month.
- Creator "$24 / $35 per month": 1800 min/month, 4k. Business "$50 / $65 per month". Annual billing saves "up to 35% over monthly plan".

**Headliner** ([Headliner pricing](https://www.headliner.app/pricing))
- Forever Free $0: 1 unwatermarked output per month, unlimited watermarked output, "1080p for videos up to 10 min long", "Ad-supported".
- Basic: $9.99/mo monthly ($7.99/mo annual), 10 unwatermarked audiograms/mo, max 10 min at 1080p.
- Pro: $25.99/mo monthly ($19.99/mo annual), unlimited videos, max "2 hours" at 1080p.
- The page also says "Headliner video tools are FREE for a limited time!" with no detail. Several page sections list different features for the same tier.

**Riverside** ([Riverside pricing](https://riverside.com/pricing); the fetched page called itself a "staging version" that "may be out of date"; riverside.fm/pricing now redirects to riverside.com/pricing)
- Free $0: up to 720p, watermark. Pro $29/mo ($24/mo annual, $288 billed annually), up to 4K, no watermark. Grow $39/mo ($34/mo annual). Magic Clips is on Free, Pro and Grow, with no number given.

**Opus Clip** ([Opus Clip pricing](https://www.opus.pro/pricing))
- Free $0: up to 1080p, media "Expires after 3 days", 9:16 only, watermark on animated caption templates.
- Starter $15/mo: 9:16 only. Pro $29/mo: 9:16, 1:1, 16:9. No annual prices on the page.

**Pictory** ([Pictory pricing](https://pictory.ai/pricing))
- Free trial (14 days): 3 videos, "5-minute maximum video length from script", 720p, watermark.
- Starter $29/mo monthly ($25/mo annual): "30 mins/mth", 1080p, no watermark. Professional $59/mo monthly ($29.50/mo annual, labelled a "Black Friday offer"). Teams $199/mo.
- Script or URL video max 30 minutes. AI video editor max 60 min on Starter.
- Licence: "Pictory has already licensed all the video clips, music and voiceovers for use in your videos." No refunds. Projects are "permanently deleted" on cancellation.

**InVideo AI** ([InVideo pricing](https://invideo.io/pricing); page shown in EUR, annual billing)
- Starter €10 per seat/mo (400 credits), Plus €30 (2,000 credits), Max €75 (5,000 credits). "Unused credits don't roll over". Credit costs "can change without notice".
- The page does not state free plan limits, export resolution, max length or licence terms.

**Lumen5** ([Lumen5 pricing](https://lumen5.com/pricing/); yearly billing only shown)
- Free $0: 720p, 2 min, 5 videos/month, branded outro. Basic $19/mo: 720p, 10 min. Starter $59/mo: 1080p, 10 min. Pro $149/mo.
- Licence: "Your videos, yours to keep", "commercially licensed stock assets".

**HeyGen** ([HeyGen pricing](https://www.heygen.com/pricing))
- Free $0: "3 videos per month", watermarked, "up to 1 minute each".
- Creator $29/mo ($24/mo annual per FAQ): 600 credits, up to 30 min per video, up to 1080p, removes HeyGen branding.
- Pro from $49/mo: up to 4K. Business $149/mo: up to 60 min.
- The page does not state commercial-use terms for self-serve plans.

**Synthesia** ([Synthesia pricing](https://www.synthesia.io/pricing))
- Basic $0: "10 minutes of Studio video creation or dubbing per month", watermark. Download may not be included (the Starter list adds "Download your content").
- Starter $19/mo ($14/mo annual, $168/yr): about 12 min/month on top of the free allowance, removes the logo. Pro $89/mo ($59/mo annual).
- MP4 downloads are "Full HD, 1920 x 1080".

**Kapwing** ([Kapwing pricing](https://www.kapwing.com/pricing))
- Free $0: watermark, export "up to 4 minutes", 720p, 30 min/month export, 2 GB upload, files stored 3 days.
- Pro $16/mo: no watermark, 4K, exports "up to 120 minutes", unlimited monthly exports, 6 GB upload. Business $50/mo. Annual saves "33%".
- "We do not currently offer a free trial for Kapwing's paid plans."

**VEED** (official page did not render plan data; figures are 3rd-party and conflict)
- Free: 720p, watermark, 10-min cap per export ([FluxNote](https://fluxnote.io/guides/veed-io-pricing-2026); [Magic Hour](https://magichour.ai/blog/veed-pricing)).
- Lite: about $19/mo monthly or about $12/mo annual, 1080p, no watermark. Pro: $24 to $59/mo across sources ([FluxNote](https://fluxnote.io/guides/veed-io-pricing-2026)). Paid plans are billed "per seat" ([VEED pricing FAQ](https://www.veed.io/pricing)).

**Canva** (official pricing page returned HTTP 403; figures are 3rd-party and conflict)
- Pro: "$15/month on a monthly plan or $120/year" (attributed to Canva's page checked 30 May 2026, Older) vs "$18.00" monthly in a 31 Oct 2026 store listing ([Style Factory](https://stylefactoryproductions.com/blog/canva-pricing); [Piktochart](https://piktochart.com/blog/canva-pricing-2026-costs-raised/)).
- Free exports can be watermark-free if the design uses only free content (3rd-party summary of Canva docs) ([Style Factory](https://stylefactoryproductions.com/blog/canva-pricing)).

**CapCut** (official pricing not fetched; 3rd-party figures conflict)
- Pro "$19.99/month or $179.99/year" (attributed to CapCut's page checked 10 Oct 2026). Older or outlier figures of $7.99/mo and $9.99/mo also appear ([Dupple](https://dupple.com/learn/is-capcut-free); [eesel](https://www.eesel.ai/en/blog/capcut-pricing)).
- Free watermark rules are disputed: Pro templates and effects add a watermark. One source says the mobile app exports with no visible watermark on Free as of Jun 2026 ([FluxNote](https://fluxnote.io/guides/capcut-questions-answered); [Dupple](https://dupple.com/learn/is-capcut-free)).
- Licence from CapCut's terms (last updated 15 Apr 2026): users grant "a non-exclusive, royalty-free, transferable, sub-licensable, perpetual and worldwide license" to use User Content "for the purposes of operating, developing and providing the Services, subject to your Platform settings". The EU/UK supplement says: "The paragraphs under "User-Generated Content" of Section 10 shall not apply." ([CapCut Terms of Service](https://www.capcut.com/clause/terms-of-service)).

**NotebookLM / Gemini Notebook**
- Video Overviews are on the free plan under a compute allowance. Cinematic needs Pro or higher (3rd-party) ([Kortex](https://www.kortex-notebooklm.com/blog/gemini-notebook-usage-limits)). Google AI Pro is "roughly $20/month" (3rd-party) ([Gemini Omni Prompts](https://geminiomniprompts.org/blog/notebooklm-limits/)).

### Inferences
- A one-month subscription, cancelled after export, is enough for one companion video. Only Kapwing (no free trial) and Pictory (no refunds) state that they have no trial or no refunds, so read the cancellation terms before you pay.
- Free tiers that fail for a 15-min, 1080p, clean export: Descript Free (720p, watermark), Kapwing Free (4-min cap), Headliner Free (10-min cap at 1080p, 1 clean export), Lumen5 (10-min cap on all plans), HeyGen Free (1 min), Pictory trial (5-min script video, 720p), Riverside Free (720p, watermark), VEED Free (10 min, 3rd-party).
- The only free routes that may give a clean 15-min 1080p file with the original audio are general editors (CapCut, Canva Free with free assets only) or a local open-source and ffmpeg pipeline. I could not confirm the CapCut and Canva limits on their own pages.

### Gaps
- Official VEED, Canva and CapCut plan tables could not be fetched (VEED page did not render plans; Canva returned 403; CapCut pricing not fetched).
- Descript does not label which of its two prices is monthly and which is annual.
- Licence terms on outputs for HeyGen, Synthesia, Opus Clip, Kapwing and Headliner were not on their pricing pages. I did not read their full Terms of Service.

## Q5. Export: 1080p, 16:9 and 9:16, YouTube chapters, Spotify video podcasts, YouTube Podcasts

### Takeaway
Spotify wants 1080p+, 16:9, H.264 or H.265 MP4, AAC-LC/PCM/FLAC audio at 128 kbps or more, and audio and video tracks of the same length. A 3rd-party source (Older) says Spotify does not accept videos that are mainly a static cover image. YouTube RSS ingestion only makes a static-image video from show art, so a companion video must be uploaded directly. YouTube chapters need at least 3 timestamps from 00:00, each at least 10 s. Among the tools, only some paid tiers give 16:9 at 1080p (Opus Clip needs Pro for 16:9).

### Cited Findings
- **Spotify for Creators video specs** ([Spotify Video specs](https://support.spotify.com/us/creators/article/video-specs/)):
  - File size: recommended "Under 10 GB", accepted "Up to 60 GB". Duration: "Under 4 hours", up to "12 hours".
  - Container: MP4 (MOV accepted; "FLV and AVI are discouraged"). One video and one audio track. "Audio and video tracks must be the same duration". Edit lists unsupported.
  - Video: H.264 or H.265 (HEVC). Resolution "1080p or higher" (accepted "180p or higher"). Aspect ratio 16:9; other ratios get letterbox or pillarbox in some apps. "Do not add a border, letterbox, or pillarbox to meet aspect ratio preferences". Bitrate for a 1080p source "25 Mbit/s CBR". Frame rate 24, 25, 30, 50 or 60 fps. Keyframes about one per second (at least one every 60 s). Rec.709, SDR, progressive.
  - Audio: AAC-LC, PCM or FLAC, "128 kbps or higher", stereo (mono is upmixed). "Multi-channel is not supported".
  - The page has no date other than "© 2026 Spotify AB".
- Static images on Spotify (Older, 3rd-party): Spotify is "not accepting videos that are primarily the static image of the podcast cover art, which differs from YouTube" ([Sounds Profitable](https://soundsprofitable.com/article/the-implications-of-spotify-for-creators/)). The same publisher says that when you upload a video, Spotify takes the audio from the video, not from the RSS feed, so dynamic ads cannot be inserted ([Sounds Profitable](https://newsletter.soundsprofitable.com/p/understanding-spotify-video)).
- **YouTube Podcasts via RSS** ([YouTube Help](https://support.google.com/youtube/answer/13525207)): "YouTube will use your podcast's show art to create a static-image video". "RSS ingestion is available in select countries/regions". New episodes upload as private first. "Re-upload from RSS feed" makes a new video and sets the old one to private.
- **YouTube chapters** ([YouTube Help](https://support.google.com/youtube/answer/9884579)): "Make sure that the first timestamp you list starts with 00:00." "Your video should have at least three timestamps listed in ascending order." "The minimum length for video chapters is 10 seconds." Automatic chapters are on by default but "Not all videos are eligible".
- Tool aspect ratios and resolution: Opus Clip Free and Starter are 9:16 only. Pro adds 1:1 and 16:9 ([Opus Clip pricing](https://www.opus.pro/pricing)). Pictory has 16:9, 9:16 and 1:1 on all plans, 1080p on paid plans ([Pictory pricing](https://pictory.ai/pricing)). Headliner exports 1080p on all tiers, with the length limits in Q4 ([Headliner pricing](https://www.headliner.app/pricing)). Synthesia MP4 is "Full HD, 1920 x 1080" ([Synthesia pricing](https://www.synthesia.io/pricing)). NotebookLM Short is a ~60 s vertical video ([Jellypod](https://www.jellypod.com/blog/notebooklm-video-overview-vs-explainer-video)).

### Inferences
- A waveform-only audiogram over a mostly still image may count as "primarily the static image" on Spotify. A companion video with changing slides or diagrams is safer. This rests on an older 3rd-party report, so check the current Spotify rules.
- Spotify takes the audio from the uploaded video, so the video export must keep the original audio at good quality (for example AAC at 128 kbps or more, or PCM), and the audio track must be exactly as long as the video track. Some editors re-encode audio on export. Check the exported file's audio with ffprobe before you upload.
- Chapters are not a tool feature you need. You can write them as timestamps in the YouTube description (from the episode script sections).
- A 16:9 master plus a few 9:16 promo clips (Opus Clip, Headliner) covers both YouTube or Spotify and Shorts or Reels.

### Gaps
- I did not fetch the Spotify "Episode chapters", "Thumbnails" or "Publishing videos" articles, so Spotify chapter rules and any current static-image rule are not confirmed from Spotify.
- No source confirms NotebookLM download resolution or file format.

## Q6. Privacy: uploading unpublished thesis material, data retention and training terms

### Takeaway
Uploading the episode audio sends unpublished thesis content to a third party in every hosted tool. Google says Gemini Notebook data "is not used to train" unless you give feedback, and Workspace or Education accounts get no human review. Descript says in-house training needs an opt-in. Canva has an AI-training privacy setting, but sources disagree on the default for Free and Pro. CapCut's terms grant a broad perpetual licence, except that the EU/UK supplement turns off the User-Generated Content paragraphs. A local open-source pipeline keeps all data on the Mac.

### Cited Findings
- **Gemini Notebook (NotebookLM)**: "Your data is protected, and is not used to train Gemini Notebook unless you provide feedback." With feedback, "we may review the full context of that interaction, including your queries, uploads, and the model's responses." "To ensure safety and reliability, we may process your data to prevent fraud, abuse, and technical issues." Workspace and Workspace for Education: uploads, queries and responses "will not be reviewed by human reviewers, and will not be used to train AI models." Personal accounts fall under the Google Terms of Service and Privacy Policy ([Learn about Gemini Notebook](https://support.google.com/notebooklm/answer/16164461?hl=en)). Public sharing of Video Overviews is turned off for Workspace Enterprise or Education accounts ([Gemini Notebook Help](https://support.google.com/notebooklm/answer/16454555)).
- **Descript**: sub-processors such as OpenAI are under agreements that bar training on Descript data. In-house training needs a clear opt-in. Production models use no Descript user data. You change the setting in App Settings, Profile tab ([Descript Help: Data privacy](https://help.descript.com/account-and-app-settings/data-privacy.md)). Pricing page: "Your Project Information is confidential, even from Descript." "opt-out of training, custom retention" is listed only for Enterprise ([Descript pricing](https://www.descript.com/pricing)). A terms-tracking site reads the Terms of Service as giving broad, permanent rights, including AI training unless you opt out ([Conduct Atlas](https://conductatlas.com/platform/descript/descript-terms-of-service/ai-training-content-license/)). This conflicts with the help page.
- **Canva**: Canva "won't use your user content to improve AI-powered features unless this is consistent with your Privacy Settings". Canva Education users cannot opt in or out ([Canva Privacy](https://www.canva.com/en_in/trust/privacy/)). Canva's co-founder said "by default, user content is not used to train any AI models" ([Digit interview](https://www.digit.in/news/general/exclusive-canva-co-founder-cameron-adams-on-how-company-protects-user-data-in-the-age-of-ai-generated-content.html/amp/)). A 3rd-party guide says Free and Pro have training on by default and you must opt out ([Redact](https://redact.dev/blog/canva-ai-training-opt-out)). These conflict.
- **CapCut**: see the licence quote in Q4. The terms have "no statement about using User Content to train AI or ML models". Third-party AI features process inputs under those providers' terms ([CapCut Terms of Service](https://www.capcut.com/clause/terms-of-service)). 3rd-party sources describe a June 2025 version as granting "perpetual, irrevocable, royalty-free rights" (Older) ([FluxNote](https://fluxnote.io/guides/capcut-questions-answered)). The 15 Apr 2026 general terms do not use "irrevocable", except in the Brazil supplement ([CapCut Terms of Service](https://www.capcut.com/clause/terms-of-service)).
- **Opus Clip**: "SOC II Type 2 compliant on all plans" ([Opus Clip pricing](https://www.opus.pro/pricing)).
- **Pictory**: projects are "permanently deleted" on cancellation ([Pictory pricing](https://pictory.ai/pricing)).
- **Kapwing**: free-plan files are stored for 3 days ([Kapwing pricing](https://www.kapwing.com/pricing)).
- **Open-source local tools**: explainroo and nemock/video-explainer-system use a local voice (Kokoro), Whisper and ffmpeg ([explainroo](https://github.com/vincentsch/explainroo); [nemock/video-explainer-system](https://github.com/nemock/video-explainer-system)).

### Inferences
- If you use NotebookLM, a university Google Workspace for Education account (if the university gives one) has stronger terms than a personal account: no human review and no training. Do not press thumbs up or down on a personal account, because feedback opens the content to review.
- In Descript and Canva, check the training toggle in account settings before you upload, because the sources disagree on the default.
- For a user in the EU, the CapCut EU/UK supplement removes the broad User-Generated Content licence paragraphs. Still, CapCut is a ByteDance product, so it is the hardest choice to justify for unpublished thesis material.
- The thesis episode is narration about methods and results, not personal data. The main risk is early disclosure of unpublished results, not GDPR. The local pipeline removes this risk fully.

### Gaps
- I did not read the full privacy or retention terms of Headliner, Riverside, Opus Clip, Pictory, InVideo, Lumen5, HeyGen, Synthesia, Kapwing or VEED. Retention periods and training terms for these are unconfirmed.
- I found a search summary that quoted a Google page saying personal-account content "will not be reviewed by human reviewers even when you provide thumbs up or down feedback". I could not confirm which official page says this. It conflicts with the "Learn about" page quoted above.
