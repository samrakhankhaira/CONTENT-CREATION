# TrendsMCP Quota

TrendsMCP has a **limited free allowance**. Default posture: **skip**.

## The ten rules

1. Never used merely because Claude was asked to set up the system.
2. Never used for generic brainstorming.
3. Not used before a concrete topic, unless Talal explicitly asks for trend-based discovery.
4. After a topic, **first decide whether it is time-sensitive.**
5. **Skip for evergreen topics** unless demand validation would materially improve packaging.
6. **One compact validation pass** per accepted topic by default.
7. **Reuse cached findings** while current.
8. Never call several trend tools when one request answers the question.
9. **Record date, query, and purpose** of every call.
10. If the allowance is close to exhausted, **stop and tell Talal** before using more.

## The gate — state this before any call

```
TRENDS QUOTA GATE
  Topic:            <concrete topic>
  Time-sensitive:   yes / no  — <why>
  Cache checked:    <files, or "no prior cache">
  Cache sufficient: yes / no  — <why not>
  Why necessary:    <what packaging or angle decision this changes>
  Requests planned: <n>  (default 1)
```

**If you cannot fill this in honestly, that is the answer: do not call.**

Log every call to `content/trend-validation/_trends-call-log.md`.

Full policy: `workflow/api-budget-policy.md`.
