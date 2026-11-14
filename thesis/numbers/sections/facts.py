"""Section module: facts and counts that the thesis text cites (keys fact.*).

build() returns dict KEY -> entry. It reads files (and runs read-only
`git log`), prints nothing, runs no test and no model. The unit tests ran once
and their logs are in thesis/evidence/; this module only parses the logs.
Status of each entry: "fact".
"""

from __future__ import annotations

import glob
import json
import os
import re
import statistics
import subprocess
from datetime import datetime, timedelta, timezone

THESIS = "/Users/georgeg/Documents/Uni Docs/Thesis"
CASES = THESIS + "/coded_project/real_test_cases"
SEC = THESIS + "/coded_project/secreqgen"
S2 = CASES + "/study2"
PROJECTS5 = ["mastodon", "keycloak", "bitwarden", "gitlab", "mattermost"]
S2_PROJECTS = ["mastodon", "keycloak", "bitwarden"]
S2_MODELS = ["gemma4_26b", "qwen3_8_27b"]
MAY_SLUGS = ["qwen3_30b-a3b-instruct-2507-q4_K_M", "qwen3_6_latest", "gemma4_26b", "mistral-small3_2_24b"]
EXPERIMENT_COMMIT = "41c56d0"  # code repository: "Study 2 complete", the code of the experiments


def _rel(p):
    return p.replace(THESIS + "/", "")


def _lines(path):
    with open(path, encoding="utf-8") as f:
        return f.read().split("\n")


def _find(path, pattern, nth=0):
    """Return (line number, regex match) of the nth line that matches."""
    k = 0
    for i, ln in enumerate(_lines(path), 1):
        m = re.search(pattern, ln)
        if m:
            if k == nth:
                return i, m
            k += 1
    raise LookupError(f"{pattern!r} not found in {path}")


