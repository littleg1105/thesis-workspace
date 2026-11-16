"""Independent recomputation of the Study 2 primary outcome and contrasts.

Written from lab notebook section 14 and the README only. Does not import
or read scripts/analyze_study2.py. Read-only on the workspace.
Never opens review/review_key.json.
"""
import itertools
import json
import math
import re
import sys
from collections import defaultdict, Counter
from pathlib import Path

import numpy as np
from scipy import stats

ROOT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2")
PROJECTS = ["mastodon", "keycloak", "bitwarden"]
MODELS = {"gemma4_26b": "gemma4", "qwen3_8_27b": "qwen3.8"}
ARMS = "ABCD"

WORD = r"A-Za-z0-9_\-"


# ---------------------------------------------------------------- matching
def make_matcher(mode):
    """mode: 'cs_sub' (README rule), 'ci_sub', 'cs_tok' (whole token)."""
    cache = {}

    def pat(ident):
        if ident in cache:
            return cache[ident]
        p = re.escape(ident)
        if mode == "cs_tok":
            left = f"(?<![{WORD}])" if re.match(f"[{WORD}]", ident[0]) else ""
            right = f"(?![{WORD}])" if re.match(f"[{WORD}]", ident[-1]) else ""
            # an identifier written as a prefix (e.g. OIDC_) keeps prefix semantics
            if ident.endswith("_"):
                right = ""
            rx = re.compile(left + p + right)
        elif mode == "ci_sub":
            rx = re.compile(p, re.IGNORECASE)
        else:
            rx = None
        cache[ident] = rx
        return rx

    def found(ident, text):
        if mode == "cs_sub":
            return ident in text
        return pat(ident).search(text) is not None

    return found


def req_text(req):
    parts = []
    for k, v in req.items():
        if k in ("id", "user_story_id", "priority", "asvs_category"):
            continue
        if isinstance(v, str):
            parts.append(v)
        elif isinstance(v, list):
            parts.extend(str(x) for x in v)
    return "\n".join(parts)


# ---------------------------------------------------------------- loading
def load():
    stories = {}
    for p in PROJECTS:
        d = json.loads((ROOT / p / "stories.json").read_text())
        for s in d["stories"]:
            stories[(p, s["id"])] = s
    recs = []
    docs = {}
    for p in PROJECTS:
        for mdir, mname in MODELS.items():
            base = ROOT / p / "results" / mdir
            frozen = json.loads((base / "retrieval_frozen.json").read_text())
            corpus = (base / "corpus_D.txt").read_text() if (base / "corpus_D.txt").exists() else None
            docs[(p, mname)] = (frozen, corpus)
            for line in (base / "records.jsonl").read_text().splitlines():
                r = json.loads(line)
                if r.get("error"):
                    continue  # failed attempt; the retry record is kept
                r["_p"], r["_m"] = p, mname
                recs.append(r)
    return stories, recs, docs


def doc_text(r, docs):
    frozen, corpus = docs[(r["_p"], r["_m"])]
    if r["arm"] == "A":
        return ""
    if r["arm"] == "D":
        return corpus
    t = frozen[r["story_id"]]["context"]
    if r["arm"] == "C":
        t += "\n" + "\n".join(r.get("extracted_tokens") or [])
    return t


# ---------------------------------------------------------------- scoring
def score_records(stories, recs, docs, mode):
    found = make_matcher(mode)
    out = []
    for r in recs:
        s = stories[(r["_p"], r["story_id"])]
        ids = s["fact_sheet"]["identifiers"]
        nondoc = r["prompt_system"] + "\n" + r["prompt_user_non_doc"]
        elig = [i for i in ids if not found(i, nondoc)]
        dtext = doc_text(r, docs)
        reqs = r["requirements"]
        hits, counts = [], []
        cited = set()
        for q in reqs:
            t = req_text(q)
            c = {i for i in elig if found(i, t)}
            cited |= c
            hits.append(1 if c else 0)
            counts.append(len(c))
        if r["arm"] == "A":
            sup, unsup = set(), set(cited)
        else:
            sup = {i for i in cited if found(i, dtext)}
            unsup = cited - sup
        out.append(dict(
            p=r["_p"], m=r["_m"], s=r["story_id"], arm=r["arm"], run=r["run"],
            n_req=len(reqs), frac=(np.mean(hits) if reqs else float("nan")),
            cnt=(np.mean(counts) if reqs else float("nan")),
            sup=len(sup), unsup=len(unsup), unsup_ids=sorted(unsup),
            elig=elig, cited=sorted(cited), prompt_tokens=r.get("prompt_tokens"),
        ))
    return out


