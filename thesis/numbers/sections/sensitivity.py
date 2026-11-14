"""Section module: the sensitivity rows, the coverage table and the open screen of Study 2
(thesis/analysis_lock.md, section 6, points 1 to 6).

build() returns a dict KEY -> entry. It reads files and runs read-only "git grep" and
"git ls-files" in the three source repositories (through scripts/study2_names.py). It writes
nothing and prints nothing. It runs no model.

Key groups
  s2.sens.<v>.<model>.<project>.<contrast>.<field>   sensitivity rows V1 to V4 (lock 6.1 to 6.4):
        the three contrasts per cell, with the fields of the registered rows of sections/study2.py.
  s2.sens.<v>.<model>.<project>.rate.<arm>           the cell rate of the outcome under the variant.
  s2.sens.<v>.<model>.<project>.rate_per_story.<arm> the 5 story values of the outcome under the variant.
  s2.sens.status, s2.sens.v3.*, s2.sens.v4.*         facts about the rows and their inputs.
  s2.cov.*                                           the coverage table (lock 6.5), no test.
  s2.open.*                                          the open screen (lock 6.6), an upper bound, no test.
Status: "sensitivity" for the rows V1 to V4, "descriptive" for s2.cov and s2.open, "fact" for facts.

Method
- The outcome comes from the registered analyzer coded_project/secreqgen/scripts/analyze_study2.py,
  function analyze(), imported by its path. For each variant a separate copy of that module is
  loaded, and only two of its functions are replaced in that copy:
    found(text, identifiers)  the match rule. analyze() calls it for all three searches of lock
                              section 4 (requirement text, non-documentation prompt, supplied
                              documentation), so each variant uses its rule for all three (lock 6).
    load_project(project)     the identifier lists (V3 and V4 only).
  The file analyze_study2.py itself does not change. The copy that sections/study2.py loads is a
  different module object, so the registered rows do not change.
- A fifth copy with no replacement must give the story values of analysis_2026-11-02.json
  (tolerance 1e-9). That shows that the harness itself changes nothing.
- Each test and effect size comes from thesis/numbers/stats.py. The display strings come from the
  functions of sections/study2.py, so the rounding is the same as in the registered rows.
- A detail that the lock leaves open is marked with the word CHOICE below.
"""

from __future__ import annotations

import csv
import hashlib
import importlib.util
import io
import json
import re
import statistics
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve()
THESIS = HERE.parents[3]  # .../Thesis
NUMBERS = HERE.parents[1]  # thesis/numbers
sys.path.insert(0, str(NUMBERS))
import stats  # noqa: E402

STUDY2 = THESIS / "coded_project" / "real_test_cases" / "study2"
SCRIPTS = THESIS / "coded_project" / "secreqgen" / "scripts"
ANALYZER = SCRIPTS / "analyze_study2.py"
NAMES_MODULE = SCRIPTS / "study2_names.py"
ANALYSIS_JSON = STUDY2 / "analysis_2026-11-02.json"
STORY_CHECK = STUDY2 / "story_check"
KEY_V4 = STORY_CHECK / "key_changes_v4.json"
APPROVAL = STORY_CHECK / "approval.json"
GENERIC = NUMBERS / "sensitivity_generic_names.json"
TOL = 1e-9

# The SHA-256 of the two key files when this module was written (14 November 2026). key_changes_v4.json
# is the file of commit 6a75033 of the thesis repository. If a file changes, build() stops.
KEY_V4_SHA256 = "ffaa6746108c0bf732eefef93dad7c14a62a94b8904c95b8b3f3bd0b93a7cc3b"
GENERIC_SHA256 = "30857408fba3a2665afd517d09c45fa322dd5890a2ef019ea16ac55f8118e32f"
# The date of the method. It is a constant, so two builds stay byte-identical (build_info.json gives
# the time of each build).
METHOD_DATE = "2026-11-14"
METHOD_DATE_TEXT = "14 November 2026"
OPEN_SCREEN_WORKERS = 4  # parallel lookups; the result does not depend on the order


def _rel(p: Path) -> str:
    return str(p.relative_to(THESIS))


def _sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _load(path: Path, name: str):
    """Import a file by its path. No bytecode file is written, so nothing changes in coded_project/."""
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    old = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.dont_write_bytecode = old
    return mod


# The display functions, models, projects, arms and contrasts of the registered rows.
S2 = _load(HERE.parent / "study2.py", "thesis_numbers_sensitivity_study2_helpers")
MODELS, PROJECTS, ARMS, ARM_TEXT, CONTRASTS = S2.MODELS, S2.PROJECTS, S2.ARMS, S2.ARM_TEXT, S2.CONTRASTS
fmt_rate, fmt_pp, fmt_p, fmt_dz, _p_text = S2.fmt_rate, S2.fmt_pp, S2.fmt_p, S2.fmt_dz, S2._p_text
DZ_WARNING = S2.DZ_WARNING


