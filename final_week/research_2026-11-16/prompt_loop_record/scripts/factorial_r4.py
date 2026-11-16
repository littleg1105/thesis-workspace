"""Round 4: read the 2 by 2 design (fact x hits) on the base v3_pn_render, and the render step against v2_passage_notes.

Usage: python factorial_r4.py <judgments file> <key file>
Story value of a version = mean over the two models of the cell value; cell value = mean over the judges.
An effect is the mean of the 10 story differences, with the standard error over the stories.
Read only, except one result file in the scratch folder.
"""
import collections
import json
import math
import sys
from pathlib import Path

SP = Path("/private/tmp/claude-501/-Users-georgeg-Documents-Uni-Docs-Thesis/27344948-045a-4aa9-b434-27da2b8542da/scratchpad/build_lab")
judg = json.load(open(sys.argv[1], encoding="utf-8"))
key = json.load(open(sys.argv[2], encoding="utf-8"))

A, B, C, D, F = "v2_passage_notes", "v3_pn_render", "v3_pn_render_fact", "v3_pn_render_hits", "v3_pn_render_fact_hits"
VERSIONS = [A, B, C, D, F]

# cell[(version, model, story)][judge] = Counter of labels
cell = collections.defaultdict(lambda: collections.defaultdict(collections.Counter))
kinds = collections.defaultdict(collections.Counter)
for story, seats in judg.items():
    for seat, rows in seats.items():
        for r in rows:
            k = key[r["qid"]]
            cell[(k["version"], k["model"], k["story_id"])][seat][r["label"]] += 1
            if r["label"] == "U":
                kinds[k["version"]][r.get("kind") or "?"] += 1 / max(1, len(seats))

stories = sorted({k["story_id"] for k in key.values()})
models = sorted({k["model"] for k in key.values()})


def cell_value(v, m, s, metric):
    vals = []
    for seat, c in cell[(v, m, s)].items():
        n = sum(c.values())
        if not n:
            continue
        sh = {x: c[x] / n for x in "SGU"}
        vals.append({"s": sh["S"], "g": sh["G"], "u": sh["U"], "net": sh["S"] - sh["U"]}[metric])
    return sum(vals) / len(vals) if vals else None


def story_value(v, s, metric, only_models=None):
    vals = [cell_value(v, m, s, metric) for m in (only_models or models)]
    vals = [x for x in vals if x is not None]
    return sum(vals) / len(vals) if vals else None


def mean_se(xs):
    xs = [x for x in xs if x is not None]
    n = len(xs)
    if n < 2:
        return (xs[0] if xs else float("nan")), float("nan"), n
    m = sum(xs) / n
    var = sum((x - m) ** 2 for x in xs) / (n - 1)
    return m, math.sqrt(var / n), n


L = ["# Round 4 (screening): the 2 by 2 design and the render step", ""]
L += ["## S, G, U of 100 for each version", "", "| version | model | S | G | U | score (S - U) |", "|---|---|---|---|---|---|"]
for v in VERSIONS:
    for ms, name in [([m], m) for m in models] + [(models, "both")]:
        vals = {}
        for metric in ("s", "g", "u", "net"):
            xs = [story_value(v, s, metric, ms) for s in stories]
            xs = [x for x in xs if x is not None]
            vals[metric] = 100 * sum(xs) / len(xs) if xs else float("nan")
        L.append(f"| {v} | {name} | {vals['s']:.1f} | {vals['g']:.1f} | {vals['u']:.1f} | {vals['net']:.1f} |")


def effect(name, fn, subset=None):
    rows = []
    for metric in ("net", "s", "g", "u"):
        ds = [fn(s, metric) for s in (subset or stories)]
        m, se, n = mean_se(ds)
        up = sum(1 for d in ds if d is not None and d > 1e-9)
        down = sum(1 for d in ds if d is not None and d < -1e-9)
        ratio = m / se if se and se == se and se > 0 else float("nan")
        rows.append(f"| {name} | {metric} | {n} | {100 * m:+.1f} | {100 * se:.1f} | {ratio:+.2f} | {up} | {down} |")
    return rows


def sv(v, s, metric):
    return story_value(v, s, metric)


