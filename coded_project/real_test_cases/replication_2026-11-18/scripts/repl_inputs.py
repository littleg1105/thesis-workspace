"""Replication, step 2 (end): the input files that both methods read.

For each product it writes inputs/<product>/user_stories.json (id, title, story, acceptance criteria of the accepted
stories, in the form of the earlier story files) and a byte copy of the system description of the product
(<product>/system_context.yaml). It writes stories/stories_index.json with the source URL of each story and the
SHA-256 of each input file. A story that the overlap check or the review removed is listed with its reason
(stories/removed.json, optional) and is left out. It never replaces an input file.

Run: python3 scripts/repl_inputs.py
"""

from __future__ import annotations

import hashlib
import json
import shutil
import sys
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]
RTC = EXP.parent
PRODUCTS = ["mastodon", "keycloak", "bitwarden", "gitlab", "mattermost", "grafana", "discourse", "joomla", "nextcloud", "strapi"]


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    removed_path = EXP / "stories" / "removed.json"
    removed = {r["id"]: r["reason"] for r in json.loads(removed_path.read_text(encoding="utf-8"))["removed"]} if removed_path.is_file() else {}
    index = {"removed": removed, "products": {}}
    for product in PRODUCTS:
        spath = EXP / "stories" / "screening" / f"{product}.json"
        if not spath.is_file():
            print(f"{product}: no screening file")
            continue
        stories = [s for s in json.loads(spath.read_text(encoding="utf-8"))["stories"] if s["id"] not in removed]
        out_dir = EXP / "inputs" / product
        out_dir.mkdir(parents=True, exist_ok=True)
        text = json.dumps({"project": product, "user_stories": [
            {"id": s["id"], "title": s["title"], "story": s["story"], "acceptance_criteria": s["acceptance_criteria"]} for s in stories]},
            indent=1, ensure_ascii=False) + "\n"
        upath, cpath = out_dir / "user_stories.json", out_dir / "system_context.yaml"
        if upath.exists() and upath.read_text(encoding="utf-8") != text:
            print(f"[FAIL] {product}: inputs/{product}/user_stories.json exists with other content; it is not replaced")
            return 1
        upath.write_text(text, encoding="utf-8")
        if not cpath.exists():
            shutil.copyfile(RTC / product / "system_context.yaml", cpath)
        if sha(cpath) != sha(RTC / product / "system_context.yaml"):
            print(f"[FAIL] {product}: the system description differs from the file of the product")
            return 1
        index["products"][product] = {
            "n_stories": len(stories), "user_stories_sha256": sha(upath), "system_context_sha256": sha(cpath),
            "screening_sha256": sha(spath),
            "stories": [{"id": s["id"], "title": s["title"], "source_id": s["source_id"], "source_url": s["source_url"],
                         "source_title": s["source_title"], "source_created": s["source_created"]} for s in stories]}
        print(f"{product}: {len(stories)} stories -> inputs/{product}/")
    (EXP / "stories" / "stories_index.json").write_text(json.dumps(index, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
