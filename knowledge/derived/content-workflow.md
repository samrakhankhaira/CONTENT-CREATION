# Content Workflow

The canonical order of operations for one long-form video. Nothing starts until Talal supplies a
concrete topic.

---

## The pipeline

```
concrete topic from Talal
  └─> 1.  topic intake            -> content/topics/
      2.  research plan           -> content/research/
      3.  selective current research (Tavily, only if claims need current evidence)
      4.  selective competitor research (YouTube MCP, small batches)
      5.  optional trend validation (TrendsMCP, quota-gated, usually skipped)
      6.  source ledger           -> content/sources/
      7.  original angle
      8.  title + thumbnail packaging -> content/titles/, content/thumbnails/
      9.  outline                 -> content/outlines/
      10. script draft            -> content/drafts/
      11. fact check              -> content/fact-checks/
      12. halal / trust edit
      13. retention edit
      14. final script            -> content/approved-scripts/
      15. visual cutaway plan
      16. metadata package        -> content/metadata/
      17. repurposing package     -> content/repurposing/
  after publication:
      18. analytics postmortem    -> content/analytics/
```

Each stage is a **separate file**. Do not collapse research, draft, verification, and metadata
into one document — separation is what makes review and correction possible.

---

## Gates

Stages are separated by gates that must be passed, not waved through. Each has a document in
`workflow/`:

| Gate | File | Blocks |
|---|---|---|
| Topic intake | `workflow/topic-intake.md` | All downstream work |
| Research | `workflow/research-gates.md` | Packaging and drafting |
| Title/thumbnail | `workflow/title-thumbnail-gate.md` | Outlining |
| Script quality | `workflow/script-quality-gate.md` | Approval |
| Pre-publish | `workflow/pre-publish-gate.md` | Publication |
| Post-publication | `workflow/post-publication-review.md` | — (learning loop) |

---

## Script spine

> **Gap — unextracted.** The Production Bible is understood to define a **seven-beat spine** plus
> per-format variants. That PDF was not available at setup, so the seven beats are **not
> reproduced here**. Inventing them would be fabricating the channel's core production standard.
>
> Until the PDF is extracted, `face-forward-script-architect` must:
> 1. state that the canonical seven-beat spine is unavailable,
> 2. work from the format definition and the trust doctrine, and
> 3. mark structural assumptions clearly for Talal's review.

What *is* known and locked, from the operator's brief:

- Face-forward delivery, primarily by Talal
- One of four formats per video
- Exactly one CTA per long-form video unless overridden
- Hook sharpens a real truth, never lies
- `[TALAL INPUT REQUIRED]` wherever his real experience, conviction, or religious reasoning is
  needed and absent

---

## Retention principles

Applied by `retention-editor`, as guidelines rather than mechanical rules:

cold-open quality · stakes · promise · open-loop integrity · pattern interrupts · compression ·
the two-number rule · turn placement · one CTA · spoken-English rhythm · read-aloud quality

Numerical retention intervals are guidelines. They never justify artificial manipulation,
manufactured cliffhangers, or padding.

---

## Separation of authorship

| Comes from Talal — never generated | May be drafted by the system |
|---|---|
| Personal experience, losses, doubts | Structure and sequencing |
| Religious conviction and reasoning | Research synthesis and sourcing |
| Real trades, real numbers, real outcomes | Packaging options |
| Final approval | Drafting, editing, metadata, repurposing |
