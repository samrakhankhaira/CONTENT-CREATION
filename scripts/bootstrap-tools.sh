#!/usr/bin/env bash
# Manual installation and rebuild of the MCP toolchain.
#
#   ./scripts/bootstrap-tools.sh [--force] [--skip-youtube-research] [--skip-youtube-studio]
#
# Installs into .runtime/ (git-ignored). Nothing is vendored into the repository:
# the competitor MCP has NO upstream license, so its source must not be redistributed.
#
# This script NEVER authenticates and NEVER calls an external content API.
set -uo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
RUNTIME="$REPO/.runtime"
LOG="$RUNTIME/bootstrap.log"

# --- pinned versions ---------------------------------------------------------
YT_RESEARCH_REPO="https://github.com/wynandw87/claude-code-youtube-mcp.git"
YT_RESEARCH_COMMIT="47efbaabeec54af3fa09a57dedb9e748b6ed987d"

YT_STUDIO_REPO="https://github.com/pauling-ai/youtube-mcp-server.git"
YT_STUDIO_COMMIT="af60f9b8d911fd15705c19a59d8eca2866b16c9e"

FORCE=0
SKIP_RESEARCH=0
SKIP_STUDIO=0
for arg in "$@"; do
  case "$arg" in
    --force) FORCE=1 ;;
    --skip-youtube-research) SKIP_RESEARCH=1 ;;
    --skip-youtube-studio)   SKIP_STUDIO=1 ;;
    -h|--help)
      sed -n '2,12p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) printf 'unknown option: %s\n' "$arg" >&2; exit 2 ;;
  esac
done

mkdir -p "$RUNTIME"
: > "$LOG"

G="\033[32m"; Y="\033[33m"; R="\033[31m"; B="\033[1m"; D="\033[2m"; X="\033[0m"
ok()   { printf "${G}✓${X} %s\n" "$*"; }
warn() { printf "${Y}!${X} %s\n" "$*"; }
err()  { printf "${R}✗${X} %s\n" "$*"; }
head_() { printf "\n${B}%s${X}\n" "$*"; }

FAILED=0

# ---------------------------------------------------------------------------
head_ "Preflight"
# ---------------------------------------------------------------------------
for c in git node npm python3; do
  if command -v "$c" >/dev/null 2>&1; then
    ok "$c $("$c" --version 2>&1 | head -1)"
  else
    err "$c is required but not installed"; FAILED=1
  fi
done
[[ $FAILED -eq 1 ]] && { err "preflight failed"; exit 1; }

NODE_MAJOR="$(node -p 'process.versions.node.split(".")[0]' 2>/dev/null || echo 0)"
[[ "$NODE_MAJOR" -ge 18 ]] || { err "Node >= 18 required (found $NODE_MAJOR)"; exit 1; }

# ---------------------------------------------------------------------------
head_ "YouTube competitor-research MCP (read-only)"
# ---------------------------------------------------------------------------
if [[ $SKIP_RESEARCH -eq 1 ]]; then
  warn "skipped by flag"
else
  YT_DIR="$RUNTIME/youtube-research"
  printf "${D}  license: NONE upstream — installed to .runtime/, never vendored${X}\n"
  printf "${D}  pinned commit: %s${X}\n" "$YT_RESEARCH_COMMIT"

  if [[ -d "$YT_DIR/.git" ]] && [[ $FORCE -eq 0 ]]; then
    CURRENT="$(git -C "$YT_DIR" rev-parse HEAD 2>/dev/null || echo none)"
    if [[ "$CURRENT" == "$YT_RESEARCH_COMMIT" ]]; then
      ok "already at pinned commit"
    else
      warn "at $CURRENT, re-pinning"
      git -C "$YT_DIR" fetch --depth 50 origin >>"$LOG" 2>&1
      git -C "$YT_DIR" checkout -q "$YT_RESEARCH_COMMIT" >>"$LOG" 2>&1 \
        && ok "checked out pinned commit" || { err "checkout failed"; FAILED=1; }
    fi
  else
    rm -rf "$YT_DIR"
    if git clone -q "$YT_RESEARCH_REPO" "$YT_DIR" >>"$LOG" 2>&1 \
       && git -C "$YT_DIR" checkout -q "$YT_RESEARCH_COMMIT" >>"$LOG" 2>&1; then
      ok "cloned at pinned commit"
    else
      err "clone failed (see $LOG)"; FAILED=1
    fi
  fi

  if [[ -d "$YT_DIR" ]]; then
    # postinstall.js was inspected: it only prints a setup banner.
    # install:claude is NEVER run — it would embed the literal API key in a CLI call.
    if [[ -f "$YT_DIR/package-lock.json" ]]; then
      printf "  installing dependencies with npm ci (lockfile present)...\n"
      (cd "$YT_DIR" && npm ci --no-audit --no-fund >>"$LOG" 2>&1) \
        && ok "dependencies installed (npm ci)" \
        || { warn "npm ci failed, falling back to npm install"
             (cd "$YT_DIR" && npm install --no-audit --no-fund >>"$LOG" 2>&1) \
               && ok "dependencies installed (npm install)" \
               || { err "dependency install failed"; FAILED=1; }; }
    else
      (cd "$YT_DIR" && npm install --no-audit --no-fund >>"$LOG" 2>&1) \
        && ok "dependencies installed" || { err "install failed"; FAILED=1; }
    fi

    (cd "$YT_DIR" && npm run build >>"$LOG" 2>&1) \
      && ok "built -> .runtime/youtube-research/dist/index.js" \
      || { err "build failed (see $LOG)"; FAILED=1; }

    # Preserve whatever license terms exist upstream for the record.
    mkdir -p "$REPO/tools/licenses"
    if ls "$YT_DIR"/LICEN[SC]E* >/dev/null 2>&1; then
      cp "$YT_DIR"/LICEN[SC]E* "$REPO/tools/licenses/youtube-research-LICENSE" 2>/dev/null || true
    fi
  fi