def d_render(s, metric):
    a, b = sv(A, s, metric), sv(B, s, metric)
    return None if a is None or b is None else b - a


def d_fact(s, metric):
    xs = [sv(v, s, metric) for v in (B, C, D, F)]
    return None if any(x is None for x in xs) else ((xs[1] + xs[3]) - (xs[0] + xs[2])) / 2


def d_hits(s, metric):
    xs = [sv(v, s, metric) for v in (B, C, D, F)]
    return None if any(x is None for x in xs) else ((xs[2] + xs[3]) - (xs[0] + xs[1])) / 2


def d_inter(s, metric):
    xs = [sv(v, s, metric) for v in (B, C, D, F)]
    return None if any(x is None for x in xs) else (xs[3] - xs[2]) - (xs[1] - xs[0])


def d_full(s, metric):
    a, f = sv(A, s, metric), sv(F, s, metric)
    return None if a is None or f is None else f - a


head = ["", "| effect | measure | stories | mean difference (points) | standard error | ratio | stories up | stories down |", "|---|---|---|---|---|---|---|---|"]
L += ["", "## Effects over the 10 stories"] + head
L += effect("render: B minus A", d_render)
L += effect("fact: (C + F) minus (B + D), halved", d_fact)
L += effect("hits: (D + F) minus (B + C), halved", d_hits)
L += effect("fact and hits together change more than the sum (interaction)", d_inter)
L += effect("all three changes: F minus A", d_full)
kc = [s for s in stories if s.startswith("KC")]
mt = [s for s in stories if s.startswith("MT")]
L += ["", "## The render step on the Keycloak stories only"] + head + effect("render: B minus A", d_render, kc)
L += ["", "## The hits change on the Mastodon stories only (the only stories where a hit can stay)"] + head + effect("hits", d_hits, mt)
L += ["", "## Effects for each model (score only)", "", "| effect | model | mean difference (points) | standard error | ratio |", "|---|---|---|---|---|"]
for name, vs in (("render: B minus A", None), ("fact", "fact"), ("hits", "hits")):
    for m in models:
        ds = []
        for s in stories:
            def val(v):
                return story_value(v, s, "net", [m])
            if vs is None:
                a, b = val(A), val(B)
                ds.append(None if a is None or b is None else b - a)
            else:
                xs = [val(v) for v in (B, C, D, F)]
                if any(x is None for x in xs):
                    ds.append(None)
                elif vs == "fact":
                    ds.append(((xs[1] + xs[3]) - (xs[0] + xs[2])) / 2)
                else:
                    ds.append(((xs[2] + xs[3]) - (xs[0] + xs[1])) / 2)
        mm, se, n = mean_se(ds)
        ratio = mm / se if se and se == se and se > 0 else float("nan")
        L.append(f"| {name} | {m} | {100 * mm:+.1f} | {100 * se:.1f} | {ratio:+.2f} |")
L += ["", "## S / G / U counts for each story (both models; one judge)", "", "| story | " + " | ".join(VERSIONS) + " |", "|---|" + "---|" * len(VERSIONS)]
for s in stories:
    row = []
    for v in VERSIONS:
        c = collections.Counter()
        for m in models:
            for seat, cc in cell[(v, m, s)].items():
                c.update(cc)
        row.append(f"{c['S']}/{c['G']}/{c['U']}")
    L.append(f"| {s} | " + " | ".join(row) + " |")
L += ["", "## Kinds of U for each version (mean over the judges)", "", "| version | " + " | ".join(["unsupported_detail", "wrong_purpose_or_case", "name_not_found", "wrong_fact", "wrong_name_form", "not_usable"]) + " |", "|---|---|---|---|---|---|---|"]
for v in VERSIONS:
    L.append(f"| {v} | " + " | ".join(f"{kinds[v][x]:.1f}" for x in ["unsupported_detail", "wrong_purpose_or_case", "name_not_found", "wrong_fact", "wrong_name_form", "not_usable"]) + " |")
out = SP / "factorial_r4_result.md"
out.write_text("\n".join(L) + "\n", encoding="utf-8")
print("\n".join(L))
print("file:", out)
