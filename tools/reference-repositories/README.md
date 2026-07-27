# tools/reference-repositories/

**Deliberately empty.**

Reference repositories (`anthropics/skills`, `anthropics/claude-plugins-official`,
`hesreallyhim/awesome-claude-code`) were cloned into a temporary location for **inspection only**
and are **not committed here**.

Committing copies would duplicate upstream code, go stale silently, and — for the "awesome" list —
imply an endorsement of unaudited third-party projects.

What each was used for is recorded in `THIRD_PARTY_INVENTORY.md`.

To consult one locally:

```bash
git clone --depth 1 https://github.com/anthropics/skills.git /tmp/skills
```

`skill-creator` is available as a **plugin**, declared at project scope in
`.claude/settings.json` — Claude Code fetches it per session, so no source lives here.
