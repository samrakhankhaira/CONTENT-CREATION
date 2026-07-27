# Gate 4 — Script Quality

**Blocks:** approval.

Three edits in order. Each can send the draft back.

## 1. Fact check — `source-verifier`

Every claim classified: **verified · partially supported · disputed · time-sensitive · opinion ·
personal experience · forecast · unsupported**.

- Unsupported claims are **cut or reframed**. They are never left in with softened wording.
- Every figure carries a source and a date.
- Religious claims carry a named, locatable source, or are framed explicitly as Talal's reasoning.

Output: `content/fact-checks/<slug>.md`.

## 2. Halal / trust edit — `halal-trust-editor` *(blocking authority)*

- [ ] Practitioner-not-scholar framing throughout
- [ ] No binding religious ruling
- [ ] No fabricated scholarly consensus
- [ ] No personalized investment advice
- [ ] No promised or implied returns
- [ ] No manufactured certainty
- [ ] Ribā, gharar, maysir handled responsibly
- [ ] Honest caveats present where warranted
- [ ] Products, positions, sponsorships, benefits disclosed
- [ ] **Hook matches delivered truth**

This editor can **block approval**. Retention and packaging do not override it.

## 3. Retention edit — `retention-editor`

Cold-open quality · stakes · promise · open-loop integrity · pattern interrupts · compression ·
two-number rule · turn placement · **one CTA** · spoken-English rhythm · read-aloud quality.

Numerical retention intervals are **guidelines**. They never justify artificial manipulation,
manufactured cliffhangers, or padding. Retention edits must not reintroduce anything the trust
edit removed.

## Fabrication check — mandatory

- [ ] No invented personal experience, trade, loss, doubt, or conviction
- [ ] No invented dialogue, dates, amounts, or outcomes
- [ ] No fabricated statistics, laws, fatwas, hadith, or technical claims
- [ ] Every hypothetical labelled as hypothetical **in the script**
- [ ] All `[TALAL INPUT REQUIRED]` markers resolved **by Talal**

## Exit condition

All three passes complete, zero unresolved markers, zero unsupported claims, and **Talal's
explicit approval**. Then `content/approved-scripts/<slug>.md`.

The system cannot approve its own script.
