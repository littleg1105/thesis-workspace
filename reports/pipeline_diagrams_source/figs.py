"""All figures of the SecReqGen pipeline page. Facts come from the code, read 2026-11-15."""
from dfd import Fig, esc

W = 1160


# ───────────────────────── Level 0 ─────────────────────────
def level0():
    f = Fig("l0", W, 450, "Level 0. SecReqGen as one process, with its inputs, the Ollama server and its outputs.")
    f.ext("eng", 20, 30, 240, 58, "Engineer", ["Runs the CLI or a script"])
    f.store("d2", 20, 118, 260, 46, "D2", "Project docs", [("docs/**/*.md", "mono")])
    f.store("d3", 20, 178, 260, 46, "D3", "User stories", [("user_stories.json · 8 stories", "mono")])
    f.store("d5", 20, 238, 260, 46, "D5", "System context", [("system_context.yaml", "mono")])
    f.store("d4", 20, 298, 260, 46, "D4", "Ground truth", [("ground_truth.json · 3 to 4 each", "mono")])
    f.store("d6", 20, 380, 260, 46, "D6", "Source code", [("repos/<project>/", "mono")])

    f.proc("sys", 500, 130, 220, 214, "0", "SecReqGen", [
        "For each user story:",
        "1. find related project text",
        "2. ask a local LLM for",
        "\u00a0\u00a0\u00a0\u00a0security requirements",
        "3. score them against the",
        "\u00a0\u00a0\u00a0\u00a0expected requirements",
        "",
        ("python -m secreqgen", "monomu"),
        ("scripts/run_*.py", "monomu"),
    ], "exp")

    f.ext("oll", 900, 30, 240, 98, "Ollama server", [
        ("localhost:11434", "mono"), "Generator model", "Agent model (code search)"])
    f.data("req", 900, 166, 240, 60, "Requirements file", ["JSON, YAML, Markdown or CSV"])
    f.store("d7", 900, 262, 240, 70, "D7", "Results", [
        ("multi_run_report.json", "mono"), ("raw_runs/run_NNN.json", "mono")])

    f.arrow([(260, 59), (560, 59), (560, 130)], "commands: ingest, generate, evaluate", lp=(410, 53))
    f.arrow([(280, 141), (500, 141)], "Markdown docs")
    f.arrow([(280, 201), (500, 201)], "user stories")
    f.arrow([(280, 261), (500, 261)], "system context")
    f.arrow([(280, 321), (500, 321)], "expected requirements")
    f.arrow([(540, 344), (540, 392), (280, 392)], "grep patterns", lp=(410, 386), dashed=True)
    f.arrow([(280, 416), (580, 416), (580, 344)], "code lines", lp=(410, 410), dashed=True)
    f.arrow([(640, 130), (640, 62), (900, 62)], "prompt", lp=(770, 56))
    f.arrow([(900, 104), (680, 104), (680, 130)], "reply text (JSON)", lp=(790, 98))
    f.arrow([(720, 196), (900, 196)], "requirements")
    f.arrow([(720, 297), (900, 297)], "scores, statistics")
    return f


