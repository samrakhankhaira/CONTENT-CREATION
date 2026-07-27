# Third-Party Inventory

Every external project this repository touches, classified from **direct inspection** of the
source at the pinned commit. Nothing was installed before being inspected.

**Inspection date:** 2026-07-27

---

## 1. anthropics/skills

| Field | Value |
|---|---|
| **Source** | https://github.com/anthropics/skills |
| **Purpose** | Official Agent Skills specification, template, and reference skills |
| **Version** | Cloned at `main` for inspection; **not vendored** |
| **License** | Per-skill; reference skills carry their own `LICENSE.txt` |
| **Status** | **Reference only** |
| **Credentials** | None |
| **Installation** | None — consulted to confirm the current `SKILL.md` frontmatter contract |
| **External API calls** | **No** |
| **Write capabilities** | None |
| **Enabled now** | N/A |
| **Security notes** | Read-only consultation. The `spec/agent-skills-spec.md` and `template/SKILL.md` confirmed that `name` + `description` are the required frontmatter fields — which is what all 15 project skills use. |

## 2. anthropics/claude-plugins-official

| Field | Value |
|---|---|
| **Source** | https://github.com/anthropics/claude-plugins-official |
| **Purpose** | Official plugin marketplace; supplies the `skill-creator` plugin |
| **Version** | Marketplace tracked at `main`; `skill-creator` source is `./plugins/skill-creator` |
| **License** | Apache-2.0 (repository `LICENSE`); `skill-creator` carries its own `LICENSE.txt` |
| **Status** | **Operational — declared at project scope** |
| **Credentials** | None |
| **Installation** | Declared in `.claude/settings.json` via `extraKnownMarketplaces` + `enabledPlugins`. Claude Code fetches it per session; **no plugin source is committed here.** |
| **External API calls** | **No** content API. Claude Code clones the marketplace repo when resolving the plugin. |
| **Write capabilities** | None (authoring tooling only) |
| **Enabled now** | **Yes** — `skill-creator@claude-plugins-official` |
| **Security notes** | Anthropic-owned marketplace. Only **one** plugin is enabled — the skill-creation capability required so future custom skills can be maintained and evaluated. No unrelated plugins were installed to inflate the setup. |

## 3. hesreallyhim/awesome-claude-code

| Field | Value |
|---|---|
| **Source** | https://github.com/hesreallyhim/awesome-claude-code |
| **Purpose** | Community "awesome list" of Claude Code resources |
| **Version** | Cloned at `main` for inspection only |
| **License** | Per the repository; individual linked projects have their own terms |
| **Status** | **Reference only — deliberately not installed** |
| **Credentials** | None |
| **Installation** | **None.** Nothing from this list was installed. |
| **External API calls** | **No** |
| **Write capabilities** | N/A |
| **Enabled now** | **No** |
| **Security notes** | Per policy, repositories from an "awesome" list are **not blindly installed**. This is an index of third-party projects with unaudited code and varying licenses. Treated as a directory to consult, never as an install source. |

---

## 4. wynandw87/claude-code-youtube-mcp — competitor research

| Field | Value |
|---|---|
| **Source** | https://github.com/wynandw87/claude-code-youtube-mcp |
| **Purpose** | YouTube competitor research: search, metadata, transcripts, comments, engagement |
| **Pinned commit** | `47efbaabeec54af3fa09a57dedb9e748b6ed987d` (2026-03-28) |
| **Package** | `youtube-mcp-server` 1.0.0 (local, not published to npm) |
| **License** | **NONE — no license file in the repository** |
| **Status** | **Installed but dormant** — built, awaiting `YOUTUBE_API_KEY` |
| **Credentials** | `YOUTUBE_API_KEY` (YouTube Data API v3) |
| **Installation** | `npm ci` from the valid `package-lock.json` (lockfileVersion 3, 95 packages), then `npm run build` (tsc). Installed into **`.runtime/youtube-research/`**, which is git-ignored. |
| **External API calls** | **Will** call YouTube Data API v3 when used. **None made during setup.** |
| **Write capabilities** | **None.** All 15 tools are reads. |
| **Enabled now** | **No** — no `YOUTUBE_API_KEY` in the environment |

### Tools (all read-only)

`parse_youtube_url` · `get_transcript` · `search_transcript` · `extract_chapters` ·
`get_clean_transcript` · `get_most_replayed` · `search_videos` · `get_video_metadata` ·
`get_channel_info` · `get_playlist_items` · `get_channel_videos` · `get_trending_videos` ·
`search_within_channel` · `get_video_comments` · `calculate_engagement`

### Security notes — read these

