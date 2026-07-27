# API Budget Policy

External providers cost money, quota, or both. This policy governs every external call. It is
enforced by `.claude/rules/03-trends-quota.md` and by the `trend-validator` skill and subagent.

---

## Universal rules

1. **No topic, no external content call.** Setup, maintenance, and status requests never justify
   an API call.
2. **Check the cache first.** Always, before every external call.
3. **Batch small.** Prefer one well-formed request over several exploratory ones.
4. **Log every call** with date, query, purpose, and where the result was cached.
5. **Never call a provider to see whether it works.** Structural validation only.

---

## TrendsMCP — strictest budget

TrendsMCP has a **limited free request allowance**. Treat every request as scarce.

### The ten rules

1. TrendsMCP must **never** be used merely because Claude was asked to set up the system.
2. TrendsMCP must **never** be used for generic brainstorming.
3. TrendsMCP must **not** be used before Talal provides a concrete topic, unless he explicitly
   asks for trend-based topic discovery.
4. After a topic is supplied, **first decide whether the topic is time-sensitive.**
5. **Skip TrendsMCP for evergreen topics** unless current demand validation would materially
   improve packaging.
6. Use **one compact validation pass per accepted topic** by default.
7. **Reuse cached trend findings** while they remain current.
8. **Never call several trend tools** when one request can answer the question.
9. **Record the date, query, and purpose** of every TrendsMCP call.
10. If the free allowance is **close to exhaustion, stop and tell Talal** before using more.

### The quota gate

Before any TrendsMCP call, the model must state, in the conversation:

```
TRENDS QUOTA GATE
  Topic:            <the concrete topic>
  Time-sensitive:   yes / no  — <why>
  Cache checked:    <file(s) checked, or "no prior cache">
  Cache sufficient: yes / no  — <why not>
  Why necessary:    <what packaging or angle decision this changes>
  Requests planned: <n>  (default 1)
```

If **time-sensitive = no** and current demand validation would not materially improve packaging,
**do not call.** Say so and continue without it.

If the gate cannot be filled in honestly, that is the answer: do not call.

### Logging

Every call is appended to `content/trend-validation/_trends-call-log.md`:

| Date | Topic | Query | Purpose | Requests | Cached to |
|---|---|---|---|---|---|

---

## Tavily

- Only after a concrete topic exists.
- Only for claims that **require current evidence** — prices, regulations, recent events, live
  product behaviour.
- Evergreen or well-established facts do not need a search.
- Prefer **primary and authoritative** sources: regulators, exchanges, official docs, primary
  research, named scholars and institutions for religious material.
- Cache useful results in `content/research/<topic-slug>/`.
- Do not repeat searches already supported by cached, still-current sources.
- **Never research merely because a session started.**

## YouTube competitor research

- Only after a concrete topic exists.
- **Small batches.** Search is the expensive call; metadata and transcripts are cheaper.
- Cache search results, metadata, and transcript references in
  `content/competitor-analysis/<topic-slug>/`.
- Avoid repeating expensive search calls across sessions — check the cache directory first.
- Extract **unanswered questions, audience objections, structural patterns, content gaps**.
- **Do not copy competitors.** Never imitate distinctive wording or creative expression.

## YouTube Studio analytics

- Dormant until explicitly activated (six conditions in
  `../knowledge/derived/tool-activation-policy.md`).
- Read-only by default even after activation.
- All write tools permanently denied at the permission layer.
- The YouTube Data API has a **daily quota of 10,000 units**; `search` costs ~100 units per call
  while most reads cost 1. Budget accordingly.

---

## Escalation

If any provider approaches its allowance, **stop and report** to Talal with what remains and what
it would be spent on. Do not silently continue, and do not silently degrade to a worse tool.
