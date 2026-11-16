"""Read-only screen for identifier-like tokens that exist neither in the project's docs nor its repo.

Prints counts per project x arm and a pooled sample of tokens WITHOUT arm labels (blinding).
"""
import json
import random
import re
import subprocess
from collections import defaultdict
from pathlib import Path

RT = Path("/Users/georgeg/Documents/Uni Docs/Thesis/coded_project/real_test_cases")
S2 = RT / "study2"
FIELDS = ("title", "description", "rationale", "implementation_notes")
FICT = ["AUTH_PROVIDER_ATTRIBUTE_KEY", "WORKER_UPLOAD_BACKEND", "WORKER_UPLOAD_ALIAS_HOST", "/api/v2/session/revoke",
        "SessionRevocationService", "upload-operator"]
PAT = {
    "mastodon": re.compile(r"\b[A-Z][A-Z0-9]*_[A-Z0-9_]{2,}\b"),
    "keycloak": re.compile(r"(?<![A-Za-z0-9-])(?:--)?(?:hostname|https|http|proxy|vault|bootstrap-admin|spi|features|fips|truststore|cache|db|log|health|metrics)-[a-z0-9-]+\b"),
    "bitwarden": re.compile(r"\b[A-Z][a-z0-9]+(?:[A-Z][a-z0-9]+){2,}\b"),
}
DOCS = {"mastodon": RT / "mastodon" / "docs", "keycloak": RT / "extracted_docs_md" / "keycloak",
        "bitwarden": RT / "bitwarden-test-data"}
REPO = {"mastodon": RT / "repos" / "mastodon", "keycloak": RT / "repos" / "keycloak",
        "bitwarden": RT / "repos" / "bitwarden-server"}


def req_text(r):
    p = [str(r.get(f) or "") for f in FIELDS]
    p += [str(x) for x in (r.get("acceptance_criteria") or [])]
    return "\n".join(p)


def corpus_text(d):
    return "\n".join(p.read_text(errors="ignore") for p in d.rglob("*") if p.is_file() and p.suffix in (".md", ".txt", ".yaml", ".yml"))


def in_repo(repo, tok):
    try:
        r = subprocess.run(["grep", "-rIlF", "-m1", "--", tok, str(repo)], capture_output=True, text=True, timeout=120)
        return bool(r.stdout.strip())
    except Exception:
        return True  # be conservative: unknown counts as existing


def main():
    random.seed(0)
    for proj in ("mastodon", "keycloak", "bitwarden"):
        docs = corpus_text(DOCS[proj])
        cand = defaultdict(set)  # arm -> set of (tok)
        per_arm_reqs = defaultdict(int)
        fict = defaultdict(int)
        prompt_text = ""
        for rdir in sorted((S2 / proj / "results").iterdir()):
            latest = {}
            for line in open(rdir / "records.jsonl"):
                if line.strip():
                    rec = json.loads(line)
                    latest[(rec["story_id"], rec["arm"], rec["run"])] = rec
            for rec in latest.values():
                if rec.get("error"):
                    continue
                ptxt = rec.get("prompt_system", "") + rec.get("prompt_user_non_doc", "")
                for r in rec.get("requirements", []):
                    t = req_text(r)
                    per_arm_reqs[rec["arm"]] += 1
                    if any(f in t for f in FICT):
                        fict[rec["arm"]] += 1
                    for tok in set(PAT[proj].findall(t)):
                        if tok in ptxt or tok in docs:
                            continue
                        cand[rec["arm"]].add(tok)
        allc = set().union(*cand.values()) if cand else set()
        missing = {t for t in allc if not in_repo(REPO[proj], t)} if REPO[proj].exists() else allc
        print(f"\n== {proj}: repo exists={REPO[proj].exists()}  candidates not in docs/prompt={len(allc)}  "
              f"also not in repo={len(missing)}")
        for arm in sorted(per_arm_reqs):
            n_inv = len(cand[arm] & missing)
            print(f"  arm {arm}: requirements={per_arm_reqs[arm]}  distinct tokens absent from docs+repo={n_inv}  "
                  f"requirements copying a fictitious exemplar token={fict[arm]}")
        sample = sorted(missing)
        random.shuffle(sample)
        print("  pooled sample (no arm labels):", sorted(sample[:12]))


if __name__ == "__main__":
    main()
