---
source_file: The_Content_Builder.pdf
source_path: knowledge/canonical/The_Content_Builder.pdf
extraction_status: PENDING — source PDF not available at setup time
extracted_by: scripts/extract-pdfs.py
extracted_at: null
page_count: null
---

# The Content Builder — Extracted Text

> **THIS FILE CONTAINS NO EXTRACTED TEXT YET.**
>
> `The_Content_Builder.pdf` was not present anywhere in the setup session, so there was
> nothing to parse. This file is a structural placeholder so that the repository layout,
> validation, and downstream references are all correct the moment the PDF arrives.
>
> **No content from this document has been guessed, summarised, or reconstructed.**
> Any statement about what this document says would be fabrication until the PDF is supplied.

## Expected contents

This document is understood to carry the general content-building method underlying the workflow. That expectation comes from the operator's brief,
**not** from the document itself, and must be replaced by the real extracted text.

## How to populate this file

1. Place `The_Content_Builder.pdf` in `knowledge/canonical/`.
2. Run `python3 scripts/extract-pdfs.py`.

The extractor overwrites this file with the real text, preserving headings, lists, tables where
detectable, page boundaries as `<!-- page N -->` markers, and the source filename in frontmatter.

## Downstream consumers

- `knowledge/derived/` — consolidated doctrine
- `.claude/skills/` — skills that cite production/packaging standards
- `workflow/` — gates that reference these standards

Until this file is populated, those consumers rely solely on the locked channel overrides in the
operator's brief, which are recorded in `knowledge/derived/channel-operating-doctrine.md`.
