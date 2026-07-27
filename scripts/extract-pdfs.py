#!/usr/bin/env python3
"""Extract the canonical Talal Builds Halal PDFs to Markdown, entirely offline.

Reads  : knowledge/canonical/*.pdf
Writes : knowledge/extracted/*.md

Uses a local PDF parser only (pypdf, falling back to the `pdftotext` binary).
No network, no OCR service, no MCP, no external content service is used.

The canonical PDFs are never modified — they are opened read-only.
"""

from __future__ import annotations

import argparse
import datetime as _dt
import hashlib
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
CANONICAL = REPO / "knowledge" / "canonical"
EXTRACTED = REPO / "knowledge" / "extracted"

# source PDF filename -> output markdown stem
DOCUMENTS = {
    "Production_Bible_Talal_Builds_Halal.pdf": "production-bible",
    "Execution_Strategy_Talal_Builds_Halal.pdf": "execution-strategy",
    "The_Content_Builder.pdf": "content-builder",
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def extract_with_pypdf(path: Path) -> list[str] | None:
    """Return a list of per-page text, or None if pypdf is unavailable."""
    try:
        from pypdf import PdfReader  # type: ignore
    except ImportError:
        try:
            from PyPDF2 import PdfReader  # type: ignore
        except ImportError:
            return None

    reader = PdfReader(str(path))
    return [(page.extract_text() or "") for page in reader.pages]


def extract_with_pdftotext(path: Path) -> list[str] | None:
    """Return per-page text via the poppler `pdftotext` binary, or None."""
    if shutil.which("pdftotext") is None:
        return None
    # -layout preserves table/column structure far better than the default mode
    proc = subprocess.run(
        ["pdftotext", "-layout", "-enc", "UTF-8", str(path), "-"],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        return None
    # pdftotext separates pages with a form feed
    return proc.stdout.split("\f")


def normalise(pages: list[str]) -> list[str]:
    out = []
    for text in pages:
        lines = [ln.rstrip() for ln in text.splitlines()]
        # collapse runs of 3+ blank lines down to one blank line
        cleaned: list[str] = []
        blank = 0
        for ln in lines:
            if ln.strip():
                blank = 0
                cleaned.append(ln)
            else:
                blank += 1
                if blank <= 1:
                    cleaned.append("")
        out.append("\n".join(cleaned).strip())
    return out


def render(src_name: str, pages: list[str], engine: str, digest: str) -> str:
    now = _dt.datetime.now(_dt.timezone.utc).isoformat(timespec="seconds")
    title = src_name.replace("_", " ").replace(".pdf", "")
    head = [
        "---",
        f"source_file: {src_name}",
        f"source_path: knowledge/canonical/{src_name}",
        "extraction_status: extracted",
        f"extraction_engine: {engine}",
        "extracted_by: scripts/extract-pdfs.py",
        f"extracted_at: {now}",
        f"page_count: {len(pages)}",
        f"source_sha256: {digest}",
        "---",
        "",
        f"# {title} — Extracted Text",
        "",
        f"> Extracted locally from `knowledge/canonical/{src_name}` with **{engine}**.",
        "> No external service was used. The canonical PDF is unmodified and remains the",
        "> authority; this file is a convenience mirror for efficient access.",
        "",
        "---",
        "",
    ]
    body = []
    for i, text in enumerate(pages, start=1):
        body.append(f"<!-- page {i} -->")
        body.append("")
        body.append(text if text.strip() else "*(no extractable text on this page)*")
        body.append("")
        body.append("---")
        body.append("")
    return "\n".join(head + body).rstrip() + "\n"


def placeholder(src_name: str, stem: str) -> str:
    return f"""---
source_file: {src_name}
source_path: knowledge/canonical/{src_name}
extraction_status: PENDING — source PDF not available
extracted_by: scripts/extract-pdfs.py
extracted_at: null
page_count: null
---

# {src_name.replace('_', ' ').replace('.pdf', '')} — Extracted Text

> **THIS FILE CONTAINS NO EXTRACTED TEXT YET.**
>
> `{src_name}` is not present in `knowledge/canonical/`.
> **No content has been guessed, summarised, or reconstructed.**

Place the PDF in `knowledge/canonical/` and re-run `python3 scripts/extract-pdfs.py`.
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--check", action="store_true",
                    help="report status only; write nothing")
    args = ap.parse_args()

    EXTRACTED.mkdir(parents=True, exist_ok=True)
    missing, done = [], []

    for src_name, stem in DOCUMENTS.items():
        src = CANONICAL / src_name
        dest = EXTRACTED / f"{stem}.md"

        if not src.is_file():
            missing.append(src_name)
            print(f"[missing]  {src_name}")
            if not args.check and not dest.exists():
                dest.write_text(placeholder(src_name, stem), encoding="utf-8")
            continue

        if args.check:
            print(f"[present]  {src_name}")
            done.append(src_name)
            continue

        pages = extract_with_pypdf(src)
        engine = "pypdf"
        if pages is None:
            pages = extract_with_pdftotext(src)
            engine = "pdftotext (poppler)"
        if pages is None:
            print(f"[ERROR]    {src_name}: no PDF parser available.", file=sys.stderr)
            print("           Install one:  pip install pypdf   (or)   apt-get install poppler-utils",
                  file=sys.stderr)
            return 2

        pages = normalise(pages)
        dest.write_text(render(src_name, pages, engine, sha256(src)), encoding="utf-8")
        print(f"[extracted] {src_name} -> {dest.relative_to(REPO)} "
              f"({len(pages)} pages, {engine})")
        done.append(src_name)

    print()
    print(f"extracted: {len(done)}   missing: {len(missing)}")
    if missing:
        print("\nMissing canonical PDFs (placeholders left in place):")
        for m in missing:
            print(f"  - knowledge/canonical/{m}")
        print("\nNothing was invented to fill the gap. Add the PDFs and re-run.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