# ───────────────────────── Level 1 ─────────────────────────
def level1():
    f = Fig("l1", W, 630, "Level 1. Ingestion fills the vector database. Retrieval reads it. Generation runs "
            "a RAG arm and a zero-shot arm. Evaluation scores both arms against the ground truth.")
    f.store("d2", 20, 44, 170, 50, "D2", "Project docs", [("docs/**/*.md", "mono")])
    f.proc("p1", 290, 30, 220, 84, "1.0", "Ingestion", ["Load, chunk, embed, store.", ("One time for each project", "muted")], "ing")
    f.store("d1", 290, 158, 220, 50, "D1", "Vector DB", [("ChromaDB · data/vectordb", "mono")])
    f.proc("p2", 290, 250, 220, 110, "2.0", "Retrieval", [
        "Find the chunks that are", "nearest to the story.", "Build the context text."], "ret")
    f.store("d6", 20, 272, 170, 62, "D6", "Source code", [("repos/<project>/", "mono")])

    f.store("d3", 560, 44, 164, 50, "D3", "User stories", [("user_stories.json", "mono")])
    f.store("d5", 744, 44, 176, 50, "D5", "System context", [("system_context.yaml", "mono")])
    f.store("d4", 950, 44, 190, 50, "D4", "Ground truth", [("ground_truth.json", "mono")])

    f.proc("p3", 600, 190, 230, 280, "3.0", "Generation", ["One model. Two prompts", "for each story."], "gen")
    f.lane(612, 268, 206, 82, "RAG arm", ["story + system context", "+ retrieved context"], "gen")
    f.lane(612, 366, 206, 82, "Zero-shot arm", ["story + system context", "no retrieved context"], "gen")

    f.proc("p4", 950, 190, 190, 280, "4.0", "Evaluation", [
        "Pair each requirement", "with an expected one.", "Count TP, FP, FN.",
        "Precision, recall, F1", "per story and pooled.", "", "Repeat N runs.",
        "Paired tests on the", "two arms."], "eva")

    f.ext("oll", 600, 540, 230, 64, "Ollama server", ["Local LLMs · port 11434"])
    f.store("d7", 950, 540, 190, 64, "D7", "Results", [
        ("multi_run_report.json", "mono"), ("raw_runs/run_NNN.json", "mono")])
    f.note(20, 470, 300, 106, "Models that run inside the tool", [
        ("all-mpnet-base-v2", "mono"), "Text to vector. Parts 1.0, 2.0, 4.0.",
        ("ms-marco-MiniLM-L-6-v2", "mono"), "Reranker. Part 2.0."], kind="info")

    f.arrow([(190, 69), (290, 69)], "Markdown")
    f.arrow([(400, 114), (400, 158)], "chunks + vectors", lp=(407, 140), anchor="start")
    f.arrow([(400, 208), (400, 250)], "nearest chunks", lp=(407, 233), anchor="start")
    f.arrow([(290, 288), (190, 288)], "grep patterns", dashed=True)
    f.arrow([(190, 322), (290, 322)], "code lines", dashed=True)
    f.arrow([(560, 69), (540, 69), (540, 290), (510, 290)], "story", lp=(534, 140), anchor="end")
    f.arrow([(640, 94), (640, 190)], "story", lp=(647, 150), anchor="start")
    f.arrow([(800, 94), (800, 190)], "system context", lp=(807, 132), anchor="start")
    f.arrow([(1045, 94), (1045, 190)], "expected requirements", lp=(1038, 166), anchor="end")
    f.arrow([(510, 320), (600, 320)], "context")
    f.arrow([(830, 309), (950, 309)], "RAG output")
    f.arrow([(830, 407), (950, 407)], "zero-shot output")
    f.arrow([(690, 470), (690, 540)], "prompt", lp=(683, 510), anchor="end")
    f.arrow([(760, 540), (760, 470)], "reply", lp=(767, 510), anchor="start")
    f.arrow([(400, 360), (400, 572), (600, 572)], "pattern request", lp=(500, 566), dashed=True, both=True)
    f.arrow([(1045, 470), (1045, 540)], "report", lp=(1038, 510), anchor="end")
    return f


def level1_cell():
    f = Fig("l1b", W, 236, "One experiment cell. Six steps run for one model and one project.")
    f.group(20, 34, 1120, 186, "One cell = 1 model × 1 project. The script loops over 4 models × 5 projects.")
    xs = [40, 222, 404, 586, 768, 950]
    steps = [
        ("Check Ollama", ["Model not there:", "skip this cell."]),
        ("Clear and ingest", ["Empty the vector DB.", "Run 1.0 on the docs", "of this project."]),
        ("Build retriever", ["Dense search", "+ reranker", "+ code agent"]),
        ("Load prompts", [("data/winning_prompts/", "mono"), "2 worked examples", "in both arms"]),
        ("Run N times", ["8 stories × 2 arms.", "Parts 2.0, 3.0, 4.0.", "Default N = 10."]),
        ("Write files", [("raw_runs/run_NNN.json", "mono"), ("multi_run_report.json", "mono")]),
    ]
    for i, (x, (title, lines)) in enumerate(zip(xs, steps)):
        f.proc(f"s{i}", x, 66, 160, 104, str(i + 1), title, lines, "exp")
        if i:
            f.arrow([(xs[i - 1] + 160, 118), (x, 118)])
    # loop mark on step 5
    f.raw('<path d="M876,66 C876,42 820,42 820,66" class="ar" marker-end="url(#ah-l1b)"/>', "arrows")
    f.text(884, 56, "N", "tl b", layer="labels")
    f.text(40, 200, "Run one script at a time. Step 2 empties the vector DB that all scripts share.", "tb wn")
    return f


