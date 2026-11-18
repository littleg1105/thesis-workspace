"""Replication of 18 November 2026, step 2: the sampling frame of real feature requests.

For each product it asks the public tracker of the project for feature requests that have a security term
in the title and that were created from 2023-01-01 to the commit date of the source checkout. It joins the
results, removes duplicates and short texts, and puts them in a random order with a fixed seed. It stores
  stories/frame/<product>.json       each request of the frame in the seeded order (no body text)
  stories/candidates/<product>.json  the first N requests of that order with the text of the FIRST post only
No comment, no linked pull request and no later text is read. No documentation and no source code is read.

Run (network needed; GitHub through the gh command):
  python3 scripts/repl_candidates.py [--product NAME] [--n 40]
"""

from __future__ import annotations

import argparse
import json
import random
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
SEED_PREFIX = "replication-2026-11-18"
WINDOW_START = "2023-01-01"
MIN_BODY_CHARS = 200
MAX_BODY_CHARS = 6000
USER_AGENT = "research-script/1.0"
TERMS = ["authentication", "login", "password", "token", "permission", "role", "two-factor", "2FA", "MFA",
         "session", "OAuth", "OIDC", "SAML", "SSO", "LDAP", "encryption", "audit", "API key", "rate limit",
         "invite", "webhook", "access"]
# cutoff = commit date (UTC) of the source checkout that the main repository records for the product
TRACKERS: dict[str, dict] = {
    "mastodon": {"kind": "github", "repo": "mastodon/mastodon", "filters": ["type:Suggestion"], "cutoff": "2025-12-19"},
    "keycloak": {"kind": "github", "repo": "keycloak/keycloak", "filters": ["label:kind/feature", "label:kind/enhancement"], "cutoff": "2025-12-29"},
    "bitwarden": {"kind": "discourse", "base": "https://community.bitwarden.com", "category": "feature-requests", "cutoff": "2025-12-30"},
    "gitlab": {"kind": "gitlab", "project": "gitlab-org/gitlab", "labels": "type::feature", "cutoff": "2025-12-31"},
    "mattermost": {"kind": "github", "repo": "mattermost/mattermost", "filters": ["label:kind/feature", 'label:"Help Wanted"'], "cutoff": "2025-12-29"},
    "discourse": {"kind": "discourse", "base": "https://meta.discourse.org", "category": "feature", "cutoff": "2025-12-31"},
    "grafana": {"kind": "github", "repo": "grafana/grafana", "filters": ["label:type/feature-request"], "cutoff": "2025-12-31"},
    "joomla": {"kind": "github", "repo": "joomla/joomla-cms", "filters": ["label:Feature"], "cutoff": "2025-12-20"},
    "nextcloud": {"kind": "github", "repo": "nextcloud/server", "filters": ["label:enhancement"], "cutoff": "2025-12-30"},
    "strapi": {"kind": "github", "repo": "strapi/strapi", "filters": ['label:"issue: feature request"', 'label:"issue: enhancement"'], "cutoff": "2025-12-23"},
}
_COMMENT_RE = re.compile(r"<!--.*?-->", re.S)


def clean_body(text: str | None) -> str:
    return _COMMENT_RE.sub("", text or "").replace("\r\n", "\n").strip()


def http_json(url: str, params: dict[str, str] | None = None, raw: bool = False):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"})
            with urllib.request.urlopen(req, timeout=40) as resp:
                data = resp.read().decode("utf-8", "replace")
            return data if raw else json.loads(data)
        except Exception as exc:  # a short wait and a new try; the last error is raised
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def github(cfg: dict, queries: list[dict]) -> list[dict]:
    out = []
    for flt in cfg["filters"]:
        for term in TERMS:
            q = f'repo:{cfg["repo"]} is:issue {flt} created:{WINDOW_START}..{cfg["cutoff"]} "{term}" in:title'
            proc = subprocess.run(["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "per_page=100",
                                   "-f", "sort=created", "-f", "order=desc"], capture_output=True, text=True)
            time.sleep(2.2)  # search limit: 30 requests in a minute
            if proc.returncode != 0:
                queries.append({"query": q, "error": proc.stderr.strip()[:200]})
                continue
            data = json.loads(proc.stdout)
            queries.append({"query": q, "total_count": data.get("total_count"), "returned": len(data.get("items", []))})
            for it in data.get("items", []):
                if "pull_request" in it:
                    continue
                out.append({"id": f'{cfg["repo"]}#{it["number"]}', "url": it["html_url"], "title": it["title"],
                            "created": it["created_at"][:10], "state": it["state"], "state_reason": it.get("state_reason"),
                            "closed": (it.get("closed_at") or "")[:10] or None, "term": term, "body": clean_body(it.get("body"))})
    return out


