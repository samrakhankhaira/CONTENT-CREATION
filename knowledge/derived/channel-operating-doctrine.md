# Channel Operating Doctrine — Talal Builds Halal

**Status:** Authoritative for everything it covers.
**Basis:** The operator's locked channel overrides, supplied directly in writing.
**Not yet reconciled with:** the three canonical PDFs, which were absent at setup time.

> **Provenance note.** Every statement in this file comes from the operator's explicit written
> brief. Nothing here is inferred from the canonical PDFs, because those PDFs were not available.
> Where the PDFs later add detail, that detail is *additive*; where they conflict, the overrides
> below win by the operator's explicit instruction, and the conflict gets recorded in
> `source-conflicts.md`.

---

## 1. Identity

| Field | Value |
|---|---|
| Active channel name | **Talal Builds Halal** |
| Language | English |
| Presentation | Face-forward, primarily delivered by Muhammad Talal Mohsin |
| Primary audience | English-speaking Muslim professionals and technically minded viewers, internationally |
| Positioning | Halal, **spot-only** trading and investing, combined with AI build-in-public credibility |

### Retired names — never use as the current brand

`Talal Ventures` · `The Wealth Wire` · `The Global Reset` · `Halal Alpha` · `Clean Capital`

If any of these appear in the canonical PDFs, they are historical brainstorming, not the brand.

---

## 2. Content pillars

- **~70% halal trading and investing**
- **~30% AI build-in-public**

The balance is measured across a body of work, not inside a single video. A run of consecutive
AI videos is drift and should be flagged.

### Framing rule for AI content

AI content must normally be framed as a **tool, system, product, or lesson connected to real
work** — something actually built, used, or learned from. AI content that is just a tutorial with
no connection to Talal's real building is off-format.

### What this channel is not

- Not a generic programming-tutorial channel
- Not a signals channel
- Not a leverage, futures, CFD, or quick-money channel

---

## 3. Trust doctrine

These are non-negotiable and bind every skill, agent, and command in this repository.

1. **Talal is a practitioner, not an Islamic scholar.**
2. Never present Talal's reasoning as a **binding religious ruling**.
3. Never **fabricate scholarly consensus**.
4. Never offer **personalized investment advice**.
5. Never **promise returns**.
6. **Show uncertainty honestly.** Uncertainty is content, not a defect.
7. Preserve the **one-in-four loss/failure-content principle** — roughly one in four videos
   should carry a real loss, failure, mistake, or thing-that-did-not-work.
8. **Hooks may sharpen a real truth but may never lie.** A hook that the video does not pay off
   is a broken promise, not a strong hook.
9. Personal experiences, losses, doubts, convictions, and religious reasoning **require Talal's
   real input**.
10. **AI must not fabricate personal experiences for him.** Where his real input is missing, the
    only correct output is the marker `[TALAL INPUT REQUIRED]`.

---

## 4. Brand identity

| Role | Hex | Usage |
|---|---|---|
| Navy | `#0B1E2D` | Primary ground; dominant surface |
| Gold | `#C9A24B` | Accent, emphasis, value markers |
| Teal | `#12705E` | Secondary accent, systems/technical cues |
| Alert red | `#B34635` | **Sparingly** — corrections and myth-busting only |

Alert red is a signal, not a decoration. If it appears on a video that is not a correction or a
myth-bust, that is a packaging error.

**Visual style:** premium, restrained, credible, finance-oriented. Explicitly avoid generic neon
crypto-bro styling — no laser eyes, no lambo imagery, no rocket emojis, no gradient neon.

---

## 5. Supported core formats

1. **Confession / Story**
2. **Myth-Bust / Correction**
3. **Technical Breakdown**
4. **Case Study / Walkthrough**

Every video must resolve to exactly one of these four. "It's a mix" is not a format; pick the
spine and let the others serve it.

> **Gap:** the Execution Strategy PDF is expected to define per-format packaging rules and the
> title engine in detail. Until it is extracted, format-specific packaging guidance is limited to
> what is written here and in `brand/packaging-formats.md`.

---

## 6. Operating rules that follow from the above

- **No content workflow begins without a concrete topic.** A setup or maintenance request is not
  a topic. See `tool-activation-policy.md`.
- **Exactly one CTA per long-form video**, unless Talal explicitly overrides it.
- Research precedes any factual script.
- Religious conviction and personal experience come from Talal, never from the model.
- Never silently resolve uncertainty by inventing an answer — surface it instead.
- English must sound natural read aloud. No generic AI-essay register.

---

## 7. Reconciliation checklist (run when the PDFs arrive)

- [ ] Extract all three PDFs via `scripts/extract-pdfs.py`
- [ ] Confirm the four formats match the Execution Strategy
- [ ] Confirm the seven-beat spine in `content-workflow.md` against the Production Bible
- [ ] Confirm the colour system and title engine against the Execution Strategy
- [ ] Confirm the one-in-four loss principle against the source that states it
- [ ] Record every disagreement in `source-conflicts.md`
- [ ] Leave the locked overrides in force regardless
