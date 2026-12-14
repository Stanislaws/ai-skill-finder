# Where to search when the catalog has no good fit

New skills, plugins and MCP servers appear every week, so the catalog can't hold all of them. Search these places, newest first, and vet anything you find with `vetting.md` before you recommend it.

Build the search terms from the person's own words. If they gave none, use the goal's entry in `search_keywords` in `catalog.json` (for example, `voice` becomes "brand voice writing style").

## GitHub, newest first

Add a suffix for each AI the person uses, and sort by last update:

| AI | Add to the search |
|---|---|
| Claude | `claude skill` (also try `claude plugin`, `claude code`) |
| ChatGPT / Codex | `codex skill` |
| Gemini | `gemini-cli extension` (also `antigravity` for unpaid users, who were moved to Antigravity CLI in June 2026) |
| DeepSeek | `deepseek agent` |
| Open-source agent | `mcp server` |

Search URL pattern (repositories, most recently updated first):
`https://github.com/search?q=<terms>&type=repositories&s=updated&o=desc`

If you have no web tool that can read GitHub search, use a web search for `<terms> site:github.com` instead.

## skills.sh (open skills directory)

Works for Claude, Codex, Gemini CLI, Cline, OpenCode and others, because they share the SKILL.md format.

- Browse: https://skills.sh
- From a terminal: `npx skills find "<terms>"`
- Install: `npx skills add <owner/repo> -a <agent>` where agent is `claude-code`, `codex`, `gemini-cli`, `antigravity-cli`, `cline`, `opencode` and others. Add `-g` to install for every project instead of only the current folder.

## Official MCP Registry

Every published MCP server. MCP servers work with Claude, Codex, Gemini CLI, Cline and most open-source agents.

`https://registry.modelcontextprotocol.io/v0/servers?search=<one word>`

## Per-AI stores

- **Claude:** in the Claude app, Customize → Connectors → Browse connectors; plugins at https://claude.com/plugins. Uploaded skills go in Customize → Skills.
- **ChatGPT and Codex:** in ChatGPT, open Plugins and search. In Codex CLI, type `/plugins`. Source list: https://github.com/openai/plugins
- **Gemini:** Gemini CLI extensions install straight from a GitHub URL. Gallery: https://geminicli.com/extensions. Since June 18, 2026, unpaid and Google One users use Antigravity CLI instead of Gemini CLI.
- **DeepSeek:** DeepSeek has no plugin store. Run any skill or MCP server through Cline or OpenCode with DeepSeek as the model provider. Community list: https://github.com/deepseek-ai/awesome-deepseek-agent

## Telling the person what you found

Label live results as found today and not part of the checked catalog. Give the repo link, the date of its last commit, who made it, and what you checked from `vetting.md`.
