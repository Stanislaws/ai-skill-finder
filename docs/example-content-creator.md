# Example run: content creator

Request: "I am a content creator and editing takes me forever. Is there a Claude skill that learns my style? I do not use a terminal much and I want free options."

The skill mapped this to field `biz`, goal `voice`, platform `claude`, setup `1`, budget `0` and ran:

```bash
python3 scripts/find_tools.py --field biz --goal voice --platforms claude --setup 1 --budget 0 --top 4
```

![Example run](example-run.png)

Output (December 13, 2026):

### Matches for Entrepreneur / marketer / sales: "Content in my own or my brand's style"

5 matches, 5 fit the setup and budget limits. Showing the top 4.

#### 1. Marketing plugin (by Anthropic), score 81
- Type: Plugin; Official (made by the AI company); cost: Free; setup: One command
- Last commit: 2026-12-08 (5 days ago)
- What it does: Content, campaign plans, competitor tracking and performance reports with a consistent brand voice.
- Needs: Claude Code or the Claude desktop app (Cowork), which come with paid Claude plans
- Why it matched: built for your field; does "Content in my own or my brand's style"; works with Claude
- Source: https://github.com/anthropics/knowledge-work-plugins
- Install for Claude:
    - Claude Code:
    - `/plugin marketplace add anthropics/knowledge-work-plugins`
    - `/plugin install marketing@knowledge-work-plugins`
    - Claude desktop app (Cowork): Settings → Plugins → Add plugin, paste https://github.com/anthropics/knowledge-work-plugins, then turn on marketing.

#### 2. Brand Voice (by Tribe AI), score 78
- Type: Plugin; Company-built; cost: Free; setup: One command
- Last commit: 2026-12-08 (5 days ago)
- What it does: Learns your voice from your own documents and conversations, writes guidelines, then checks new AI content against them. Commands: /brand-voice:discover-brand and /brand-voice:generate-guidelines.
- Needs: Claude Code or the Claude desktop app (Cowork), which come with paid Claude plans
- Why it matched: built for your field; does "Content in my own or my brand's style"; works with Claude
- Source: https://github.com/anthropics/knowledge-work-plugins
- Install for Claude:
    - Claude Code:
    - `/plugin marketplace add anthropics/knowledge-work-plugins`
    - `/plugin install brand-voice@knowledge-work-plugins`
    - Claude desktop app (Cowork): Settings → Plugins → Add plugin, paste https://github.com/anthropics/knowledge-work-plugins, then turn on brand-voice.

#### 3. Claude Projects (by Anthropic), score 63
- Type: App feature; Official (made by the AI company); cost: Free; setup: No terminal
- Last checked: 2026-12-11 (2 days ago)
- What it does: A project keeps your instructions and reference files, so every chat in it starts with your style guide and examples.
- Why it matched: works for any field; does "Content in my own or my brand's style"; works with Claude
- Source: https://claude.ai
- Install for Claude:
    - In Claude, create a project. Add instructions about your style and upload samples of your own work.

#### 4. Claude connectors directory (by Anthropic), score 38
- Type: Directory; Official (made by the AI company); cost: Free; setup: No terminal
- Last checked: 2026-12-11 (2 days ago)
- What it does: Connect Claude to apps you already use (and browse plugins) without a terminal.
- Why it matched: works for any field; a place to search for your task; works with Claude
- Source: https://claude.com/plugins
- Install for Claude:
    - In the Claude app: Customize → Connectors → Browse connectors, then search for your app.
    - Plugins and skills are listed at claude.com/plugins.

Catalog checked on 2026-12-13. Confirm a repo's last commit before recommending it.
