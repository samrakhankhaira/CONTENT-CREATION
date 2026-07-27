#!/usr/bin/env bash
# SessionStart hook — Talal Builds Halal Content OS
#
# Runs on every session start in Claude Code Web (fresh clone, nothing installed)
# and locally (usually everything already installed → exits fast).
#
# Contract:
#   - idempotent; installs only what is missing
#   - NEVER authenticates
#   - NEVER calls an external content API (Tavily / YouTube / Trends)
#   - NEVER starts a long-running daemon
#   - NEVER blocks startup because an optional provider is unavailable
#   - always exits 0; optional-tool failures are recorded, not fatal
set -uo pipefail   # deliberately NOT -e: optional steps must not kill the hook

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUNTIME="$REPO/.runtime"
LOG="$RUNTIME/session-start.log"
STAMP="$(date -u '+%Y-%m-%dT%H:%M:%SZ')"

mkdir -p "$RUNTIME" 2>/dev/null || true

log() { printf '[%s] %s\n' "$STAMP" "$*" >> "$LOG" 2>/dev/null || true; }
say() { printf '%s\n' "$*"; }

# Keep the log from growing without bound across many sessions.
if [[ -f "$LOG" ]] && [[ "$(wc -l < "$LOG" 2>/dev/null || echo 0)" -gt 500 ]]; then
  tail -n 200 "$LOG" > "$LOG.tmp" 2>/dev/null && mv "$LOG.tmp" "$LOG" 2>/dev/null || true
fi

log "=== session start ==="
[[ -n "${CLAUDE_CODE_REMOTE:-}" ]] && log "environment: cloud (CLAUDE_CODE_REMOTE set)" \
                                   || log "environment: local"

STATUS_LINES=()
add() { STATUS_LINES+=("$1"); }

# ---------------------------------------------------------------------------
# 1. Runtime scaffolding (git-ignored)
# ---------------------------------------------------------------------------
mkdir -p "$RUNTIME"/{youtube-research,youtube-studio,cache} 2>/dev/null || true

# ---------------------------------------------------------------------------
# 2. Canonical PDFs — report only, never fabricate
# ---------------------------------------------------------------------------
MISSING_PDFS=0
for f in Production_Bible_Talal_Builds_Halal.pdf \
         Execution_Strategy_Talal_Builds_Halal.pdf \
         The_Content_Builder.pdf; do
  [[ -f "$REPO/knowledge/canonical/$f" ]] || MISSING_PDFS=$((MISSING_PDFS + 1))
done
if [[ $MISSING_PDFS -gt 0 ]]; then
  add "canonical PDFs: ${MISSING_PDFS}/3 missing — see knowledge/canonical/README.md"
  log "canonical PDFs missing: $MISSING_PDFS of 3"
else
  add "canonical PDFs: all 3 present"
  log "canonical PDFs: all present"
fi

# ---------------------------------------------------------------------------
# 3. Python PDF parser (needed only to extract the canonical PDFs)
# ---------------------------------------------------------------------------
if python3 -c 'import pypdf' >/dev/null 2>&1; then
  log "pypdf: already available"
elif command -v pdftotext >/dev/null 2>&1; then
  log "pypdf: absent, but pdftotext is available (sufficient fallback)"
else
  if [[ $MISSING_PDFS -lt 3 ]]; then
    # Only worth installing if there is actually something to extract.
    log "pypdf: installing (PDFs present, no parser found)"
    pip3 install --quiet --disable-pip-version-check pypdf >>"$LOG" 2>&1 \
      && log "pypdf: installed" \
      || log "pypdf: install failed (non-fatal)"
  else
    log "pypdf: skipped (no canonical PDFs to extract yet)"
  fi
fi

# ---------------------------------------------------------------------------
# 4. YouTube competitor MCP — build only if missing or stale
#    License is UNKNOWN upstream, so source lives in the ignored runtime cache,
#    never vendored into the repository.
# ---------------------------------------------------------------------------
YT_DIR="$RUNTIME/youtube-research"
YT_DIST="$YT_DIR/dist/index.js"
YT_PINNED_COMMIT="47efbaabeec54af3fa09a57dedb9e748b6ed987d"

if [[ -f "$YT_DIST" ]]; then
  # stale if any source file is newer than the build output
  if [[ -n "$(find "$YT_DIR/src" -name '*.ts' -newer "$YT_DIST" -print -quit 2>/dev/null)" ]]; then
    log "youtube-research: build is stale, rebuilding"
    (cd "$YT_DIR" && npm run build >>"$LOG" 2>&1) \
      && { add "youtube-research MCP: rebuilt"; log "youtube-research: rebuilt"; } \
      || { add "youtube-research MCP: rebuild FAILED (non-fatal)"; log "youtube-research: rebuild failed"; }
  else
    add "youtube-research MCP: built (dormant)"
    log "youtube-research: build present and current"
  fi
else
  add "youtube-research MCP: not built — run ./scripts/bootstrap-tools.sh"
  log "youtube-research: not built (pinned commit $YT_PINNED_COMMIT)"
fi

# ---------------------------------------------------------------------------
# 5. YouTube Studio MCP executable — presence check only, never authenticated
# ---------------------------------------------------------------------------
if [[ -x "$RUNTIME/youtube-studio/bin/youtube-studio-mcp" ]] \
   || command -v youtube-studio-mcp >/dev/null 2>&1; then
  add "youtube-studio MCP: installed (intentionally dormant)"
  log "youtube-studio: executable resolved"
else
  add "youtube-studio MCP: not installed — run ./scripts/bootstrap-tools.sh"
  log "youtube-studio: executable not found"
fi

# ---------------------------------------------------------------------------
# 6. Credential presence — names only, values NEVER printed or logged
# ---------------------------------------------------------------------------
CREDS_PRESENT=()
CREDS_ABSENT=()
for v in YOUTUBE_API_KEY TRENDSMCP_API_KEY YOUTUBE_MCP_CLIENT_SECRET; do
  if [[ -n "${!v:-}" ]]; then CREDS_PRESENT+=("$v"); else CREDS_ABSENT+=("$v"); fi
done
log "credentials present: ${CREDS_PRESENT[*]:-none}"
log "credentials absent:  ${CREDS_ABSENT[*]:-none}"
[[ ${#CREDS_ABSENT[@]} -gt 0 ]] && add "credentials absent: ${CREDS_ABSENT[*]}"

# ---------------------------------------------------------------------------
# 7. Concise status to the session
# ---------------------------------------------------------------------------
say "Talal Builds Halal Content OS"
for line in "${STATUS_LINES[@]}"; do say "  · $line"; done
say "  · content tools are DORMANT — no research runs without a concrete topic"

log "=== session start complete ==="

# Optional-tool failures must never block a session.
exit 0
