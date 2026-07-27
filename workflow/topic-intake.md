# Gate 1 — Topic Intake

**Blocks:** all downstream work.

## Purpose

Turn a topic into a specification precise enough that research and drafting cannot drift.

## Required fields

| Field | Notes |
|---|---|
| **Topic** | The concrete subject, in one sentence |
| **Format** | Confession / Myth-Bust / Technical Breakdown / Case Study — exactly one |
| **Pillar** | Halal trading & investing, or AI build-in-public |
| **Intended audience** | Which slice, and what they already know |
| **Runtime** | Target length |
| **One thing the viewer leaves knowing** | A single sentence. If it needs two, the topic is two videos. |
| **Talal's real experience** | What he has actually done here — **from Talal only** |
| **What Talal is uncertain about** | Genuine uncertainty; feeds honest-uncertainty requirement |
| **Current or evergreen** | Determines whether Tavily/TrendsMCP are even considered |

## Rules

- Fields may be **inferred from the topic** where obvious, and the inference must be shown for
  confirmation.
- **`[TALAL INPUT REQUIRED]`** for anything about his real experience, uncertainty, or religious
  conviction. Never invent these to complete the form.
- **TrendsMCP must not be used to fill missing fields.** A gap in the intake form is not a reason
  to spend quota.
- If the format is unclear, ask. Do not average two formats together.

## Pillar-balance check

Check recent output in `content/published/`. If the ~70/30 balance is drifting, flag it. Do not
block on it — flag it and let Talal decide.

## One-in-four check

If it has been several videos since a loss/failure video, note it here.

## Output

`content/topics/<slug>.md`, from `templates/topic-intake.md`.

## Exit condition

All fields present or explicitly marked `[TALAL INPUT REQUIRED]`, format chosen, and the
one-sentence takeaway written. Then research planning may begin.