# ───────────────────────── Level 2: Ingestion ─────────────────────────
def ingestion():
    f = Fig("ing", W, 476, "Level 2, ingestion. Load, strip front matter, split into sections, add the "
            "heading path, split large sections, embed, store.")
    f.store("d2", 20, 77, 140, 50, "D2", "Project docs", [("docs/**/*.md", "mono")])
    f.proc("a1", 214, 40, 170, 124, "1.1", "Load", ["Read each .md file", "as UTF-8 text.", "", ("MarkdownLoader", "monomu")], "ing")
    f.proc("a2", 438, 40, 190, 124, "1.2", "Strip front matter", [
        "Remove the YAML block", "between --- and ---", "at the top of the file."], "ing")
    f.proc("a3", 682, 40, 200, 124, "1.3", "Split into sections", [
        "New section at each", "#, ## or ### heading.", "#### and deeper stay", "in the ### parent."], "ing")
    f.proc("a4", 938, 40, 202, 124, "1.4", "Add heading path", [
        "Put the heading path", "before the text:", "", ("Section: A > B > C", "mono")], "ing")
    f.arrow([(160, 102), (214, 102)], "files")
    f.arrow([(384, 102), (438, 102)], "text")
    f.arrow([(628, 102), (682, 102)], "text")
    f.arrow([(882, 102), (938, 102)], "sections")
    f.arrow([(1039, 164), (1039, 208), (110, 208), (110, 252)], "one section at a time", lp=(575, 202))

    f.diamond("dec", 110, 312, 180, 120, ["512 tokens", "or less?"])
    f.proc("a5", 254, 250, 200, 124, "1.5", "Split large section", [
        "Cut at paragraphs,", "then at sentences.", "Repeat the last 50", "tokens in the next chunk."], "ing")
    f.proc("a6", 514, 250, 200, 124, "1.6", "Embed", [
        ("all-mpnet-base-v2", "mono"), "768 numbers per chunk", "Vector length = 1", "32 chunks per batch"], "ing")
    f.proc("a7", 774, 250, 180, 124, "1.7", "Store", ["Upsert by chunk ID.", "ID = hash of", "file path + index"], "ing")
    f.store("d1", 1008, 287, 132, 50, "D1", "Vector DB", [("ChromaDB", "mono")])
    f.arrow([(200, 312), (254, 312)], "no")
    f.arrow([(454, 312), (514, 312)], "chunks")
    f.arrow([(714, 312), (774, 312)], "vectors")
    f.arrow([(954, 312), (1008, 312)], "rows")
    f.arrow([(110, 372), (110, 416), (574, 416), (574, 374)], "yes: the section is one chunk", lp=(342, 410))
    f.raw('<path d="M680,374 V398" class="lead"/>', "arrows")
    f.note(640, 398, 500, 64, "Limit of the embedding model", [
        "It reads only the first 384 word pieces of a chunk.", "The stored text stays complete."])
    return f


def chunk_example():
    f = Fig("chk", W, 350, "Example. One Markdown file becomes three chunks. Front matter is removed. "
            "Level 4 headings stay inside their level 3 parent.")
    B = f.L["boxes"]
    B.append('<rect x="20" y="24" width="400" height="312" rx="3" class="d"/>')
    f.text(34, 46, "auth.md", "monob", layer="boxes")
    lines = [
        "---", "title: Auth settings", "---",
        "# Configuration",
        "## Authentication", "Intro text for this part.",
        "### LDAP", "How LDAP login works.", "#### LDAP_HOST", "Host name of the server.",
        "#### LDAP_PORT", "Port of the server.",
        "### SAML", "How SAML login works.",
    ]
    y0, st = 74, 19

    def ly(i):
        return y0 + (i - 1) * st

    bands = [(1, 3, "bw"), (5, 6, "b1"), (7, 12, "b2"), (13, 14, "b1")]
    for a, b, cls in bands:
        B.append(f'<rect x="28" y="{ly(a)-13}" width="384" height="{ly(b)-ly(a)+19}" class="cb {cls}"/>')
    for i, s in enumerate(lines, 1):
        kind = "monomu" if i <= 4 else "mono"
        if s.startswith("#") and i > 4:
            kind = "monob"
        f.text(40, ly(i), s, kind, layer="boxes")
    # right side
    f.arrow([(420, 93), (516, 93)], "removed")
    f.text(526, 97, "Step 1.2 removes the front matter.", "warn")
    f.arrow([(420, 127), (516, 127)], "no chunk")
    f.text(526, 131, "No text sits directly below this heading.", "muted")

    def chunk(y, h, mid, n, head, rest):
        f.arrow([(420, mid), (516, mid)], f"chunk {n}")
        B.append(f'<rect x="516" y="{y}" width="624" height="{h}" rx="6" class="p p-ing chunkbox"/>')
        f.text(528, y + 21, head, "monob", layer="boxes")
        for k, r in enumerate(rest):
            f.text(528, y + 21 + 16 * (k + 1), r, "monomu", layer="boxes")

    chunk(140, 48, 160, 1, "Section: Configuration > Authentication", ["Intro text for this part."])
    chunk(200, 64, 232, 2, "Section: Configuration > Authentication > LDAP",
          ["How LDAP login works. #### LDAP_HOST Host name of the server.", "#### LDAP_PORT Port of the server."])
    chunk(280, 48, 308, 3, "Section: Configuration > Authentication > SAML", ["How SAML login works."])
    return f