def story_means(rows, key="frac"):
    g = defaultdict(list)
    for x in rows:
        if not math.isnan(x[key]):
            g[(x["p"], x["m"], x["s"], x["arm"])].append(x[key])
    return {k: float(np.mean(v)) for k, v in g.items()}


# ---------------------------------------------------------------- statistics
def exact_wilcoxon(d, zero="wilcox"):
    """Exact two-sided Wilcoxon signed-rank by full enumeration, midranks for ties."""
    d = np.asarray(d, dtype=float)
    d = np.round(d, 12)
    if zero == "wilcox":
        d = d[d != 0]
    n = len(d)
    if n == 0:
        return 1.0, 0
    ranks = stats.rankdata(np.abs(d))
    if zero == "pratt":
        nz = d != 0
        r_nz = ranks[nz]
        n = int(nz.sum())
        d = d[nz]
        ranks = r_nz
    t_obs = ranks[d > 0].sum()
    mean = ranks.sum() / 2.0
    dev_obs = abs(t_obs - mean)
    cnt = 0
    tot = 0
    for signs in itertools.product([0, 1], repeat=n):
        t = sum(r for r, sg in zip(ranks, signs) if sg)
        tot += 1
        if abs(t - mean) >= dev_obs - 1e-9:
            cnt += 1
    return cnt / tot, n


def contrast(a, b):
    d = np.asarray(b) - np.asarray(a)
    mean = float(d.mean())
    sd = float(d.std(ddof=1)) if len(d) > 1 else float("nan")
    dz = mean / sd if sd > 0 else float("nan")
    p_exact, n_nz = exact_wilcoxon(d)
    try:
        p_scipy = float(stats.wilcoxon(d).pvalue)  # scipy default
    except ValueError:
        p_scipy = float("nan")
    try:
        p_scipy_approx = float(stats.wilcoxon(d, method="approx").pvalue)
    except ValueError:
        p_scipy_approx = float("nan")
    pos = int((np.round(d, 12) > 0).sum())
    neg = int((np.round(d, 12) < 0).sum())
    zer = len(d) - pos - neg
    return dict(n=len(d), mean=mean, dz=dz, p_exact=p_exact, p_scipy=p_scipy,
                p_approx=p_scipy_approx, pos=pos, zero=zer, neg=neg)


CONTRASTS = [("C", "B"), ("B", "A"), ("D", "B")]


def cell_contrasts(sm):
    res = {}
    for p in PROJECTS:
        for m in MODELS.values():
            sids = sorted({k[2] for k in sm if k[0] == p and k[1] == m})
            for hi, lo in CONTRASTS:
                if not all((p, m, s, hi) in sm for s in sids):
                    continue
                a = [sm[(p, m, s, lo)] for s in sids]
                b = [sm[(p, m, s, hi)] for s in sids]
                res[(p, m, f"{hi}-{lo}")] = contrast(a, b)
    return res


def pooled_contrasts(sm):
    res = {}
    for m in MODELS.values():
        for hi, lo in CONTRASTS:
            keys = sorted({(k[0], k[2]) for k in sm if k[1] == m and (k[0], m, k[2], hi) in sm and (k[0], m, k[2], lo) in sm})
            a = [sm[(p, m, s, lo)] for p, s in keys]
            b = [sm[(p, m, s, hi)] for p, s in keys]
            res[(m, f"{hi}-{lo}")] = contrast(a, b)
    return res


