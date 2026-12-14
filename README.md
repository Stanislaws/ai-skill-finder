# AI skill finder

A skill for Claude (and other AI agents that read the SKILL.md format) that finds the AI skill, plugin, agent or MCP server that best fits what you want to get done, then gives you the install steps for the AI you already use.

Ask it things like:

- "I'm a content creator and editing takes me forever. Is there a Claude skill that learns my style?"
- "I'm a financial analyst. What can help me build DCF models in ChatGPT?"
- "Which AI agents can research trading strategies with DeepSeek?"
- "I'm a lawyer with no coding experience. What can review NDAs for me?"

It asks only what it can't tell from your message (your field, your goal, which AIs you use, how much setup you can handle, and what you're willing to pay), ranks a checked catalog of 70 tools, and recommends the best two to four with the reason each one fits.

## What's inside

```
skills/ai-skill-finder/
├── SKILL.md                    instructions Claude follows
├── scripts/
│   ├── find_tools.py           ranks the catalog for your answers (Python standard library only)
│   └── refresh_catalog.py      updates each repo's last-commit date
└── references/
    ├── catalog.json            70 tools: maker, cost, setup level, last update, install steps per AI
    ├── where-to-search.md      where to look live when the catalog has no fit
    └── vetting.md              what to check before recommending a tool
```

The catalog covers five fields: software developers and AI engineers; financial analysts, investors and researchers; entrepreneurs, marketers and sales; data scientists and BI analysts; and lawyers and legal consultants. It covers five kinds of AI: Claude, ChatGPT/Codex, Gemini, DeepSeek and open-source agents such as Cline and OpenCode. Every install command comes from the tool's own README.

## Install

**Claude app (claude.ai or desktop):** download `ai-skill-finder.zip` from the Releases page. In Claude, go to Customize → Skills, click "+", then "Upload a skill", and choose the ZIP. Code execution must be turned on.

**Claude Code, Codex, Gemini CLI and other agents** (needs Node.js):

```bash
npx skills add Stanislaws/ai-skill-finder -a claude-code   # or -a codex, -a gemini-cli, -a cline, -a opencode
```

Or copy the `skills/ai-skill-finder` folder into `~/.claude/skills/`.

## How it ranks tools

Each tool gets points for fitting your field (30) and your goal (35), for matching your own keywords, for being official (8) or company-built (5), and for code updated in the last 45 days (8). It loses points for code not updated in over a year (−15), for needing more setup than you can handle (−25), and for costing more than you accept (−30). Tools that miss a limit still show up with a warning, so you can see what you'd get by stretching.

## Keeping it current

```bash
cd skills/ai-skill-finder
python3 scripts/refresh_catalog.py
```

This updates every GitHub tool's last-commit date. To add a tool, copy an entry in `references/catalog.json` and fill in every field from that tool's README.

## Limits

The catalog is a snapshot (last refreshed December 13, 2026). New tools appear every week, so the skill also tells Claude where to search live and how to vet what it finds. Recommendations in finance and law need human review and are not professional advice.

## Example

See [docs/example-content-creator.md](docs/example-content-creator.md) for a full run of the content-creator request above.

## License

MIT. See [LICENSE](LICENSE).

## About

Built by Estanislao Suhit Nadal for the AIML-500 professional portfolio (MS in Artificial Intelligence, Indiana Wesleyan University), with Claude (Anthropic) as a coding assistant. It started as an interactive web page and was rebuilt as a skill so it works inside the AI people already use.
