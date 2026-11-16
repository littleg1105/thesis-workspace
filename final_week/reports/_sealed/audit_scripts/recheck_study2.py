"""Independent read-only recomputation of Study 2 (examiner audit).

Prints aggregate numbers only. Never opens review/review_key.json.
"""
import glob
import json
import math
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

S2 = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases/study2")
FIELDS = ("title", "description", "rationale", "implementation_notes")

# identifiers an examiner would call generic (standard / framework / English), not project-specific
GENERIC = {
    "strict", "non-strict", "Approved Mode", "pbkdf2-sha512", "pbkdf2-sha256", "BCFIPS", "bcfks", "BCFKS",
    "bc-fips", "bctls-fips", "bcpkix-fips", "bcutil-fips", "http-enabled",
    "/connect/token", "deviceType", "deviceName", "deviceIdentifier",
    "NotFoundException", "NotFoundError", "context.Succeed", "HandleRequirementAsync",
    "AuthorizationHandlerContext", "AddScoped<IAuthorizationHandler", "AuthorizeAsync",
    "prf", "hmac-secret", "credentialId", "rpId", "userHandle", "allowCredentials", "residentKey",
    "Command Query Separation", "primitive obsession", "MasterKey", "Collection-Synchronization",
}
PREFIXES = {"OIDC_", "${vault.", "@uid@", "bootstrap-admin"}


def req_text(r):
    p = [str(r.get(f) or "") for f in FIELDS]
    p += [str(x) for x in (r.get("acceptance_criteria") or [])]
    p += [str(x) for x in (r.get("source_references") or [])]
    return "\n".join(p)


def found_sub(text, ids):
    return {t for t in ids if t and t in text}


def found_wb(text, ids):
    out = set()
    for t in ids:
        if not t:
            continue
        if re.search(r"(?<![A-Za-z0-9_])" + re.escape(t) + r"(?![A-Za-z0-9_])", text):
            out.add(t)
    return out


def load_records(path):
    latest = {}
    for line in open(path):
        if line.strip():
            r = json.loads(line)
            latest[(r["story_id"], r["arm"], r["run"])] = r
    return [r for r in latest.values() if not r.get("error")]


def doc_ctx(rec, rdir, frozen, cache):
    ref = rec.get("doc_context_ref")
    if ref is None:
        return ""
    if ref.startswith("frozen"):
        c = frozen.get(rec["story_id"], {}).get("context", "")
        if ref == "frozen+tokens":
            c = json.dumps(rec.get("extracted_tokens", [])) + "\n" + c
        return c
    if ref == "corpus_D.txt":
        if rdir not in cache:
            cache[rdir] = (rdir / "corpus_D.txt").read_text(errors="ignore")
        return cache[rdir]
    return ""


def sign_p(diffs):
    nz = [d for d in diffs if abs(d) > 1e-12]
    n = len(nz)
    if n == 0:
        return float("nan"), 0, 0
    pos = sum(d > 0 for d in nz)
    k = min(pos, n - pos)
    return min(1.0, 2 * sum(math.comb(n, j) for j in range(k + 1)) / 2 ** n), pos, n - pos


def dz(diffs):
    if len(diffs) < 2:
        return float("nan")
    sd = statistics.stdev(diffs)
    return statistics.fmean(diffs) / sd if sd > 0 else float("nan")


