# Future Video Workflow

The end-to-end sequence for one long-form video. **Nothing here runs until Talal supplies a
concrete topic.**

## Entry condition

A concrete topic from Talal. Not a setup request, not a status check, not an idea the model had.
See `../knowledge/derived/tool-activation-policy.md`.

## Sequence

| # | Stage | Owner | Output |
|---|---|---|---|
| 1 | Topic intake | `topic-intake` | `content/topics/<slug>.md` |
| 2 | Research plan | `research-planner` / `research-director` | `content/research/<slug>/plan.md` |
| 3 | Current research | `source-and-fact-verifier` (Tavily) | `content/research/<slug>/` |
| 4 | Competitor research | `youtube-competitor-research` | `content/competitor-analysis/<slug>/` |
| 5 | Trend validation *(optional, gated)* | `trend-validator` | `content/trend-validation/<slug>.md` |
| 6 | Source ledger | `source-verifier` | `content/sources/<slug>.md` |
| 7 | Original angle | `executive-editor` | recorded in the topic file |
| 8 | Title + thumbnail packaging | `title-thumbnail-packaging` | `content/titles/`, `content/thumbnails/` |
| 9 | Outline | `face-forward-script-architect` | `content/outlines/<slug>.md` |
| 10 | Script draft | `script-architect` | `content/drafts/<slug>.md` |
| 11 | Fact check | `source-verifier` | `content/fact-checks/<slug>.md` |
| 12 | Halal / trust edit | `halal-trust-editor` | annotated draft |
| 13 | Retention edit | `retention-editor` | annotated draft |
| 14 | Final script | `executive-editor` + **Talal's approval** | `content/approved-scripts/<slug>.md` |
| 15 | Visual cutaway plan | `visual-production-planner` | with the approved script |
| 16 | Metadata package | `metadata-packager` | `content/metadata/<slug>.md` |
| 17 | Repurposing package | `repurposing-engine` | `content/repurposing/<slug>/` |
| 18 | Post-publication review | `analytics-postmortem` | `content/analytics/<slug>.md` |

## Non-negotiables

- **Every stage is its own file.** No collapsing.
- **Stage 14 requires Talal's explicit approval.** The system cannot self-approve a script.
- **`[TALAL INPUT REQUIRED]` blocks approval** until resolved by Talal.
- **Steps 3–5 are selective**, not automatic. Skip what the topic does not need.
- **One CTA** per long-form video unless Talal overrides.
- Publication itself is **manual and human**. No MCP uploads anything, ever.

## Slug convention

`YYYY-MM-DD-short-kebab-topic` — consistent across every directory for one video.
