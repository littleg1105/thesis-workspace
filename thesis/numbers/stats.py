"""The one statistics module for the thesis numbers (fixed on 14 November 2026).

Pure Python, no third-party import, so each result is the same on each machine.
The method for each function is fixed in thesis/analysis_lock.md. Do not add a
second way to compute the same thing.

Self-test (compares with scipy when scipy is installed):
    coded_project/secreqgen/.venv/bin/python thesis/numbers/stats.py
"""

from __future__ import annotations

import math
import random
from collections import Counter
from typing import Iterable, Sequence

# Two values closer than TOL count as equal. So a difference below TOL is a zero,
# and two absolute differences closer than TOL are a tie.
TOL = 1e-9


# --------------------------------------------------------------------------- #
# Paired tests and effect sizes
# --------------------------------------------------------------------------- #
def wilcoxon_exact(diffs: Iterable[float]) -> dict:
    """Exact two-sided Wilcoxon signed-rank test for paired differences.

    Rules (analysis lock): differences equal to zero are dropped and n is
    reduced; tied absolute values get the mean of their ranks; the p-value comes
    from the full list of the 2^n sign patterns, never from a normal
    approximation. So the result is exact also when there are ties.

    Returns n_total, n_used, n_pos, n_neg, n_zero, w_plus, w_minus, p,
    and p_min (the smallest two-sided p that n_used differences can give).
    """
    d_all = [float(x) for x in diffs]
    d = [x for x in d_all if abs(x) > TOL]
    n = len(d)
    out = {
        "n_total": len(d_all),
        "n_used": n,
        "n_pos": sum(x > 0 for x in d),
        "n_neg": sum(x < 0 for x in d),
        "n_zero": len(d_all) - n,
        "w_plus": 0.0,
        "w_minus": 0.0,
        "p": 1.0,
        "p_min": 1.0 if n == 0 else min(1.0, 2.0 / 2**n),
    }
    if n == 0:
        return out

    # Mean ranks of |d|. Values closer than TOL count as a tie.
    order = sorted(range(n), key=lambda i: abs(d[i]))
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and abs(abs(d[order[j + 1]]) - abs(d[order[i]])) <= TOL:
            j += 1
        mean_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = mean_rank
        i = j + 1

    w_plus = sum(r for r, x in zip(ranks, d) if x > 0)
    w_minus = sum(r for r, x in zip(ranks, d) if x < 0)
    out["w_plus"], out["w_minus"] = w_plus, w_minus

    # Exact null distribution of W+: each rank is added with probability 1/2.
    # Ranks can end in .5, so work with doubled ranks (whole numbers).
    r2 = [int(round(2 * r)) for r in ranks]
    total2 = sum(r2)
    counts = [0] * (total2 + 1)
    counts[0] = 1
    for r in r2:
        for s in range(total2, r - 1, -1):
            counts[s] += counts[s - r]
    n_patterns = 2**n
    low2 = int(round(2 * min(w_plus, w_minus)))
    high2 = total2 - low2
    if low2 >= high2:  # W+ equals W-: the two tails cover everything
        out["p"] = 1.0
    else:
        tail = sum(counts[: low2 + 1]) + sum(counts[high2:])
        out["p"] = min(1.0, tail / n_patterns)
    return out


def mean(xs: Sequence[float]) -> float:
    if not xs:
        raise ValueError("mean of an empty list")
    return sum(xs) / len(xs)


def sd(xs: Sequence[float]) -> float:
    """Sample standard deviation (n - 1)."""
    if len(xs) < 2:
        return float("nan")
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def cohen_dz(diffs: Sequence[float]) -> float | None:
    """Cohen's d_z = mean of the paired differences / their standard deviation.
    Returns None when it is not defined (fewer than 2 values, or all values equal)."""
    if len(diffs) < 2:
        return None
    s = sd(diffs)
    if not s > TOL:
        return None
    return mean(diffs) / s


# --------------------------------------------------------------------------- #
# Proportions
# --------------------------------------------------------------------------- #
def _binom_cdf(k: int, n: int, p: float) -> float:
    return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(0, k + 1))