1. **No license.** Per policy, source with no clear license is installed into an **ignored
   runtime cache** and **never vendored or redistributed** through this repository. Only the
   pinned commit and build instructions are committed.
2. **`postinstall` hook inspected before running.** `scripts/postinstall.js` was read in full: it
   only prints a setup banner to stdout. No network, no filesystem writes, no config mutation.
3. **`npm run install:claude` is NEVER used.** `scripts/install-claude-code.js` interpolates the
   literal API key into a shell command (`claude mcp add ... -e YOUTUBE_API_KEY=<key>`), which
   would place the plaintext key into user-level config and shell history. It is **blocked** by a
   deny rule in `.claude/settings.json`. This project uses `${YOUTUBE_API_KEY}` expansion instead.
4. **Network hosts reached at runtime** (from static inspection of `src/`):
   `www.googleapis.com/youtube/v3` · `www.youtube.com/watch` ·
   `www.youtube.com/youtubei/v1/player` · **`sponsor.ajay.app/api`** (SponsorBlock, a third-party
   community service). The SponsorBlock dependency is worth knowing about: it sends video IDs to a
   service unrelated to Google.
5. **Unresolved concern:** the missing license means redistribution rights are undefined. Using it
   locally is fine; vendoring it into this repository would not be. This is why it lives in
   `.runtime/`.

---

## 5. pauling-ai/youtube-mcp-server — Studio analytics

| Field | Value |
|---|---|
| **Source** | https://github.com/pauling-ai/youtube-mcp-server |
| **Purpose** | YouTube Data, Analytics, and Reporting APIs for the owned channel |
| **Pinned commit** | `af60f9b8d911fd15705c19a59d8eca2866b16c9e` (2026-02-12) |
| **Package** | `youtube-studio-mcp` **0.1.0** (verified installed) |
| **License** | **MIT** — preserved at `tools/licenses/youtube-studio-LICENSE` |
| **Status** | **Installed but dormant — intentionally** |
| **Credentials** | `YOUTUBE_MCP_CLIENT_SECRET` (path to OAuth client secret), `YOUTUBE_API_KEY` |
| **Installation** | `pip install` from the pinned source into an isolated venv at `.runtime/youtube-studio/venv`. Executable symlinked to `.runtime/youtube-studio/bin/youtube-studio-mcp`. |
| **External API calls** | **None made during setup.** No OAuth started, no token created. |
| **Write capabilities** | **YES — 11 write tools.** All are denied at the permission layer. |
| **Enabled now** | **No** — intentionally dormant |

### Tools — 41 total, by module

**Read (denied nothing):** `youtube_auth_status` · `youtube_get_channel` · `youtube_list_videos` ·
`youtube_get_video` · `youtube_search` · `youtube_search_suggestions` · `youtube_trending` ·
`youtube_get_categories` · `youtube_list_captions` · `youtube_get_transcript` ·
`youtube_list_comments` · `youtube_list_playlists` · all 13 `youtube_analytics_*` ·
`youtube_reporting_list_types` · `youtube_reporting_list_jobs` · `youtube_reporting_list_reports` ·
`youtube_reporting_download`

**WRITE — all denied in `.claude/settings.json`:**

| Tool | Action |
|---|---|
| `youtube_upload_video` | Uploads a video |
| `youtube_update_video` | Changes metadata |
| `youtube_set_thumbnail` | Uploads a thumbnail |
| `youtube_delete_video` | **Deletes a video** |
| `youtube_post_comment` | Posts a comment |
| `youtube_reply_to_comment` | Replies to a comment |
| `youtube_create_playlist` | Creates a playlist |
| `youtube_add_to_playlist` | Modifies a playlist |
| `youtube_remove_from_playlist` | Modifies a playlist |
| `youtube_reporting_create_job` | Creates a provider-side reporting job |

`youtube_auth` (starts Google OAuth) is set to **ask**, not deny — it must remain reachable for
the eventual, deliberate activation, but never fires silently.

### Security notes

1. Tool names were obtained by **static source inspection** of the `@mcp.tool()` decorators —
   the server was never started to enumerate them.
2. The deny list uses **exact tool names**, verified against the pinned commit. If the upstream
   renames a tool, the deny list must be re-verified before re-enabling.
3. Read-only remains the default **even after activation**. Enabling analytics never enables writes.
4. Verified by import test only (`import youtube_mcp` succeeds). No API call, no authentication.

---

## 6. trendsmcp-ai/Trends-MCP — trend validation

