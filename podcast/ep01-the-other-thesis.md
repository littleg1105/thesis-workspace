# Episode 1 — The Other Thesis
*The Null Result — episode 1 of 8*

**NORA:** There's a file I want to read you. 1stMeeting.log, in a folder named "0 - Stage - Presenting Ideas and Initial Proposal." Folders numbered from zero. Stages. That already tells you something about our guy.

**THEO:** An archivist.

**NORA:** A recorder. November twentieth, 2025 — George Georgopoulos sits down with his supervisor at the University of Piraeus to pitch his master's thesis, and he records the meeting. Next day he runs the video through Whisper, the speech-to-text model, and out comes a transcript, machine-translated from Greek to English.

**THEO:** How's the transcript?

**NORA:** (dry) It has moments. At minute two it nails the core term of the whole thesis — Retrieval Augmented Generation, letter perfect. A minute later George says it again and it comes out "Retrieval of Media Generation." The model knew the term. It just stopped caring.

**THEO:** Strong start.

**NORA:** Then the ending. The talking stops around minute twenty-five, the recording rolls eight more minutes, and Whisper does not do silence. First it snags on the professor's last real sentence and prints "I do not see anything" — sixty-one lines of it. Then, minute twenty-seven to the end of the file: "Thank you very much." Seventy times. The final one is a single timestamp stretched across twenty-two seconds.

**THEO:** The professor said it once.

**NORA:** Roughly once. So that file is the record of the most consequential half hour of George's academic year. And somewhere in the real half hour, one thesis gets born and another one dies.

**THEO:** Which is my actual question. Where did this thesis come from? I've only ever heard it described one way — the RAG security-requirements tool.

**NORA:** That's the one that lived. He walked in with two.

**THEO:** Two full pitches.

**NORA:** Prepared ones. His words in the transcript: "I have prepared something very quick."

**THEO:** Before the pitches — the thank-you wall. Why does Whisper do that?

**NORA:** It learned from internet video with subtitles. In that world, silence near the end of a file usually means credits, and credits mean "thanks for watching." So faced with nothing, it writes the most statistically polite thing it knows. It stops transcribing the room and starts dreaming about YouTube. Anyway—

**THEO:** No, hang on, I want more of this—

**NORA:** Anyway. Topic one is the tool. And I want to flag its origin, because it matters: the idea came from George's manager. At work. The transcript does name the employer, sort of, but the machine translation mangles it badly enough that I won't repeat its guess.

**THEO:** Manager suggests thesis topic. That's either a gift or a chore.

**NORA:** George treats it as a gift. He even asks the professor — quote, "as the president of the department" — whether the thesis could double as something useful for his workplace. The answer is essentially: maybe, but if it's inside the postgraduate program, quote, "something should be published." Hold that word, published. It comes back in about twenty minutes.

**THEO:** So what's the actual pitch?

**NORA:** Modern agile teams ship features faster than security engineers can review them. His line — and everything I quote today is Whisper's English of their Greek, so the phrasing belongs to nobody — "Many times, and I have faced this recently in my field of work, the experience of a software engineer — a security engineer — is sometimes lost or needs some help." So: take an organization's documentation, its code, its user stories. Index all of it. When a new feature comes along, retrieve the relevant context and have a local language model draft the security requirements. Local, so nothing confidential leaves the building. And — his words again — "in the end, there should be a human-in-the-loop validation."

**THEO:** RAG in one line, for anyone who needs it: instead of making the model answer from memory, you let it look things up first. You hand it the relevant pages from your own shelf and say, now answer. It's an open-book exam.

**NORA:** That's the nickname, and we're keeping it. Closed-book, the model answers from whatever it absorbed in training. Open-book, it gets your documents. The whole thesis, eventually, is one question — does the open book help?

**THEO:** And the professor buys it?

**NORA:** He probes first. What's the input? Is this for open-source projects, or for a company? There's a genuinely confusing two minutes where they talk past each other about GitHub. They land in the right place: any organization would run this on its own internal docs, and open-source projects are just how you demonstrate it in public. George keeps reaching for a bank as his example — a bank shipping a new web-banking feature, what could go wrong, what the tool should catch.

**THEO:** Spoken like a man who's sat in a bank's sprint planning.

**NORA:** The transcript hints he's been near exactly that, recently. Too garbled to say more, so I won't. Topic two.

**THEO:** Topic two.

**NORA:** Topic two is the one he loves. You can tell even through two layers of machine mangling — the sentences get longer, he stops hedging. Quote: "it is personal to me, a small vision." George wants to build a cyber range.

