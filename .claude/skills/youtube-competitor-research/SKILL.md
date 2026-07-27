---
name: youtube-competitor-research
description: Researches how a specific video topic is already covered on YouTube, to find gaps and an original angle. Use only after a concrete topic exists and only when competitor evidence would change the angle or packaging. Extracts search language, title patterns, audience objections, comment questions, structural patterns, and unanswered gaps. Never copies a competitor and never imitates distinctive wording.
---

# YouTube Competitor Research

Finds what the audience is asking that nobody answers well — so Talal can answer it.

## Activation

**Only** after a concrete topic exists, and only when competitor evidence would actually change
the angle or packaging. Not as a default step.

## Quota discipline

The YouTube Data API allows **10,000 units/day**. `search` costs **~100 units** per call; most
reads cost 1. So:

1. **Check the cache first** — `content/competitor-analysis/<slug>/`
2. **Small batches.** One well-formed search beats five exploratory ones.
3. Prefer cheap reads (metadata, comments) over repeated searches
4. Cache everything: search results, metadata, transcript references

## Extract

- **Relevant videos** — what already exists
- **Search language** — how the audience actually phrases this
- **Common titles** — patterns, and which are overused
- **Audience objections** — what viewers push back on
- **Comment questions** — what gets asked and left unanswered
- **Structural patterns** — what strong videos do, as *observation*
- **Unanswered gaps** — the opening
- **Original angle** — usually Talal's real experience, his halal lens, or his build evidence

## Never copy

- **Never** imitate distinctive wording or creative expression
- **Never** replicate a structure wholesale
- **Never** reuse a title with the nouns swapped
- Patterns are observations, not templates

The output is a **gap analysis**, not a template to fill.

## Output

`content/competitor-analysis/<slug>/`, from `templates/competitor-matrix.md`. Log every call with
date, query, and results.

## If the MCP is dormant

If `youtube-research` is not enabled, say so and note it needs `YOUTUBE_API_KEY` plus
`./scripts/enable-mcp.sh youtube-research`. **Do not** substitute a web search and present it as
competitor research.

Reference: `workflow/api-budget-policy.md`.
