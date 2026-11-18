"""Replication, step 6: the planned analysis (protocol, section 8) and the figure.

Input: judging/final_labels_<product>.json, the private key of each sample, the generation records and the search
manifests. Output below analysis/: results.json, results.md and figure_s_difference.(png|pdf).
Only products with final labels are analysed; the output names the products that are missing.

Run from coded_project/secreqgen with PYTHONDONTWRITEBYTECODE=1 PYTHONPATH=src:scripts:
  <python> ../real_test_cases/replication_2026-11-18/scripts/repl_analysis.py
"""

from __future__ import annotations

import collections
import itertools
import json
import math
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repl_common as C  # noqa: E402

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
from tuning_lib.guard import guarded_mkdir, guarded_write_text  # noqa: E402
from tuning_lib.paths import model_slug  # noqa: E402
from tuning_lib.records import read_jsonl  # noqa: E402

SEED = 20261118
N_BOOT = 10_000
N_FLIPS = 200_000
EXACT_LIMIT = 20          # stories: exact sign-flip test up to this number, random sign vectors above it
FINAL_TEST = {"S_old": 53.0, "S_new": 84.5, "U_old": 32.7, "U_new": 4.2}   # of 100, final_test/measure2.json
REF_DIFF = FINAL_TEST["S_new"] - FINAL_TEST["S_old"]                        # 31.5 points
U_GUARD = 3.0
OUT = C.EXP / "analysis"
GROUP_TEXT = {"original": "Original three products (final test)", "search_only": "GitLab and Mattermost (search-only comparison before)",
              "new": "New products"}
OLD, NEW = "v0_old", "s1_word_3000"
SHOWN = {"mastodon": "Mastodon", "keycloak": "Keycloak", "bitwarden": "Bitwarden", "gitlab": "GitLab", "mattermost": "Mattermost",
         "grafana": "Grafana", "discourse": "Discourse", "joomla": "Joomla", "nextcloud": "Nextcloud", "strapi": "Strapi"}


def signed(x: float) -> str:
    """A whole number with its sign, with a true minus sign; zero has no sign."""
    text = f"{x:+.0f}"
    return "0" if text in ("+0", "-0") else text.replace("-", "\u2212")


def load(product: str):
    """(key, final labels, two-judge rows) of a product, or None when it has no final labels."""
    fpath = C.JUDGING / f"final_labels_{product}.json"
    if not fpath.is_file():
        return None
    key = json.loads((C.RUNS / f"rp_{product}" / "judging" / "main" / "private" / "key.json").read_text(encoding="utf-8"))
    final = json.loads(fpath.read_text(encoding="utf-8"))
    two = json.loads((C.JUDGING / f"two_judges_{product}.json").read_text(encoding="utf-8"))
    if set(final) != set(key):
        raise SystemExit(f"[FAIL] {product}: the final labels do not cover the drawn items ({len(final)} of {len(key)})")
    return key, final, two


def t_interval(values: list[float]) -> tuple[float, float | None, float | None, float | None]:
    """mean, standard error, low and high of the 95% interval (t). One value: no interval."""
    mean = statistics.fmean(values)
    if len(values) < 2:
        return mean, None, None, None
    se = statistics.stdev(values) / math.sqrt(len(values))
    half = stats.t.ppf(0.975, len(values) - 1) * se
    return mean, se, mean - half, mean + half


def sign_flip_p(by_product: dict[str, list[float]], rng: np.random.Generator) -> tuple[float, str]:
    """Two-sided sign-flip test of the mean over products of the mean story difference."""
    names = sorted(by_product)
    diffs = [np.array(by_product[n], dtype=float) for n in names]
    n_total = sum(len(d) for d in diffs)
    weights = np.concatenate([np.full(len(d), 1.0 / (len(d) * len(names))) for d in diffs])
    flat = np.concatenate(diffs) * weights
    observed = abs(flat.sum())
    if n_total <= EXACT_LIMIT:
        count = total = 0
        for signs in itertools.product((1.0, -1.0), repeat=n_total):
            total += 1
            count += abs(float(np.dot(flat, signs))) >= observed - 1e-12
        return count / total, f"exact, {total} sign vectors"
    signs = rng.choice((1.0, -1.0), size=(N_FLIPS, n_total))
    sums = np.einsum("ij,j->i", signs, flat)  # einsum, not the @ operator: numpy 1.26 on macOS prints false warnings for matmul
    hits = int((np.abs(sums) >= observed - 1e-12).sum())
    return (hits + 1) / (N_FLIPS + 1), f"{N_FLIPS} random sign vectors"