# --------------------------------------------------------------------------- #
# Match rules (lock 6.1 and 6.2). Each has the signature of analyze_study2.found.
# --------------------------------------------------------------------------- #
def v1_found(text: str, identifiers: list[str]) -> set[str]:
    """V1: lock section 4 with a case-insensitive substring match."""
    # CHOICE C1: "case-insensitive" is str.lower() on both sides (not str.casefold(), not a fold of
    # A-Z only). Each fact-sheet identifier is ASCII, so the choice can only matter for a non-ASCII
    # character in the text whose lower-case form is ASCII.
    low = text.lower()
    return {t for t in identifiers if t and t.lower() in low}


_TOKEN_CHAR = re.compile(r"[A-Za-z0-9_-]")
_V2_RX: dict[str, re.Pattern] = {}


def v2_pattern(ident: str) -> re.Pattern:
    """The whole-token pattern of lock 6.2 for one identifier.
    Start: when the identifier starts with a character of [A-Za-z0-9_-], no such character may stand
    just before it. End: when it ends with such a character, no such character may stand just after
    it. The one exception: an identifier that ends in "_" (only OIDC_) gets no check at its end."""
    rx = _V2_RX.get(ident)
    if rx is None:
        before = r"(?<![A-Za-z0-9_-])" if _TOKEN_CHAR.fullmatch(ident[0]) else ""
        if ident.endswith("_"):
            after = ""  # the exception of lock 6.2: it stays a prefix
        else:
            after = r"(?![A-Za-z0-9_-])" if _TOKEN_CHAR.fullmatch(ident[-1]) else ""
        rx = re.compile(before + re.escape(ident) + after)
        _V2_RX[ident] = rx
    return rx


def v2_found(text: str, identifiers: list[str]) -> set[str]:
    """V2: lock section 4 with the whole-token match of lock 6.2 (case-sensitive, as registered)."""
    return {t for t in identifiers if t and t in text and v2_pattern(t).search(text)}


# --------------------------------------------------------------------------- #
# Identifier lists (lock 6.3 and 6.4)
# --------------------------------------------------------------------------- #
def generic_names() -> list[str]:
    assert _sha256(GENERIC) == GENERIC_SHA256, "sensitivity_generic_names.json differs from the file of the method"
    names = json.loads(GENERIC.read_text(encoding="utf-8"))["names"]
    assert len(names) == 35 and len(set(names)) == 35, "the V3 list must hold 35 distinct names (lock 6.3)"
    return names


def key_changes_v4() -> dict:
    assert _sha256(KEY_V4) == KEY_V4_SHA256, "key_changes_v4.json differs from the committed file (lock 6.4)"
    return json.loads(KEY_V4.read_text(encoding="utf-8"))


def v4_approved() -> str | None:
    """The approval time of the corrected key, or None (then V4 is "not delivered", lock 6.4)."""
    if not APPROVAL.exists():
        return None
    a = json.loads(APPROVAL.read_text(encoding="utf-8"))
    return a.get("approved_at") or None


def v3_map(gen: set[str]):
    # CHOICE C9: V3 removes a name only when the identifier string is equal to it (case-sensitive),
    # and it starts from the as-run identifier lists (not from the V4 lists).
    def f(_sid: str, ids: list[str]) -> list[str]:
        return [i for i in ids if i not in gen]
    return f


def v4_map(changes: dict):
    """E1 and E2 remove the named identifier; E3 adds the named generic term to the identifiers;
    E4 to E6 do not change the key (lock 6.4). The field no_credit_already (code E5) is not used."""
    def f(sid: str, ids: list[str]) -> list[str]:
        c = changes[sid]
        rm = set(c["remove_identifiers"])
        assert rm <= set(ids), f"V4 removes a name that is not an identifier of {sid}"
        return [i for i in ids if i not in rm] + [a for a in c["add_identifiers"] if a not in ids]
    return f


def variant_analyzer(tag: str, found_fn=None, id_map=None):
    """A separate copy of analyze_study2.py with the match rule and/or the identifier lists replaced."""
    an = _load(ANALYZER, f"analyze_study2_sensitivity_{tag}")
    if found_fn is not None:
        an.found = found_fn
    if id_map is not None:
        original = an.load_project

        def load_project(project: str):
            data, sheets = original(project)
            new = {}
            for sid, fs in sheets.items():
                fs2 = dict(fs)
                fs2["identifiers"] = id_map(sid, list(fs["identifiers"]))
                new[sid] = fs2
            return data, new

        an.load_project = load_project
    return an