# ───────────────────────── Level 2: Retrieval ─────────────────────────
def retrieval():
    f = Fig("ret", W, 740, "Level 2, retrieval. Build a query from the story, embed it, search the vector "
            "database, filter by similarity, rerank, format. The experiment configuration adds a code search.")
    f.data("us", 20, 56, 150, 98, "User story", ["title", "story", "acceptance criteria"])
    f.proc("b1", 222, 40, 220, 130, "2.1", "Build query", [
        "Look for 30 known words", "in the story (login, token,", "upload …). For each word",
        "found, add up to 3", "security terms."], "ret")
    f.proc("b2", 494, 40, 190, 130, "2.2", "Embed query", [
        ("all-mpnet-base-v2", "mono"), "The same model as 1.6", "768 numbers"], "ret")
    f.proc("b3", 736, 40, 220, 130, "2.3", "Dense search", [
        "Get the 30 nearest chunks", "(5 when no reranker).", "Score each chunk:", "",
        ("similarity = 1 − distance / 2", "mono")], "ret")
    f.store("d1", 1010, 80, 130, 50, "D1", "Vector DB", [("ChromaDB", "mono")])
    f.arrow([(170, 105), (222, 105)], "story")
    f.arrow([(442, 105), (494, 105)], "query")
    f.arrow([(684, 105), (736, 105)], "vector")
    f.arrow([(1010, 105), (956, 105)], "chunks")
    f.arrow([(846, 170), (846, 214), (110, 214), (110, 258)], "candidates with scores", lp=(478, 208))

    f.diamond("dec", 110, 318, 180, 120, ["Score is", "0.4 or more?"])
    f.proc("b4", 252, 256, 220, 124, "2.4", "Rerank", [
        "A cross-encoder reads the", "query and one chunk", "together. Keep the best 5.",
        ("ms-marco-MiniLM-L-6-v2", "mono")], "ret")
    f.proc("b5", 528, 256, 196, 124, "2.5", "Merge", [
        "Order: doc 1, code 1,", "doc 2, code 2 …", "Keep 8 at most."], "ret", dashed=True)
    f.proc("b6", 780, 256, 196, 124, "2.6", "Format context", [
        "One block per chunk:", ("### [1] file > section", "mono"), ("(Relevance: 0.52)", "mono"),
        "Blocks joined by ---"], "ret")
    f.data("ctx", 1024, 284, 116, 68, "Context text", ["goes to 3.1"])
    f.arrow([(200, 318), (252, 318)], "yes")
    f.arrow([(472, 318), (528, 318)], "≤ 5 docs")
    f.arrow([(724, 318), (780, 318)], "≤ 8")
    f.arrow([(976, 318), (1024, 318)], "text")
    f.arrow([(110, 378), (110, 440)], "no chunk passes", lp=(117, 414), anchor="start")
    f.note(20, 440, 340, 136, "Fallback text", [
        "No doc chunk and no code hit? Then the",
        "context is this fixed text (41 characters):",
        ('"No relevant security documentation found."', "mono"),
        "A warning goes to the log.",
        "Before 2026-05-19 the limit was 0.7.",
        "Then no doc chunk passed, in any query."])

    # code lane (experiment only)
    f.data("us2", 400, 500, 112, 62, "User story", [("the same story", "muted")])
    f.proc("c1", 560, 466, 200, 130, "2.5a", "Ask for patterns", [
        "An agent LLM writes", "3 regex patterns for", "the story.", "",
        ('{"patterns": [p1, p2, p3]}', "mono")], "ret", dashed=True)
    f.proc("c2", 810, 466, 210, 130, "2.5b", "Search the code", [
        ("grep -rEnI --max-count=3", "mono"), "Source files only.", "3 lines per pattern.",
        "5 hits at most in total.", "Each hit gets score 0.55."], "ret", dashed=True)
    f.arrow([(512, 531), (560, 531)], "story", dashed=True)
    f.arrow([(760, 531), (810, 531)], "regex", dashed=True)
    f.arrow([(870, 466), (870, 422), (660, 422), (660, 380)], "≤ 5 code hits", lp=(765, 416), dashed=True)
    f.ext("oll", 560, 652, 200, 72, "Ollama: agent model", [
        ("mistral-small3.2:24b", "mono"), ("or qwen3.6 (mistral runs)", "monomu")])
    f.store("d6", 810, 656, 210, 56, "D6", "Source code", [("repos/<project>/", "mono")])
    f.arrow([(630, 596), (630, 652)], "prompt", lp=(623, 628), anchor="end", dashed=True)
    f.arrow([(700, 652), (700, 596)], "JSON", lp=(707, 628), anchor="start", dashed=True)
    f.arrow([(880, 596), (880, 656)], "patterns", lp=(873, 630), anchor="end", dashed=True)
    f.arrow([(950, 656), (950, 596)], "lines", lp=(957, 630), anchor="start", dashed=True)
    return f


