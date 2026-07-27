# Canonical Source Documents

This directory holds the **byte-for-byte originals** of the three source documents that
govern the Talal Builds Halal channel. They are the source of truth for the whole repository.

## Required files

| File | Status |
|---|---|
| `Production_Bible_Talal_Builds_Halal.pdf` | **MISSING — not present in the setup session** |
| `Execution_Strategy_Talal_Builds_Halal.pdf` | **MISSING — not present in the setup session** |
| `The_Content_Builder.pdf` | **MISSING — not present in the setup session** |

## Why they are missing

At setup time this repository was an **empty Git repository with zero commits**, and a
filesystem-wide search of the cloud session found none of the three PDFs. They were never
uploaded into the environment, so there was nothing to copy, extract, or preserve.

Nothing was invented to fill the gap. See `../extracted/` for the extraction placeholders and
`../derived/` for the doctrine that *was* safely derivable from the operator's explicit written
brief (the "locked channel overrides"), which takes precedence over the documents anyway.

## How to add them

1. Copy the three PDFs into this directory using their **exact filenames** above.
2. Run the extractor:

   ```bash
   python3 scripts/extract-pdfs.py
   ```

3. Re-run validation:

   ```bash
   python3 scripts/validate-setup.py
   ```

4. Ask Claude to reconcile `knowledge/derived/` against the freshly extracted text and to record
   any disagreements in `knowledge/derived/source-conflicts.md`.

## Handling rules

- **Never** edit, compress, re-save, rename internally, or rewrite these PDFs.
- **Never** replace a canonical PDF with an extracted or summarised version.
- The PDFs are the authority. `../extracted/` is a convenience mirror. `../derived/` is a
  consolidation. When they disagree, the PDF wins — except where the locked channel overrides in
  `knowledge/derived/channel-operating-doctrine.md` explicitly supersede them.
- These PDFs are **tracked in Git** (they are the project's spine). They are deliberately exempt
  from the `*.pdf` ignore patterns elsewhere in the tree.
