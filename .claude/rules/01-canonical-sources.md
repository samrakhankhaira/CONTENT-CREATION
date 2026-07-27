# Canonical Sources

## Hierarchy

1. **Talal's direct instruction** in the current conversation
2. **Locked channel overrides** — `knowledge/derived/channel-operating-doctrine.md`
3. **The three canonical PDFs** in `knowledge/canonical/`
4. **Extracted text** — `knowledge/extracted/` (convenience mirror)
5. **Derived doctrine** — `knowledge/derived/` (consolidation)

The PDFs outrank the derived docs, **except** where the locked overrides explicitly supersede them.

## Current state — the PDFs are MISSING

None of the three canonical PDFs were present at setup:

- `Production_Bible_Talal_Builds_Halal.pdf`
- `Execution_Strategy_Talal_Builds_Halal.pdf`
- `The_Content_Builder.pdf`

**Consequences you must respect:**

- The **seven-beat script spine** is unknown. Do not invent one and present it as the channel's.
- The **title engine** is unknown. Do not invent a formula and call it the channel's system.
- Per-format packaging detail beyond `brand/packaging-formats.md` is unknown.

When a task needs one of these, **say it is unextracted** and work from what is known.

## Handling

- Never edit, compress, rename, or rewrite a canonical PDF.
- Never replace a PDF with an extracted version.
- Extraction is local only: `scripts/extract-pdfs.py`. Never OCR services, never Tavily, never MCP.
- Conflicts go in `knowledge/derived/source-conflicts.md` — never silently resolved.
