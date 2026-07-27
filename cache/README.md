# Cache

Scratch space for intermediate artefacts that are cheap to regenerate.

Contents are **git-ignored** except this file and `.gitkeep`.

## What belongs here

- Intermediate PDF extraction artefacts
- Temporary working files during a session
- Anything regenerable that would only add noise to the repository

## What does NOT belong here

| Instead of here | Put it in |
|---|---|
| External research results | `content/research/<slug>/` |
| Competitor findings | `content/competitor-analysis/<slug>/` |
| Trend validation results | `content/trend-validation/` |
| **Any credential** | An environment variable. Never a file in this repo. |

Research results are cached under `content/` **on purpose**: caching is what keeps
API quota from being wasted re-fetching things across sessions. If it were ignored
here, every fresh cloud clone would re-spend quota. See `workflow/api-budget-policy.md`.
