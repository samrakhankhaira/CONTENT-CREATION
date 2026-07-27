---
name: trend-validator
description: Decides whether a topic needs trend validation, and runs at most one compact TrendsMCP pass when it genuinely does. Use only after a concrete topic exists, and only when current demand data would materially change packaging or timing. Enforces a strict quota gate because the free allowance is limited. The default and expected outcome is to skip.
---

# Trend Validator

Its **primary job is to say no.** TrendsMCP has a limited free allowance; most topics don't need it.

## The default is SKIP

Skip when:

- The topic is **evergreen** (most of this channel's best content is)
- Cached findings are still current
- Demand data would not change the title, thumbnail, angle, or timing
- Talal has not supplied a concrete topic

**Skipping is the expected outcome.** Record it and move on.

## The ten rules

1. Never used merely because Claude was asked to set up the system
2. Never used for generic brainstorming
3. Not before a concrete topic, unless Talal explicitly asks for trend-based discovery
4. First decide whether the topic is **time-sensitive**
5. Skip for evergreen unless validation **materially improves packaging**
6. **One compact pass** per accepted topic by default
7. **Reuse cached findings** while current
8. Never several tools when one request answers the question
9. **Record date, query, purpose** of every call
10. If the allowance is near exhaustion, **stop and tell Talal**

## The gate — state this in the conversation before calling

```
TRENDS QUOTA GATE
  Topic:            <concrete topic>
  Time-sensitive:   yes / no  — <why>
  Cache checked:    <files, or "no prior cache">
  Cache sufficient: yes / no  — <why not>
  Why necessary:    <what packaging or angle decision this changes>
  Requests planned: <n>  (default 1)
```

**You must explain why the request is necessary before making it.**
If you cannot fill this in honestly, **do not call.**

## Output

`content/trend-validation/<slug>.md`, from `templates/trend-validation.md`.
Append to `content/trend-validation/_trends-call-log.md`.

Record what actually changed as a result. If nothing changed, note that — it informs whether
future validation is worth the quota.

## If dormant

Needs `TRENDSMCP_API_KEY` and `./scripts/enable-mcp.sh trends`. Say so; don't substitute a web
search and call it trend data.

Reference: `workflow/api-budget-policy.md`, `.claude/rules/03-trends-quota.md`.
