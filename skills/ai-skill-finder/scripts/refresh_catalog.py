#!/usr/bin/env python3
"""Update each GitHub tool's last_commit date in references/catalog.json.

Needs git and network access to github.com. It makes a shallow, file-less
clone of each repo, reads the date of the newest commit, and deletes the clone.
Tools whose URL is not a GitHub repo keep their date. Run it from the skill
folder:

  python3 scripts/refresh_catalog.py           # update the catalog
  python3 scripts/refresh_catalog.py --dry-run # only print what would change
"""
import argparse
import concurrent.futures as cf
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "references" / "catalog.json"


def repo_of(url):
    m = re.match(r"https://github\.com/([^/]+/[^/#?]+)", url)
    return m.group(1) if m else None


def last_commit(repo):
    with tempfile.TemporaryDirectory() as tmp:
        r = subprocess.run(["git", "clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout",
                            "https://github.com/%s" % repo, tmp + "/r"],
                           capture_output=True, text=True, timeout=120)
        if r.returncode:
            return None, r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "clone failed"
        out = subprocess.run(["git", "-C", tmp + "/r", "log", "-1", "--format=%cs"],
                             capture_output=True, text=True)
        return out.stdout.strip() or None, None


def main():
    # Windows consoles default to a legacy code page that cannot print arrows (→).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    cat = json.loads(CATALOG.read_text(encoding="utf-8"))
    repos = sorted({repo_of(t["url"]) for t in cat["tools"]} - {None})
    with cf.ThreadPoolExecutor(8) as ex:
        dates = dict(zip(repos, ex.map(last_commit, repos)))
    changed, failed = 0, []
    for t in cat["tools"]:
        repo = repo_of(t["url"])
        if not repo:
            continue
        date, err = dates[repo]
        if not date:
            failed.append("%s (%s): %s" % (t["name"], repo, err))
            continue
        if date != t["last_commit"]:
            print("%-40s %s -> %s" % (t["name"], t["last_commit"], date))
            t["last_commit"] = date
            changed += 1
    print("\n%d dates changed, %d repos failed" % (changed, len(failed)))
    for f in failed:
        print("  failed: " + f)
    if not a.dry_run:
        cat["generated"] = dt.date.today().isoformat()
        CATALOG.write_text(json.dumps(cat, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("Saved %s" % CATALOG)


if __name__ == "__main__":
    main()