| Field | Value |
|---|---|
| **Source** | https://github.com/trendsmcp-ai/Trends-MCP |
| **Purpose** | Cross-platform trend data (Google, TikTok, Reddit, Amazon, YouTube) |
| **Version** | `server.json` declares **1.0.6**; inspected at commit `d33b22d957ae006895d7fc274ad9808b7147ead4` |
| **Endpoint** | `https://api.trendsmcp.ai/mcp` (streamable-http) |
| **License** | **MIT** |
| **Status** | **Activation-ready, awaiting key** |
| **Credentials** | `TRENDSMCP_API_KEY` (Bearer token) |
| **Installation** | **Remote server — nothing installed.** Template at `tools/mcp-templates/trendsmcp.json`. |
| **External API calls** | **No. Zero requests made. No trend query, no test call.** |
| **Write capabilities** | None (read-only trend data) |
| **Enabled now** | **No** — no `TRENDSMCP_API_KEY` present |

### Security notes

1. **Limited free allowance.** This is the reason for the strictest policy in the repository —
   `workflow/api-budget-policy.md` and `.claude/rules/03-trends-quota.md`. Default posture: **skip**.
2. The endpoint and header shape were taken from the repository's own `.mcp.json` and `server.json`,
   not from memory.
3. The key is referenced as `Bearer ${TRENDSMCP_API_KEY}` — never written to disk.
4. **Enabling it is not permission to call it.** Every call requires the quota gate.

---

## 7. Tavily MCP — web research

| Field | Value |
|---|---|
| **Source** | https://github.com/tavily-ai/tavily-mcp · https://docs.tavily.com |
| **Purpose** | Current-web research: search, extract, map, crawl |
| **Version** | `tavily-mcp` **0.2.21**; inspected at commit `259bfd205de90d74a131e9d2b29cb69ebe11feb7` |
| **Endpoint** | `https://mcp.tavily.com/mcp` (remote, HTTP) |
| **License** | **MIT** (Alpha AI Technologies Inc.) |
| **Status** | **Configured, authentication pending** |
| **Credentials** | OAuth (interactive) — **or** an API key, which this setup deliberately avoids |
| **Installation** | **Remote server — nothing installed.** Project entry in `.mcp.json`. |
| **External API calls** | **No. Zero searches. OAuth never started.** |
| **Write capabilities** | None (research only) |
| **Enabled now** | **Configured, not authenticated** |

### Security notes

1. Tavily documents **two** auth methods: an API key embedded in the URL
   (`?tavilyApiKey=<key>`), or an **OAuth flow**. This setup uses **OAuth**, because the key-in-URL
   form would write a literal secret into `.mcp.json` — which this repository forbids.
2. Because OAuth embeds no credential, the entry is safe to commit at project scope. Claude Code
   registered the server and reported that it **requires authentication** — the expected
   "configured, authentication pending" state.
3. **Authentication was not started and no Tavily tool was called.** Auth happens later,
   interactively, via `/mcp`.
4. The docs site returned HTTP 403 to automated fetches; the endpoint and config were therefore
   confirmed from the **official repository's own README** at the pinned commit.

---

## Summary

| Project | Status | Credential | External calls at setup | Writes |
|---|---|---|---|---|
| anthropics/skills | Reference only | — | No | — |
| claude-plugins-official | Operational (1 plugin) | — | No | No |
| awesome-claude-code | Reference only, not installed | — | No | — |
| claude-code-youtube-mcp | Installed but dormant | `YOUTUBE_API_KEY` | **No** | No |
| youtube-mcp-server (Studio) | Installed but dormant | `YOUTUBE_MCP_CLIENT_SECRET` | **No** | **Yes — all denied** |
| Trends-MCP | Activation-ready, awaiting key | `TRENDSMCP_API_KEY` | **No** | No |
| Tavily MCP | Configured, auth pending | OAuth | **No** | No |

## Unresolved concerns

1. **`claude-code-youtube-mcp` has no license.** Redistribution rights are undefined, so it is
   confined to the git-ignored `.runtime/` cache and never committed. Ask upstream to add a
   license, or replace it with a licensed equivalent, before vendoring anything.
2. **`claude-code-youtube-mcp` contacts `sponsor.ajay.app`** (SponsorBlock) at runtime, sending
   video IDs to a third party unrelated to Google. Acceptable for competitor research; worth
   knowing.
3. **`youtube-studio-mcp` is version 0.1.0, "Development Status :: 3 - Alpha"** and holds real
   write capability against the channel. This is the reason for the exact-name deny list rather
   than trusting a read-only mode.
4. **Deny lists are name-based.** If an upstream release renames or adds a write tool, the deny
   list will not cover it. Re-verify the tool list before upgrading either pinned commit.
