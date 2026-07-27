---
description: Enable eligible content-research MCPs after checking credentials (no API calls)
argument-hint: [tavily|youtube-research|trends|youtube-studio|all]
---

# Enable Content Tools

Target: **$ARGUMENTS** (default: check everything eligible)

## What this does

Checks which credentials exist, enables **only** eligible MCPs, and reports what remains blocked.

> **This performs no API request and no authentication.** It only edits `.mcp.json`.

## Step 1 — Check current state

```bash
python3 scripts/check-mcp-config.py
```

Reports credential **presence** — never values.

## Step 2 — Enable what's eligible

| Server | Requires | Command |
|---|---|---|
| `tavily` | Nothing (OAuth, interactive later) | `./scripts/enable-mcp.sh tavily` |
| `youtube-research` | `YOUTUBE_API_KEY` + built server | `./scripts/enable-mcp.sh youtube-research` |
| `trends` | `TRENDSMCP_API_KEY` | `./scripts/enable-mcp.sh trends` |
| `youtube-studio` | All six activation conditions | `./scripts/enable-mcp.sh youtube-studio` |

The scripts **refuse** to enable a server whose credentials are missing. That refusal is correct
behaviour — report it, don't work around it.

If a server isn't built yet: `./scripts/bootstrap-tools.sh`.

## Step 3 — Report

For each server: enabled / blocked, and **exactly what's needed** to unblock it.

## Rules

- **Never print a secret value.** Report presence only.
- **Never perform an API request** — not even to "test" a connection.
- **Never authenticate.**
- Never enable `youtube-studio` unless all six conditions hold **and** Talal explicitly asked.
- Keep `trends` disabled without `TRENDSMCP_API_KEY`.
- Keep `youtube-research` disabled without `YOUTUBE_API_KEY`.

## Then tell Talal

**A Claude Code restart may be required** for newly enabled servers to appear — or run `/mcp` to
refresh. Tavily additionally needs its **OAuth flow completed interactively via `/mcp`**.

**Enabling a tool is not permission to use it.** No content research runs without a concrete
topic; TrendsMCP additionally requires its quota gate.