def _story_values(rep: dict, mname: str) -> dict:
    m = rep["models"][mname]
    return {arm: {sid: v["frac_reqs_citing"] for sid, v in m["per_story"][arm].items()} for arm in m["per_story"]}


# --------------------------------------------------------------------------- #
# The open screen (lock 6.6)
# --------------------------------------------------------------------------- #
def open_screen() -> dict:
    """Distinct "not found" names for each (model, project, arm), and the pooled (project, name) list.

    A name is "not found" when ProjectSources.lookup(name, story_id, use_frozen=True) gives
    "not found", and the whole name is also not in the non-documentation prompt of its record."""
    nm = _load(NAMES_MODULE, "study2_names_open_screen")
    cells: dict[tuple, set] = {}
    pooled: dict[str, set] = {}
    screened: dict[str, int] = {}
    heads: dict[str, str] = {}
    for proj in PROJECTS:
        src = nm.ProjectSources(proj)
        heads[proj] = subprocess.run(["git", "-C", str(src.repo_dir), "rev-parse", "HEAD"],
                                     capture_output=True, text=True, check=True).stdout.strip()
        occ = []  # (model key, arm, story, name, non-documentation prompt)
        for mk, (_mname, slug) in MODELS.items():
            _lines, latest = S2._read_records(STUDY2 / proj / "results" / slug / "records.jsonl")
            # CHOICE C8: the screened requirements are those of the kept successful records
            # (last line for each story, arm and run; error records left out), as lock 4.1.
            for key in sorted(latest):
                r = latest[key]
                if r.get("error"):
                    continue
                prompt = r.get("prompt_system", "") + "\n" + r.get("prompt_user_non_doc", "")
                names: set[str] = set()
                for req in r.get("requirements") or []:
                    names.update(nm.extract_names(nm.requirement_text(req), src.vocab))
                for n in sorted(names):
                    occ.append((mk, r["arm"], r["story_id"], n, prompt))
        pairs = sorted({(sid, n) for _mk, _a, sid, n, _p in occ})
        with ThreadPoolExecutor(max_workers=OPEN_SCREEN_WORKERS) as ex:
            found_status = dict(zip(pairs, ex.map(lambda p: src.lookup(p[1], p[0], use_frozen=True)["status"], pairs)))
        screened[proj] = len({n for _sid, n in pairs})
        pooled[proj] = set()
        for mk in MODELS:
            for arm in ARMS:
                cells.setdefault((mk, proj, arm), set())
        for mk, arm, sid, n, prompt in occ:
            if found_status[(sid, n)] != "not found":
                continue
            # CHOICE C2: "the whole name is not in the non-documentation prompt" uses whole_rx() of
            # study2_names.py (its definition of a whole name), on the name as written (not the form
            # without leading dashes). The prompt is prompt_system + prompt_user_non_doc, as in the
            # analyzer (lock 4.4).
            if nm.whole_rx(n).search(prompt):
                continue
            # CHOICE C3: a name counts one time for a (model, project, arm) when at least one of its
            # occurrences there is "not found" (the lookup depends on the story, the prompt on the record).
            cells[(mk, proj, arm)].add(n)
            pooled[proj].add(n)
    return {"cells": cells, "pooled": pooled, "screened": screened, "heads": heads}


def pooled_rows(screen: dict) -> list[tuple[str, str]]:
    # CHOICE C7: sorted by project, then name, in Python string order (case-sensitive code points).
    return sorted((proj, n) for proj, names in screen["pooled"].items() for n in names)


