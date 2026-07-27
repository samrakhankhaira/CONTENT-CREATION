#!/usr/bin/env python3
"""Scan the repository for committed secrets.

Detects obvious credential material without ever printing a full secret value:
matches are reported by file, line number, and a redacted fingerprint only.

Exit codes:
  0  clean
  1  findings
  2  usage/internal error
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

# Directories never worth scanning
SKIP_DIRS = {
    ".git", "node_modules", "__pycache__", ".venv", "venv", ".runtime",
    "dist", "build", ".mypy_cache", ".pytest_cache", ".ruff_cache",
}

# Binary / non-text extensions
SKIP_EXT = {
    ".pdf", ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".mp4", ".mov",
    ".zip", ".gz", ".tar", ".woff", ".woff2", ".ttf", ".otf", ".pyc", ".so",
}

# (name, compiled pattern, whether a match is fatal)
PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("Google API key",          re.compile(r"AIza[0-9A-Za-z_\-]{35}")),
    ("Google OAuth client ID",  re.compile(r"[0-9]{10,}-[0-9a-z]{32}\.apps\.googleusercontent\.com")),
    ("Google OAuth secret",     re.compile(r"GOCSPX-[0-9A-Za-z_\-]{20,}")),
    ("AWS access key id",       re.compile(r"AKIA[0-9A-Z]{16}")),
    ("Private key block",       re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH |PGP )?PRIVATE KEY-----")),
    ("Slack token",             re.compile(r"xox[baprs]-[0-9A-Za-z\-]{10,}")),
    ("GitHub token",            re.compile(r"gh[pousr]_[0-9A-Za-z]{36,}")),
    ("Anthropic key",           re.compile(r"sk-ant-[0-9A-Za-z_\-]{20,}")),
    ("OpenAI key",              re.compile(r"sk-[A-Za-z0-9]{32,}")),
    ("Tavily key",              re.compile(r"tvly-[0-9A-Za-z_\-]{16,}")),
    ("Bearer token literal",    re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{24,}")),
    ("JWT",                     re.compile(r"eyJ[A-Za-z0-9_\-]{10,}\.eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}")),
]

# Assignment of a known credential variable to a non-empty, non-placeholder value
CRED_VARS = [
    "YOUTUBE_API_KEY", "TRENDSMCP_API_KEY", "YOUTUBE_MCP_CLIENT_SECRET",
    "TAVILY_API_KEY", "ANTHROPIC_API_KEY", "GOOGLE_CLIENT_SECRET",
]
ASSIGN = re.compile(
    r"\b(" + "|".join(CRED_VARS) + r")\b\s*[:=]\s*[\"']?([^\s\"',}]+)",
)

# Values that are obviously not real credentials
PLACEHOLDER = re.compile(
    r"^(|null|none|false|true|xxx+|your[_\-]?.*|<.*>|\$\{.*\}|\$[A-Z_]+|"
    r"changeme|placeholder|example|replace.*|todo|\.\.\.|\*+)$",
    re.IGNORECASE,
)

# Files allowed to mention credential variable names (they define the contract)
ALLOWLIST_FILES = {
    ".env.example", "SECURITY.md", "MANUAL_ACTIVATION.md", "README.md",
    "SETUP_STATUS.md", "THIRD_PARTY_INVENTORY.md", "CLAUDE.md",
    "scan-secrets.py", "enable-mcp.sh", "disable-mcp.sh", "check-mcp-config.py",
    "validate-setup.py", "session-start.sh", "bootstrap-tools.sh",
}


def fingerprint(secret: str) -> str:
    """Redacted, non-reversible display form. Never prints the full value."""
    if len(secret) <= 8:
        return f"{secret[:1]}***  (len {len(secret)})"
    return f"{secret[:4]}…{secret[-2:]}  (len {len(secret)})"


def tracked_files() -> list[Path]:
    """Prefer git-tracked files; fall back to a filesystem walk."""
    try:
        out = subprocess.run(
            ["git", "-C", str(REPO), "ls-files", "-z"],
            capture_output=True, text=True, check=True,
        ).stdout
        paths = [REPO / p for p in out.split("\0") if p]
        if paths:
            return paths
    except (subprocess.CalledProcessError, FileNotFoundError):
        pass

    found = []
    for p in REPO.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        found.append(p)
    return found


def scan_file(path: Path) -> list[tuple[int, str, str]]:
    """Return [(lineno, rule, redacted)]."""
    if path.suffix.lower() in SKIP_EXT:
        return []
    if any(part in SKIP_DIRS for part in path.parts):
        return []
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except (OSError, UnicodeDecodeError):
        return []

    hits: list[tuple[int, str, str]] = []
    allowed = path.name in ALLOWLIST_FILES

    for lineno, line in enumerate(text.splitlines(), start=1):
        if len(line) > 4000:
            continue
        for rule, pat in PATTERNS:
            for m in pat.finditer(line):
                hits.append((lineno, rule, fingerprint(m.group(0))))
        if not allowed:
            for m in ASSIGN.finditer(line):
                var, val = m.group(1), m.group(2)
                if PLACEHOLDER.match(val):
                    continue
                hits.append((lineno, f"{var} assigned a literal value",
                             fingerprint(val)))
    return hits


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--quiet", action="store_true", help="only print findings")
    args = ap.parse_args()

    files = tracked_files()
    findings: list[tuple[Path, int, str, str]] = []

    for f in files:
        for lineno, rule, redacted in scan_file(f):
            findings.append((f, lineno, rule, redacted))

    if not args.quiet:
        print(f"scanned {len(files)} files")

    if findings:
        print(f"\n!! {len(findings)} potential secret(s) found:\n")
        for path, lineno, rule, redacted in findings:
            try:
                rel = path.relative_to(REPO)
            except ValueError:
                rel = path
            print(f"  {rel}:{lineno}")
            print(f"      rule      : {rule}")
            print(f"      value     : {redacted}   <- redacted, never printed in full")
        print("\nRemove the value, rotate the credential, and use an environment")
        print("variable instead. See SECURITY.md for rotation steps.")
        return 1

    if not args.quiet:
        print("clean — no obvious committed secrets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