def bootstrap(by_product: dict[str, list[float]], rng: np.random.Generator) -> tuple[float, float]:
    """95% interval of the mean over products: stories drawn again inside each product."""
    sims = np.zeros(N_BOOT)
    for values in by_product.values():
        arr = np.array(values, dtype=float)
        sims += arr[rng.integers(0, len(arr), size=(N_BOOT, len(arr)))].mean(axis=1)
    sims /= len(by_product)
    low, high = np.percentile(sims, [2.5, 97.5])
    return float(low), float(high)


def kappa(a: list[str], b: list[str]) -> float | None:
    n = len(a)
    if not n:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(l) / n) * (b.count(l) / n) for l in "SGU")
    return None if pe == 1 else (po - pe) / (1 - pe)


def word(s_diff: float, u_diff: float) -> str:
    if s_diff < 0:
        return "reversed"
    if s_diff == 0:
        return "no difference"
    if s_diff < REF_DIFF / 2 or u_diff > U_GUARD:
        return "weakened"
    return "held"


def group_summary(names: list[str], story_diffs: dict[str, dict[str, list[float]]], counts: dict, rng) -> dict:
    out: dict = {"products": names, "n_stories": sum(len(story_diffs[n]["S"]) for n in names)}
    for label in ("S", "U"):
        per = {n: story_diffs[n][label] for n in names}
        product_means = [statistics.fmean(v) for v in per.values()]
        mean = statistics.fmean(product_means)
        low, high = bootstrap(per, rng)
        p, how = sign_flip_p(per, rng)
        _, se_p, low_p, high_p = t_interval(product_means)
        out[label] = {"diff_points": 100 * mean, "boot_low": 100 * low, "boot_high": 100 * high, "sign_flip_p": p, "sign_flip_method": how,
                      "products_as_sample": {"n": len(names), "se": None if se_p is None else 100 * se_p,
                                             "low": None if low_p is None else 100 * low_p, "high": None if high_p is None else 100 * high_p},
                      "products_up": sum(m > 1e-9 for m in product_means), "products_down": sum(m < -1e-9 for m in product_means),
                      "stories_up": sum(d > 1e-9 for v in per.values() for d in v), "stories_down": sum(d < -1e-9 for v in per.values() for d in v)}
    for version in (OLD, NEW):
        # each product has the same weight: mean of the product shares
        out[C.METHOD[version]] = {l: 100 * statistics.fmean(counts[n][version][l] / sum(counts[n][version].values()) for n in names) for l in "SGU"}
    return out


