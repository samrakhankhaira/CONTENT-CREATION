---
name: content-orchestrator
description: Coordinates the complete end-to-end video production workflow from a concrete topic through to the repurposing package, sequencing the specialist skills and enforcing the gates between them. Use when Talal provides a concrete video topic and wants the full pipeline run. Does nothing during repository setup, refuses to start without a concrete topic, and never invokes TrendsMCP without satisfying the quota gate.
---

# Content Orchestrator

Runs the full pipeline. **Does nothing during setup.**

## Entry condition — enforced

> **A concrete topic from Talal.**
>
> A setup request is not a topic. A maintenance request is not a topic. A status check is not a
> topic. An idea you had is not a topic.
>
> **If there is no concrete topic, state that and stop.** Do not begin. Do not "prepare" by
> researching. Do not call any content MCP.

## Sequence

```
 1. topic intake              -> topic-intake
 2. research plan             -> research-planner
 3. selective current research-> source-and-fact-verifier (Tavily)
 4. selective competitor res. -> youtube-competitor-research
 5. optional trend validation -> trend-validator        [QUOTA GATE]
 6. source ledger             -> source-and-fact-verifier
 7. original angle
 8. title + thumbnail         -> title-thumbnail-packaging
 9. outline                   -> face-forward-script-architect
10. script draft              -> face-forward-script-architect
11. fact check                -> source-and-fact-verifier
12. halal / trust edit        -> halal-trust-editor      [BLOCKING]
13. retention edit            -> retention-editor
14. final script              -> TALAL'S APPROVAL REQUIRED
15. visual cutaway plan       -> visual-cutaway-planner
16. metadata package          -> metadata-packager
17. repurposing package       -> repurposing-engine
```

## Gate enforcement

| Gate | Rule |
|---|---|
| **Steps 3–5** | **Selective, not automatic.** Skip what the topic doesn't need. |
| **Step 5** | Default **skip**. Never call TrendsMCP without stating the full quota gate. |
| **Step 12** | `halal-trust-editor` can **block**. Retention/packaging do not override it. |
| **Step 14** | **Only Talal approves.** The system cannot promote its own draft. |
| **All** | Unresolved `[TALAL INPUT REQUIRED]` markers block approval. |

## Between stages

- Write each stage to its **own file** in the right `content/` directory
- Use the same slug throughout: `YYYY-MM-DD-short-kebab-topic`
- Check the cache before every external call
- Report progress plainly; surface blockers immediately rather than working around them

## Never

- Start without a topic
- Call TrendsMCP without the quota gate
- Call any content MCP before a topic exists
- Fabricate Talal's personal material to keep the pipeline moving
- Self-approve a script
- Touch YouTube in any write capacity

## When blocked

Say exactly what is blocked, why, and what Talal needs to supply. A pipeline halted on a missing
`[TALAL INPUT REQUIRED]` is **working correctly**.

Reference: `workflow/future-video-workflow.md`.