def run_level_contrasts(rows):
    by = {(x["p"], x["m"], x["s"], x["arm"], x["run"]): x["frac"] for x in rows}
    res = {}
    for scope in ["cell", "pooled"]:
        for m in MODELS.values():
            for hi, lo in CONTRASTS:
                groups = PROJECTS if scope == "cell" else [None]
                for p in groups:
                    a, b = [], []
                    for (pp, mm, s, arm, run), v in by.items():
                        if mm != m or arm != lo or (p and pp != p):
                            continue
                        k2 = (pp, mm, s, hi, run)
                        if k2 in by:
                            a.append(v)
                            b.append(by[k2])
                    if not a:
                        continue
                    d = np.asarray(b) - np.asarray(a)
                    dd = d[d != 0]
                    p_approx = float(stats.wilcoxon(d).pvalue) if len(dd) else 1.0
                    sd = d.std(ddof=1)
                    res[(scope, p, m, f"{hi}-{lo}")] = dict(n=len(d), mean=float(d.mean()), dz=float(d.mean() / sd) if sd > 0 else float("nan"), p=p_approx)
    return res


# ---------------------------------------------------------------- invented identifiers
ID_RX = [
    re.compile(r"\b[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+\b"),            # UPPER_SNAKE env vars
    re.compile(r"(?<![A-Za-z0-9_-])--?[a-z][a-z0-9]*(?:-[a-z0-9]+)+(?:=[a-z0-9-]+)?"),  # cli / kebab options
    re.compile(r"\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+){2,}\b"),     # CamelCase class names (3+ humps)
    re.compile(r"\b[a-z]+(?:[A-Z][a-z0-9]+){1,}\b"),              # camelCase members
]
BT_RX = re.compile(r"`([^`\n]{3,80})`")


def invented_scan(recs, docs):
    """Identifier-shaped strings in requirements that occur nowhere in the full prompt."""
    per = []
    for r in recs:
        full = r["prompt_system"] + "\n" + r["prompt_user_non_doc"] + "\n" + doc_text(r, docs)
        cands, bts = set(), set()
        for q in r["requirements"]:
            t = req_text(q)
            for rx in ID_RX:
                cands |= set(rx.findall(t))
            bts |= set(BT_RX.findall(t))
        cands = {c.lstrip() for c in cands if len(c) >= 5}
        inv = sorted(c for c in cands if c not in full)
        bt_inv = sorted(b for b in bts if b not in full)
        per.append(dict(p=r["_p"], m=r["_m"], s=r["story_id"], arm=r["arm"], run=r["run"],
                        n_cand=len(cands), inv=inv, n_bt=len(bts), bt_inv=bt_inv))
    return per


# ---------------------------------------------------------------- main
def fmt(c):
    return (f"{c['mean']:+.3f}, dz {c['dz']:+.2f}, p_exact {c['p_exact']:.4f}, "
            f"p_scipy {c['p_scipy']:.4f}, p_approx {c['p_approx']:.4f} "
            f"({c['pos']}+/{c['zero']}=/{c['neg']}-)")


