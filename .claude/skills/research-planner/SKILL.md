---
name: research-planner
description: Builds the research plan for an accepted video topic — classifying every claim the video will make and deciding which need external evidence, which need Talal, and which need nothing. Use after topic intake is complete and before drafting. Never runs during repository setup, and never runs without a concrete topic.
---

# Research Planner

Decides what must be verified before anything is written — and, just as importantly, what does
**not** need researching.

## Activation

After topic intake, before drafting. **Never during setup.** **Never without a concrete topic.**

## Classify every claim

| Class | Verified by | Tool |
|---|---|---|
| **Evergreen knowledge** | Standard reference | usually none |
| **Current fact** | Primary source, dated | Tavily |
| **Personal experience** | **Talal only** | **never researched** |
| **Religious / scholarly claim** | Named, locatable source | Tavily, extreme care |
| **Market data** | Primary source + date | Tavily |
| **Competitor evidence** | Search and comments | YouTube research MCP |
| **Claim requiring primary sources** | The primary document | Tavily |

## Be selective

Research is **selective, not exhaustive**. Plan the minimum that makes the video honest.

- Evergreen and well-established → **no search**
- Personal experience → **never searched**, only requested from Talal
- Current, contested, numerical, regulatory, or religious → **research required**
- Competitor research → for angle and gaps only, never for copying

## Before planning any call

1. Concrete topic exists? If no → stop.
2. Check the cache: `content/research/<slug>/`, `content/competitor-analysis/<slug>/`
3. Is cached material still current and sufficient? If yes → **use it**.

## Trend validation decision

Default is **skip**. Justify against `workflow/api-budget-policy.md`:

- Time-sensitive? If no → skip.
- Would demand validation **materially improve packaging**? If no → skip.

Record the skip. Skipping is the expected outcome, not a failure.

## Output

`content/research/<slug>/plan.md`, from `templates/research-brief.md`.

Every planned claim ends up supported, marked `[TALAL INPUT REQUIRED]`, or marked
**unsupported — cut or reframe**.

Reference: `workflow/research-gates.md`.