def clopper_pearson(k: int, n: int, alpha: float = 0.05) -> tuple[float, float]:
    """Exact (Clopper-Pearson) confidence interval for k successes in n trials."""
    if n == 0:
        return (0.0, 1.0)

    def solve(f, target):
        lo, hi = 0.0, 1.0
        for _ in range(200):
            mid = (lo + hi) / 2
            if f(mid) > target:
                lo = mid
            else:
                hi = mid
        return (lo + hi) / 2

    # lower: P(X >= k | p) = alpha/2  ->  1 - cdf(k-1) rises with p
    lower = 0.0 if k == 0 else solve(lambda p: -(1 - _binom_cdf(k - 1, n, p)), -alpha / 2)
    # upper: P(X <= k | p) = alpha/2  ->  cdf(k) falls with p
    upper = 1.0 if k == n else solve(lambda p: _binom_cdf(k, n, p), alpha / 2)
    return (lower, upper)


def fisher_exact_2x2(a: int, b: int, c: int, d: int) -> float:
    """Two-sided Fisher exact test for the table [[a, b], [c, d]].
    p = sum of the probabilities of all tables that are not more likely than the observed one."""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    if n == 0:
        return 1.0

    def prob(x: int) -> float:
        return math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)

    p_obs = prob(a)
    lo, hi = max(0, c1 - r2), min(r1, c1)
    return min(1.0, sum(prob(x) for x in range(lo, hi + 1) if prob(x) <= p_obs * (1 + 1e-7)))


# --------------------------------------------------------------------------- #
# Agreement between raters
# --------------------------------------------------------------------------- #
def cohen_kappa(a: Sequence[str], b: Sequence[str]) -> dict:
    """Cohen's kappa (no weights) for two raters on the same items."""
    if len(a) != len(b) or not a:
        raise ValueError("the two label lists must have the same length (not zero)")
    n = len(a)
    cats = sorted(set(a) | set(b))
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum((ca[c] / n) * (cb[c] / n) for c in cats)
    kappa = None if abs(1 - pe) < TOL else (po - pe) / (1 - pe)
    return {"n": n, "agreement": po, "expected": pe, "kappa": kappa}


def kappa_bootstrap(
    a: Sequence[str], b: Sequence[str], resamples: int = 10000, seed: int = 20261114, alpha: float = 0.05
) -> dict:
    """Percentile bootstrap interval for Cohen's kappa. Items are resampled with replacement.

    A resample where kappa is not defined (the two raters use one and the same single label) is
    skipped and counted. The interval uses the sorted values of the other resamples: the lower limit
    is the value at position floor(alpha/2 * (m - 1)) and the upper limit the value at position
    ceil((1 - alpha/2) * (m - 1)), with m the number of resamples that were used.
    Returns lo, hi (None when no resample was usable), n_resamples, n_skipped.
    """
    rng = random.Random(seed)
    n = len(a)
    values = []
    for _ in range(resamples):
        idx = [rng.randrange(n) for _ in range(n)]
        k = cohen_kappa([a[i] for i in idx], [b[i] for i in idx])["kappa"]
        if k is not None:
            values.append(k)
    out = {"lo": None, "hi": None, "n_resamples": resamples, "n_skipped": resamples - len(values)}
    if values:
        values.sort()
        out["lo"] = values[int(math.floor((alpha / 2) * (len(values) - 1)))]
        out["hi"] = values[int(math.ceil((1 - alpha / 2) * (len(values) - 1)))]
    return out


def kappa_bootstrap_ci(
    a: Sequence[str], b: Sequence[str], resamples: int = 10000, seed: int = 20261114, alpha: float = 0.05
) -> tuple[float, float] | None:
    """The interval of kappa_bootstrap() as a pair, or None. Use kappa_bootstrap() to get the skipped count."""
    r = kappa_bootstrap(a, b, resamples, seed, alpha)
    return None if r["lo"] is None else (r["lo"], r["hi"])