def sim_scale():
    f = Fig("sim", W, 128, "Similarity scale from 0 to 1. The limit is 0.4 now. It was 0.7 before the audit. "
            "A relevant chunk typically scores 0.45 to 0.65.")
    x0, x1, y = 80, 1080, 74

    def X(v):
        return x0 + (x1 - x0) * v

    B = f.L["boxes"]
    B.append(f'<rect x="{X(0)}" y="{y-22}" width="{X(0.4)-X(0)}" height="22" class="zone z-drop"/>')
    B.append(f'<rect x="{X(0.4)}" y="{y-22}" width="{X(1)-X(0.4)}" height="22" class="zone z-keep"/>')
    B.append(f'<rect x="{X(0.45)}" y="{y-22}" width="{X(0.65)-X(0.45)}" height="22" class="zone z-typ"/>')
    B.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" class="axis"/>')
    for i in range(11):
        v = i / 10
        B.append(f'<line x1="{X(v)}" y1="{y}" x2="{X(v)}" y2="{y+5}" class="axis"/>')
        f.text(X(v), y + 19, f"{v:.1f}", "tm mu", anchor="middle", layer="boxes")
    f.text(X(0.2), y - 7, "dropped", "tl", anchor="middle", layer="boxes")
    f.text(X(0.55), y - 7, "typical relevant chunk", "tl b", anchor="middle", layer="boxes")
    f.text(X(0.85), y - 7, "kept", "tl", anchor="middle", layer="boxes")
    B.append(f'<line x1="{X(0.4)}" y1="{y-52}" x2="{X(0.4)}" y2="{y+5}" class="lim lim-now"/>')
    f.text(X(0.4) - 7, y - 40, "limit now: 0.4", "tb b", anchor="end", layer="boxes")
    B.append(f'<line x1="{X(0.7)}" y1="{y-52}" x2="{X(0.7)}" y2="{y+5}" class="lim lim-old"/>')
    f.text(X(0.7) + 7, y - 40, "limit before 2026-05-19: 0.7", "tb wn", layer="boxes")
    f.text(x0, y + 44, "similarity (cosine)", "tl", layer="boxes")
    return f


# ───────────────────────── Level 2: Generation ─────────────────────────
def prompts():
    f = Fig("prm", W, 246, "The two prompts side by side. Only the retrieved context block and the task "
            "block differ between the arms.")
    cols = {  # name: (x, w)
        "sys": (150, 130), "ex": (300, 140), "sc": (450, 140), "rc": (600, 150),
        "us": (760, 130), "task": (900, 140), "sch": (1050, 90),
    }
    B = f.L["boxes"]
    # brackets
    B.append('<path d="M150,58 V50 H280 V58" class="brk"/>')
    f.text(215, 42, "system prompt", "tl", anchor="middle", layer="boxes")
    B.append('<path d="M300,58 V50 H1140 V58" class="brk"/>')
    f.text(720, 42, "user prompt (one text, top to bottom in this order)", "tl", anchor="middle", layer="boxes")

    def blk(col, y, title, subs, hi=False, empty=False):
        x, w = cols[col]
        cls = "blk blk-empty" if empty else ("blk blk-hi" if hi else "blk")
        B.append(f'<rect x="{x}" y="{y}" width="{w}" height="62" rx="5" class="{cls}"/>')
        if empty:
            f.text(x + w / 2, y + 36, title, "tb mu", anchor="middle", layer="boxes")
            return
        f.text(x + 9, y + 22, title, "tb b", layer="boxes")
        for i, s in enumerate(subs):
            f.text(x + 9, y + 38 + i * 14, s, "tl", layer="boxes")

    rows = {"zs": 70, "rag": 164}
    f.text(20, 98, "Zero-shot", "tt", layer="boxes")
    f.text(20, 114, "arm", "tt", layer="boxes")
    f.text(20, 200, "RAG arm", "tt", layer="boxes")
    for key, y in rows.items():
        blk("sys", y, "System prompt", ["role + 6 rules"])
        blk("ex", y, "2 worked examples", ["format and depth"])
        blk("sc", y, "System context", ["YAML text of the", "project"])
        blk("us", y, "User story", ["text + criteria"])
        blk("sch", y, "Schema", ["10 JSON", "fields"])
    blk("rc", rows["zs"], "none", [], empty=True)
    blk("rc", rows["rag"], "Retrieved context", ["text from step 2.6"], hi=True)
    blk("task", rows["zs"], "Task", ["4 general points"])
    blk("task", rows["rag"], "Task", ["use the docs first:", "5 rules, 3 samples"], hi=True)
    for col, (x, w) in cols.items():
        diff = col in ("rc", "task")
        f.text(x + w / 2, 153, "≠" if diff else "=", "eqd" if diff else "eq", anchor="middle", layer="boxes")
    return f


