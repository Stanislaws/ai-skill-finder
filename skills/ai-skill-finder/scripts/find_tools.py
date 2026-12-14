#!/usr/bin/env python3
"""Rank the AI tools in references/catalog.json for one person's needs.

Standard library only. Examples:

  python3 scripts/find_tools.py --list
  python3 scripts/find_tools.py --field fin --goal model --platforms claude,chatgpt
  python3 scripts/find_tools.py --field biz --goal voice --platforms claude,gemini --setup 0 --budget 0
  python3 scripts/find_tools.py --field other --keywords "video editing" --platforms claude

--setup is how much setup the person can handle:
  0 = no terminal, 1 = one command, 2 = terminal and config files (default)
--budget is the most extra cost the person accepts:
  0 = free only, 1 = pay-per-use API key (default), 2 = vendor account, often paid
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

CATALOG = Path(__file__).resolve().parent.parent / "references" / "catalog.json"
ORIGIN = {"official": "Official (made by the AI company)",
          "company": "Company-built",
          "community": "Community-built"}
COST = ["Free", "Pay-per-use API key", "Vendor account, often paid"]
SETUP = ["No terminal", "One command", "Terminal and config"]


def load():
    with open(CATALOG, encoding="utf-8") as f:
        return json.load(f)


def days_since(date_str, today):
    y, m, d = (int(x) for x in date_str.split("-"))
    return (today - dt.date(y, m, d)).days


STOP = {"and", "the", "for", "with", "my", "our", "a", "an", "to", "of", "in", "on", "or", "me", "i"}


def keyword_hits(keywords, tool):
    """Count the person's keywords that appear in the tool's name or summary.
    Long words match on their stem, so "editing" also finds "edits"."""
    if not keywords:
        return 0
    hay = " ".join([tool["name"], tool["summary"], tool["by"], tool["kind"]]).lower()
    n = 0
    for w in set(re.findall(r"[a-z0-9&+#.-]+", keywords.lower())) - STOP:
        if len(w) < 2:
            continue
        stem = w[:max(4, len(w) - 3)] if len(w) >= 5 else w
        if re.search(r"\b" + re.escape(stem), hay):
            n += 1
    return n


def score(tool, a, cat, today):
    plats = [p for p in a.platforms if p in tool["install"]]
    if not plats:
        return None
    why, flags, s = [], [], 0
    hits = keyword_hits(a.keywords, tool)
    hit = hits > 0
    field_ok = a.field in tool["fields"]
    if field_ok:
        s += 30
        why.append("built for your field")
    elif "all" in tool["fields"]:
        s += 12
        why.append("works for any field")
    goal_ok = False
    if a.field != "other":
        label = cat["goals"][a.field].get(a.goal, a.goal)
        if a.goal in tool["goals"]:
            s += 35
            goal_ok = True
            why.append('does "%s"' % label)
        elif "*" in tool["goals"]:
            s += 10
            why.append("a place to search for your task")
    if hit:
        s += min(30, 12 * hits)
        why.append("matches %d of your keywords" % hits if hits > 1 else "matches your keywords")
    # Drop tools that fit neither the field nor the task (keywords can rescue them).
    if not field_ok and "all" not in tool["fields"] and not hit:
        return None
    if a.field == "other":
        if not hit and "*" not in tool["goals"]:
            return None
    elif not goal_ok and "*" not in tool["goals"] and not hit:
        return None
    s += {"official": 8, "company": 5}.get(tool["origin"], 0)
    age = days_since(tool["last_commit"], today)
    if age <= 45:
        s += 8
    elif age <= 180:
        s += 3
    elif age > 365:
        s -= 15
        flags.append("no commits in over a year")
    if tool["setup_level"] > a.setup:
        s -= 25
        flags.append("needs more setup: " + SETUP[tool["setup_level"]].lower())
    if tool["cost"] > a.budget:
        s -= 30
        flags.append("over budget: " + COST[tool["cost"]].lower())
    why.append("works with " + ", ".join(cat["platforms"][p] for p in plats))
    return {"tool": tool, "score": s, "why": why, "flags": flags,
            "platforms": plats, "age_days": age, "keyword_hits": hits}


def rank(a, cat, today):
    rows = [r for r in (score(t, a, cat, today) for t in cat["tools"]) if r]
    rows.sort(key=lambda r: (-r["keyword_hits"], -r["score"], r["age_days"]))
    return rows


def as_markdown(rows, a, cat, top):
    out = []
    if a.field == "other":
        head = 'Matches for keywords "%s"' % (a.keywords or "")
    else:
        head = 'Matches for %s: "%s"' % (cat["fields"][a.field], cat["goals"][a.field].get(a.goal, a.goal))
    fits = sum(1 for r in rows if not r["flags"])
    out.append("# %s\n\n%d matches, %d fit the setup and budget limits. Showing the top %d.\n"
               % (head, len(rows), fits, min(top, len(rows))))
    for i, r in enumerate(rows[:top], 1):
        t = r["tool"]
        out.append("## %d. %s (by %s), score %d" % (i, t["name"], t["by"], max(0, r["score"])))
        out.append("- Type: %s; %s; cost: %s; setup: %s"
                   % (t["kind"], ORIGIN[t["origin"]], COST[t["cost"]], SETUP[t["setup_level"]]))
        label = "Last commit" if t["url"].startswith("https://github.com/") else "Last checked"
        out.append("- %s: %s (%d days ago)" % (label, t["last_commit"], r["age_days"]))
        out.append("- What it does: " + t["summary"])
        if t.get("requires"):
            out.append("- Needs: " + t["requires"])
        out.append("- Why it matched: " + "; ".join(r["why"]))
        if r["flags"]:
            out.append("- Warnings: " + "; ".join(r["flags"]))
        out.append("- Source: " + t["url"])
        for p in r["platforms"]:
            out.append("- Install for %s:" % cat["platforms"][p])
            for step in t["install"][p]:
                out.append("    - `%s`" % step[2:] if step.startswith("$ ") else "    - " + step)
        out.append("")
    if not rows:
        out.append("Nothing in the catalog matches. Search live with references/where-to-search.md.")
    return "\n".join(out)


def main():
    # Windows consoles default to a legacy code page that cannot print arrows (→).
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except AttributeError:
            pass
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="print the fields, goals and platforms, then exit")
    ap.add_argument("--field", help="dev, fin, biz, data, law, or other")
    ap.add_argument("--goal", help="a goal id from --list (ignored when --field other)")
    ap.add_argument("--platforms", default="claude,chatgpt,gemini,deepseek,open",
                    help="comma list: claude, chatgpt, gemini, deepseek, open")
    ap.add_argument("--setup", type=int, default=2, choices=[0, 1, 2])
    ap.add_argument("--budget", type=int, default=1, choices=[0, 1, 2])
    ap.add_argument("--keywords", default="")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--json", action="store_true", help="print JSON instead of Markdown")
    ap.add_argument("--today", help="YYYY-MM-DD, for testing")
    a = ap.parse_args()
    cat = load()

    if a.list:
        print("Catalog date: %s, %d tools\n" % (cat["generated"], len(cat["tools"])))
        print("Platforms: " + ", ".join("%s = %s" % kv for kv in cat["platforms"].items()))
        for f, label in cat["fields"].items():
            print("\n%s = %s" % (f, label))
            for g, gl in cat["goals"][f].items():
                print("  %s = %s" % (g, gl))
        print("\nother = none of these fields; pass --keywords instead")
        return

    if not a.field or (a.field != "other" and a.field not in cat["fields"]):
        sys.exit("Pass --field (dev, fin, biz, data, law or other). Run --list to see the options.")
    if a.field != "other" and a.goal not in cat["goals"][a.field]:
        sys.exit("Pass a --goal for %s: %s" % (a.field, ", ".join(cat["goals"][a.field])))
    if a.field == "other" and not a.keywords:
        sys.exit("With --field other, pass --keywords.")
    a.platforms = [p.strip() for p in a.platforms.split(",") if p.strip()]
    bad = [p for p in a.platforms if p not in cat["platforms"]]
    if bad:
        sys.exit("Unknown platform(s): %s" % ", ".join(bad))

    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    rows = rank(a, cat, today)
    if a.json:
        print(json.dumps([{**{k: v for k, v in r.items() if k != "tool"}, "name": r["tool"]["name"],
                           "url": r["tool"]["url"],
                           "install": {p: r["tool"]["install"][p] for p in r["platforms"]}}
                          for r in rows[:a.top]], indent=1))
    else:
        print(as_markdown(rows, a, cat, a.top))
        print("Catalog checked on %s. Confirm a repo's last commit before recommending it." % cat["generated"])


if __name__ == "__main__":
    main()