fi

# ---------------------------------------------------------------------------
head_ "YouTube Studio MCP (dormant, MIT)"
# ---------------------------------------------------------------------------
if [[ $SKIP_STUDIO -eq 1 ]]; then
  warn "skipped by flag"
else
  ST_DIR="$RUNTIME/youtube-studio"
  printf "${D}  license: MIT — pinned commit %s${X}\n" "$YT_STUDIO_COMMIT"

  if [[ -d "$ST_DIR/src/.git" ]] && [[ $FORCE -eq 0 ]]; then
    ok "source already present"
  else
    rm -rf "$ST_DIR/src"
    mkdir -p "$ST_DIR"
    if git clone -q "$YT_STUDIO_REPO" "$ST_DIR/src" >>"$LOG" 2>&1 \
       && git -C "$ST_DIR/src" checkout -q "$YT_STUDIO_COMMIT" >>"$LOG" 2>&1; then
      ok "cloned at pinned commit"
      cp "$ST_DIR/src/LICENSE" "$REPO/tools/licenses/youtube-studio-LICENSE" 2>/dev/null || true
    else
      err "clone failed (see $LOG)"; FAILED=1
    fi
  fi

  if [[ -d "$ST_DIR/src" ]]; then
    # Isolated venv so the repo's Python stays clean.
    if [[ ! -d "$ST_DIR/venv" ]] || [[ $FORCE -eq 1 ]]; then
      python3 -m venv "$ST_DIR/venv" >>"$LOG" 2>&1 && ok "venv created" \
        || { err "venv creation failed"; FAILED=1; }
    fi
    if [[ -x "$ST_DIR/venv/bin/pip" ]]; then
      printf "  installing youtube-studio-mcp (this pulls Google API client libs)...\n"
      "$ST_DIR/venv/bin/pip" install --quiet --disable-pip-version-check \
        "$ST_DIR/src" >>"$LOG" 2>&1 \
        && ok "installed into venv" \
        || { err "pip install failed (see $LOG)"; FAILED=1; }

      mkdir -p "$ST_DIR/bin"
      if [[ -x "$ST_DIR/venv/bin/youtube-studio-mcp" ]]; then
        ln -sf "$ST_DIR/venv/bin/youtube-studio-mcp" "$ST_DIR/bin/youtube-studio-mcp"
        ok "executable: .runtime/youtube-studio/bin/youtube-studio-mcp"
      fi
    fi
  fi
fi

# ---------------------------------------------------------------------------
head_ "Python PDF parser"
# ---------------------------------------------------------------------------
if python3 -c 'import pypdf' >/dev/null 2>&1; then
  ok "pypdf available"
elif command -v pdftotext >/dev/null 2>&1; then
  ok "pdftotext available (fallback parser)"
else
  pip3 install --quiet --disable-pip-version-check pypdf >>"$LOG" 2>&1 \
    && ok "pypdf installed" || warn "no PDF parser installed (non-fatal)"
fi

# ---------------------------------------------------------------------------
head_ "Summary"
# ---------------------------------------------------------------------------
printf "  log: %s\n" "${LOG#$REPO/}"
printf "${D}  No authentication was performed. No content API was called.${X}\n"
printf "${D}  Both MCP servers remain DORMANT until enabled via ./scripts/enable-mcp.sh${X}\n"

if [[ $FAILED -eq 1 ]]; then
  printf "\n${Y}Completed with failures — see the log above.${X}\n"
  printf "Optional tooling failures do not break the repository; the content OS\n"
  printf "still works for everything that does not need that server.\n"
  exit 1
fi

printf "\n${G}Bootstrap complete.${X}\n"
exit 0
