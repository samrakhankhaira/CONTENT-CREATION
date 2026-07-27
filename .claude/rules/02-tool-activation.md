# Tool Activation

> # NO TOPIC = NO CONTENT RESEARCH MCP CALLS
>
> **A repository setup request is not a content topic.**
> A maintenance request is not a content topic.
> A status check is not a content topic.
> Session start is not a content topic.
> An idea you had is not a topic.

## A concrete topic

A **specific video subject supplied by Talal**. Topic *discovery* is separate and requires his
explicit request.

## Classes

| Class | Tools | Condition |
|---|---|---|
| **A** | File ops, builds, JSON/YAML parsing, `--help`, static inspection | Always. **Zero API requests.** |
| **B** | Tavily · YouTube competitor research · TrendsMCP *(quota-gated)* | Concrete topic exists |
| **C** | YouTube Studio analytics | Channel has data **and** explicit activation |
| **D** | **All YouTube writes** | **Never** without explicit approval — denied at the permission layer |

## Before any external call

1. Is there a concrete topic? If no → **stop**.
2. Does this specific claim need external evidence? If no → **stop**.
3. Is it already in the cache and still current? If yes → **use the cache**.
4. For TrendsMCP, fill in the quota gate honestly. If you cannot → **stop**.

## Default posture

The system is **idle and ready**. It does not research because a session started, because
credentials exist, because a tool is available, or because researching seems helpful.

**Curiosity is not authorization.**

Full policy: `knowledge/derived/tool-activation-policy.md`.