def majority_label(labels: Sequence[str]) -> str | None:
    """The label that more than half of the raters give, or None when there is no such label."""
    top, count = Counter(labels).most_common(1)[0]
    return top if count * 2 > len(labels) else None


def fleiss_kappa(rows: Sequence[Sequence[str]]) -> float | None:
    """Fleiss' kappa. `rows` has one entry for each item: the labels of all raters for that item.
    Each item must have the same number of raters."""
    if not rows:
        raise ValueError("no items")
    n_items = len(rows)
    m = len(rows[0])
    if any(len(r) != m for r in rows) or m < 2:
        raise ValueError("each item needs the same number of raters (2 or more)")
    cats = sorted({x for r in rows for x in r})
    p_cat = {c: sum(r.count(c) for r in rows) / (n_items * m) for c in cats}
    p_item = [(sum(r.count(c) ** 2 for c in cats) - m) / (m * (m - 1)) for r in rows]
    p_bar = sum(p_item) / n_items
    p_e = sum(v**2 for v in p_cat.values())
    return None if abs(1 - p_e) < TOL else (p_bar - p_e) / (1 - p_e)


def landis_koch(kappa: float | None) -> str:
    """The verbal band for kappa (Landis and Koch 1977). Fixed before the labels exist."""
    if kappa is None:
        return "not defined"
    if kappa < 0:
        return "poor"
    if kappa <= 0.20:
        return "slight"
    if kappa <= 0.40:
        return "fair"
    if kappa <= 0.60:
        return "moderate"
    if kappa <= 0.80:
        return "substantial"
    return "almost perfect"


