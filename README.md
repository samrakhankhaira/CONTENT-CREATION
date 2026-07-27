# Talal Builds Halal — Content OS

A persistent, production-grade content operating system for the YouTube channel
**Talal Builds Halal** — English, face-forward, presented by Muhammad Talal Mohsin.

Halal, spot-only trading and investing, plus AI build-in-public credibility.

---

## What this repository is

Not a scratchpad. It is the channel's **operating system**: doctrine, workflow, gates, templates,
and a deliberately lazy toolchain — all version-controlled so a fresh cloud session reconstructs
the whole environment from Git.

| Layer | What it holds |
|---|---|
| `knowledge/` | Canonical PDFs, extracted text, derived doctrine |
| `brand/` | Identity, audience, voice, visuals, packaging, trust and financial policy |
| `workflow/` | The six gates from topic intake to post-publication review |
| `templates/` | 14 working templates, one per stage |
| `content/` | Per-video outputs, one directory per stage |
| `.claude/` | 15 skills, 12 subagents, 12 commands, 11 rules, settings |
| `scripts/` | Bootstrap, session start, MCP enable/disable, validation, secret scan |
| `tools/` | Dormant MCP templates and preserved licenses |

---

## The governing rule

> ## NO TOPIC = NO CONTENT RESEARCH MCP CALLS
>
> **A repository setup request is not a content topic.** Neither is maintenance, a status check,
> or an idea the model had.

The system sits **idle and ready**. It does not research because a session started, because
credentials exist, or because researching seems helpful. **Curiosity is not authorization.**

### Why laziness is the design

External research costs money and quota, and quota spent on speculation is quota unavailable when
a real video needs it. TrendsMCP in particular has a **limited free allowance**, so its default
posture is **skip** — most of this channel's best content is evergreen and needs no trend data at
all.

Every external result is **cached** under `content/`, and the cache is checked before any call.

---

## Component status

| Component | Status |
|---|---|
| Canonical PDFs | **Missing** — see below |
| Derived doctrine | Ready |
| 15 custom skills | Ready |
| 12 custom subagents | Ready |
| 12 project commands | Ready |
| `skill-creator` plugin | Enabled at project scope |
| SessionStart hook | Ready |
| **Tavily MCP** | Configured, **authentication pending** |
| **YouTube competitor MCP** | Installed, built, **dormant** — awaiting `YOUTUBE_API_KEY` |
| **TrendsMCP** | **Activation-ready**, awaiting `TRENDSMCP_API_KEY` |
| **YouTube Studio MCP** | Installed, **intentionally dormant** |
| YouTube write tools | **Permanently denied** |

Full detail: `SETUP_STATUS.md`. Remaining human steps: `MANUAL_ACTIVATION.md`.

### ⚠ The three canonical PDFs are missing

`Production_Bible_Talal_Builds_Halal.pdf`, `Execution_Strategy_Talal_Builds_Halal.pdf`, and
`The_Content_Builder.pdf` were **not present** when this repository was set up — it was an empty
Git repo with zero commits, and a filesystem search found none of them.

**Nothing was invented to fill the gap.** Doctrine was built from the operator's explicit locked
overrides, which supersede the documents anyway. Two things remain genuinely unknown and are
flagged wherever they matter:

- the **seven-beat script spine** (Production Bible)
- the **title engine** (Execution Strategy)

To fix: drop the PDFs into `knowledge/canonical/`, run `python3 scripts/extract-pdfs.py`, and ask
Claude to reconcile `knowledge/derived/`.

---

## Getting started

### First session

```bash
./scripts/bootstrap-tools.sh      # install & build the MCP servers (no auth, no API calls)
python3 scripts/validate-setup.py # verify structure
python3 scripts/check-mcp-config.py  # see what's enabled and what's blocked
```

The **SessionStart hook** runs automatically each session and does the idempotent subset of this,
so a fresh cloud clone is usable without manual steps.

### Starting a video

```
/new-video why I stopped using leverage
```

`/new-video` **refuses to proceed without a concrete topic** — that refusal is the design, not a bug.

The pipeline:

```
topic intake -> research plan -> selective current research -> selective competitor research
-> optional trend validation [QUOTA GATE] -> source ledger -> original angle
-> title+thumbnail packaging -> outline -> draft -> fact check -> halal/trust edit [BLOCKING]
-> retention edit -> final script [TALAL APPROVES] -> visual plan -> metadata -> repurposing
```

### Other commands

`/validate-topic` · `/research-topic` · `/package-video` · `/build-script` ·
`/fact-check-script` · `/retention-review` · `/prepare-publication` · `/repurpose-video` ·
`/analytics-review` · `/enable-content-tools` · `/content-tools-status`

---

## Enabling credentials securely

Credentials live in **environment variables**, never in this repository.

- **Cloud:** set them in the Claude Code web environment's variable settings
- **Local:** copy `.env.example` → `.env` (git-ignored), or export in your shell

```bash
./scripts/enable-mcp.sh youtube-research   # requires YOUTUBE_API_KEY
./scripts/enable-mcp.sh trends             # requires TRENDSMCP_API_KEY
./scripts/enable-mcp.sh tavily             # OAuth, no key needed
```

The scripts **refuse** to enable a server whose credentials are missing, back up `.mcp.json`
before every change, merge JSON structurally with Python, and **never print a secret value**.

Full detail: `SECURITY.md` · step-by-step: `MANUAL_ACTIVATION.md`.

---

## Inspecting and maintaining

```bash
python3 scripts/check-mcp-config.py   # MCP status, credential presence (never values)
python3 scripts/scan-secrets.py       # committed-secret scan, redacted output
python3 scripts/validate-setup.py     # full structural validation, offline
./scripts/bootstrap-tools.sh --force  # rebuild the toolchain from pinned commits
```

Both MCP servers are pinned to exact commits in `scripts/bootstrap-tools.sh`. To upgrade, change
the pin — and **re-verify the write-tool deny list first** (`THIRD_PARTY_INVENTORY.md`), because
deny rules are name-based.

### Disabling a compromised integration

```bash
./scripts/disable-mcp.sh youtube-studio   # one server
./scripts/disable-mcp.sh --all            # emergency cut-off
```

Then restart Claude Code or run `/mcp`. **Disabling does not revoke the credential** — rotate it
(`SECURITY.md` §5).

---

## Non-negotiables

- Talal is a **practitioner, not a scholar**. Never a binding religious ruling, never fabricated
  scholarly consensus.
- **No signals. No personalized advice. Never promise returns.**
- **Never fabricate Talal's personal experiences** — the system emits `[TALAL INPUT REQUIRED]`
  instead. A draft full of those markers is a *correct* draft.
- Hooks may sharpen a real truth but **may never lie**.
- **One in four** videos carries a real loss or failure.
- **Exactly one CTA** per long-form video unless Talal overrides.
- **Publication is manual.** All YouTube write tools are permanently denied.