def generation():
    f = Fig("gen", W, 490, "Level 2, generation. Build the prompts, call the model, extract JSON, retry on "
            "bad JSON, parse each requirement.")
    f.data("in", 20, 46, 160, 118, "Inputs", ["User story", "System context", "Context text", ("(RAG arm only)", "muted")])
    f.proc("g1", 232, 40, 200, 130, "3.1", "Build prompts", [
        "Fill the $placeholders", "in the template files.", "", ("prompts_dir/*.txt", "mono"),
        ("No file: built-in text", "muted")], "gen")
    f.proc("g2", 484, 40, 210, 130, "3.2", "Call the model", [
        ("POST /api/generate", "mono"), "temperature 0.1", "max 4096 output tokens",
        "JSON mode on, thinking off"], "gen")
    f.ext("oll", 790, 60, 190, 90, "Ollama server", ["The generator model", ("one of the 4 locked models", "muted")])
    f.arrow([(180, 105), (232, 105)])
    f.arrow([(432, 105), (484, 105)], "prompts")
    f.arrow([(694, 85), (790, 85)], "2 prompts")
    f.arrow([(790, 125), (694, 125)], "reply text")

    f.proc("g3", 232, 250, 210, 130, "3.3", "Extract JSON", [
        "Try in this order:", "1. a fenced ``` block", "2. first { to last }", "3. the whole text"], "gen")
    f.arrow([(520, 170), (520, 212), (337, 212), (337, 250)], "reply text", lp=(428, 206))
    f.diamond("dec", 600, 315, 170, 116, ["Valid", "JSON?"])
    f.arrow([(442, 315), (515, 315)])
    f.arrow([(600, 257), (600, 170)], "no: wait 1 s, then 2 s, ask again", lp=(607, 226), anchor="start")
    f.arrow([(685, 315), (735, 315)], "yes")
    f.proc("g4", 735, 250, 215, 130, "3.4", "Parse requirements", [
        "Read each requirement.", "ASVS category: name,", "V-number or keyword. Else V1.",
        "Unknown priority: medium.", "Bad item: skip + warning."], "gen")
    f.arrow([(950, 315), (1000, 315)])
    f.data("out", 1000, 258, 140, 114, "GenerationResult", [
        ("requirements", "mono"), ("model_used", "mono"), ("rag_enabled", "mono"), ("retrieval_context", "mono")])
    f.arrow([(600, 373), (600, 410)], "no, after 3 tries", lp=(607, 396), anchor="start")
    f.note(440, 410, 320, 66, "GenerationError", [
        "The run logs the error. This story has no", "output for this arm. A timeout ends here too."])
    return f