def _key(s):
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def build():
    out = {}

    def add(key, value, unit, display, definition, source):
        out[key] = {"value": value, "unit": unit, "display": display,
                    "definition": definition, "source": source, "status": "fact"}

    def cnt(key, v, definition, source):
        add(key, v, "count", f"{v:,}" if v >= 1000 else str(v), definition, source)  # 1,278, as in the text of the thesis

    def txt(key, v, definition, source):
        add(key, v, "text", str(v), definition, source)

    # ---- retriever fallback and thresholds ---------------------------------
    rp = SEC + "/src/secreqgen/retrieval/retriever.py"
    ln, m = _find(rp, r'return "(No relevant security documentation found\.)"')
    fb = m.group(1)
    txt("fact.retriever.fallback_string", fb, "The string that the retriever returns when no chunk passes the threshold.",
        f"{_rel(rp)} line {ln}")
    add("fact.retriever.fallback_length", len(fb), "characters", str(len(fb)),
        "Length in characters of the fallback string (len() in Python).", f"{_rel(rp)} line {ln}, length computed by code")

    cp = SEC + "/src/secreqgen/config.py"
    ln, m = _find(cp, r"similarity_threshold: float = ([0-9.]+)")
    add("fact.threshold.locked", float(m.group(1)), "fraction", m.group(1),
        "The locked retrieval similarity threshold (RetrievalConfig default).", f"{_rel(cp)} line {ln}")
    hp = SEC + "/docs/HANDOFF.md"
    ln2, m2 = _find(hp, r"Similarity threshold: `([0-9.]+)`")
    add("fact.threshold.locked_handoff", float(m2.group(1)), "fraction", m2.group(1),
        "The locked retrieval similarity threshold as written in the configuration locks of HANDOFF.md.", f"{_rel(hp)} line {ln2}")
    ln3, m3 = _find(hp, r"`similarity_threshold = ([0-9.]+)` in")
    add("fact.threshold.old", float(m3.group(1)), "fraction", m3.group(1),
        "The old threshold that caused the audit bug of 19 May 2026: no all-mpnet-base-v2 cosine score reached it on this corpus.",
        f"{_rel(hp)} line {ln3}; also {_rel(SEC)}/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md")
    ln4, m4 = _find(rp, r"similarity_threshold: float = ([0-9.]+),")
    add("fact.threshold.retriever_class_default", float(m4.group(1)), "fraction", m4.group(1),
        "The default of the SimpleRetriever constructor argument in the code as it is now. It was set to the locked value on "
        "14 November 2026, after all experiments.",
        f"{_rel(rp)} line {ln4}")
    # The same default in the code of the experiments: the commit 'Study 2 complete' of the code repository.
    old_code = subprocess.run(["git", "-C", SEC, "show", EXPERIMENT_COMMIT + ":src/secreqgen/retrieval/retriever.py"],
                              capture_output=True, text=True, check=True).stdout
    m5 = re.search(r"similarity_threshold: float = ([0-9.]+),", old_code)
    add("fact.threshold.retriever_class_default_at_experiments", float(m5.group(1)), "fraction", m5.group(1),
        "The default of the SimpleRetriever constructor argument in the code of the experiments (commit " + EXPERIMENT_COMMIT
        + " of the code repository). It was the old value. The experiment scripts passed the locked value, so no result used this default.",
        f"git show {EXPERIMENT_COMMIT}:src/secreqgen/retrieval/retriever.py in {_rel(SEC)}")

    # ---- audit: pre-audit queries that returned the fallback -----------------
    ap = SEC + "/docs/RAG_RETRIEVAL_AUDIT_2026-05-19.md"
    ln, m = _find(ap, r"All ([0-9,]+) RAG queries")
    documented = int(m.group(1).replace(",", ""))
    cnt("fact.audit.queries_documented", documented,
        "Number of pre-audit RAG queries that the audit document says returned the fallback string.",
        f"{_rel(ap)} line {ln} (also lines 71 and 276)")
    total = fb_n = cells = 0
    for model in ("gemma4", "mistral_small_32", "qwen3", "qwen36"):
        for proj in ("bitwarden", "keycloak", "mastodon", "mattermost"):
            fs = sorted(glob.glob(f"{CASES}/{proj}/results_compare_runs_{model}_n10/run_comparison_*/raw_runs/run_*.json"))
            if fs:
                cells += 1
            for f in fs:
                for s in json.load(open(f))["per_story_results"]:
                    rr = s.get("rag_result")
                    if rr is None:
                        continue
                    total += 1
                    if rr.get("retrieval_context") == fb:
                        fb_n += 1
    src = (f"recount by code: {_rel(CASES)}/<project>/results_compare_runs_<model>_n10/run_comparison_*/raw_runs/run_*.json, "
           "projects bitwarden, keycloak, mastodon, mattermost; models gemma4, mistral_small_32, qwen3, qwen36; "
           "each story-run with a rag_result; exact match of retrieval_context with the fallback string")
    cnt("fact.audit.cells_recounted", cells, "Number of pre-audit cells (model by project) with raw runs, recounted.", src)
    cnt("fact.audit.queries_recounted", total, "Number of pre-audit RAG story-runs found in the raw run files of the 16 pre-audit cells.", src)
    cnt("fact.audit.fallback_recounted", fb_n, "Number of those story-runs whose retrieved context is exactly the fallback string.", src)
    agree = (documented == total == fb_n)
    txt("fact.audit.recount_agrees", "yes" if agree else f"no: documented {documented}, recounted {total}, fallback {fb_n}",
        "Whether the documented count, the recounted number of RAG story-runs and the recounted number of fallback contexts are equal.", src)

    # ---- May data ------------------------------------------------------------
    n_st = {}
    for p in PROJECTS5:
        u = json.load(open(f"{CASES}/{p}/user_stories.json"))["user_stories"]
        g = json.load(open(f"{CASES}/{p}/ground_truth.json"))["ground_truth"]
        n_st[p] = len(u)
        reqs = [len(x["requirements"]) for x in g]
        cnt(f"fact.may.{p}.n_stories", len(u), f"Number of user stories of the May project {p}.", f"{_rel(CASES)}/{p}/user_stories.json, counted by code")
        cnt(f"fact.may.{p}.n_ground_truth", sum(reqs), f"Number of ground-truth requirements of the May project {p}.",
            f"{_rel(CASES)}/{p}/ground_truth.json, summed over the stories by code")
        cnt(f"fact.may.{p}.n_ground_truth_stories", len(g), f"Number of stories that have a ground truth in the May project {p}.",
            f"{_rel(CASES)}/{p}/ground_truth.json")
        add(f"fact.may.{p}.ground_truth_per_story_min", min(reqs), "count", str(min(reqs)),
            f"Smallest number of ground-truth requirements of one story in {p}.", f"{_rel(CASES)}/{p}/ground_truth.json")
        add(f"fact.may.{p}.ground_truth_per_story_max", max(reqs), "count", str(max(reqs)),
            f"Largest number of ground-truth requirements of one story in {p}.", f"{_rel(CASES)}/{p}/ground_truth.json")
    cnt("fact.may.n_projects", len(PROJECTS5), "Number of projects of the May matrix.", "list of projects in the lab notebook and in HANDOFF.md; the five folders exist under real_test_cases")
    cnt("fact.may.n_stories", sum(n_st.values()), "Total number of May stories (sum over the five projects).", "sum of the five fact.may.<project>.n_stories")
    gt_total = sum(out[f"fact.may.{p}.n_ground_truth"]["value"] for p in PROJECTS5)
    cnt("fact.may.n_ground_truth", gt_total, "Total number of ground-truth requirements of the May projects.", "sum of the five fact.may.<project>.n_ground_truth")
    mp = THESIS + "/MASTER_PLAN_2026-11-14.md"
    ln, _ = _find(mp, r"ground truth for the 40 May stories was written by AI")
    txt("fact.may.ground_truth_author", "The ground truth of the 40 May stories was written by AI.",
        "Who wrote the ground truth of the May stories.",
        f"statement of the author, 14 November 2026; recorded in {_rel(mp)} line {ln}")

    # ---- Study 2 data --------------------------------------------------------
    gtot = {"identifiers": 0, "generic_terms": 0, "facts": 0, "stories": 0}
    mdates, rdates = [], []
    for p in S2_PROJECTS:
        sp = f"{S2}/{p}/stories.json"
        sj = json.load(open(sp))
        ptot = {"identifiers": 0, "generic_terms": 0, "facts": 0}
        for st in sj["stories"]:
            fs = st["fact_sheet"]
            sk = f"fact.study2.{p}.{_key(st['id'])}"
            for fld, nm in (("identifiers", "identifiers"), ("generic_terms", "generic terms"), ("facts", "facts")):
                n = len(fs[fld])
                ptot[fld] += n
                cnt(f"{sk}.n_{fld}", n, f"Number of {nm} on the fact sheet of story {st['id']}.", f"{_rel(sp)}, field stories[].fact_sheet.{fld}, counted by code")
        n_s = len(sj["stories"])
        gtot["stories"] += n_s
        cnt(f"fact.study2.{p}.n_stories", n_s, f"Number of Study 2 stories of {p}.", f"{_rel(sp)}")
        for fld, nm in (("identifiers", "identifiers"), ("generic_terms", "generic terms"), ("facts", "facts")):
            gtot[fld] += ptot[fld]
            cnt(f"fact.study2.{p}.n_{fld}", ptot[fld], f"Number of {nm} on the fact sheets of the {n_s} Study 2 stories of {p}.", f"{_rel(sp)}, summed by code")
        # documentation folder
        dd = f"{CASES}/{sj['docs_dir']}"
        files = sorted(os.path.join(a, f) for a, _, fs_ in os.walk(dd) for f in fs_)
        md = [f for f in files if f.endswith(".md")]
        ds = f"{_rel(sp)} field docs_dir = {sj['docs_dir']}; files walked recursively under {_rel(dd)}"
        cnt(f"fact.study2.{p}.docs_files", len(files), f"Number of files (all types) in the documentation folder of {p}.", ds)
        add(f"fact.study2.{p}.docs_bytes", sum(os.path.getsize(f) for f in files), "count", f"{sum(os.path.getsize(f) for f in files):,}",
            f"Total size in bytes of all files in the documentation folder of {p}.", ds)
        cnt(f"fact.study2.{p}.docs_md_files", len(md), f"Number of .md files in the documentation folder of {p}. The retrieval index uses Markdown files.", ds)
        add(f"fact.study2.{p}.docs_md_bytes", sum(os.path.getsize(f) for f in md), "count", f"{sum(os.path.getsize(f) for f in md):,}",
            f"Total size in bytes of the .md files in the documentation folder of {p}.", ds)
        for mdl in S2_MODELS:
            mf = f"{S2}/{p}/results/{mdl}/manifest.json"
            mj = json.load(open(mf))
            mdates.append(mj["started_at"])
            for ln_ in open(f"{S2}/{p}/results/{mdl}/records.jsonl"):
                ln_ = ln_.strip()
                if ln_:
                    rdates.append(json.loads(ln_)["ts"])
        mq = json.load(open(f"{S2}/{p}/results/qwen3_8_27b/manifest.json"))
        cnt(f"fact.study2.{p}.corpus_est_tokens", mq["corpus_est_tokens"],
            f"Estimated number of tokens of the whole documentation corpus of {p} (arm D context).",
            f"{_rel(S2)}/{p}/results/qwen3_8_27b/manifest.json, field corpus_est_tokens")
    cnt("fact.study2.n_stories", gtot["stories"], "Number of Study 2 stories (3 projects).", "sum of the three fact.study2.<project>.n_stories")
    cnt("fact.study2.n_projects", len(S2_PROJECTS), "Number of Study 2 projects.", "the three folders under study2 with a stories.json")
    for fld, nm in (("identifiers", "identifiers"), ("generic_terms", "generic terms"), ("facts", "facts")):
        cnt(f"fact.study2.n_{fld}", gtot[fld], f"Total number of {nm} on the fact sheets of all Study 2 stories.", "sum over the 15 stories of stories.json, by code")

    # ---- registration timing -------------------------------------------------
    gl = subprocess.run(["git", "-C", SEC, "log", "--reverse", "-S## §14 — Study 2 pre-registration", "--format=%H|%aI|%s",
                         "--", "docs/RAG_ABLATION_LAB_NOTEBOOK.md"], capture_output=True, text=True, check=True).stdout.strip().split("\n")[0]
    h, t, subj = gl.split("|", 2)
    ct = datetime.fromisoformat(t)
    gsrc = f"git -C {_rel(SEC)} log --reverse -S'## §14 — Study 2 pre-registration' -- docs/RAG_ABLATION_LAB_NOTEBOOK.md (first hit)"
    txt("fact.registration.commit_hash", h, "Hash of the secreqgen commit that added section 14 (the registration of Study 2) to the lab notebook.", gsrc)
    txt("fact.registration.commit_time", t, "Author time of that commit, with the UTC offset.", gsrc)
    txt("fact.registration.commit_subject", subj, "Subject line of that commit.", gsrc)
    local = timezone(ct.utcoffset())
    first_rec = datetime.fromisoformat(min(rdates)).replace(tzinfo=local)
    first_man = datetime.fromisoformat(min(mdates)).replace(tzinfo=local)
    rs = (f"{_rel(S2)}/<project>/results/<model>/records.jsonl field ts (minimum over all 6 files), "
          f"and manifest.json field started_at; the times have no UTC offset, so the offset of the commit ({t[-6:]}) is assumed")
    txt("fact.registration.first_record_time", min(rdates), "Time stamp of the first Study 2 record (the earliest ts over all records.jsonl files).", rs)
    txt("fact.registration.first_manifest_start", min(mdates), "Earliest started_at over the six Study 2 manifests.", rs)
    for nm, tt in (("first_record", first_rec), ("first_manifest", first_man)):
        mins = (tt - ct) / timedelta(minutes=1)
        add(f"fact.registration.minutes_commit_to_{nm}", round(mins, 1), "count", f"{mins:.0f} minutes",
            f"Minutes from the commit of section 14 to the {nm.replace('_', ' ')} of Study 2. A positive value means the registration came first.",
            rs + "; difference computed by code")

    # ---- tests (parse the saved logs) ----------------------------------------
    def parse(path):
        last = [x for x in _lines(path) if re.search(r"\d+ (passed|failed|error)", x)]
        d = {"passed": 0, "failed": 0, "skipped": 0, "deselected": 0, "error": 0}
        if last:
            for n, w in re.findall(r"(\d+) (passed|failed|skipped|deselected|errors?)\b", last[-1]):
                d["error" if w.startswith("error") else w] = int(n)
        return d, (len(_lines(path)) if last else 0)
    t1 = THESIS + "/thesis/evidence/T1_T2_unit_tests_2026-11-14.log"
    t2 = THESIS + "/thesis/evidence/T2_cli_tests_2026-11-14.log"
    d1, _ = parse(t1)
    d2, _ = parse(t2)
    c1 = "pytest tests/unit -m 'not slow' -q, one run on 14 November 2026; saved log parsed by code: " + _rel(t1)
    c2 = "pytest tests/unit/test_cli.py -m 'not slow' -q, one run on 14 November 2026; saved log parsed by code: " + _rel(t2)
    for k, nm in (("passed", "passed"), ("failed", "failed"), ("skipped", "skipped"), ("deselected", "deselected by the marker 'not slow'"), ("error", "with a collection or setup error")):
        cnt(f"fact.tests.unit.{k}", d1[k], f"Number of fast unit tests {nm} in the full run of tests/unit.", c1)
        cnt(f"fact.tests.cli.{k}", d2[k], f"Number of tests {nm} in tests/unit/test_cli.py alone.", c2)

    # ---- literature ----------------------------------------------------------
    lp = THESIS + "/final_week/reports/_sealed/literature_sources.json"
    lj = json.load(open(lp))
    ls = f"{_rel(lp)}, counted by code"
    tot = 0
    ids = set()
    verd = {}
    for a in lj["angles"]:
        n = len(a["sources"])
        tot += n
        for s in a["sources"]:
            ids.add((s.get("identifier") or s.get("title") or "").strip().lower())
        for v in a.get("verification", []):
            verd[v["verdict"]] = verd.get(v["verdict"], 0) + 1
        cnt(f"fact.literature.angle.{_key(a['angle'])}", n, f"Number of sources of the literature angle '{a['angle']}'.", ls)
    cnt("fact.literature.n_sources", tot, "Number of sources in the literature file, summed over the angles (a source in two angles counts twice).", ls)
    cnt("fact.literature.n_unique_sources", len(ids), "Number of distinct sources by identifier (or title when no identifier).", ls)
    cnt("fact.literature.n_angles", len(lj["angles"]), "Number of literature angles.", ls)
    for v in sorted(verd):
        cnt(f"fact.literature.verdict.{_key(v)}", verd[v], f"Number of source checks with the verdict '{v}' (second model opened each source).", ls)

    # ---- locked parameters (text facts) --------------------------------------
    may_models = []
    for slug in MAY_SLUGS:
        for p in PROJECTS5:
            fs = sorted(glob.glob(f"{CASES}/{p}/results_compare_runs_winning_{slug}_n10/run_comparison_*/multi_run_report.json"))
            if fs:
                c = json.load(open(fs[-1]))["config"]
                if c["model"] not in may_models:
                    may_models.append(c["model"])
                break
    txt("fact.params.may_models", ", ".join(may_models), "Generator models of the May matrix.",
        "config.model in the newest multi_run_report.json of each winning folder; the same list is in HANDOFF.md, Configuration locks")
    s2m = []
    for mdl in S2_MODELS:
        s2m.append(json.load(open(f"{S2}/mastodon/results/{mdl}/manifest.json"))["model"])
    txt("fact.params.study2_models", ", ".join(sorted(s2m)), "Generator models of Study 2.", f"{_rel(S2)}/<project>/results/<model_slug>/manifest.json, field model")
    mc = json.load(open(f"{S2}/mastodon/results/gemma4_26b/manifest.json"))["config"]
    ms = f"{_rel(S2)}/mastodon/results/gemma4_26b/manifest.json, field config (the same in the six manifests)"
    txt("fact.params.embedding_model", mc["embedding_model"], "Embedding model of the retrieval index.", ms + "; HANDOFF.md Configuration locks writes sentence-transformers/all-mpnet-base-v2")
    txt("fact.params.reranker", mc["reranker"], "Cross-encoder reranker.", ms)
    add("fact.params.retrieval_threshold", mc["similarity_threshold"], "fraction", str(mc["similarity_threshold"]),
        "Similarity threshold of the retrieval, as run in Study 2.", ms)
    txt("fact.params.top_k_and_candidates", f"top_k {mc['top_k']}, rerank candidates {mc['rerank_candidates']}",
        "Passages given to the model and candidates that the reranker scored.", ms)
    rep = sorted(glob.glob(f"{CASES}/mastodon/results_compare_runs_winning_gemma4_26b_n10/run_comparison_*/multi_run_report.json"))[-1]
    rc = json.load(open(rep))["config"]
    rs_ = f"{_rel(rep)}, field config"
    txt("fact.params.match_threshold", str(rc["match_threshold"]), "Match threshold of the semantic F1 matching (May matrix).", rs_ + "; HANDOFF.md Configuration locks")
    txt("fact.params.partial_threshold", str(rc["partial_threshold"]), "Partial-match threshold of the semantic F1 matching (May matrix).", rs_ + "; HANDOFF.md Configuration locks")
    txt("fact.params.temperature_study2", str(mc["temperature"]), "Sampling temperature of the generator in Study 2.", ms)
    ln, mt = _find(cp, r"temperature: float = ([0-9.]+)")
    txt("fact.params.temperature_may", mt.group(1), "Sampling temperature of the generator in the May matrix (default of LLMConfig, which the winning script passes on).",
        f"{_rel(cp)} line {ln}; {_rel(SEC)}/scripts/run_cross_family_winning_config.py line 361 passes cfg.llm.temperature")
    txt("fact.params.repeats_may", str(rc["n_runs"]), "Paired runs for each story in the May matrix.", rs_)
    txt("fact.params.repeats_study2", str(json.load(open(f"{S2}/mastodon/results/gemma4_26b/manifest.json"))["n_runs"]),
        "Runs for each story and arm in Study 2.", ms.replace("field config", "field n_runs"))
    ag = rc.get("agent_model")
    txt("fact.params.agent_model_may", str(ag), "Model of the code-search agent in the May matrix (for a mistral generator the lock names qwen3.6:latest).",
        rs_ + "; HANDOFF.md line 312")
    return out


if __name__ == "__main__":
    import sys
    sys.stderr.write(f"{len(build())} entries\n")
