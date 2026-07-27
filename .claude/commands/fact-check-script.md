---
description: Verify every claim in a draft script and produce the fact-check ledger
argument-hint: [topic slug]
---

# Fact-Check Script

Slug: **$ARGUMENTS**

## Preconditions

`content/drafts/<slug>.md` exists. If not, stop.

## Task

Use `source-and-fact-verifier` (agent: `source-verifier`). Go **line by line**.

Assign every claim a verdict:

`verified` · `partially supported` · `disputed` · `time-sensitive` · `opinion` ·
`personal experience` · `forecast` · `unsupported`

## Required actions

| Verdict | Action |
|---|---|
| verified | Keep |
| partially supported | **Narrow the claim** to what the source supports |
| disputed | Present both sides, or cut |
| time-sensitive | Add "as of \<date\>" |
| opinion | **Label as opinion in the script** |
| personal experience | Confirm it came from Talal |
| forecast | Label as forecast; show reasoning |
| **unsupported** | **Cut or reframe** |

**Softening the wording of an unsupported claim is not an acceptable action.**

## Special scrutiny

**Numbers** — every figure needs a source and date. Never round to flatter the argument.

**Religious claims** — named, **locatable** source, or explicit framing as Talal's own reasoning.
No claimed consensus that doesn't exist. No paraphrase presented as a quotation.

## Fabrication sweep

- [ ] No invented personal experience, trade, loss, or conviction
- [ ] No invented dialogue, dates, amounts, or outcomes
- [ ] No fabricated statistics, laws, or technical claims
- [ ] Every hypothetical **labelled as hypothetical in the script**

## Output

`content/fact-checks/<slug>.md`, from `templates/fact-check-ledger.md`.

**If you cannot verify something, say so.** That is a complete answer. Never invent a source.
