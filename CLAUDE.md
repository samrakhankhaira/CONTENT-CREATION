# Talal Builds Halal — Content OS

This repository is the content operating system for the YouTube channel **Talal Builds Halal**:
English, face-forward, presented by Muhammad Talal Mohsin.

---

## The governing rule

> # NO TOPIC = NO CONTENT RESEARCH MCP CALLS
>
> **A repository setup request is not a content topic.** Neither is maintenance, a status check,
> a question about this repo, or an idea you had.
>
> No content workflow begins without a **concrete topic from Talal**, or an **explicit request
> for topic discovery**.

**Curiosity is not authorization.** The system is idle and ready by default. It does not research
because a session started, because credentials exist, or because researching seems helpful.

---

## Channel

- **Language:** English. **Presentation:** face-forward, primarily Talal.
- **Audience:** English-speaking Muslim professionals and technically minded viewers, internationally.
- **Positioning:** halal, **spot-only** trading and investing + AI build-in-public credibility.
- **Pillars:** ~70% halal trading and investing · ~30% AI build-in-public. AI content is framed as
  a tool, system, product, or lesson **tied to real work** — not generic tutorials.
- **Formats — exactly one per video:** Confession / Story · Myth-Bust / Correction ·
  Technical Breakdown · Case Study / Walkthrough.
- **Colours:** Navy `#0B1E2D` · Gold `#C9A24B` *(accent)* · Teal `#12705E` ·
  Alert red `#B34635` *(corrections only)*.
- **Not:** a signals channel · a leverage/futures/CFD/quick-money channel · a generic
  programming-tutorial channel · a source of religious rulings.
- **Never use former brand names:** `Talal Ventures` · `The Wealth Wire` · `The Global Reset` ·
  `Halal Alpha` · `Clean Capital`.

---

## Sources of truth

1. Talal's direct instruction
2. Locked overrides — `knowledge/derived/channel-operating-doctrine.md`
3. **The three canonical PDFs** in `knowledge/canonical/` — the authority
4. `knowledge/extracted/` — derived Markdown, for efficient access
5. `knowledge/derived/` — consolidated doctrine

> **The three canonical PDFs are currently MISSING** — they were not present at setup. The
> **seven-beat script spine** and the **title engine** are therefore **unknown**. When they are
> needed, **say they are unextracted**. Never invent them and present them as the channel's system.
> See `knowledge/canonical/README.md`.

---

## Tool policy

| Class | Tools | Condition |
|---|---|---|
| **A** | File ops, builds, parsing, `--help`, static inspection | Always. **Zero API requests.** |
| **B** | Tavily · YouTube competitor research · TrendsMCP | **A concrete topic exists** |
| **C** | YouTube Studio analytics | Channel has data **and** explicit activation |
| **D** | **All YouTube writes** | **Never.** Denied at the permission layer. |

- **Never use TrendsMCP during setup or ordinary idle sessions.** Never before its quota gate.
  Default posture is **skip** — most topics here are evergreen.
- **Never use YouTube competitor research before a topic exists.**
- **Never use YouTube Studio until explicitly activated** (six conditions + Talal's request).
- **Never perform any YouTube write action** — upload, delete, metadata, thumbnail, playlist,
  comment, reply. Publication is manual and human.
- **Cache external research** in `content/` and check the cache before every call. Quota is finite.

---

## Content rules

- **Research must precede factual scripts.** Establish what's true, then write.
- **Personal experience comes from Talal.** So does religious conviction. Never fabricate his
  experiences, losses, doubts, trades, or reasoning — use `[TALAL INPUT REQUIRED]`.
- **Scholarly claims require careful verification** — named, locatable sources. Never fabricate
  consensus, hadith, verses, or fatwas.
- Talal is a **practitioner, not a scholar**. Never present his reasoning as a binding ruling.
- **No signals. No personalized advice. Never promise returns.**
- Show uncertainty honestly. Preserve the **one-in-four** loss/failure principle.
- **Hooks may sharpen a real truth but may never lie.**
- **Exactly one CTA** per long-form video unless Talal explicitly overrides.
- **Never silently resolve uncertainty by inventing an answer.** Surface it instead.

---

## Writing

English that **survives being read aloud**. Short sentences. Contractions. One idea per sentence.

**Do not write generic AI-style essays.** Banned: "in today's video" · "let's dive in" ·
"it's important to note" · "in the ever-evolving landscape" · tricolon padding · any sentence
that would fit unchanged in an essay about a different subject.

**Do not copy competitors.** Never imitate distinctive wording or creative expression.

---

## Output organisation

**Keep every stage in its own file** — research, source ledger, packaging, draft, verification,
approved script, and metadata never collapse into one document.

Save into the correct directory, with slug `YYYY-MM-DD-short-kebab-topic`:

`content/topics/` · `research/` · `sources/` · `competitor-analysis/` · `trend-validation/` ·
`titles/` · `thumbnails/` · `outlines/` · `drafts/` · `fact-checks/` · `approved-scripts/` ·
`metadata/` · `repurposing/` · `published/` · `analytics/`

Start from `templates/`. **Only Talal's explicit approval** promotes a draft to
`approved-scripts/` — the system never self-approves.

---

## Models

Use **Opus for final high-stakes creative editing** where available — script architecture, the
halal/trust edit, and executive review. Sonnet for research and operational analysis.

---

## Where things are

| Need | Path |
|---|---|
| Doctrine | `knowledge/derived/` |
| Brand & policy | `brand/` |
| Gates & workflow | `workflow/` |
| Templates | `templates/` |
| Rules | `.claude/rules/` |
| Skills / agents / commands | `.claude/skills/`, `.claude/agents/`, `.claude/commands/` |
| Tool status | `python3 scripts/check-mcp-config.py` |
| Setup state | `SETUP_STATUS.md` · `MANUAL_ACTIVATION.md` |