# ───────────────────────── Level 2: Evaluation ─────────────────────────
def eval_run():
    f = Fig("ev1", W, 250, "Level 2, evaluation of one run. Generate both arms, match each story against "
            "the ground truth, count and score.")
    f.store("d3", 20, 52, 160, 50, "D3", "User stories", [("user_stories.json", "mono")])
    f.store("d4", 20, 132, 160, 50, "D4", "Ground truth", [("ground_truth.json", "mono")])
    f.proc("e1", 236, 40, 200, 150, "4.1", "Generate both arms", [
        "All stories, zero-shot.", "Then all stories, RAG.", "Uses parts 2.0 and 3.0.",
        "A failed story is logged", "and skipped.", ("BaselineRunner", "monomu")], "eva")
    f.proc("e2", 516, 40, 210, 150, "4.2", "Match per story", [
        "Text = title + description.", "Embed both sides", "(all-mpnet-base-v2).",
        "Pair each requirement with", "one expected requirement.", ("SemanticMatcher", "monomu")], "eva")
    f.proc("e3", 786, 40, 200, 150, "4.3", "Count and score", [
        "TP, FP, FN per story.", "Precision, recall, F1.", "The same, pooled over",
        "all stories.", "Flag: RAG ≥ 1.2 × zero-shot", ("MetricsCalculator", "monomu")], "eva")
    f.data("res", 1040, 70, 100, 90, "Run result", ["per story", "and pooled"])
    f.arrow([(180, 77), (236, 77)], "stories")
    f.arrow([(436, 115), (516, 115)], "requirements")
    f.arrow([(726, 115), (786, 115)], "pairs")
    f.arrow([(986, 115), (1040, 115)], "scores")
    f.arrow([(100, 182), (100, 222), (621, 222), (621, 190)], "expected requirements", lp=(360, 216))
    return f


def match_example():
    f = Fig("mx", W, 400, "Example of matching for one story. Four generated requirements, three expected "
            "requirements. Result: 2 true positives, 1 partial, 1 false positive, recall 1.00.")
    B = f.L["boxes"]
    f.text(20, 30, "Example for one story (invented scores)", "tt", layer="boxes")
    cx = [150, 240, 330]
    f.text(240, 52, "expected requirements", "tl", anchor="middle", layer="boxes")
    for j, x in enumerate(cx):
        f.text(x, 70, f"T{j+1}", "tm b", anchor="middle", layer="boxes")
    f.text(20, 70, "generated", "tl", layer="boxes")
    M = [[0.91, 0.62, 0.40], [0.88, 0.74, 0.51], [0.55, 0.60, 0.48], [0.30, 0.35, 0.86]]
    pick = [(0, "match"), (1, "part"), (2, "none"), (2, "match")]
    used_before = [set(), {0}, {0, 1}, {0, 1}]
    out = [
        ("match → TP", "T1 is the best free item"),
        ("partial → in no count", "T1 is used. Best free: T2"),
        ("no match → FP", "Only T3 is free: 0.48"),
        ("match → TP", "T3 is free"),
    ]
    late = []
    for i in range(4):
        y = 78 + i * 40
        f.text(84, y + 25, f"G{i+1}", "tm b", anchor="end", layer="boxes")
        for j in range(3):
            x = cx[j] - 45
            cls = "cell"
            if j == pick[i][0]:
                cls += f" c-{pick[i][1]}"
            elif j in used_before[i]:
                cls += " c-used"
            (late if j == pick[i][0] else B).append(f'<rect x="{x}" y="{y}" width="90" height="40" class="{cls}"/>')
            tcls = "tm b" if j == pick[i][0] else ("tm mu" if j in used_before[i] else "tm")
            f.text(cx[j], y + 25, f"{M[i][j]:.2f}", tcls, anchor="middle", layer="labels")
            if j in used_before[i] and j != pick[i][0]:
                B.append(f'<line x1="{cx[j]-17}" y1="{y+21}" x2="{cx[j]+17}" y2="{y+21}" class="strike"/>')
        f.text(392, y + 19, out[i][0], "tb b", layer="boxes")
        f.text(392, y + 34, out[i][1], "tl", layer="boxes")
    B.extend(late)
    f.text(20, 268, "The matcher takes G1 first, then G2, G3, G4.", "muted", layer="boxes")
    f.text(20, 284, "Each expected requirement can be used one time.", "muted", layer="boxes")
    f.text(20, 318, "Counts for the example", "tt", layer="boxes")
    counts = [("TP", "2", "G1, G4"), ("FP", "1", "G3"), ("partial", "1", "G2 uses T2"),
              ("FN", "0", "3 expected − 3 used")]
    for k, (a, b, c) in enumerate(counts):
        x = 20 + k * 135
        B.append(f'<rect x="{x}" y="330" width="125" height="50" rx="5" class="blk"/>')
        f.text(x + 10, 351, f"{a} = {b}", "tm b", layer="boxes")
        f.text(x + 10, 368, c, "tl", layer="boxes")

    # scale
    f.text(600, 30, "How a score becomes a label", "tt", layer="boxes")
    x0, x1 = 600, 1120

    def X(v):
        return x0 + (x1 - x0) * v

    B.append(f'<rect x="{X(0)}" y="52" width="{X(0.7)-X(0)}" height="30" class="zone c-none"/>')
    B.append(f'<rect x="{X(0.7)}" y="52" width="{X(0.85)-X(0.7)}" height="30" class="zone c-part"/>')
    B.append(f'<rect x="{X(0.85)}" y="52" width="{X(1)-X(0.85)}" height="30" class="zone c-match"/>')
    f.text(X(0.35), 71, "no match", "tb b", anchor="middle", layer="boxes")
    f.text(X(0.775), 71, "partial", "tb b", anchor="middle", layer="boxes")
    f.text(X(0.925), 71, "match", "tb b", anchor="middle", layer="boxes")
    B.append(f'<line x1="{x0}" y1="82" x2="{x1}" y2="82" class="axis"/>')
    for v, lab in [(0, "0"), (0.7, "0.70"), (0.85, "0.85"), (1, "1.0")]:
        B.append(f'<line x1="{X(v)}" y1="82" x2="{X(v)}" y2="88" class="axis"/>')
        f.text(X(v), 101, lab, "tm mu", anchor="middle", layer="boxes")
    f.text(X(0.35), 124, "counts as FP", "tl", anchor="middle", layer="boxes")
    f.text(X(0.775), 124, "not counted", "tl", anchor="middle", layer="boxes")
    f.text(X(0.925), 124, "counts as TP", "tl", anchor="middle", layer="boxes")

    f.text(600, 170, "Scores for the example", "tt", layer="boxes")
    rows = [
        ("precision", "TP / (TP + FP)", "2 / 3", "0.67"),
        ("recall", "TP / (TP + FN)", "2 / 2", "1.00"),
        ("F1", "2 · P · R / (P + R)", "", "0.80"),
        ("hallucination rate", "FP / generated", "1 / 4", "0.25"),
    ]
    for k, (a, b, c, d) in enumerate(rows):
        y = 196 + k * 24
        B.append(f'<line x1="600" y1="{y+8}" x2="1120" y2="{y+8}" class="rule"/>')
        f.text(600, y, a, "tb b", layer="boxes")
        f.text(760, y, b, "tm", layer="boxes")
        f.text(960, y, c, "tm mu", layer="boxes")
        f.text(1120, y, d, "tm b", anchor="end", layer="boxes")
    f.note(600, 304, 520, 76, "Why recall is 1.00 here", [
        "The partial pair uses T2. T2 is then not a false negative.",
        "G2 itself is in no count: not TP and not FP.",
        "FN = expected items that no match and no partial used."], kind="info")
    return f


