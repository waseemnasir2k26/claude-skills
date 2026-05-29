# n8n-skills — ARCHIVED 2026-04-30

**Status:** deprecated. Replaced by live `mcp__n8n-mcp__*` MCP tools.

**Why archived:**
- Nested under `n8n-skills/skills/<name>/SKILL.md` — Claude Code skill loader expects flat structure → never registered
- Functional duplication with active n8n-mcp MCP server (already in `settings.json`)
- Active project `aeo-content-engine` uses MCP directly

**Physical rename pending:**
Folder rename to `n8n-skills.archived` blocked by OneDrive sync lock. Retry via PowerShell admin OR close OneDrive sync OR delete via File Explorer when convenient.

```powershell
# After closing OneDrive sync:
Move-Item "C:\Users\info\.claude\skills\n8n-skills" "C:\Users\info\.claude\skills\n8n-skills.archived"
```

**Discovery impact:** zero. Skill loader does NOT register this folder (wrong nesting), so it's invisible to skill triggers regardless of physical name.
