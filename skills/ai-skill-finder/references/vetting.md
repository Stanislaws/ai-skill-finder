# Vetting a tool before recommending it

A skill or plugin can run code and read files on the person's computer, and an MCP server can see whatever data it is connected to. Check these before you recommend anything found outside the catalog. For catalog tools, check at least the first two.

1. **The repo still exists and is active.** Open the repo and look at the date of the last commit. Under 45 days is active, under a year is fine, and over a year needs a warning: it may not work with current versions of the AI.
2. **Who made it.** Rank official (the AI company: Anthropic, OpenAI, Google, DeepSeek) above company-built (the vendor of the data or app it connects to) above community. A community tool can be excellent, but say that it is community-built.
3. **The install steps come from the tool's own README.** Never invent a command or guess a package name. If the README has no clear install steps, say so instead of filling them in.
4. **What it touches.** Read the SKILL.md or the README's description of tools and permissions. Mention it if the tool can send email, spend money, trade, delete files or post publicly.
5. **Keys and accounts.** If it needs an API key, say where the key comes from and that it goes in an environment variable or the app's settings, never into a chat message. Say if the vendor account is paid.
6. **Adoption, as a weak signal.** Stars and recent issues show that people use it. They don't prove it is safe.

If a tool fails check 1 or 3, leave it out or say plainly why it is risky.

## Finance, legal and health tools

Tools in these fields can give confident wrong answers. When you recommend one, add one line that its outputs need human review before anyone acts on them, and that it is not financial, legal or medical advice.
