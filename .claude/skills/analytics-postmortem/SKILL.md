---
name: analytics-postmortem
description: Reviews a published video's performance and audience response, separating evidence from inference and speculation. Use only after a video has been published long enough for meaningful data, the channel has real data, and the YouTube Studio MCP has been explicitly activated. Falls back to qualitative review when analytics are unavailable, and never treats a single video as a trend.
---

# Analytics Postmortem

## Activation

All three must hold:

1. The video has been published long enough for meaningful data
2. The channel exists and has data
3. The YouTube Studio MCP has been **explicitly activated** by Talal

**If analytics are unavailable, say so and run a qualitative review** from Talal's own
observation. Label which mode you are in. Do not present impressions as measurements.

## Read-only

Analytics only. **All YouTube write tools are denied.** Never modify anything in response to a
finding — the recommendation goes to Talal.

## What to review

| Signal | Question |
|---|---|
| Impressions & CTR | Did packaging earn the click? |
| First 30s retention | Did the cold open hold? |
| Retention curve | Where did people leave, and what was on screen there? |
| Average view duration | Was the runtime right? |
| Traffic sources | Who found it, and how? |
| Comments | What was misunderstood, asked, objected to? |
| Subscriber delta | Did it recruit, or just entertain? |

## Evidence discipline — the core of this skill

Label every statement:

- **Evidence** — what the data shows
- **Inference** — what it plausibly implies
- **Speculation** — what is guessed
- **Unknown** — what the data cannot answer

**Never present inference as evidence.** "Retention dropped at 4:20" is evidence. "The tangent
bored them" is inference. "Viewers don't like technical detail" is speculation — and probably wrong.

**One video is a data point, not a trend.** Do not rewrite channel strategy from a single result.
Say plainly when there isn't enough data to conclude anything.

## Trust review — not just performance

- [ ] Did the video keep the promise its packaging made?
- [ ] Did any claim need correcting after publication?
- [ ] Did comments reveal a misunderstanding worth addressing?
- [ ] Is the one-in-four loss principle still honoured?
- [ ] Is the ~70/30 pillar balance holding?

**A high-performing video that strained the trust doctrine is recorded as a problem, not a win.**

## Output

`content/analytics/<slug>.md`, from `templates/analytics-postmortem.md`.

> This postmortem **does not start a new video.** Correction candidates require Talal to supply
> the topic.

Reference: `workflow/post-publication-review.md`.
