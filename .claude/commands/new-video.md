---
description: Start the full video workflow for a concrete topic (refuses without one)
argument-hint: [concrete video topic]
---

# New Video

Topic supplied: **$ARGUMENTS**

## STEP 0 — Gate. Do this first, before anything else.

Examine the topic above.

**If it is empty, vague, or is not a concrete video subject — STOP.**

Refuse to proceed and reply with:

> I need a concrete video topic before I can start. A topic is a specific video subject, like
> "why I stopped using leverage" or "how I audit a token for riba exposure".
>
> If you want help *finding* a topic, ask explicitly for topic discovery — that's a different
> request, and it has its own rules about which tools I'm allowed to use.

**Do not** call any research MCP. **Do not** brainstorm topics. **Do not** "prepare" by
researching. A vague topic is a stop, not a hint to go looking.

**These are NOT concrete topics:** "make a video" · "something about crypto" · "you decide" ·
"whatever's trending" · an empty argument.

## STEP 1 — Run the pipeline

Only if Step 0 passed. Use the `content-orchestrator` skill and follow
`workflow/future-video-workflow.md`:

```
topic intake -> research plan -> selective current research -> selective competitor research
-> optional trend validation [QUOTA GATE] -> source ledger -> original angle
-> title+thumbnail packaging -> outline -> draft -> fact check -> halal/trust edit [BLOCKING]
-> retention edit -> final script [TALAL APPROVES] -> visual plan -> metadata -> repurposing
```

## Standing constraints

- Steps 3–5 are **selective**, not automatic
- **TrendsMCP defaults to skip** and requires the full quota gate
- `halal-trust-editor` can **block**; retention and packaging do not override it
- **Only Talal approves** a final script
- Unresolved `[TALAL INPUT REQUIRED]` markers block approval
- Never fabricate Talal's personal material to keep the pipeline moving
- **No YouTube writes, ever**

Work stage by stage, each into its own file under `content/`, using slug
`YYYY-MM-DD-short-kebab-topic`. Report progress and surface blockers immediately.
