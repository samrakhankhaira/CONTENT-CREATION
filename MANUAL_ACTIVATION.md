# Manual Activation

Everything below genuinely requires a human. Anything that could be automated already was.

Nothing here is urgent. The repository is complete and usable as a doctrine and workflow system
right now — these steps unlock the **external research tools**, which stay dormant until a real
video needs them.

---

## Priority order

| # | Step | Effort | Blocks |
|---|---|---|---|
| **1** | **Add the three canonical PDFs** | 2 min | The seven-beat spine and title engine |
| 2 | GitHub — nothing to do | — | — |
| 3 | YouTube Data API key | ~10 min | Competitor research |
| 4 | Tavily authorization | ~3 min | Web research |
| 5 | TrendsMCP key | ~5 min | Trend validation *(rarely needed)* |
| 6 | YouTube Studio OAuth | ~20 min | Analytics — **defer until the channel has data** |

---

## 1. Add the three canonical PDFs ← the important one

**Why this is unavoidable:** the files did not exist anywhere in the setup session. There was
nothing to copy. No amount of automation can produce a document that was never provided.

**What is blocked without them:** the **seven-beat script spine** (Production Bible) and the
**title engine** (Execution Strategy). Both were deliberately left unwritten rather than invented.

**Steps**

1. Copy these three files into `knowledge/canonical/`, with **exactly** these names:
   - `Production_Bible_Talal_Builds_Halal.pdf`
   - `Execution_Strategy_Talal_Builds_Halal.pdf`
   - `The_Content_Builder.pdf`
2. Run:
   ```bash
   python3 scripts/extract-pdfs.py
   python3 scripts/validate-setup.py
   ```
3. Ask Claude to reconcile `knowledge/derived/` against the extracted text and record any
   disagreements in `knowledge/derived/source-conflicts.md`.

Extraction is fully local (pypdf, with a `pdftotext` fallback). No external service is used.

---

## 2. GitHub connection

**Nothing to do.** The repository is already connected and the setup branch is pushed.

---

## 3. YouTube Data API key — competitor research

**Why unavoidable:** creating a Google Cloud project and issuing an API key requires an
authenticated human in the Google Cloud console.

1. Go to https://console.cloud.google.com/
2. Create a project (or select one) — e.g. *Talal Builds Halal*
3. **APIs & Services → Library** → enable **YouTube Data API v3**
4. **APIs & Services → Credentials → Create credentials → API key**
5. **Restrict the key** (do not skip): *Restrict key* → **YouTube Data API v3** only
6. Add it to your environment as `YOUTUBE_API_KEY`:
   - **Cloud:** Claude Code web → environment settings → environment variables
   - **Local:** `.env` (git-ignored), or export in your shell
7. **Start a new session**, then:
   ```bash
   ./scripts/enable-mcp.sh youtube-research
   ```

The quota is **10,000 units/day**. A `search` costs ~100 units; most other reads cost 1. The
research skills batch small and cache accordingly.

---

## 4. Tavily authorization — web research

**Why unavoidable:** OAuth requires an interactive browser consent that cannot run in a
non-interactive cloud session.

The server is **already configured** in `.mcp.json` at
`https://mcp.tavily.com/mcp`, with **no credential embedded**. Claude Code has registered it and
reports that it needs authorization — the expected "configured, authentication pending" state.

**Option A — interactive Claude Code (recommended)**

1. Open an interactive session (local terminal, or the web UI where prompts can be answered)
2. Run `/mcp`
3. Select **tavily** and complete the authentication flow

**Option B — Claude.ai connector**

Add Tavily from your claude.ai connector settings and authorize it there.

**Option C — API key instead of OAuth**

If you prefer a key, get one at https://www.tavily.com/ and set `TAVILY_API_KEY` in your
environment. Do **not** paste the key into `.mcp.json` — the key-in-URL form
(`?tavilyApiKey=…`) would write a literal secret into a tracked file, which this repository
forbids.

> **Cloud limitation, stated plainly:** the OAuth handshake could not be completed during setup
> because this session is non-interactive. That is why the status is "authentication pending"
> rather than "connected".

---

## 5. TrendsMCP key — trend validation

**Why unavoidable:** account signup and key issuance require a human.

**You may reasonably skip this indefinitely.** Most of this channel's content is evergreen, and
the policy default is to **skip** trend validation. Add the key only when you actually want
demand validation on time-sensitive topics.

1. Get a free key at https://trendsmcp.ai
2. Set `TRENDSMCP_API_KEY` in your environment
3. Start a new session, then:
   ```bash
   ./scripts/enable-mcp.sh trends
   ```

> **Enabling it is not permission to use it.** Every call must pass the quota gate in
> `workflow/api-budget-policy.md`. The free allowance is limited; if it nears exhaustion the
> system will stop and tell you.

---

## 6. YouTube Studio OAuth — analytics

**Do this later.** The channel needs to exist and accumulate real data first. Activating early
gives you noise and an unnecessary credential.

### All six conditions must be true

1. The **Talal Builds Halal channel exists**
2. The correct **owner Google account** is available
3. **OAuth credentials** have been created
4. The required **YouTube APIs are enabled**
5. The **credentials path** is in an environment variable
6. **You explicitly ask** to activate analytics

### Steps

1. https://console.cloud.google.com/ → same project as step 3
2. **Enable**: *YouTube Analytics API* and *YouTube Reporting API*
3. **OAuth consent screen** → External → add yourself as a **test user**
4. **Credentials → Create credentials → OAuth client ID → Desktop app**
5. **Download the JSON.** Store it **outside this repository** (or somewhere git-ignored) —
   e.g. `~/.config/talal/client_secret.json`
6. Set environment variables:
   ```bash
   YOUTUBE_MCP_CLIENT_SECRET=/absolute/path/to/client_secret.json   # a PATH, not the secret
   TALAL_BUILDS_HALAL_CHANNEL_CREATED=true
   ENABLE_YOUTUBE_STUDIO_MCP=true
   ```
7. Start a new session, then:
   ```bash
   ./scripts/enable-mcp.sh youtube-studio
   ```
   The script refuses unless every gate above is satisfied.
8. Complete Google OAuth **interactively** via `/mcp` when first used.

> **Write tools stay denied regardless.** Upload, delete, metadata update, thumbnail upload,
> playlist changes, comments, and replies are denied by exact name in `.claude/settings.json`.
> Enabling analytics never enables writes. Publication remains manual.

---

## Restart and reload

| Change | What's needed |
|---|---|
| New environment variable | **New session** — variables are injected at session start |
| Newly enabled MCP server | Restart Claude Code, or `/mcp` to refresh |
| OAuth completion | Interactive session, via `/mcp` |
| Skill / agent / command / rule edits | Picked up next session |
| `.claude/settings.json` edits | Restart Claude Code |

---

## Verifying

```bash
python3 scripts/check-mcp-config.py   # what's enabled, which credentials are present
python3 scripts/validate-setup.py     # full structural validation
python3 scripts/scan-secrets.py       # confirm nothing sensitive got committed
```

`check-mcp-config.py` reports credential **presence only** — never values — so its output is safe
to share.

---

## Security reminders

- **Never** paste a credential into `.mcp.json`, `settings.json`, `CLAUDE.md`, or any tracked file
- Environment variables in a cloud environment are visible to **anyone who can open a session
  there** — use restricted, project-specific keys
- To revoke or rotate: `SECURITY.md` §5
- To cut off an integration immediately: `./scripts/disable-mcp.sh --all` *(then rotate the key —
  disabling alone does not revoke it)*