**THEO:** Ah. This is my neighborhood. A cyber range is a network you're allowed to attack. A firing range, but for hacking — you spin up a fake company, fake domain controllers, fake users with bad passwords, and students or red teams break in without breaking laws. His inspiration is Game of Active Directory — GOAD — a real, beloved open-source lab. Deliberately misconfigured Windows domain, deployed with a couple of scripts. Every pentester I know has run it.

**NORA:** And his pitch is that the classic ranges are aging.

**THEO:** He's right about that. He wants the modern version — supply-chain attacks, CI/CD pipelines, multiple identity providers federating badly, and LLMs planted inside the environment, because that's what real companies look like now. The attack surface of 2026, not 2016.

**NORA:** For the record, the transcript renders CI/CD as "CIBCD" and the identity part as — I wrote this down — "Federation of Nullabilities."

**THEO:** Federation of Nullabilities is the name of my next band.

**NORA:** He'd done real homework, too. He mentions surveying the existing ranges — what exists for cloud, where the gaps are. Research hours, spent before the meeting ever happened.

**THEO:** And the supervisor kills it.

**NORA:** Gently. Two moves. First — hedged quote, machine translation: "we have seen it again in works." Meaning it's been done as student theses before. Then: "personally, it seems to me more interesting, the first." That's the entire execution. One preference, softly stated, and the small vision is gone. So were the research hours.

**THEO:** (beat) Can I mourn for a second? Because I think they shot the wrong topic. Security teams use ranges. You train juniors on them, you rehearse incidents on them, they change how people think. Requirements documents — I have watched requirements documents get written, approved, and ignored inside a single quarter.

**NORA:** A range is a product, though. Not a question. What's the experiment — "does the lab vibe"? You can't put an error bar on a playground. The tool topic has a measurable claim buried in it: retrieval on versus retrieval off, same model, same stories. That's a controlled comparison. The supervisor picked the one you can science.

**THEO:** You can science it. That's not the same as it mattering to a security team on an actual Tuesday.

**NORA:** We're not settling that today. Possibly not ever.

**THEO:** Fine. But logged: I'm not conceding.

**NORA:** Logged. And the meeting isn't done, because the professor doesn't just pick topic one. He attaches something to it.

**THEO:** What?

**NORA:** Context first. Kotzanikolaou's group has its own risk-assessment methodology — attack paths through a system, which weaknesses chain together, which assets are reachable at the end of the chain. And a piece of it is what he calls capability vectors. Theo, do CVSS for the class.

**THEO:** CVSS is how the industry scores how bad a vulnerability is. Attack vector — can you hit it over the network, or do you need to be in the building? Attack complexity. Privileges required. It rolls up to a score from zero to ten, and ten means cancel your weekend. The professor's trick is to run that backwards: instead of scoring the hole, score the attacker. A generic cybercriminal — works remotely, can pull off high-complexity attacks, no inside access. That's a vector too. Lay the attacker's vector against the weaknesses along a path and ask: can this class of adversary actually walk this path to the crown jewels?

**NORA:** Now — the professor had started laying track for this early. Minute fifteen, middle of pitch one, quote: "a block could be made which would be like a don in the methodology we have created."

**THEO:** A don.

**NORA:** I'm fairly confident the Greek was "add-on." The translation chose organized crime.

**THEO:** The methodology has a don now. You don't extend the methodology. The methodology sends for you.

**NORA:** And at minute twenty-one, with the cyber range freshly dead, he comes back to it and attaches the prize. The don survives translation both times, by the way. Quote: "this could be like a don on the methodology that we have already made... and a publication would come out, that would obviously be your main goal."

**THEO:** There's the promised word.

**NORA:** Twenty minutes, as advertised. So that's the deal on the table, November twentieth. Build the requirements tool as the thesis. Then bolt on a threat-agent mapping — requirements in, adversary categories out, feeding his capability vectors — and there's a paper in it.

**THEO:** And George says yes.

**NORA:** The transcript's version of his yes deserves to be read verbatim: "Yes, yes, and I see that you are also interested in this thing, and I think that this is the essence of diplomacy."

**THEO:** Diplomacy.

**NORA:** The Greek word for a master's thesis is "diplomatiki." The translator grabbed the nearest English cousin and accidentally wrote the most accurate sentence in the file. He's just traded away his small vision to keep the room aligned, and the machine calls it the essence of diplomacy.

**THEO:** It kind of was.

**NORA:** Keep that extension in mind, by the way — the threat-agent add-on, the publication. From this day it's officially part of the plan. It's even in the paperwork we're about to open.

**THEO:** The proposal.

**NORA:** Five weeks and change later. The formal proposal is dated December thirty-first, 2025.

**THEO:** He filed on New Year's Eve?

