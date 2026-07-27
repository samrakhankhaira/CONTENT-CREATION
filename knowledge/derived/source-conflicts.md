# Source Conflicts Register

Records disagreements between the three canonical PDFs, and between the PDFs and the operator's
locked channel overrides.

---

## Status: no document-level conflicts recorded yet

The three canonical PDFs were **not available** during setup, so no cross-document comparison has
been performed. This register is live and empty rather than complete.

---

## Recorded items

### CONFLICT-000 — canonical sources unavailable at setup

| Field | Value |
|---|---|
| Type | Missing input, not a content conflict |
| Detected | Repository setup |
| Sources | `Production_Bible_Talal_Builds_Halal.pdf`, `Execution_Strategy_Talal_Builds_Halal.pdf`, `The_Content_Builder.pdf` |
| Description | None of the three PDFs existed in the setup session; the repository was an empty Git repo with zero commits. |
| Resolution | Doctrine in `knowledge/derived/` was built **only** from the operator's locked overrides. Document-specific material (seven-beat spine, title engine, per-format packaging rules) was deliberately **left unwritten** rather than guessed. |
| Outstanding | Supply the PDFs, run `scripts/extract-pdfs.py`, then reconcile and refill this register. |

---

## How to record a conflict

When the PDFs are extracted and two sources disagree, add an entry. **Do not silently pick one.**

```markdown
### CONFLICT-00N — <short title>

| Field | Value |
|---|---|
| Type | Direct contradiction / Ambiguity / Outdated guidance / Override |
| Detected | <when, by which skill or person> |
| Source A | <file>, page <n> — "<what it says>" |
| Source B | <file>, page <n> — "<what it says>" |
| Impact | <what decision this blocks or distorts> |
| Interim handling | <what the system does until resolved> |
| Resolution | UNRESOLVED — awaiting Talal's decision |
```

### The only automatic resolutions

1. **Locked overrides win.** The operator's written overrides (channel name, language,
   presentation, audience, positioning, pillars, trust rules, colours, formats) supersede anything
   in the PDFs. Still record it as an override entry.
2. **Retired brand names lose.** Any occurrence of `Talal Ventures`, `The Wealth Wire`,
   `The Global Reset`, `Halal Alpha`, or `Clean Capital` is historical, never current.

Everything else waits for Talal. The system must not invent channel strategy to break a tie.
