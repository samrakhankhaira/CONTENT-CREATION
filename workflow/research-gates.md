# Gate 2 — Research

**Blocks:** packaging and drafting.

## Purpose

Establish what is actually true before anything is written, and make every claim traceable.

## Claim taxonomy

Every claim the video will make is sorted into exactly one class:

| Class | Verification | Tool |
|---|---|---|
| **Evergreen knowledge** | Standard reference | Usually none |
| **Current fact** | Primary source, dated | Tavily |
| **Personal experience** | Talal only | **None — never researched** |
| **Religious / scholarly claim** | Named, locatable source | Tavily, extreme care |
| **Market data** | Primary source + date | Tavily |
| **Competitor evidence** | YouTube research MCP | YouTube MCP |
| **Claim requiring primary source** | The primary document itself | Tavily |

## Selectivity

Research is **selective, not exhaustive**:

- Evergreen and well-established → no search
- Personal experience → never searched, only requested from Talal
- Current, contested, numerical, regulatory, or religious → research required
- Competitor research → only for angle and gap analysis, never for copying

## Source standards

Preferred: regulators, exchanges, official documentation, primary research, court/legal texts,
named scholars and institutions with locatable sources.

Acceptable with caution: reputable journalism, well-maintained industry data.

Never sufficient alone: social posts, forum claims, AI output, other YouTube videos,
aggregators without primary attribution.

## Hard rules

- **Never fabricate** a quotation, statistic, law, fatwa, hadith, scholarly consensus, market
  figure, or technical claim.
- **Never fill a gap with something plausible.** Mark it unsupported.
- Every external result is **cached** under `content/research/<slug>/`.
- Check the cache **before** every call.
- Religious claims need a **named, locatable** source or explicit framing as Talal's own
  reasoning.

## Output

- `content/research/<slug>/plan.md`
- `content/research/<slug>/` — cached findings
- `content/sources/<slug>.md` — the source ledger

## Exit condition

Every planned claim is either supported by a ledger entry, marked
`[TALAL INPUT REQUIRED]`, or explicitly marked **unsupported — cut or reframe**.