def eval_stats():
    f = Fig("ev2", W, 320, "Level 2, evaluation over N runs. Results are paired by story and by run, then "
            "tested with Wilcoxon, a paired t-test, Shapiro-Wilk and Cohen's d_z.")
    f.proc("r1", 20, 100, 184, 124, "4.4", "Repeat N runs", [
        "Run 4.1 to 4.3 N times,", "one after the other.", "Same stories each time.",
        ("run_multi_evaluation", "monomu")], "eva")
    f.proc("r2", 320, 30, 240, 120, "4.5", "Pair by story (main)", [
        "For each story: mean score", "over the N runs, per arm.", "8 stories give 8 pairs.",
        "For F1, recall, precision."], "eva")
    f.proc("r3", 320, 180, 240, 120, "4.6", "Pair by run (check)", [
        "For each run: pooled F1", "per arm.", "N runs give N pairs."], "eva")
    f.proc("r4", 640, 60, 240, 190, "4.7", "Paired tests", [
        "Wilcoxon signed-rank", ("the main test", "muted"),
        "Paired t-test", ("a second check", "muted"),
        "Shapiro-Wilk", ("are the differences normal?", "muted"),
        "Cohen's d_z", ("mean(diff) / std(diff)", "monomu")], "eva")
    f.store("d7", 950, 120, 190, 70, "D7", "Results", [
        ("multi_run_report.json", "mono"), ("raw_runs/run_NNN.json", "mono")])
    f.arrow([(204, 162), (274, 162), (274, 90), (320, 90)], "N results", lp=(239, 153))
    f.arrow([(274, 162), (274, 240), (320, 240)])
    f.arrow([(560, 110), (640, 110)], "8 pairs")
    f.arrow([(560, 220), (640, 220)], "N pairs")
    f.arrow([(880, 155), (950, 155)], "report")
    f.text(640, 276, "Size label for d_z: under 0.2 negligible, under 0.5 small,", "tl", layer="boxes")
    f.text(640, 292, "under 0.8 medium, 0.8 or more large.", "tl", layer="boxes")
    return f


ALL = [level0, level1, level1_cell, ingestion, chunk_example, retrieval, sim_scale,
       prompts, generation, eval_run, match_example, eval_stats]
