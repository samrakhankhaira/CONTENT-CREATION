# Security

How credentials, permissions, and integrations are handled in this repository.

---

## 1. Where credentials belong

**Never in this repository.** Not in `.mcp.json`, `.claude/settings.json`, `CLAUDE.md`, shell
scripts, Markdown, committed JSON, command output, or Git history.

Credentials live in **environment variables**, referenced by `${NAME}` expansion.

### Claude Code on the web (cloud)

Set them in the **environment's variable settings** in the Claude Code web UI — the same place
the environment's network policy and setup script are configured. They are injected into the
session at start and never touch the repository.

Configuration docs: https://code.claude.com/docs/en/claude-code-on-the-web

### Local (Windows / Linux / macOS)

Copy `.env.example` → `.env` (git-ignored) and fill it in, or export in your shell profile.

```bash
export YOUTUBE_API_KEY="..."
export TRENDSMCP_API_KEY="..."
export YOUTUBE_MCP_CLIENT_SECRET="/absolute/path/to/client_secret.json"
```

The OAuth client-secret **file** must live outside the repository, or in a git-ignored location.
`YOUTUBE_MCP_CLIENT_SECRET` holds a **path**, not the secret itself.

---

## 2. Who can see cloud environment settings

Environment variables set on a Claude Code web environment are visible to:

- **You**, the account owner, in the environment settings UI
- **Anyone with access to that environment or the sessions it runs** — including anyone you share
  a session with
- **Any process inside the session container**, including tools Claude runs

Treat them as **shared with everyone who can open a session in that environment.** If your
Anthropic account is part of an organization, check whether administrators can view or manage the
environment before storing anything sensitive.

**Practical consequences:**

- Use **least-privilege** keys. A YouTube Data API key restricted to the YouTube Data API is much
  safer than an unrestricted Google Cloud key.
- Use a **separate key** for this project so you can rotate it without breaking anything else.
- Session transcripts can echo tool output. Scripts here **never print secret values** — only
  presence — precisely so a shared transcript cannot leak one.

---

## 3. Why secrets must never be committed

Git history is **permanent and distributed**. A committed secret is:

- In every clone, including any fork, and in the remote forever
- **Not removed by deleting the file** — it stays in history
- Visible to anyone with repository access, now or later
- Likely to be scraped within minutes if the repository ever becomes public

Removing a committed secret requires **rewriting history** (`git filter-repo`) *and* **rotating
the credential**, because you must assume it was captured.

**The rule: rotate first, clean up second.** A rotated key in history is inert. A cleaned-up
history with a live key is still a breach.

### Automated check

```bash
python3 scripts/scan-secrets.py
```

Detects Google API keys, OAuth client IDs and secrets, AWS keys, private key blocks, Slack and
GitHub tokens, Anthropic/OpenAI/Tavily keys, bearer tokens, JWTs, and literal assignments to
known credential variables. It reports **file, line, and a redacted fingerprint** — never the
full value. It also runs inside `scripts/validate-setup.py`.

---

## 4. Why YouTube write tools are globally denied

The Studio MCP (`youtube-studio-mcp` 0.1.0) ships **11 tools that modify the channel**, including
`youtube_delete_video`. An accidental or misdirected call could delete a video, overwrite
metadata on a live upload, or post a comment as Talal.

These actions are **irreversible or publicly visible**, and no content workflow in this
repository needs them: **publication is manual and human.** Talal uploads by hand in YouTube
Studio.

So they are denied by **exact tool name** in `.claude/settings.json`:

```
youtube_upload_video · youtube_update_video · youtube_set_thumbnail · youtube_delete_video
youtube_post_comment · youtube_reply_to_comment
youtube_create_playlist · youtube_add_to_playlist · youtube_remove_from_playlist
youtube_reporting_create_job
```

Read-only is the default **even after analytics activation**. Enabling analytics never enables
writes.

> **Deny lists are name-based.** If an upstream release renames or adds a write tool, the deny
> list will not automatically cover it. **Re-verify the tool list before upgrading the pinned
> commit** — see `THIRD_PARTY_INVENTORY.md`.

`youtube_auth` is set to **ask** rather than deny: it must stay reachable for a deliberate future
activation, but it can never fire silently.

---

## 5. Revoking and rotating credentials

### YouTube Data API key

1. https://console.cloud.google.com/apis/credentials
2. Select the project → **Credentials** → find the key
3. **Delete** (immediate revocation) or **Regenerate**
4. Update `YOUTUBE_API_KEY` in your environment settings and start a new session
5. Recommended: restrict the key to the **YouTube Data API v3** and, where possible, by referrer/IP

### Google OAuth client (Studio MCP)

1. https://console.cloud.google.com/apis/credentials → **OAuth 2.0 Client IDs**
2. Delete the client to invalidate it
3. Revoke the *granted* access separately at https://myaccount.google.com/permissions — deleting
   the client does not always revoke live tokens
4. Delete any local token cache: `rm -rf .runtime/youtube-studio/config`
5. Create a new client, download the JSON, update `YOUTUBE_MCP_CLIENT_SECRET`

### TrendsMCP key

Rotate from your account at https://trendsmcp.ai, then update `TRENDSMCP_API_KEY`.

### Tavily

Revoke the OAuth authorization from your Tavily account at https://app.tavily.com. If you ever
used a key instead, rotate it there.

---

## 6. Disabling an integration quickly

**Cut off one server:**

```bash
./scripts/disable-mcp.sh youtube-studio
```

**Cut off everything (emergency):**

```bash
./scripts/disable-mcp.sh --all
```

Then **restart Claude Code**, or run `/mcp` to refresh.

> Disabling stops Claude Code from starting the server. It does **not** revoke the credential.
> If you believe a key is compromised, **rotate it** (§5) — disabling alone is not enough.

Check current state at any time:

```bash
python3 scripts/check-mcp-config.py
```

Reports credential **presence** only — never values.

---

## 7. Handling private channel data

Analytics exports can contain private channel data (revenue, demographics, geography).

- `.gitignore` excludes `content/analytics/**/*.csv`, `*.xlsx`, `*.zip`, and provider report
  directories
- Keep written postmortems in `content/analytics/*.md` — analysis, not raw exports
- Before committing a screenshot or artefact, check for account numbers, balances, identifiers,
  open tabs, notifications, and third-party information (see `templates/visual-cutaway-plan.md`)

---

## 8. Reporting a problem

If you find a committed secret or a permission gap:

1. **Rotate the credential first.** Assume it was captured.
2. Run `python3 scripts/scan-secrets.py` to find every occurrence.
3. Remove it and, if it reached the remote, rewrite history with `git filter-repo`.
4. Record the incident and the fix in a commit message so the timeline is auditable.