**NORA:** It's dated New Year's Eve — when it physically went in, I can't tell you. University of Piraeus template, in Greek, student ID and everything. The title, in its English version, in one breath: "AI-Augmented Security Requirements Engineering: Evaluating RAG-Enhanced LLMs for Context-Aware Security Analysis in Agile Development."

**THEO:** A title written to be indexed, not read.

**NORA:** And inside is the tidiest research plan in this whole archive. Twenty-four weeks. Five steps. Deliverables labeled with the letter pi — pi one point one, pi one point two, down through pi five point three. Dataset and literature survey by week four. Theory chapter, week six. Working pipeline, week twelve. Evaluation by week eighteen. Full thesis, week twenty-four.

**THEO:** Tools?

**NORA:** Llama 3 8B or Mistral 7B, running locally for privacy. ChromaDB as the vector database. LangChain for orchestration. And the evaluation dataset: forty-plus user stories. Twenty-five reverse-engineered from OWASP Juice Shop—

**THEO:** Which, quickly: Juice Shop is a deliberately vulnerable web store the OWASP folks maintain for training. Every bug in it is documented. That's why it's attractive as an answer key — the ground truth is already written.

**NORA:** —plus fifteen synthetic high-risk stories. Money transfers, file uploads, admin privileges. Remember the name Juice Shop.

**THEO:** Why?

**NORA:** Because it's about to have the shortest career of anything in this story. Next episode's problem.

**THEO:** Huh. Okay. And the targets? What does he promise?

**NORA:** Careful with "promise." The Greek filing itself stays modest — dataset, models, one similarity threshold. The numbers live in the English planning document he wrote alongside it, the one with the targets table. Four numbers and a delta. Recall of at least point seven five. Precision, point seven zero. F1 — the balance of the two — at least point seven two.

**THEO:** Hang on. F1 of point seven five?

**NORA:** Recall is point seven five. F1 is point seven two.

**THEO:** Close enough.

**NORA:** It is not. Then a hallucination rate of at most fifteen percent — no more than about one generated requirement in seven allowed to be fabricated or irrelevant. And the headline target, the reason the thesis exists: RAG improves F1 by at least twenty percent over the closed-book baseline.

**THEO:** Twenty percent. Written down in advance.

**NORA:** In black and white, with a measurement plan attached: you compare a generated requirement to an answer-key requirement by embedding both and taking the cosine similarity. Above point eight five counts as a match. Between point seven and point eight five, a human reviews it. And tucked into the technical plan, the professor's fingerprint: an output format mapping requirements to threat-agent categories, aligned with the capability-vector methodology. The don made it into the documents.

**THEO:** Before we grade any promises — can I ground this? Because "generate security requirements" can sound like generating horoscopes if you've never held one.

**NORA:** Please.

**THEO:** Take the most boring user story alive: "As a user, I want to reset my password by email." A developer reads that and builds the happy path — form, email, link, new password, done. The security requirement is the unhappy path, written down before any code exists. The reset token is single-use. It expires in minutes, not days. It goes only to the address already on the account. And the form answers the same way whether the account exists or not, so nobody can fish for valid usernames. Four sentences. Boring on purpose.

**NORA:** And the case for a tool that drafts them?

**THEO:** Because a couple of years back, a major code-hosting platform — I'll leave it unnamed for now — shipped a reset form that would accept extra email addresses. Type the victim's email plus your own, and the platform helpfully mailed the reset link to both. Account takeover. Zero interaction from the victim. Scored at the very top of that zero-to-ten scale we just talked about. And one boring sentence in a requirements doc — reset links go only to pre-registered addresses — kills that bug before it's born. That's the job. Now scale it. The planning doc itself says teams see fifty to a hundred stories per sprint. Each one wants half an hour to an hour of security thinking. Worst case, that's a hundred hours of review. Per sprint. Forever. Nobody staffs that. So stories go unreviewed, and the unreviewed ones grow up to be breaches. A tool that writes a decent first draft for every story is a real product. Someone would pay for it this afternoon.

**NORA:** So the manager handed him a real problem.

**THEO:** A real problem, and I'll defend it with a straight face. The lab was still cooler.

**NORA:** So — a party game for the rest of this series. That proposal package contains one dataset, two named models, four numeric targets, one improvement threshold, and a twenty-four-week schedule. Keep a running tally of how many survive.

**THEO:** Ballpark?

**NORA:** I've read the whole archive. You won't need a big piece of paper.

**THEO:** (dry) Encouraging.

**NORA:** The official thesis plan goes into the department's records on January third — a PDF with his student ID in the filename, sitting in a folder called "1 - Plan." Which, yes, comes right after the folder called "0 - Stage."

**THEO:** The man numbers from zero. He's one of us.

