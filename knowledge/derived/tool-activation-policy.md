# Tool Activation Policy

**The governing rule of this repository.**

> ## NO TOPIC = NO CONTENT RESEARCH MCP CALLS
>
> A repository setup request is not a content topic.
> A maintenance request is not a content topic.
> A question about this repo is not a content topic.
> Session start is not a content topic.

---

## What counts as a concrete topic

A concrete topic is a **specific video subject supplied by Talal**, for example:
"why I stopped using leverage", "how I audit a token for riba exposure", "the AI agent I built
to journal my trades". It names a subject the video is about.

**Not** a concrete topic:

- "set up the repo", "install the tools", "check status"
- "give me some ideas" — this is *topic discovery*, which is a separate explicit request
- "what should I make next?" without an explicit instruction to discover topics
- Anything the model thought of on its own

**Topic discovery** is permitted only when Talal explicitly asks for it, and even then TrendsMCP
is gated by the quota policy in `workflow/api-budget-policy.md`.

---

## Tool classification

### A. Available without a topic

Structural work only. **Zero API requests.**

- Reading and writing files in this repository
- Configuring, installing, and building MCP servers
- JSON/YAML parsing, `--help`, `--version`, `npm run build`, Python imports
- Static source inspection

No external research MCP may make a **content request** in this class.

### B. Available after a concrete topic exists

| Tool | Condition |
|---|---|
| Tavily research | After a concrete topic, for claims needing current evidence |
| YouTube competitor research | After a concrete topic, in small batches, cached |
| TrendsMCP | After a concrete topic **and** only when trend validation is genuinely necessary — see the quota gate |

### C. Available only after the channel exists and has data

| Tool | Condition |
|---|---|
| YouTube Studio analytics MCP | All six activation conditions met **and** Talal explicitly asks to activate analytics |

The six conditions:

1. The Talal Builds Halal channel exists
2. The correct owner Google account is available
3. OAuth credentials have been created
4. The required YouTube APIs are enabled
5. The credentials path is available as an environment variable
6. Talal explicitly asks to activate analytics

### D. Never allowed without explicit user approval

All YouTube **write** actions, permanently denied at the permission layer:

- Video upload · video deletion · metadata update · thumbnail upload
- Playlist creation or modification
- Comment posting · comment replies
- Any other YouTube write action

These are denied in `.claude/settings.json` by exact tool name. Removing a deny entry is a
deliberate act that requires Talal's explicit instruction.

---

## Default posture

The system is **idle and ready**. It does not research because a session started, because it has
credentials, because a tool is available, or because researching seems helpful. It researches
because Talal gave it a topic and the workflow reached a step that requires evidence.

Curiosity is not authorization.

---

## Caching obligation

Every external result is cached under `content/research/`, `content/competitor-analysis/`, or
`content/trend-validation/`. Before any new external call, check the cache. Do not repeat a
search that cached, still-current sources already answer.