def analyse() -> dict:
    rng = np.random.default_rng(SEED)
    res: dict = {"seed": SEED, "final_test_reference": FINAL_TEST, "reference_diff_points": REF_DIFF, "products": {}, "missing_products": []}
    counts: dict = {}
    story_diffs: dict[str, dict[str, list[float]]] = {}
    by_model: dict = collections.defaultdict(collections.Counter)
    u_kinds: dict = collections.defaultdict(collections.Counter)
    sources = collections.Counter()
    seat_a, seat_b = [], []
    alt_counts: dict = collections.defaultdict(collections.Counter)   # without the decisions of the main session
    yields: dict = collections.defaultdict(list)
    for name, product in C.PRODUCTS.items():
        loaded = load(name)
        if loaded is None:
            res["missing_products"].append(name)
            continue
        key, final, two = loaded
        cell = collections.defaultdict(collections.Counter)             # (story, version) -> labels
        counts[name] = {OLD: collections.Counter(), NEW: collections.Counter()}
        for q, k in key.items():
            f = final[q]
            cell[(k["story_id"], k["version"])][f["label"]] += 1
            counts[name][k["version"]][f["label"]] += 1
            by_model[(k["version"], k["model"])][f["label"]] += 1
            if f["label"] == "U":
                u_kinds[k["version"]][f["kind"]] += 1
            sources[f["source"]] += 1
            seat_a.append(two[q]["seat1"]["label"])
            seat_b.append(two[q]["seat2"]["label"])
            alt = f["opus"] if f["source"] == "main session" and f.get("opus") else f["label"]
            alt_counts[k["version"]][alt] += 1
        stories = sorted({s for s, _ in cell})
        diffs = {"S": [], "U": []}
        per_story = {}
        for s in stories:
            o, n = cell[(s, OLD)], cell[(s, NEW)]
            row = {}
            for label in ("S", "U"):
                so, sn = o[label] / sum(o.values()), n[label] / sum(n.values())
                diffs[label].append(sn - so)
                row[label] = {"old": [o[label], sum(o.values())], "new": [n[label], sum(n.values())], "diff_points": 100 * (sn - so)}
            per_story[s] = row
        story_diffs[name] = diffs
        entry: dict = {"group": product.group, "n_stories": len(stories), "stories": per_story}
        for version in (OLD, NEW):
            c = counts[name][version]
            total = sum(c.values())
            entry[C.METHOD[version]] = {"n": total, **{l: c[l] for l in "SGU"}, **{f"{l}_share": 100 * c[l] / total for l in "SGU"}}
        for label in ("S", "U"):
            mean, se, low, high = t_interval(diffs[label])
            pooled = entry["NEW"][f"{label}_share"] - entry["OLD"][f"{label}_share"]
            entry[f"{label}_diff"] = {"pooled_points": pooled, "story_mean_points": 100 * mean, "se": None if se is None else 100 * se,
                                      "low": None if low is None else 100 * low, "high": None if high is None else 100 * high,
                                      "stories_up": sum(d > 1e-9 for d in diffs[label]), "stories_equal": sum(abs(d) <= 1e-9 for d in diffs[label]),
                                      "stories_down": sum(d < -1e-9 for d in diffs[label])}
        entry["word"] = word(entry["S_diff"]["pooled_points"], entry["U_diff"]["pooled_points"])
        # records: answers, failed attempts, empty answers; requirements for one answer
        run = {"answers_ok": 0, "attempts_failed": 0, "answers_with_no_requirement": 0, "answers_after_a_retry": 0}
        for model in C.MODELS:
            n_req = collections.defaultdict(list)
            for rec in read_jsonl(C.RUNS / f"rp_{name}" / name / model_slug(model) / "records.jsonl"):
                if rec.get("error") is not None:
                    run["attempts_failed"] += 1
                    continue
                run["answers_ok"] += 1
                run["answers_after_a_retry"] += rec.get("attempt", 1) > 1
                run["answers_with_no_requirement"] += not rec.get("requirements")
                n_req[rec["config_id"]].append(len(rec.get("requirements") or []))
            for version, values in n_req.items():
                yields[(name, version, model)] = values
        entry["run"] = run
        search = {"stories_without_documentation_old_search": 0, "story_model_pairs": 0, "pairs_without_code_hit": 0}
        for model in C.MODELS:
            mpath = C.OLD_SEARCH / name / model_slug(model) / "manifest.json"
            if mpath.is_file():
                for row in json.loads(mpath.read_text(encoding="utf-8"))["per_story"].values():
                    search["story_model_pairs"] += 1
                    search["stories_without_documentation_old_search"] += row["fallback_text"] or row["documentation_passages"] == 0
                    search["pairs_without_code_hit"] += row["code_hits"] == 0
        entry["search"] = search
        res["products"][name] = entry
    done = list(res["products"])
    if not done:
        return res
    groups = {"all products": done, "original three": [n for n in done if C.PRODUCTS[n].group == "original"],
              "other products": [n for n in done if C.PRODUCTS[n].group != "original"],
              "GitLab and Mattermost": [n for n in done if C.PRODUCTS[n].group == "search_only"],
              "new products": [n for n in done if C.PRODUCTS[n].group == "new"]}
    res["groups"] = {g: group_summary(names, story_diffs, counts, rng) for g, names in groups.items() if names}
    res["by_model"] = {f"{C.METHOD[v]} {m}": {"n": sum(c.values()), **{l: 100 * c[l] / sum(c.values()) for l in "SGU"}} for (v, m), c in sorted(by_model.items())}
    res["u_kinds"] = {C.METHOD[v]: dict(c) for v, c in u_kinds.items()}
    res["judges"] = {"n_items": len(seat_a), "two_judges_equal_share": 100 * sum(a == b for a, b in zip(seat_a, seat_b)) / len(seat_a),
                     "kappa": kappa(seat_a, seat_b), "source_of_final_label": dict(sources),
                     "without_main_session_decisions": {C.METHOD[v]: {l: 100 * c[l] / sum(c.values()) for l in "SGU"} for v, c in alt_counts.items()}}
    per_answer = {}
    for version in (OLD, NEW):
        per_model = []
        for model in C.MODELS:
            c = by_model[(version, model)]
            n_mean = statistics.fmean(statistics.fmean(yields[(n, version, model)]) for n in done if yields[(n, version, model)])
            per_model.append({"requirements": n_mean, **{l: n_mean * c[l] / sum(c.values()) for l in "SGU"}})
        per_answer[C.METHOD[version]] = {k: statistics.fmean(pm[k] for pm in per_model) for k in ("requirements", "S", "G", "U")}
    res["per_answer"] = per_answer
    return res