def gitlab(cfg: dict, queries: list[dict]) -> list[dict]:
    out = []
    base = "https://gitlab.com/api/v4/projects/" + urllib.parse.quote(cfg["project"], safe="") + "/issues"
    for term in TERMS:
        params = {"labels": cfg["labels"], "search": term, "in": "title", "created_after": WINDOW_START + "T00:00:00Z",
                  "created_before": cfg["cutoff"] + "T23:59:59Z", "per_page": "100", "scope": "all", "order_by": "created_at", "sort": "desc"}
        try:
            data = http_json(base, params)
        except Exception as exc:
            queries.append({"query": term, "error": f"{type(exc).__name__}"})
            continue
        time.sleep(1.5)
        queries.append({"query": f'labels={cfg["labels"]} search="{term}" in=title', "returned": len(data)})
        for it in data:
            out.append({"id": f'{cfg["project"]}#{it["iid"]}', "url": it["web_url"], "title": it["title"], "created": it["created_at"][:10],
                        "state": it["state"], "state_reason": None, "closed": (it.get("closed_at") or "")[:10] or None, "term": term,
                        "body": clean_body(it.get("description"))})
    return out


def discourse(cfg: dict, queries: list[dict]) -> list[dict]:
    out = []
    for term in TERMS:
        q = f'{term} in:title #{cfg["category"]} after:{WINDOW_START} before:{cfg["cutoff"]}'
        try:
            data = http_json(cfg["base"] + "/search.json", {"q": q})
        except Exception as exc:
            queries.append({"query": q, "error": f"{type(exc).__name__}"})
            continue
        time.sleep(2.0)
        topics = data.get("topics", [])
        queries.append({"query": q, "returned": len(topics)})
        for t in topics:
            out.append({"id": f'{cfg["base"].split("//")[1]}/t/{t["id"]}', "url": f'{cfg["base"]}/t/{t["slug"]}/{t["id"]}', "title": t["title"],
                        "created": t["created_at"][:10], "state": "closed" if t.get("closed") else "open", "state_reason": None,
                        "closed": None, "term": term, "body": None, "_topic_id": t["id"]})
    return out


def first_post(cfg: dict, topic_id: int) -> str:
    time.sleep(1.5)
    return clean_body(http_json(f'{cfg["base"]}/raw/{topic_id}/1', raw=True))


