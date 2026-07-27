---
description: Run the pre-publish gate and build the metadata package for an approved script
argument-hint: [topic slug]
---

# Prepare Publication

Slug: **$ARGUMENTS**

## Precondition — strict

`content/approved-scripts/<slug>.md` exists **and was approved by Talal**.

If the script is still in `drafts/`, **stop**. Metadata written against a draft promises things
the final video may not deliver.

## Step 1 — Pre-publish gate (`workflow/pre-publish-gate.md`)

**Script** — approved by Talal · zero `[TALAL INPUT REQUIRED]` markers · zero unsupported
claims · exactly one CTA

**Packaging** — title and thumbnail final and consistent · promise matches content · colour
discipline correct · no retired brand names

**Compliance** — no personalized advice anywhere · no promised returns · no religious ruling
framing · sponsorship disclosed

If any check fails, **stop and report it**. Don't proceed and note it in passing.

## Step 2 — Metadata package (`metadata-packager`)

`content/metadata/<slug>.md`: title · description · chapters · limited tags · captions ·
pinned comment · social copy.

**Every claim in the metadata must already exist in the verified script.** Metadata is not a
place for new claims — nothing here has been fact-checked.

- Description: first 2–3 lines carry the weight. **Not keyword-stuffed.**
- Tags: limited and relevant. **No stuffing.**
- Chapters: match the actual edit.
- Disclosures: positions · sponsorship/affiliate · not financial advice ·
  practitioner-not-scholar caveat where religious content appears.

## Step 3 — Visual plan

`templates/visual-cutaway-plan.md` if not already done. Review real artefacts for **private data**.

## Publication is manual

> **No MCP uploads, edits, or publishes anything. Ever.**
> All YouTube write tools are denied at the permission layer.
> Talal uploads by hand in YouTube Studio.

After publication, record it in `content/published/<slug>.md` with the date and URL so the
pillar-balance and one-in-four checks stay accurate.