**NORA:** Twenty-four weeks, starting January. Implementation scheduled for weeks five through twelve — a working pipeline sometime in spring. And that's where I have to stop us. Except for one thing that won't wait. While those boxes were being drawn — weeks five through twelve, pipeline in spring — George did something strange for a man with a twenty-four-week plan.

**THEO:** Which was?

**NORA:** He built the entire system in five days. Over Christmas.

**THEO:** The entire— wait. Christmas is before January third.

**NORA:** Next time.

---

## Show notes

- Primary artifact: `0 - Stage - Presenting Ideas and Initial Proposal/1stMeeting.log` — Whisper transcript (machine-translated Greek) of the first supervision meeting, recorded 2025-11-20 (`1stMeetingwithKotza.mov`, 165 MB, dated 2025-11-20; transcript file dated 2025-11-21). Recording runs to 00:32:53; substantive conversation ends ~00:25:11.
- The RAG term: correct on first mention at 00:02:10 ("it is about using Retrieval Augmented Generation and then LLMs"); garbled on the second at 00:03:20–25 ("to take these with Retrieval of Media Generation").
- Hallucination tail: "I do not see anything" — 61 lines (log lines 491, 495–554, from 00:25:03); "Thank you very much" — 70 lines (555–624; 00:27:17 → 00:32:53); final line spans 00:32:30.870 → 00:32:53.280, ~22 s. Grep-verified; series callback registry and E6 callback both use ×70.
- Other garbles quoted on air: "CIBCD pipeline" (00:20:14); "Federation of Nullabilities" (00:20:18); "the essence of diplomacy" (George's acceptance, 00:22:00–00:22:07 — Greek "diplomatiki" = thesis).
- Two topics pitched: (1) RAG security-requirements tool, origin George's manager at work ("this first issue that I suggest to you has come from my manager", 00:01:58) — the employer name in the transcript is a translation artifact and is deliberately not repeated; the engineer quote at 00:02:51–00:03:07 is verbatim including the self-correction ("a software engineer, a security engineer"); human-in-the-loop line at 00:09:25; "as the president of the department" at 00:00:53. (2) Modern cyber range inspired by Game of Active Directory ("it is personal to me, a small vision", 00:18:59–00:19:03).
- Kill and counter-offer chronology: add-on first floated mid-pitch-one — "a block could be made which would be like a don in the methodology we have created" (00:15:39–00:15:44); range killed at 00:20:53–00:21:02 ("we have seen it again in works... personally it seems to me more interesting the first"); offer returns with the prize at 00:21:33–00:21:57 ("a small group could be made... this could be like a don on the methodology that we have already made... and a publication would come out, that would obviously be your main goal"). "Something should be published" at 00:01:35–00:01:42 — the publish beats sit ~20 minutes apart.
- Greek formal proposal: `notebookLM_knowledge_base/05_thesis_proposal_gr.md` — dated 31-12-2025, student Γεώργιος Γεωργόπουλος, ID ΜΠΚΕΔ24005; models Llama 3 8B / Mistral 7B (local), ChromaDB, LangChain, embeddings all-mpnet-base-v2; dataset 40+ stories (25 OWASP Juice Shop + 15+ synthetic); semantic match cosine > 0.85; deliverables Π1.1–Π5.3 due weeks 4 (lit review Π1.1 + dataset Π1.2), 6 (theory chapter Π2.1), 12, 18, 24. The five numeric targets are not in this filing.
- English companion doc: `notebookLM_knowledge_base/04_initial_thesis_goals.md` — targets table (§7): Recall ≥ 0.75, Precision ≥ 0.70, F1 ≥ 0.72, hallucination ≤ 0.15; RAG Improvement Delta target ≥ 20%; manual-review band cosine 0.70–0.85; sprint load 50–100 user stories × 30–60 min each (Theo's "worst case ~100 hours/sprint" = 100 × 60 min); §4.4 Threat Agent Category Mapping, output "aligned with Capability Vector methodology" (the planted extension).
- Official plan PDF filed 2026-01-03: `1 - Plan/Thesis_Plan_GGeorgopoulos_MPKED24005_3-1-2026.pdf`; implementation scheduled weeks 5–12.
- Theo's unnamed password-reset breach: GitLab CVE-2023-7028 (disclosed January 2024; CVSS 10.0; reset emails deliverable to attacker-supplied addresses; no user interaction) — named on air in episode 2 alongside the dataset.
- Out tease: core system built 2025-12-27 → 2025-12-31 (git init 2025-12-27 13:44; secreqgen git log via scratchpad notes_history.md) — episode 2 territory.
- Timeline context: scratchpad `notes_history.md` (origin and proposal sections).