def names_csv(screen: dict) -> str:
    """The pooled list for the marking step of lock 6.6: arm and model hidden, mark and note empty."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["project", "name", "mark", "note"])
    for proj, n in pooled_rows(screen):
        w.writerow([proj, n, "", ""])
    return buf.getvalue()


# --------------------------------------------------------------------------- #
# build()
# --------------------------------------------------------------------------- #
VARIANTS = {
    "v1": ("V1 (case-insensitive match)",
           "the registered method of lock section 4 with a case-insensitive substring match in all three searches",
           "found() replaced by sensitivity.v1_found (case-insensitive substring)"),
    "v2": ("V2 (whole token)",
           "the registered method of lock section 4 with the whole-token match of lock 6.2 in all three searches",
           "found() replaced by sensitivity.v2_found (whole token, lock 6.2)"),
    "v3": ("V3 (whole token, 35 generic names removed)",
           "V2 with the 35 names of thesis/numbers/sensitivity_generic_names.json removed from the identifier lists",
           "found() replaced by sensitivity.v2_found; fact_sheet.identifiers without the 35 names of "
           "thesis/numbers/sensitivity_generic_names.json"),
    "v4": ("V4 (corrected key)",
           "the registered method of lock section 4 with the corrected identifier lists of the story check "
           "(codes E1 and E2 removed, code E3 added)",
           "registered found(); fact_sheet.identifiers corrected by "
           "coded_project/real_test_cases/study2/story_check/key_changes_v4.json (remove_identifiers, add_identifiers)"),
}


def build() -> dict:
    out: dict[str, dict] = {}

    def add(key, value, unit, display, definition, source, status):
        assert key not in out, f"duplicate key {key}"
        assert status in ("sensitivity", "descriptive", "fact"), status
        out[key] = {"value": value, "unit": unit, "display": display, "definition": definition,
                    "source": source, "status": status}

    reg = {r["project"]: r for r in json.loads(ANALYSIS_JSON.read_text())}
    an_src = f"{_rel(ANALYZER)}, function analyze()"
    inputs = ("coded_project/real_test_cases/study2/<project>/stories.json and "
              "results/<model>/records.jsonl, retrieval_frozen.json, corpus_D.txt")

    # ---- the harness with no replacement gives the registered story values ----
    base = variant_analyzer("v0")
    base_rep = {}
    for proj in PROJECTS:
        rep = base.analyze(proj)
        base_rep[proj] = rep
        for mk, (mname, _s) in MODELS.items():
            got = _story_values(rep, mname)
            want = {arm: {sid: v["frac_reqs_citing"] for sid, v in ps.items()}
                    for arm, ps in reg[proj]["models"][mname]["per_story"].items()}
            assert set(got) == set(want), f"harness: arm set differs: {mk} {proj}"
            for arm in got:
                assert set(got[arm]) == set(want[arm]), f"harness: story set differs: {mk} {proj} {arm}"
                for sid in got[arm]:
                    assert abs(got[arm][sid] - want[arm][sid]) <= TOL, f"harness: story value differs: {mk} {proj} {arm} {sid}"

    # ---- the variants ----
    gen = generic_names()
    changes = key_changes_v4()
    approved_at = v4_approved()
    sheets_all = {}
    for proj in PROJECTS:
        _d, sh = base.load_project(proj)
        sheets_all.update(sh)
    assert set(changes) == set(sheets_all), "key_changes_v4.json must name each of the 15 stories"
    ends_ = sorted({i for fs in sheets_all.values() for i in fs["identifiers"] if i.endswith("_")})
    assert ends_ == ["OIDC_"], "lock 6.2 names OIDC_ as the only identifier that ends in _"
    gen_set = set(gen)
    in_sheets = {i for fs in sheets_all.values() for i in fs["identifiers"]}
    assert gen_set <= in_sheets, "each V3 name must be an identifier of a fact sheet"

    analyzers = {
        "v1": variant_analyzer("v1", found_fn=v1_found),
        "v2": variant_analyzer("v2", found_fn=v2_found),
        "v3": variant_analyzer("v3", found_fn=v2_found, id_map=v3_map(gen_set)),
    }
    if approved_at:
        analyzers["v4"] = variant_analyzer("v4", id_map=v4_map(changes))

    gen_src = f"thesis/numbers/sensitivity_generic_names.json (SHA-256 {GENERIC_SHA256})"
    key_src = f"{_rel(KEY_V4)} (SHA-256 {KEY_V4_SHA256}; commit 6a75033 of the thesis repository)"
    add("s2.sens.status", "computed", "text", f"computed on {METHOD_DATE_TEXT}",
        f"The sensitivity rows V1 to V4, the coverage table and the open screen of lock section 6 are computed by "
        f"thesis/numbers/sections/sensitivity.py, written on {METHOD_DATE_TEXT} ({METHOD_DATE}); "
        "build_info.json gives the time of each build.",
        "thesis/analysis_lock.md, section 6; thesis/numbers/sections/sensitivity.py", "fact")
    removed_v3 = sum(1 for fs in sheets_all.values() for i in fs["identifiers"] if i in gen_set)
    add("s2.sens.v3.identifiers_removed", removed_v3, "count", str(removed_v3),
        "Number of fact-sheet identifiers that row V3 removes, over the 15 Study 2 stories.", gen_src, "fact")
    st3 = sum(1 for fs in sheets_all.values() if set(fs["identifiers"]) & gen_set)
    add("s2.sens.v3.stories_changed", st3, "count", str(st3),
        "Number of Study 2 stories whose identifier list row V3 changes.", gen_src, "fact")
    if approved_at:
        add("s2.sens.v4.status", "delivered", "text", "delivered",
            f"Row V4 (corrected key) is computed, because the author approved the list of corrections as a whole on "
            f"{approved_at[:10]} (he did not verify its technical content; lock 6.4).",
            f"{_rel(APPROVAL)}; {key_src}", "fact")
    else:
        add("s2.sens.v4.status", "not delivered", "text", "not delivered",
            "Row V4 (corrected key) is not delivered, because the author has not approved the list of corrections (lock 6.4).",
            _rel(APPROVAL), "fact")
    add("s2.sens.v4.key_sha256", KEY_V4_SHA256, "text", KEY_V4_SHA256,
        "SHA-256 hash of the file of key changes that row V4 uses.", key_src, "fact")

    for v, an in analyzers.items():
        vname, vdesc, vsrc = VARIANTS[v]
        extra = {"v3": f"; {gen_src}", "v4": f"; {key_src}"}.get(v, "")
        src = f"{an_src}, a separate copy with {vsrc}; {inputs}{extra}; thesis/numbers/sections/sensitivity.py"
        for proj in PROJECTS:
            rep = an.analyze(proj)
            assert "error" not in rep, f"analyzer gives no result for {proj} ({v})"
            for mk, (mname, _slug) in MODELS.items():
                pre = f"s2.sens.{v}.{mk}.{proj}"
                m_rep = rep["models"][mname]
                m_reg = reg[proj]["models"][mname]
                assert set(m_rep["arms"]) == set(m_reg["arms"]), f"arm set differs: {v} {mk} {proj}"
                for arm in ARMS:
                    if arm not in m_rep["arms"]:
                        assert arm == "D" and proj == "keycloak", f"arm {arm} missing in {v} {mk} {proj}"
                        continue
                    a = arm.lower()
                    t = m_rep["arms"][arm]
                    ps = m_rep["per_story"][arm]
                    assert set(ps) == set(m_reg["per_story"][arm]), f"story set differs: {v} {mk} {proj} {arm}"
                    add(f"{pre}.rate.{a}", t["frac_reqs_citing"], "fraction", fmt_rate(t["frac_reqs_citing"]),
                        f"Sensitivity row {vname}: cell rate of {ARM_TEXT[arm]} for {mname} on {proj}, with {vdesc}: "
                        "the share of requirements that cite at least one fact-sheet identifier not given by the "
                        f"non-documentation prompt, mean over runs, then over the {t['stories']} stories. "
                        f"It does not replace the registered rate s2.{mk}.{proj}.rate.{a}.",
                        f"{src}; field arms.{arm}.frac_reqs_citing", "sensitivity")
                    add(f"{pre}.rate_per_story.{a}", [[s, ps[s]["frac_reqs_citing"]] for s in sorted(ps)], "fraction",
                        "; ".join(f"{s}: {fmt_rate(ps[s]['frac_reqs_citing'])}" for s in sorted(ps)),
                        f"Sensitivity row {vname}: story values (mean over the successful runs) of the outcome in "
                        f"{ARM_TEXT[arm]}, {mname}, {proj}, with {vdesc}.",
                        f"{src}; field per_story.{arm}", "sensitivity")
                for ckey, x, y, an_name, c_text in CONTRASTS:
                    if x not in m_rep["arms"] or y not in m_rep["arms"]:
                        continue
                    common = sorted(set(m_rep["per_story"][x]) & set(m_rep["per_story"][y]))
                    assert common == m_reg["contrasts"][an_name]["stories"], f"contrast stories differ: {v} {mk} {proj} {ckey}"
                    diffs = [m_rep["per_story"][x][s]["frac_reqs_citing"] - m_rep["per_story"][y][s]["frac_reqs_citing"]
                             for s in common]
                    _contrast_entries(add, pre, ckey, c_text, diffs, common, mname, proj, mk, vname, vdesc,
                                      f"{src}; per_story values; stats.wilcoxon_exact and stats.cohen_dz")

    # ---- self-checks of the variants (no output) ----
    # V4: a story with no key change keeps its registered story values.
    if "v4" in analyzers:
        unchanged = {sid for sid, c in changes.items() if not c["remove_identifiers"] and not c["add_identifiers"]}
        for proj in PROJECTS:
            for mk, (mname, _s) in MODELS.items():
                for arm in ARMS:
                    k = f"s2.sens.v4.{mk}.{proj}.rate_per_story.{arm.lower()}"
                    if k not in out:
                        continue
                    want = reg[proj]["models"][mname]["per_story"][arm]
                    for sid, val in out[k]["value"]:
                        if sid in unchanged:
                            assert abs(val - want[sid]["frac_reqs_citing"]) <= TOL, f"V4 changed a story with no key change: {sid}"
    # V3: a story with none of the 35 names keeps its V2 story values.
    for proj in PROJECTS:
        for mk in MODELS:
            for arm in ARMS:
                k2 = f"s2.sens.v2.{mk}.{proj}.rate_per_story.{arm.lower()}"
                k3 = f"s2.sens.v3.{mk}.{proj}.rate_per_story.{arm.lower()}"
                if k2 not in out:
                    continue
                v2v = dict((s, x) for s, x in out[k2]["value"])
                for sid, val in out[k3]["value"]:
                    if not set(sheets_all[sid]["identifiers"]) & gen_set:
                        assert abs(val - v2v[sid]) <= TOL, f"V3 changed a story with none of the 35 names: {sid}"

    # ---- coverage table (lock 6.5), registered match and as-run identifier lists ----
    # CHOICE C6: the identifier lists of the coverage table are the as-run lists (not V4).
    for proj in PROJECTS:
        _d, sheets = base.load_project(proj)
        sids = sorted(sheets)
        n_ids = sum(len(set(sheets[s]["identifiers"])) for s in sids)
        sheet_src = f"coded_project/real_test_cases/study2/{proj}/stories.json, fact_sheet.identifiers"
        add(f"s2.cov.{proj}.n_identifiers", n_ids, "count", str(n_ids),
            f"Number of distinct fact-sheet identifiers (as run), summed over the {len(sids)} {proj} stories; "
            "the denominator of the coverage shares of lock 6.5.", sheet_src, "fact")
        for mk, (mname, slug) in MODELS.items():
            rdir = STUDY2 / proj / "results" / slug
            frozen = json.loads((rdir / "retrieval_frozen.json").read_text())
            arms_run = set(base_rep[proj]["models"][mname]["arms"])
            cache: dict = {}
            for arm, ref in (("B", "frozen"), ("D", "corpus_D.txt")):
                if arm not in arms_run:
                    assert arm == "D" and proj == "keycloak"
                    continue
                n_found, none = 0, []
                for sid in sids:
                    if ref == "frozen":
                        assert sid in frozen, f"no stored passages for {sid}"
                    text = base.doc_context_for({"doc_context_ref": ref, "story_id": sid}, rdir, frozen, cache)
                    f_ = base.found(text, sorted(set(sheets[sid]["identifiers"])))
                    n_found += len(f_)
                    if not f_:
                        none.append(sid)
                a = arm.lower()
                what = ("the stored arm B passages of their story" if arm == "B"
                        else "the arm D corpus (corpus_D.txt, the same text for each story)")
                csrc = (f"{_rel(rdir)}/{'retrieval_frozen.json (context)' if arm == 'B' else 'corpus_D.txt'}; {sheet_src}; "
                        "registered match: case-sensitive substring (analyze_study2.found, text from analyze_study2.doc_context_for)")
                k = f"s2.cov.{mk}.{proj}.{a}"
                add(f"{k}.n_found", n_found, "count", str(n_found),
                    f"Number of fact-sheet identifiers, summed over the {len(sids)} {proj} stories, that {what} contain, "
                    f"for {mname} (lock 6.5; no test).", csrc, "descriptive")
                add(f"{k}.share", n_found / n_ids, "fraction", fmt_rate(n_found / n_ids),
                    f"Share of all fact-sheet identifiers of the {len(sids)} {proj} stories that {what} contain, "
                    f"for {mname} (lock 6.5; no test).", csrc, "descriptive")
                if arm == "B":
                    # CHOICE C5: "the stories with no identifier in their passages" is computed for the
                    # arm B passages only, not for corpus_D.txt.
                    add(f"{k}.n_stories_none", len(none), "count", str(len(none)),
                        f"Number of the {len(sids)} {proj} stories whose stored arm B passages contain no fact-sheet "
                        f"identifier, for {mname} (lock 6.5).", csrc, "descriptive")
                    add(f"{k}.stories_none", none, "text", ", ".join(none) if none else "none",
                        f"The {proj} stories whose stored arm B passages contain no fact-sheet identifier, for {mname} (lock 6.5).",
                        csrc, "descriptive")

    # ---- open screen (lock 6.6) ----
    scr = open_screen()
    nm_src = f"{_rel(NAMES_MODULE)}: extract_names, requirement_text, ProjectSources.lookup(name, story_id, use_frozen=True), whole_rx"
    for proj in PROJECTS:
        repo = json.loads((STUDY2 / proj / "stories.json").read_text())["repo_dir"]
        rsrc = (f"{nm_src}; coded_project/real_test_cases/study2/{proj}/results/<model>/records.jsonl; documentation folder of "
                f"{proj}; stored passages of both models; repository coded_project/real_test_cases/repos/{repo} at commit {scr['heads'][proj]}")
        add(f"s2.open.{proj}.repo_commit", scr["heads"][proj], "text", scr["heads"][proj],
            f"Commit of the source repository repos/{repo} that the open screen searched (git grep and git ls-files) for {proj}.",
            f"git rev-parse HEAD in coded_project/real_test_cases/repos/{repo}", "fact")
        add(f"s2.open.{proj}.names_screened", scr["screened"][proj], "count", f"{scr['screened'][proj]:,}",
            f"Number of distinct code-like names that extract_names finds in the shown text of the {proj} requirements, "
            "over both models and all arms (the names that the open screen looked up).", rsrc, "descriptive")
        for mk, (mname, _s) in MODELS.items():
            for arm in ARMS:
                if arm == "D" and proj == "keycloak":
                    continue
                n = len(scr["cells"][(mk, proj, arm)])
                add(f"s2.open.{mk}.{proj}.not_found.{arm.lower()}", n, "count", str(n),
                    f"Open screen (lock 6.6): number of distinct code-like names in the shown text of the requirements of "
                    f"{ARM_TEXT[arm]}, {mname}, {proj}, that the case-sensitive text search (the name as written, and also "
                    "without leading dashes) did not find in the documentation folder (file contents and file names), the "
                    "system description, the stored passages of the story (both models) or the source repository (tracked "
                    "file contents and file names), and that the non-documentation prompt of the record does not contain as "
                    "a whole name. It is an upper bound for invented names, not a hallucination rate, and it gets no test.",
                    rsrc, "descriptive")
        # CHOICE C4: the totals are only the pooled counts of the marking list (arm and model hidden).
        add(f"s2.open.{proj}.pooled_not_found", len(scr["pooled"][proj]), "count", f"{len(scr['pooled'][proj]):,}",
            f"Number of distinct {proj} names that are \"not found\" in one or more arms or models (arm and model hidden): "
            "the rows of the list that the author marks after the label lock (lock 6.6).", rsrc, "descriptive")
    tot = len(pooled_rows(scr))
    add("s2.open.pooled_not_found", tot, "count", f"{tot:,}",
        "Number of distinct (project, name) pairs that are \"not found\" in one or more arms or models of Study 2: "
        "the rows of the marking list of lock 6.6 (arm and model hidden).",
        f"{nm_src}; the three projects", "descriptive")
    return out


def _contrast_entries(add, pre, ckey, c_text, diffs, labels, mname, proj, mk, vname, vdesc, src):
    w = stats.wilcoxon_exact(diffs)
    dz = stats.cohen_dz(diffs)
    n = len(diffs)
    mean_pp = 100 * statistics.fmean(diffs)
    k = f"{pre}.{ckey}"
    row = f"Sensitivity row {vname} ({vdesc})"
    tail = f" It does not replace the registered row s2.{mk}.{proj}.{ckey}."
    floor = " With 5 stories the smallest possible two-sided p is 0.0625, so no single project can pass 0.05."
    add(f"{k}.mean_pp", mean_pp, "percentage points", fmt_pp(mean_pp),
        f"{row}: mean paired story difference of the outcome for {c_text}, {mname}, {proj}, over {n} stories, in percentage points.{tail}",
        src, "sensitivity")
    add(f"{k}.p", w["p"], "p", fmt_p(w),
        f"{row}: exact two-sided Wilcoxon signed-rank p for {c_text}, {mname}, {proj}, over {n} stories: zero differences dropped, "
        f"mean ranks for ties, all sign patterns.{floor}{tail}", src, "sensitivity")
    add(f"{k}.p_min", w["p_min"], "p", _p_text(w["p_min"]),
        f"{row}: smallest two-sided p that the {w['n_used']} non-zero differences of {c_text}, {mname}, {proj}, can give (2 / 2^n_used).",
        src, "sensitivity")
    add(f"{k}.dz", dz, "d_z", fmt_dz(dz),
        f"{row}: Cohen's d_z for {c_text}, {mname}, {proj}: mean of the story differences divided by their sample standard "
        f"deviation, zeros included.{DZ_WARNING}", src, "sensitivity")
    for fld, what in (("n_pos", "positive"), ("n_zero", "zero"), ("n_neg", "negative")):
        add(f"{k}.{fld}", w[fld], "count", str(w[fld]),
            f"{row}: number of stories with a {what} difference for {c_text}, {mname}, {proj} (a difference below 1e-9 is zero).",
            src, "sensitivity")
    add(f"{k}.n_used", w["n_used"], "count", str(w["n_used"]),
        f"{row}: number of non-zero story differences that the exact test of {c_text}, {mname}, {proj}, uses.", src, "sensitivity")
    add(f"{k}.w_plus", w["w_plus"], "count", f"{w['w_plus']:g}",
        f"{row}: sum of the ranks of the positive differences (W+) for {c_text}, {mname}, {proj}.", src, "sensitivity")
    add(f"{k}.w_minus", w["w_minus"], "count", f"{w['w_minus']:g}",
        f"{row}: sum of the ranks of the negative differences (W-) for {c_text}, {mname}, {proj}.", src, "sensitivity")
    add(f"{k}.per_story", [[s, 100 * d] for s, d in zip(labels, diffs)], "percentage points",
        "; ".join(f"{s}: {fmt_pp(100 * d)}" for s, d in zip(labels, diffs)),
        f"{row}: the story differences for {c_text}, {mname}, {proj}, in percentage points.", src, "sensitivity")


# --------------------------------------------------------------------------- #
# Command line: two files for the sealed folder. Each prints counts only.
#   --names-csv PATH   the pooled list of "not found" names to mark (runs the open screen)
#   --tables PATH      the result tables, read from numbers.json (run build_numbers.py first)
# --------------------------------------------------------------------------- #
def _tables(numbers: dict) -> tuple[str, int]:
    g = lambda k: numbers[k]["display"] if k in numbers else "not run"  # noqa: E731
    lines = ["SEALED: do not open this file before the 60 review labels are locked. It holds Study 2 results.", "",
             "# Study 2: sensitivity rows, coverage table and open screen (tables)", "",
             "Made by `thesis/numbers/sections/sensitivity.py --tables` from `thesis/numbers/numbers.json`. "
             "Each cell is the display string of a key.", ""]
    rows = 0
    for v, (vname, vdesc, _s) in VARIANTS.items():
        if f"s2.sens.{v}.qwen.mastodon.rate.a" not in numbers:
            lines += [f"## {vname}", "", "Not delivered.", ""]
            continue
        lines += [f"## {vname}", "", vdesc[0].upper() + vdesc[1:] + ".", "",
                  "| Model | Project | Contrast | Mean (pp) | p | d_z | +/0/- | Registered mean (pp) |",
                  "|---|---|---|---|---|---|---|---|"]
        for mk in MODELS:
            for proj in PROJECTS:
                for ckey, *_rest in CONTRASTS:
                    k = f"s2.sens.{v}.{mk}.{proj}.{ckey}"
                    if f"{k}.mean_pp" not in numbers:
                        continue
                    lines.append(f"| {mk} | {proj} | {ckey} | {g(k + '.mean_pp')} | {g(k + '.p')} | {g(k + '.dz')} | "
                                 f"{g(k + '.n_pos')}/{g(k + '.n_zero')}/{g(k + '.n_neg')} | {g(f's2.{mk}.{proj}.{ckey}.mean_pp')} |")
                    rows += 1
        lines += ["", "| Model | Project | A | B | C | D |", "|---|---|---|---|---|---|"]
        for mk in MODELS:
            for proj in PROJECTS:
                lines.append(f"| {mk} | {proj} | " + " | ".join(g(f"s2.sens.{v}.{mk}.{proj}.rate.{a}") for a in "abcd") + " |")
                rows += 1
        lines.append("")
    lines += ["## Coverage table (lock 6.5)", "",
              "| Model | Project | Identifiers | B found | B share | B stories with none | D found | D share |",
              "|---|---|---|---|---|---|---|---|"]
    for mk in MODELS:
        for proj in PROJECTS:
            k = f"s2.cov.{mk}.{proj}"
            lines.append(f"| {mk} | {proj} | {g(f's2.cov.{proj}.n_identifiers')} | {g(k + '.b.n_found')} | {g(k + '.b.share')} | "
                         f"{g(k + '.b.stories_none')} | {g(k + '.d.n_found')} | {g(k + '.d.share')} |")
            rows += 1
    lines += ["", "## Open screen (lock 6.6): distinct names not found", "",
              "| Model | Project | A | B | C | D |", "|---|---|---|---|---|---|"]
    for mk in MODELS:
        for proj in PROJECTS:
            lines.append(f"| {mk} | {proj} | " + " | ".join(g(f"s2.open.{mk}.{proj}.not_found.{a}") for a in "abcd") + " |")
            rows += 1
    lines += ["", "Pooled (arm and model hidden): " + "; ".join(f"{p}: {g(f's2.open.{p}.pooled_not_found')}" for p in PROJECTS)
              + f"; all: {g('s2.open.pooled_not_found')}.", ""]
    return "\n".join(lines), rows


if __name__ == "__main__":
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument("--names-csv", default=None)
    ap.add_argument("--tables", default=None)
    args = ap.parse_args()
    if args.names_csv:
        scr = open_screen()
        Path(args.names_csv).write_text(names_csv(scr), encoding="utf-8")
        print(f"names csv: {len(pooled_rows(scr))} rows written")
    if args.tables:
        text, n_rows = _tables(json.loads((NUMBERS / "numbers.json").read_text()))
        Path(args.tables).write_text(text, encoding="utf-8")
        print(f"tables: {n_rows} table rows written")
    if not args.names_csv and not args.tables:
        sys.stderr.write(f"{len(build())} entries\n")