def fmt(x: float | None, sign: bool = False) -> str:
    return "n/a" if x is None else (f"{x:+.1f}" if sign else f"{x:.1f}")


def fmt_p(p: float) -> str:
    return "below 0.0001" if p < 0.0001 else f"{p:.4f}"


def render_md(res: dict) -> str:
    lines = ["# Replication: results of the planned analysis", "",
             "Made by `scripts/repl_analysis.py`. S = specific to the product and supported by its sources. G = general. U = wrong, not supported or not usable.",
             "A difference is NEW minus OLD in percentage points. The interval of a product comes from its 5 story differences (t, 95%); it is rough.", ""]
    if res["missing_products"]:
        lines += [f"**Not in this analysis (no labels yet):** {', '.join(res['missing_products'])}.", ""]
    lines += ["## Each product", "",
              "| Product | Group | S, OLD | S, NEW | S difference (95% interval) | Stories up / equal / down | U, OLD | U, NEW | U difference | G, OLD | G, NEW | Word |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for name, e in res["products"].items():
        o, n, sd, ud = e["OLD"], e["NEW"], e["S_diff"], e["U_diff"]
        lines.append(f"| {name} | {e['group']} | {o['S']}/{o['n']} ({o['S_share']:.0f}%) | {n['S']}/{n['n']} ({n['S_share']:.0f}%) | "
                     f"{fmt(sd['pooled_points'], True)} ({fmt(sd['low'], True)} to {fmt(sd['high'], True)}) | {sd['stories_up']} / {sd['stories_equal']} / {sd['stories_down']} | "
                     f"{o['U']}/{o['n']} ({o['U_share']:.0f}%) | {n['U']}/{n['n']} ({n['U_share']:.0f}%) | {fmt(ud['pooled_points'], True)} | "
                     f"{o['G']}/{o['n']} ({o['G_share']:.0f}%) | {n['G']}/{n['n']} ({n['G_share']:.0f}%) | {e['word']} |")
    lines += ["", "## Groups (each product has the same weight)", "",
              "| Group | Products | Stories | S, OLD | S, NEW | S difference (bootstrap 95%) | p (sign flip) | Products up / down | U, OLD | U, NEW | U difference (bootstrap 95%) | p (sign flip) |",
              "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for g, e in res.get("groups", {}).items():
        s, u = e["S"], e["U"]
        lines.append(f"| {g} | {len(e['products'])} | {e['n_stories']} | {e['OLD']['S']:.1f}% | {e['NEW']['S']:.1f}% | {fmt(s['diff_points'], True)} ({fmt(s['boot_low'], True)} to {fmt(s['boot_high'], True)}) | "
                     f"{fmt_p(s['sign_flip_p'])} | {s['products_up']} / {s['products_down']} | {e['OLD']['U']:.1f}% | {e['NEW']['U']:.1f}% | "
                     f"{fmt(u['diff_points'], True)} ({fmt(u['boot_low'], True)} to {fmt(u['boot_high'], True)}) | {fmt_p(u['sign_flip_p'])} |")
    if "groups" in res:
        a = res["groups"]["all products"]["S"]["products_as_sample"]
        lines += ["", f"Products as the sample (all products, S difference): standard error {fmt(a['se'])}, 95% interval {fmt(a['low'], True)} to {fmt(a['high'], True)} (t over {a['n']} products).",
                  f"Reference: the final test gave S {FINAL_TEST['S_old']} against {FINAL_TEST['S_new']} of 100 (difference {REF_DIFF:+.1f}) and U {FINAL_TEST['U_old']} against {FINAL_TEST['U_new']} of 100.", ""]
        lines += ["## Each model (all analysed products together)", "", "| Method and model | Items | S | G | U |", "|---|---|---|---|---|"]
        for k, e in res["by_model"].items():
            lines.append(f"| {k} | {e['n']} | {e['S']:.1f}% | {e['G']:.1f}% | {e['U']:.1f}% |")
        lines += ["", "## One answer (mean of the two models)", "", "| Method | Requirements | S | G | U |", "|---|---|---|---|---|"]
        for k, e in res["per_answer"].items():
            lines.append(f"| {k} | {e['requirements']:.2f} | {e['S']:.2f} | {e['G']:.2f} | {e['U']:.2f} |")
        lines += ["", "## Kinds of U", "", "| Method | " + " | ".join(k for k in ("name_not_found", "unsupported_detail", "wrong_fact", "wrong_name_form", "wrong_purpose_or_case", "not_usable")) + " |",
                  "|---|---|---|---|---|---|---|"]
        for m, c in res["u_kinds"].items():
            lines.append(f"| {m} | " + " | ".join(str(c.get(k, 0)) for k in ("name_not_found", "unsupported_detail", "wrong_fact", "wrong_name_form", "wrong_purpose_or_case", "not_usable")) + " |")
        j = res["judges"]
        lines += ["", "## Judges", "", f"- Items: {j['n_items']}. The two judges gave the same label for {j['two_judges_equal_share']:.1f} of 100 (kappa {j['kappa']:.2f}).",
                  f"- Source of the final label: {j['source_of_final_label']}.",
                  f"- With the label of the third judge in place of each decision of the main session: {json.dumps({m: {l: round(v, 1) for l, v in c.items()} for m, c in j['without_main_session_decisions'].items()})}.", ""]
        lines += ["## Runs and searches", "", "| Product | Answers | Failed attempts | Answers after a new attempt | Answers with no requirement | Old search: story and model pairs with no documentation | Pairs with no code hit |",
                  "|---|---|---|---|---|---|---|"]
        for name, e in res["products"].items():
            r, s = e["run"], e["search"]
            lines.append(f"| {name} | {r['answers_ok']} | {r['attempts_failed']} | {r['answers_after_a_retry']} | {r['answers_with_no_requirement']} | "
                         f"{s['stories_without_documentation_old_search']} of {s['story_model_pairs']} | {s['pairs_without_code_hit']} of {s['story_model_pairs']} |")
    return "\n".join(lines) + "\n"


def figure(res: dict) -> None:
    """One figure with two panels on the same scale: the planned panel (difference of the S share) and, beside it, the
    difference of the U share (wrong, not supported or not usable). Addendum 4 of the protocol records the second panel."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    ink, ink2, muted, grid, axis, surface = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7", "#fcfcfb"
    colour = {"original": "#2a78d6", "search_only": "#eb6834", "new": "#1baf7a"}   # fixed order of the palette, one hue for each group
    rows: list[tuple] = []   # (kind, text, entry)
    for group in ("original", "search_only", "new"):
        names = [n for n, e in res["products"].items() if e["group"] == group]
        if not names:
            continue
        rows.append(("head", GROUP_TEXT[group], group))
        rows += [("product", n, res["products"][n]) for n in names]
    rows.append(("head", "All analysed products (same weight for each product)", None))
    rows.append(("all", "Overall", res["groups"]["all products"]))
    height = 0.42 * len(rows) + 2.15
    fig, axes = plt.subplots(1, 2, figsize=(12.6, height), dpi=200, sharey=True)
    fig.patch.set_facecolor(surface)
    panels = (("S", "Specific to the product and supported (S)", REF_DIFF, "higher is better"),
              ("U", "Wrong, not supported or not usable (U)", FINAL_TEST["U_new"] - FINAL_TEST["U_old"], "lower is better"))
    for ax, (label, title, ref, hint) in zip(axes, panels):
        ax.set_facecolor(surface)
        y = len(rows)
        ticks = []
        for kind, text, e in rows:
            y -= 1
            if kind == "head":
                ax.axhspan(y - 0.45, y + 0.4, color=surface, zorder=5)   # the grid does not cross the row of a group title
                if label == "S":
                    ax.text(-0.52, y - 0.05, text, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=9.5, color=ink,
                            fontweight="bold", zorder=6, clip_on=False)
                continue
            if kind == "product":
                d, low, high = e[f"{label}_diff"]["pooled_points"], e[f"{label}_diff"]["low"], e[f"{label}_diff"]["high"]
                c, marker, size = colour[e["group"]], "o", 7
                note = f"{signed(d)}   {e['OLD'][label]}/{e['OLD']['n']} to {e['NEW'][label]}/{e['NEW']['n']}"
            else:
                d, low, high = e[label]["diff_points"], e[label]["boot_low"], e[label]["boot_high"]
                c, marker, size = ink, "D", 7.5
                note = f"{signed(d)}   {e['OLD'][label]:.0f}% to {e['NEW'][label]:.0f}%"
            if low is not None:
                ax.plot([max(low, -100), min(high, 100)], [y, y], color=c, lw=2, solid_capstyle="round", zorder=3)
            ax.plot([d], [y], marker=marker, ms=size, color=c, mec=surface, mew=1.2, zorder=4)
            ax.text(1.02, y, note, transform=ax.get_yaxis_transform(), ha="left", va="center", fontsize=8.5, color=ink2)
            ticks.append((y, SHOWN.get(text, text)))
        ax.axvline(0, color=axis, lw=1.2, zorder=1)
        ax.axvline(ref, color=muted, lw=1.2, ls=(0, (4, 3)), zorder=1)
        top = len(rows) - 0.42
        if ref > 0:
            ax.text(ref + 2, top, f"final test: {signed(ref)[0]}{abs(ref):.1f}", ha="left", va="bottom", fontsize=8.5, color=ink2)
            ax.text(-2, top, "no difference", ha="right", va="bottom", fontsize=8.5, color=ink2)
        else:
            ax.text(ref - 2, top, f"final test: {signed(ref)[0]}{abs(ref):.1f}", ha="right", va="bottom", fontsize=8.5, color=ink2)
            ax.text(2, top, "no difference", ha="left", va="bottom", fontsize=8.5, color=ink2)
        ax.set_title(f"{title}: {hint}", fontsize=10, color=ink, loc="left", pad=20)
        ax.set_yticks([t[0] for t in ticks])
        ax.set_yticklabels([t[1] for t in ticks], fontsize=9.5, color=ink)
        ax.set_ylim(-0.7, len(rows) - 0.4)
        ax.set_xlim(-100, 100)
        ax.set_xticks(range(-100, 101, 50))
        ax.tick_params(axis="x", colors=muted, labelsize=8.5, length=0)
        ax.tick_params(axis="y", length=0, pad=10)
        ax.grid(axis="x", color=grid, lw=0.8, zorder=0)
        for side in ("top", "right", "left", "bottom"):
            ax.spines[side].set_visible(False)
        ax.set_xlabel("NEW minus OLD (percentage points)", fontsize=9, color=ink2, labelpad=6)
    fig.suptitle("New method minus old method, for each product: share of the judged requirements with each label",
                 x=0.012, y=0.985, ha="left", fontsize=11.5, color=ink, fontweight="bold")
    fig.text(0.012, 0.012, "Point: difference of the shares of the judged sample (the counts beside it: OLD to NEW). Line: 95% interval (a product: t interval over its 5 stories, rough;\n"
                           "overall: bootstrap over stories). Labels by AI judges (two Sonnet, one Opus for disputes). 30 judged requirements for each method and product.",
             fontsize=7.5, color=muted, ha="left", va="bottom")
    fig.subplots_adjust(left=0.2, right=0.87, top=1 - 0.95 / height, bottom=1.05 / height, wspace=0.62)
    for ext in ("png", "pdf"):
        C.GUARD.check(OUT / f"figure_s_difference.{ext}")
        fig.savefig(OUT / f"figure_s_difference.{ext}", facecolor=surface)
    plt.close(fig)


def main() -> int:
    res = analyse()
    guarded_mkdir(OUT, guard=C.GUARD)
    guarded_write_text(OUT / "results.json", json.dumps(res, indent=1) + "\n", guard=C.GUARD)
    guarded_write_text(OUT / "results.md", render_md(res), guard=C.GUARD)
    if res["products"]:
        figure(res)
    print(f"analysed: {', '.join(res['products']) or 'none'}; missing: {', '.join(res['missing_products']) or 'none'}")
    print("written: analysis/results.json, analysis/results.md" + (", analysis/figure_s_difference.png and .pdf" if res["products"] else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