def build(product: str, n: int) -> None:
    cfg = TRACKERS[product]
    queries: list[dict] = []
    rows = {"github": github, "gitlab": gitlab, "discourse": discourse}[cfg["kind"]](cfg, queries)
    merged: dict[str, dict] = {}
    for row in rows:  # one entry for each request; the terms that found it are joined
        if row["id"] in merged:
            merged[row["id"]]["terms"].append(row["term"])
        else:
            merged[row["id"]] = {**{k: v for k, v in row.items() if k != "term"}, "terms": [row["term"]]}
    frame = [merged[k] for k in sorted(merged)]
    n_all = len(frame)
    if cfg["kind"] != "discourse":
        frame = [r for r in frame if len(r["body"]) >= MIN_BODY_CHARS]
    random.Random(f"{SEED_PREFIX}|{product}").shuffle(frame)
    candidates = []
    for row in frame:
        if len(candidates) >= n:
            break
        if cfg["kind"] == "discourse":
            row["body"] = first_post(cfg, row["_topic_id"])
            if len(row["body"]) < MIN_BODY_CHARS:
                row["dropped"] = "first post shorter than the limit"
                continue
        candidates.append({"order": len(candidates) + 1, "id": row["id"], "url": row["url"], "title": row["title"], "created": row["created"],
                           "first_post": row["body"][:MAX_BODY_CHARS], "first_post_cut": len(row["body"]) > MAX_BODY_CHARS})
    meta = {"product": product, "tracker": {k: v for k, v in cfg.items()}, "window": [WINDOW_START, cfg["cutoff"]], "terms": TERMS,
            "seed": f"{SEED_PREFIX}|{product}", "min_first_post_chars": MIN_BODY_CHARS, "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "n_found": n_all, "n_in_frame": len(frame), "queries": queries}
    slim = [{k: v for k, v in r.items() if k not in ("body", "_topic_id")} for r in frame]
    (EXP / "stories" / "frame" / f"{product}.json").write_text(json.dumps({**meta, "frame": slim}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (EXP / "stories" / "candidates" / f"{product}.json").write_text(
        json.dumps({"product": product, "n": len(candidates), "candidates": candidates}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    errors = sum(1 for q in queries if "error" in q)
    print(f"{product}: {len(queries)} queries ({errors} errors), {n_all} requests found, {len(frame)} in the frame, {len(candidates)} candidates stored", flush=True)


def extend(product: str) -> None:
    """Store the first posts of the REST of the frame (after the candidates that exist), in the same seeded order.

    Used when the first candidates gave fewer than five stories. GitHub trackers only: each request is read
    again by its number (first post only).
    """
    cfg = TRACKERS[product]
    if cfg["kind"] != "github":
        raise SystemExit("extend: only for a GitHub tracker")
    out = EXP / "stories" / "candidates" / f"{product}_part2.json"
    if out.exists():
        print(f"{product}: part 2 exists already; it is not replaced")
        return
    frame = json.loads((EXP / "stories" / "frame" / f"{product}.json").read_text(encoding="utf-8"))["frame"]
    have = json.loads((EXP / "stories" / "candidates" / f"{product}.json").read_text(encoding="utf-8"))["candidates"]
    position = {row["id"]: k for k, row in enumerate(frame)}
    start = position[have[-1]["id"]] + 1
    candidates = []
    for row in frame[start:]:
        number = row["id"].split("#")[1]
        proc = subprocess.run(["gh", "api", f'repos/{cfg["repo"]}/issues/{number}', "--jq", ".body"], capture_output=True, text=True)
        time.sleep(0.4)
        body = clean_body(proc.stdout) if proc.returncode == 0 else ""
        if len(body) < MIN_BODY_CHARS:
            continue
        candidates.append({"order": len(have) + len(candidates) + 1, "id": row["id"], "url": row["url"], "title": row["title"],
                           "created": row["created"], "first_post": body[:MAX_BODY_CHARS], "first_post_cut": len(body) > MAX_BODY_CHARS})
    out.write_text(json.dumps({"product": product, "n": len(candidates), "continues_after_order": len(have), "candidates": candidates},
                              indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{product}: part 2 stored, {len(candidates)} candidates (orders {len(have) + 1} to {len(have) + len(candidates)})")


FALLBACK_START = "2019-01-01"


def fallback(product: str, step: int) -> None:
    """The fallback frame of the protocol (section 4) for a product that gave fewer than five stories.

    step 1: the window starts on 2019-01-01, the term is in the title.
    step 2: the window starts on 2019-01-01, the term is in the title or in the first post.
    Requests of an earlier frame of the product are left out. The first frame stays as it is. GitHub trackers only.
    """
    cfg = TRACKERS[product]
    if cfg["kind"] != "github":
        raise SystemExit("fallback: only for a GitHub tracker")
    name = f"{product}_ext{step}"
    if (EXP / "stories" / "frame" / f"{name}.json").exists():
        print(f"{name}: the frame exists already; it is not replaced")
        return
    seen: set[str] = set()
    for path in sorted((EXP / "stories" / "frame").glob(f"{product}*.json")):
        seen.update(row["id"] for row in json.loads(path.read_text(encoding="utf-8"))["frame"])
    scope = "in:title" if step == 1 else "in:title,body"
    queries: list[dict] = []
    rows = []
    for flt in cfg["filters"]:
        for term in TERMS:
            q = f'repo:{cfg["repo"]} is:issue {flt} created:{FALLBACK_START}..{cfg["cutoff"]} "{term}" {scope}'
            proc = subprocess.run(["gh", "api", "-X", "GET", "search/issues", "-f", f"q={q}", "-f", "per_page=100",
                                   "-f", "sort=created", "-f", "order=desc"], capture_output=True, text=True)
            time.sleep(2.2)
            if proc.returncode != 0:
                queries.append({"query": q, "error": proc.stderr.strip()[:200]})
                continue
            data = json.loads(proc.stdout)
            queries.append({"query": q, "total_count": data.get("total_count"), "returned": len(data.get("items", []))})
            for it in data.get("items", []):
                if "pull_request" in it:
                    continue
                rows.append({"id": f'{cfg["repo"]}#{it["number"]}', "url": it["html_url"], "title": it["title"], "created": it["created_at"][:10],
                             "state": it["state"], "state_reason": it.get("state_reason"), "closed": (it.get("closed_at") or "")[:10] or None,
                             "term": term, "body": clean_body(it.get("body"))})
    merged: dict[str, dict] = {}
    for row in rows:
        if row["id"] in seen:
            continue
        if row["id"] in merged:
            if row["term"] not in merged[row["id"]]["terms"]:
                merged[row["id"]]["terms"].append(row["term"])
        else:
            merged[row["id"]] = {**{k: v for k, v in row.items() if k != "term"}, "terms": [row["term"]]}
    frame = [merged[k] for k in sorted(merged) if len(merged[k]["body"]) >= MIN_BODY_CHARS]
    random.Random(f"{SEED_PREFIX}|{product}|ext{step}").shuffle(frame)
    candidates = [{"order": k, "id": r["id"], "url": r["url"], "title": r["title"], "created": r["created"],
                   "first_post": r["body"][:MAX_BODY_CHARS], "first_post_cut": len(r["body"]) > MAX_BODY_CHARS} for k, r in enumerate(frame[:40], start=1)]
    meta = {"product": product, "fallback_step": step, "tracker": dict(cfg), "window": [FALLBACK_START, cfg["cutoff"]], "term_scope": scope, "terms": TERMS,
            "seed": f"{SEED_PREFIX}|{product}|ext{step}", "min_first_post_chars": MIN_BODY_CHARS, "left_out_from_earlier_frames": len(seen),
            "fetched_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "n_in_frame": len(frame), "queries": queries}
    slim = [{k: v for k, v in r.items() if k != "body"} for r in frame]
    (EXP / "stories" / "frame" / f"{name}.json").write_text(json.dumps({**meta, "frame": slim}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (EXP / "stories" / "candidates" / f"{name}.json").write_text(
        json.dumps({"product": product, "fallback_step": step, "n": len(candidates), "candidates": candidates}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    errors = sum(1 for q in queries if "error" in q)
    print(f"{name}: {len(queries)} queries ({errors} errors), {len(frame)} new requests in the frame, {len(candidates)} candidates stored")


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--product", choices=sorted(TRACKERS))
    p.add_argument("--n", type=int, default=40)
    p.add_argument("--extend", action="store_true", help="store the rest of the frame of --product as part 2")
    p.add_argument("--fallback", type=int, choices=(1, 2), default=None, help="build the fallback frame of --product (protocol, section 4)")
    args = p.parse_args()
    if args.fallback:
        fallback(args.product, args.fallback)
        return 0
    if args.extend:
        extend(args.product)
        return 0
    for product in ([args.product] if args.product else list(TRACKERS)):
        if (EXP / "stories" / "frame" / f"{product}.json").exists():
            print(f"{product}: the frame exists already; it is not replaced")
            continue
        build(product, args.n)
    return 0


if __name__ == "__main__":
    sys.exit(main())
