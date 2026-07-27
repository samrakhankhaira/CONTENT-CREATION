---
description: Build and execute the research plan for an accepted topic
argument-hint: [topic slug]
---

# Research Topic

Slug: **$ARGUMENTS**

## Preconditions

1. A **concrete topic exists**. If not, stop and say so.
2. `content/topics/<slug>.md` exists. If not, run topic intake first.

## Step 1 — Plan (`research-planner`)

Classify **every claim** the video will make:

evergreen · current fact · **personal experience (never researched)** · religious/scholarly ·
market data · competitor evidence · requires primary source

Decide which need external evidence, which need Talal, and **which need nothing**. Research is
selective, not exhaustive.

Write `content/research/<slug>/plan.md`.

## Step 2 — Check the cache FIRST

Before any external call:

- `content/research/<slug>/`
- `content/competitor-analysis/<slug>/`
- `content/trend-validation/`

**If cached material is current and sufficient, use it.** Do not re-spend quota.

## Step 3 — Execute selectively

| Need | Tool | Rule |
|---|---|---|
| Current evidence | Tavily | Only claims genuinely needing it; prefer primary sources |
| Competitor evidence | `youtube-research` | Small batches; search is ~100 quota units |
| Trend validation | `trends` | **Default skip.** Full quota gate required. |
| Personal experience | **None** | `[TALAL INPUT REQUIRED]` |

## Step 4 — Source ledger

`content/sources/<slug>.md`. Every claim gets a verdict, source, type, and date.

**Unsupported claims are cut or reframed** — never softened.

## Never

Fabricate a source, quotation, statistic, law, fatwa, hadith, consensus, or figure. If it can't
be verified, **say so**. Never research merely because a session started.