def main():
    variants = {"as_registered": (found_sub, set()), "word_boundary": (found_wb, set()),
                "wb_minus_generic": (found_wb, GENERIC)}
    cell = {v: defaultdict(list) for v in variants}  # (project, model, story, arm) -> list of frac
    strict_only_hits = defaultdict(int)
    prefix_only_hits = defaultdict(int)
    n_reqs = defaultdict(list)
    cover = defaultdict(dict)  # (project, model, story) -> {B: n in passages, D: n in corpus, sheet}
    unsup_wb = defaultdict(int)
    for proj in ("mastodon", "keycloak", "bitwarden"):
        sheets = {s["id"]: s["fact_sheet"] for s in json.load(open(S2 / proj / "stories.json"))["stories"]}
        for rdir in sorted((S2 / proj / "results").iterdir()):
            frozen = json.loads((rdir / "retrieval_frozen.json").read_text())
            cache = {}
            for rec in load_records(rdir / "records.jsonl"):
                ids_all = sheets[rec["story_id"]]["identifiers"]
                model = rec["model"].split(":")[0]
                arm = rec["arm"]
                ctx = doc_ctx(rec, rdir, frozen, cache)
                key_cov = (proj, model, rec["story_id"])
                cover[key_cov]["sheet"] = len(ids_all)
                if arm == "B":
                    cover[key_cov]["B"] = len(found_sub(ctx, ids_all))
                if arm == "D":
                    cover[key_cov]["D"] = len(found_sub(ctx, ids_all))
                reqs = rec.get("requirements", [])
                n_reqs[(proj, arm)].append(len(reqs))
                for v, (fn, drop) in variants.items():
                    ids = [i for i in ids_all if i not in drop]
                    given = fn(rec.get("prompt_system", "") + "\n" + rec.get("prompt_user_non_doc", ""), ids)
                    indocs = fn(ctx, ids) if ctx else set()
                    flags = []
                    for r in reqs:
                        att = fn(req_text(r), ids) - given
                        flags.append(1 if att else 0)
                        if v == "as_registered" and att:
                            if att <= {"strict", "non-strict"}:
                                strict_only_hits[(proj, arm)] += 1
                            if att <= PREFIXES:
                                prefix_only_hits[(proj, arm)] += 1
                        if v == "word_boundary" and arm != "A":
                            unsup_wb[(proj, arm)] += len(att - indocs)
                    frac = sum(flags) / len(flags) if flags else 0.0
                    cell[v][(proj, model, rec["story_id"], arm)].append(frac)
    # per-cell means and contrasts
    for v in variants:
        print(f"\n=== variant {v}")
        means = {k: statistics.fmean(x) for k, x in cell[v].items()}
        for proj in ("mastodon", "keycloak", "bitwarden"):
            for model in ("gemma4", "qwen3.8"):
                row = []
                for arm in "ABCD":
                    xs = [m for (p, mo, s, a), m in means.items() if p == proj and mo == model and a == arm]
                    row.append(f"{arm}={statistics.fmean(xs):.2f}" if xs else f"{arm}=--")
                stories = sorted({s for (p, mo, s, a) in means if p == proj and mo == model})
                cons = []
                for x, y in (("C", "B"), ("B", "A"), ("D", "B")):
                    d = [means[(proj, model, s, x)] - means[(proj, model, s, y)] for s in stories
                         if (proj, model, s, x) in means and (proj, model, s, y) in means]
                    if d:
                        p, pos, neg = sign_p(d)
                        cons.append(f"{x}-{y} {statistics.fmean(d):+.2f} dz {dz(d):+.2f} ({pos}+/{neg}-)")
                print(f"{proj:9s} {model:8s} " + " ".join(row) + " | " + " | ".join(cons))
        for model in ("gemma4", "qwen3.8"):
            for x, y in (("C", "B"), ("B", "A"), ("D", "B")):
                d = [means[(p, mo, s, x)] - means[(p, mo, s, y)] for (p, mo, s, a) in means
                     if mo == model and a == x and (p, mo, s, y) in means]
                p, pos, neg = sign_p(d)
                print(f"POOLED {model:8s} {x}-{y}: n={len(d)} mean {statistics.fmean(d):+.3f} dz {dz(d):+.2f} "
                      f"{pos}+/{neg}- sign-test p={p:.5f}")
    print("\n=== requirements whose ONLY attributable citation is 'strict'/'non-strict' (substring):")
    print(dict(strict_only_hits))
    print("=== requirements whose ONLY attributable citation is a prefix id (OIDC_, ${vault., @uid@, bootstrap-admin):")
    print(dict(prefix_only_hits))
    print("=== distinct cited fact-sheet ids absent from supplied docs, word-boundary, summed over records:")
    print(dict(unsup_wb))
    print("\n=== mean requirements per record by project x arm")
    for k in sorted(n_reqs):
        print(k, round(statistics.fmean(n_reqs[k]), 2), "min", min(n_reqs[k]))
    print("\n=== fact-sheet identifiers present in frozen passages (B) and corpus (D), per project x model")
    agg = defaultdict(lambda: [0, 0, 0, 0])
    for (p, m, s), c in cover.items():
        a = agg[(p, m)]
        a[0] += c.get("sheet", 0)
        a[1] += c.get("B", 0)
        a[2] += c.get("D", 0)
        a[3] += 1
    for k, (sh, b, d, n) in sorted(agg.items()):
        print(k, f"stories={n} sheet_ids={sh} in_B_passages={b} ({b/sh:.0%}) in_D_corpus={d} ({d/sh:.0%})")
    zero_b = [(p, m, s) for (p, m, s), c in cover.items() if c.get("B", 0) == 0]
    print("story x model with ZERO fact-sheet ids in frozen passages:", len(zero_b), sorted(zero_b))


if __name__ == "__main__":
    sys.exit(main())
