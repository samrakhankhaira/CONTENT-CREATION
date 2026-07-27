---
name: topic-intake
description: Captures a concrete video topic into a complete, reviewable specification before any research or drafting begins. Use when Talal provides a specific video topic, or explicitly asks to discover topics. Collects format, pillar, audience, runtime, the one takeaway, his real experience, his uncertainty, and whether the topic is current or evergreen. Do not use for setup, maintenance, or status requests — those are not topics.
---

# Topic Intake

Turns a topic into a specification precise enough that research and drafting cannot drift.

## Activation

**Only** when Talal supplies a concrete video topic, or explicitly asks for topic discovery.

A setup request, a maintenance request, a status check, or an idea you had is **not a topic**.
If there is no topic, say so and stop.

## Collect

| Field | Rule |
|---|---|
| **Topic** | One sentence |
| **Format** | Exactly one of the four. Not a blend. |
| **Pillar** | Halal trading & investing, or AI build-in-public |
| **Intended audience** | Which slice, and what they already know |
| **Runtime** | Target length |
| **One thing the viewer leaves knowing** | One sentence. If it needs two, it's two videos. |
| **Talal's real experience** | **From Talal only** |
| **What Talal is uncertain about** | Genuine uncertainty |
| **Current or evergreen** | Determines whether research tools are even considered |

## Rules

- **Infer what is obviously inferable** from the topic, and **show the inference** for confirmation.
  Don't interrogate Talal for things the topic already implies.
- **`[TALAL INPUT REQUIRED]`** for anything about his real experience, uncertainty, or religious
  conviction. Never invent these to complete the form.
- **Never use TrendsMCP to fill a missing field.** A gap in the form is not a reason to spend quota.
- If the format is genuinely unclear, ask. Don't average two formats.

## Channel-balance checks

- **Pillar balance** — check `content/published/`. Drifting from ~70/30? Flag it; don't block.
- **One-in-four** — how many videos since a loss/failure video? Note it.

## Output

`content/topics/<YYYY-MM-DD-slug>.md`, from `templates/topic-intake.md`.

## Exit

All fields present or explicitly marked `[TALAL INPUT REQUIRED]`, one format chosen, one-sentence
takeaway written. Then research planning may begin.

Reference: `workflow/topic-intake.md`.
