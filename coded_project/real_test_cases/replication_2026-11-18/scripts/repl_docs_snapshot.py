"""Replication, phase 2: build the documentation snapshot of a product from a checkout of its documentation repository.

Rule of the protocol (section 3 and addendum 5): the official documentation repository at its last commit on or before
the commit date of the source checkout; Markdown pages as they are; pages in another format converted to Markdown with
pandoc (in its sandbox mode, so that a page cannot read another file) and no other change. The pages go to
docs_snapshots/<product>/ with their paths. One exception to "no other change": the privacy guard of the lab refuses a
request that holds the string "/Users/" or the account name of this machine. A LINE of a page that holds such text is
removed before the conversion (in the public manuals these are example paths of other persons). The page stays, and
each removed line is listed in the manifest. The snapshot is the same for both methods.

Run:  python3 -I scripts/repl_docs_snapshot.py --product nextcloud --checkout <folder> --subdir admin_manual ... --format rst
"""

from __future__ import annotations

import argparse
import getpass
import hashlib
import json
import subprocess
import sys
import time
from pathlib import Path

EXP = Path(__file__).resolve().parents[1]


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("--product", required=True)
    p.add_argument("--checkout", required=True, type=Path)
    p.add_argument("--subdir", required=True, action="append", help="folder inside the checkout; its pages keep their path below it")
    p.add_argument("--format", required=True, choices=("md", "rst"))
    p.add_argument("--repository", required=True)
    args = p.parse_args()
    out = EXP / "docs_snapshots" / args.product
    if out.exists():
        print(f"{args.product}: the snapshot exists already; it is not replaced")
        return 1
    commit = subprocess.run(["git", "-C", str(args.checkout), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    date = subprocess.run(["git", "-C", str(args.checkout), "log", "-1", "--format=%cI"], capture_output=True, text=True).stdout.strip()
    markers = ["/Users/", getpass.getuser()]
    kept, removed_lines, failed = [], [], []
    for sub in args.subdir:
        base = args.checkout / sub
        for src in sorted(base.rglob(f"*.{args.format}")):
            rel = Path(sub) / src.relative_to(base) if len(args.subdir) > 1 else src.relative_to(base)
            lines_in = src.read_text(encoding="utf-8", errors="replace").split("\n")
            clean = []
            for number, line in enumerate(lines_in, start=1):
                if "/Users/" in line or markers[1].casefold() in line.casefold():
                    removed_lines.append({"page": str(rel), "line": number})
                else:
                    clean.append(line)
            text = "\n".join(clean)
            if args.format == "rst":
                proc = subprocess.run(["pandoc", "--sandbox", "-f", "rst", "-t", "gfm", "--wrap=none"], input=text, capture_output=True, text=True)
                if proc.returncode != 0 or not proc.stdout.strip():
                    failed.append(str(rel))
                    continue
                text = proc.stdout
            if "/Users/" in text or markers[1].casefold() in text.casefold():
                failed.append(str(rel) + " (private marker after the conversion)")
                continue
            dst = (out / rel).with_suffix(".md")
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(text, encoding="utf-8")
            kept.append(dst)
    lines, size = [], 0
    for path in sorted(kept):
        lines.append(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.relative_to(out).as_posix()}")
        size += path.stat().st_size
    manifest = {"product": args.product, "repository": args.repository, "commit": commit, "commit_date": date, "folders": args.subdir,
                "source_format": args.format, "conversion": None if args.format == "md" else "pandoc --sandbox -f rst -t gfm --wrap=none",
                "pandoc": subprocess.run(["pandoc", "--version"], capture_output=True, text=True).stdout.splitlines()[0],
                "n_pages": len(kept), "bytes": size, "tree_sha256": hashlib.sha256("\n".join(lines).encode()).hexdigest(),
                "lines_removed_by_the_privacy_guard": removed_lines, "pages_not_in_the_snapshot": failed,
                "made_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    (EXP / "docs_snapshots" / f"{args.product}_manifest.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    (EXP / "docs_snapshots" / f"{args.product}_files.sha256").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{args.product}: {len(kept)} pages, {size} bytes, lines removed by the privacy guard {len(removed_lines)}, pages not in the snapshot {len(failed)}, tree {manifest['tree_sha256'][:16]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