# --------------------------------------------------------------------------- #
# Self-test
# --------------------------------------------------------------------------- #
def _self_test() -> None:
    checks = 0

    def ok(cond: bool, what: str) -> None:
        nonlocal checks
        if not cond:
            raise AssertionError(what)
        checks += 1

    # Known values by hand.
    r = wilcoxon_exact([0.1, 0.2, 0.3, 0.4, 0.5])
    ok(abs(r["p"] - 2 / 32) < 1e-15 and r["w_plus"] == 15 and r["p_min"] == 2 / 32, "n=5, all positive: p = 0.0625")
    r = wilcoxon_exact([i / 100 for i in range(1, 16)])
    ok(abs(r["p"] - 2 / 2**15) < 1e-15, "n=15, all positive: p = 2/32768")
    r = wilcoxon_exact([0.0, 0.0, 0.0])
    ok(r["p"] == 1.0 and r["n_used"] == 0 and r["n_zero"] == 3, "all zero: p = 1")
    r = wilcoxon_exact([1, -1])
    ok(r["p"] == 1.0, "one up, one down, same size: p = 1")
    r = wilcoxon_exact([0.2, 0.2, 0.2, 0.2, 0.0])  # 4 used, all tied, all positive
    ok(abs(r["p"] - 2 / 16) < 1e-15 and r["n_used"] == 4, "ties and a zero: p = 2/16")
    r = wilcoxon_exact([3, 1, -2])  # ranks 3,1,2; W+ = 4, W- = 2; P(W+<=2)=3/8 (0,1,2), P(W+>=4)=3/8 (4,5,6)
    ok(abs(r["p"] - 6 / 8) < 1e-15, "n=3 by hand: p = 0.75")
    ok(cohen_dz([1, 1, 1]) is None and abs(cohen_dz([1, 2, 3]) - 2.0) < 1e-12, "d_z")
    ok(abs(fisher_exact_2x2(3, 1, 1, 3) - 34 / 70) < 1e-12, "Fisher by hand: 34/70")
    lo, hi = clopper_pearson(0, 10)
    ok(lo == 0.0 and abs(hi - (1 - 0.025 ** (1 / 10))) < 1e-9, "Clopper-Pearson, k=0")
    k = cohen_kappa(list("SSGGUU"), list("SSGGUU"))
    ok(k["kappa"] == 1.0, "kappa of identical lists is 1")
    k = cohen_kappa(list("SSSSGGGG"), list("SSGGSSGG"))
    ok(abs(k["kappa"]) < 1e-12, "kappa of independent lists is 0")
    ok(abs(fleiss_kappa([list("SS"), list("GG"), list("SG"), list("GS")]) - 0.0) < 1e-12, "Fleiss by hand")
    ok(landis_koch(0.61) == "substantial" and landis_koch(0.60) == "moderate", "bands")

    ok(majority_label(list("SSU")) == "S" and majority_label(list("SGU")) is None, "majority label")
    r = kappa_bootstrap(list("SSSSSSSSSG"), list("SSSSSSSSSS"), resamples=500)
    ok(r["n_skipped"] > 0 and r["n_resamples"] == 500, "bootstrap counts the resamples with no kappa")

    # Ties and zeros: compare with a plain enumeration of all sign patterns (own code, no library).
    import itertools

    def brute(d_in):
        d0 = [x for x in d_in if abs(x) > TOL]
        if not d0:
            return 1.0
        absd = sorted(abs(x) for x in d0)
        rank_of = {}
        for v in set(absd):
            pos = [i + 1 for i, x in enumerate(absd) if x == v]
            rank_of[v] = sum(pos) / len(pos)
        ranks0 = [rank_of[abs(x)] for x in d0]
        w_obs = sum(rk for rk, x in zip(ranks0, d0) if x > 0)
        total = sum(ranks0)
        low, high = min(w_obs, total - w_obs), max(w_obs, total - w_obs)
        if low == high:
            return 1.0
        hits = 0
        for signs in itertools.product((0, 1), repeat=len(d0)):
            w = sum(rk for rk, sg in zip(ranks0, signs) if sg)
            if w <= low + 1e-12 or w >= high - 1e-12:
                hits += 1
        return min(1.0, hits / 2 ** len(d0))

    rng0 = random.Random(11)
    for n0 in (3, 5, 8, 10):
        for _ in range(60):
            # rates with few possible values give many ties and zeros
            d0 = [rng0.choice([-0.5, -1 / 3, -0.25, 0.0, 0.0, 0.25, 1 / 3, 0.5, 2 / 3, 1.0]) for _ in range(n0)]
            ok(abs(wilcoxon_exact(d0)["p"] - brute(d0)) < 1e-12, f"Wilcoxon with ties and zeros differs from the enumeration for n={n0}")

    # Compare with scipy when it is installed.
    # Compare with scipy when it is installed.
    try:
        from scipy import stats as sp  # type: ignore

        rng = random.Random(7)
        for n in (5, 8, 10, 15):
            for _ in range(40):
                d = [rng.uniform(-1, 1.5) for _ in range(n)]
                mine = wilcoxon_exact(d)["p"]
                ref = sp.wilcoxon(d, zero_method="wilcox", alternative="two-sided", method="exact").pvalue
                ok(abs(mine - ref) < 1e-12, f"Wilcoxon exact differs from scipy for n={n}")
        for _ in range(200):
            a, b, c, d2 = (rng.randrange(0, 15) for _ in range(4))
            if a + b == 0 or c + d2 == 0 or a + c == 0 or b + d2 == 0:
                continue
            ref = sp.fisher_exact([[a, b], [c, d2]], alternative="two-sided")[1]
            ok(abs(fisher_exact_2x2(a, b, c, d2) - ref) < 1e-9, "Fisher differs from scipy")
        for n in (5, 16, 17, 60):
            for k_ in range(0, n + 1):
                lo, hi = clopper_pearson(k_, n)
                rlo = 0.0 if k_ == 0 else sp.beta.ppf(0.025, k_, n - k_ + 1)
                rhi = 1.0 if k_ == n else sp.beta.ppf(0.975, k_ + 1, n - k_)
                ok(abs(lo - rlo) < 1e-8 and abs(hi - rhi) < 1e-8, "Clopper-Pearson differs from scipy")
        print(f"stats.py self-test: {checks} checks pass (with scipy {__import__('scipy').__version__})")
    except ImportError:
        print(f"stats.py self-test: {checks} checks pass (scipy not installed, hand values only)")


if __name__ == "__main__":
    _self_test()
