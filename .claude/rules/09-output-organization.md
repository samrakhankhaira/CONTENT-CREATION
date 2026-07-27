# Output Organization

## One stage, one file

Never collapse research, ledger, packaging, draft, verification, approved script, and metadata
into one document. Separation is what makes review and correction possible.

## Where things go

| Stage | Directory |
|---|---|
| Topic intake | `content/topics/` |
| Research plan & cached findings | `content/research/<slug>/` |
| Source ledger | `content/sources/` |
| Competitor analysis | `content/competitor-analysis/<slug>/` |
| Trend validation | `content/trend-validation/` |
| Titles | `content/titles/` |
| Thumbnails | `content/thumbnails/` |
| Outlines | `content/outlines/` |
| Drafts | `content/drafts/` |
| Fact checks | `content/fact-checks/` |
| **Approved scripts** | `content/approved-scripts/` |
| Metadata | `content/metadata/` |
| Repurposing | `content/repurposing/<slug>/` |
| Published record | `content/published/` |
| Analytics | `content/analytics/` |

## Slug convention

`YYYY-MM-DD-short-kebab-topic` — the same slug across every directory for one video.

## Templates

Start from `templates/`. Don't improvise a structure when a template exists.

## Approved scripts are special

Only a script Talal has **explicitly approved** goes in `content/approved-scripts/`. The system
cannot promote its own draft. Zero unresolved `[TALAL INPUT REQUIRED]` markers, zero unsupported
claims.

## Never write to

- `knowledge/canonical/` — except placing a new source PDF
- `knowledge/extracted/` — except via `scripts/extract-pdfs.py`
- `.runtime/`, `cache/` — regenerable, git-ignored
