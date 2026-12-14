---
name: ai-skill-finder
description: Finds the AI skill, plugin, agent or MCP server that best fits what a person wants to get done, for Claude, ChatGPT/Codex, Gemini, DeepSeek or open-source agents, and gives install steps for the AI they use. Use it whenever someone asks "is there a skill/plugin/agent/tool for X", "what AI tool should I use for my job", "how do I make Claude (or ChatGPT, Gemini) do X", or wants AI help that fits their field (developers, finance, marketing and sales, data and BI, legal) or their own style, even if they never say "skill".
---

# AI skill finder

People often know what they want done ("edit my videos in my style", "build a DCF faster") but not which of the thousands of skills, plugins, agents and MCP servers does it, or whether it works with the AI they already pay for. This skill narrows that down to a few checked options, explains why each one fits, and gives install steps for that person's AI.

The checked catalog is `references/catalog.json`: 70 tools across five fields, each with who made it, cost, setup level, the date its code last changed, and install steps per AI taken from the tool's own README.

## Step 1: Get five answers

Take them from the conversation when they are already there, and ask only for what is missing, in one short message.

1. **Field.** One of: `dev` (software developer or AI engineer), `fin` (financial analyst, investor, researcher), `biz` (entrepreneur, marketer, sales), `data` (data scientist, BI analyst), `law` (lawyer, legal consultant). If none fits, use `other` and work from keywords.
2. **Goal.** What they want done. Map it to a goal id; run `python3 scripts/find_tools.py --list` to see them. If the goal is broader than any id, pick the closest one and also pass their words as `--keywords`.
3. **Which AIs they use:** `claude`, `chatgpt`, `gemini`, `deepseek`, `open` (open-source agents such as Cline or OpenCode). Default to all five if they don't say.
4. **Setup they can handle:** `0` no terminal, `1` one command, `2` terminal and config files. People who never mention a terminal are usually `0` or `1`.
5. **Extra cost they accept:** `0` free only, `1` pay-per-use API key, `2` a vendor account, often paid. Default `1`.

Don't ask about anything you can reasonably infer. A content creator asking for a Claude skill has told you field `biz`, platform `claude`, and probably setup `0` or `1`.

## Step 2: Rank the catalog

```bash
python3 scripts/find_tools.py --field biz --goal voice --platforms claude,gemini --setup 0 --budget 0 --keywords "video editing" --top 5
```

The script scores each tool on field and goal fit, keyword matches, who made it, how recently its code changed, and whether it fits the setup and budget limits. Tools that miss a limit stay in the list with a warning, so the person can see what they would get by stretching. Use `--json` if you want to process the results further.

On Windows, use `python` (or `py`) if `python3` is not found.

If you can't run code, read `references/catalog.json` directly and apply the same idea: field and goal first, then official before company-built before community, then recent before stale.

## Step 3: Check the top picks

The catalog dates are from the day it was last refreshed (shown at the top of `--list`). If you have web access, open the repo of each tool you are about to recommend and confirm it still exists and was updated recently. If a repo is gone or stale, drop it or say so. Use `references/vetting.md` for what to check.

## Step 4: Answer

Recommend the best two to four, not every match. For each one, give:

- the name, who made it (official, company-built or community) and a link to its source
- what it does, in a sentence
- why it fits this person's answers, and any warning (needs a terminal, paid account, not updated in a year)
- install steps for the AI they use, copied from the catalog or the tool's README, with commands in code blocks
- the date its code last changed

Put the strongest fit first and say in one line why it beats the next one. If two AIs are involved, give steps for the one they use most and offer the other.

When the person wants output that matches their own style (writing, video, design, reports), say how the tool learns it: Brand Voice reads their own documents, and Claude Projects or Gemini Gems keep their style guide and samples. Suggest they give it a few examples of their own past work.

## Step 5: When the catalog falls short

If nothing fits, or the person's field or goal is outside the catalog, search live with `references/where-to-search.md` and vet each find with `references/vetting.md`. Label those results as found today and not part of the checked catalog.

## Rules

- Never invent a tool, repo, package name or install command. If you can't find a fit, say so and give the person the search links instead.
- Never ask the person to paste an API key, password or token into the chat. Tell them to set it as an environment variable or in the tool's settings.
- Don't install or run anything on the person's computer unless they ask you to, and show them the command first.
- For finance, legal and health tools, add one line that the output needs human review and is not professional advice.
- Gemini: since June 18, 2026, Google has moved unpaid and Google One users from Gemini CLI to Antigravity CLI. If the person uses Gemini without a paid plan, say so, and for skills use `npx skills add <owner/repo> -a antigravity-cli` instead of `-a gemini-cli`.

## Keeping the catalog current

`python3 scripts/refresh_catalog.py` updates every GitHub tool's last-commit date (needs git and network access). To add a tool, copy an existing entry in `catalog.json` and fill in every field from the tool's own README.