def main():
    stories, recs, docs = load()
    print("records kept:", len(recs), Counter(r["arm"] for r in recs))
    out = {}
    for mode in ["cs_sub", "ci_sub", "cs_tok"]:
        rows = score_records(stories, recs, docs, mode)
        sm = story_means(rows)
        cm = story_means(rows, "cnt")
        print(f"\n================ MODE {mode} ================")
        print("cell rates (mean over 3 runs, then 5 stories):")
        for p in PROJECTS:
            for m in MODELS.values():
                line = []
                for arm in ARMS:
                    v = [sm[k] for k in sm if k[0] == p and k[1] == m and k[3] == arm]
                    line.append(f"{arm}={np.mean(v):.3f}" if v else f"{arm}=--")
                cl = []
                for arm in ARMS:
                    v = [cm[k] for k in cm if k[0] == p and k[1] == m and k[3] == arm]
                    cl.append(f"{arm}={np.mean(v):.2f}" if v else f"{arm}=--")
                print(f"  {p:9s} {m:8s} frac " + " ".join(line) + " | count/req " + " ".join(cl))
        cc = cell_contrasts(sm)
        print("per-cell contrasts (story = unit):")
        for k, c in cc.items():
            print(f"  {k[0]:9s} {k[1]:8s} {k[2]}: {fmt(c)}")
        pc = pooled_contrasts(sm)
        print("pooled within model (exploratory):")
        for k, c in pc.items():
            print(f"  {k[0]:8s} {k[1]}: n={c['n']} {fmt(c)}")
        if mode == "cs_sub":
            # supported / unsupported
            print("sup / unsup distinct per record, mean over runs then stories:")
            for p in PROJECTS:
                for m in MODELS.values():
                    sp = story_means(rows, "sup")
                    us = story_means(rows, "unsup")
                    l1 = " ".join(f"{a}:{np.mean([sp[k] for k in sp if k[:2]==(p,m) and k[3]==a]):.2f}" for a in ARMS if any(k[:2]==(p,m) and k[3]==a for k in sp))
                    l2 = " ".join(f"{a}:{np.mean([us[k] for k in us if k[:2]==(p,m) and k[3]==a]):.2f}" for a in ARMS if any(k[:2]==(p,m) and k[3]==a for k in us))
                    print(f"  {p:9s} {m:8s} sup {l1} | unsup {l2}")
            print("unsupported identifiers (B/C/D), pooled, no arm shown:")
            print("  ", Counter(i for x in rows if x["arm"] != "A" for i in x["unsup_ids"]))
            # eligibility table
            print("eligible identifiers per story (subtracted ones listed):")
            seen = set()
            for x in rows:
                key = (x["p"], x["s"], x["arm"] == "A")
                if key in seen:
                    continue
                seen.add(key)
                ids = stories[(x["p"], x["s"])]["fact_sheet"]["identifiers"]
                sub = [i for i in ids if i not in x["elig"]]
                print(f"  {x['p']:9s} {x['s']} {'A' if key[2] else 'BCD'}: {len(x['elig'])}/{len(ids)} eligible; subtracted {sub}")
            # which identifiers drive hits, by arm A only (memorised) and overall
            print("arm-A cited identifiers (memorised or generic):", Counter(i for x in rows if x["arm"] == "A" for i in x["cited"]))
            hitc = Counter(i for x in rows if x["arm"] != "A" for i in x["cited"])
            print("most frequently cited ids in B/C/D (record-level, pooled):", hitc.most_common(25))
            rl = run_level_contrasts(rows)
            print("RUN as unit (scipy default p):")
            for k, c in rl.items():
                print(f"  {k}: n={c['n']} mean {c['mean']:+.3f} dz {c['dz']:+.2f} p {c['p']:.2e}")
            # mastodon only pooled across models (not independent: same stories)
            nreq = defaultdict(list)
            for x in rows:
                nreq[(x["p"], x["m"], x["arm"])].append(x["n_req"])
            print("requirements per record:", {k: round(float(np.mean(v)), 2) for k, v in nreq.items()})
        out[mode] = (sm, cc, pc)

    # invented identifiers outside the fact sheet
    inv = invented_scan(recs, docs)
    print("\n================ INVENTED identifier-shaped strings not in the full prompt ================")
    agg = defaultdict(list)
    for x in inv:
        agg[(x["p"], x["m"], x["arm"])].append(len(x["inv"]))
    for k in sorted(agg):
        print(f"  {k}: mean per record {np.mean(agg[k]):.2f}")
    byarm = defaultdict(list)
    for x in inv:
        byarm[x["arm"]].append(len(x["inv"]))
    print("  by arm:", {a: round(float(np.mean(v)), 2) for a, v in sorted(byarm.items())})
    pooled_inv = Counter(i for x in inv for i in x["inv"])
    print("  most common (pooled over arms, no arm label):", pooled_inv.most_common(40))
    print("  backtick spans: by arm (cand, not-in-prompt):",
          {a: (round(float(np.mean([x['n_bt'] for x in inv if x['arm'] == a])), 2),
               round(float(np.mean([len(x['bt_inv']) for x in inv if x['arm'] == a])), 2)) for a in ARMS})
    for p in PROJECTS:
        print("   ", p, {a: round(float(np.mean([len(x['bt_inv']) for x in inv if x['arm'] == a and x['p'] == p])), 2)
                         for a in ARMS if any(x['arm'] == a and x['p'] == p for x in inv)})
    pooled_bt = Counter(i for x in inv for i in x["bt_inv"])
    print("  backtick not-in-prompt, most common (pooled, no arm label):", pooled_bt.most_common(40))
    # upper-snake only (Mastodon env-var shape)
    us = re.compile(r"^[A-Z][A-Z0-9]*(?:_[A-Z0-9]+)+$")
    for a in ARMS:
        v = [len([i for i in x["inv"] if us.match(i)]) for x in inv if x["arm"] == a and x["p"] == "mastodon"]
        if v:
            print(f"  mastodon UPPER_SNAKE not in prompt, arm {a}: mean {np.mean(v):.2f} per record")

    # floors
    print("\nexact two-sided Wilcoxon floor: n=5 ->", 2 / 2**5, " n=10 ->", 2 / 2**10, " n=15 ->", 2 / 2**15)

    # ---- extra checks (cs_sub, the README rule)
    rows = score_records(stories, recs, docs, "cs_sub")
    sm = story_means(rows)
    cm = story_means(rows, "cnt")
    print("\n==== count of distinct documented ids per requirement: contrasts ====")
    for k, c in cell_contrasts(cm).items():
        print(f"  {k}: {fmt(c)}")
    for k, c in pooled_contrasts(cm).items():
        print(f"  pooled {k}: n={c['n']} {fmt(c)}")
    print("\n==== per-story B-A and C-B differences ====")
    for p in PROJECTS:
        for m in MODELS.values():
            sids = sorted({k[2] for k in sm if k[0] == p and k[1] == m})
            print(f"  {p} {m} B-A:", [round(sm[(p, m, s, 'B')] - sm[(p, m, s, 'A')], 3) for s in sids],
                  " C-B:", [round(sm[(p, m, s, 'C')] - sm[(p, m, s, 'B')], 3) for s in sids])
    print("\n==== pooled qwen C-B under different zero/tie handling ====")
    pc = pooled_contrasts(sm)
    m = "qwen3.8"
    keys = sorted({(k[0], k[2]) for k in sm if k[1] == m})
    d = np.array([sm[(p, m, s, 'C')] - sm[(p, m, s, 'B')] for p, s in keys])
    print("  exact midrank wilcox:", exact_wilcoxon(d, "wilcox"))
    print("  scipy pratt approx:", stats.wilcoxon(d, zero_method="pratt").pvalue)
    print("  scipy zsplit approx:", stats.wilcoxon(d, zero_method="zsplit").pvalue)
    pos, neg = int((d > 1e-12).sum()), int((d < -1e-12).sum())
    print(f"  sign test {pos}+/{neg}-:", stats.binomtest(pos, pos + neg).pvalue)
    print("  t-test:", stats.ttest_1samp(d, 0).pvalue)
    print("\n==== Mastodon only (frozen before run) ====")
    for m in MODELS.values():
        for hi, lo in CONTRASTS:
            k = ("mastodon", m, f"{hi}-{lo}")
            c = cell_contrasts(sm).get(k)
            if c:
                print(f"  {k}: {fmt(c)}")
    # average over the two models per story (stories are the independent unit)
    for hi, lo in CONTRASTS:
        sids = sorted({k[2] for k in sm if k[0] == "mastodon"})
        a = [np.mean([sm[("mastodon", m, s, lo)] for m in MODELS.values()]) for s in sids]
        b = [np.mean([sm[("mastodon", m, s, hi)] for m in MODELS.values()]) for s in sids]
        print(f"  mastodon model-averaged {hi}-{lo}: {fmt(contrast(a, b))}")
    print("\n==== B-A pooled across BOTH models, story averaged over models (15 independent stories) ====")
    for hi, lo in CONTRASTS:
        keys = sorted({(k[0], k[2]) for k in sm if (k[0], 'gemma4', k[2], hi) in sm and (k[0], 'qwen3.8', k[2], hi) in sm})
        a = [np.mean([sm[(p, mm, s, lo)] for mm in MODELS.values()]) for p, s in keys]
        b = [np.mean([sm[(p, mm, s, hi)] for mm in MODELS.values()]) for p, s in keys]
        print(f"  {hi}-{lo} n={len(keys)}: {fmt(contrast(a, b))}")
    print("\n==== run-to-run spread of B (story x model): mean SD across runs ====")
    g = defaultdict(list)
    for x in rows:
        g[(x['p'], x['m'], x['s'], x['arm'])].append(x['frac'])
    for arm in ARMS:
        v = [np.std(g[k], ddof=1) for k in g if k[3] == arm]
        print(f"  arm {arm}: mean within-story SD over runs {np.mean(v):.3f}")


if __name__ == "__main__":
    main()
