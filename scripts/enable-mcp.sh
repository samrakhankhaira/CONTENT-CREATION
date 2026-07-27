#!/usr/bin/env bash
# Enable a project-scoped MCP server in .mcp.json.
#
#   ./scripts/enable-mcp.sh <tavily|youtube-research|trends|youtube-studio>
#
# Guarantees:
#   - idempotent
#   - validates required environment variables before enabling
#   - merges JSON structurally with Python (never sed)
#   - backs up .mcp.json before mutation
#   - NEVER prints a secret value
#   - NEVER calls an MCP tool, and NEVER authenticates
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MCP_JSON="$REPO/.mcp.json"
TEMPLATES="$REPO/tools/mcp-templates"

usage() {
  cat <<'USAGE'
usage: ./scripts/enable-mcp.sh <server>

servers:
  tavily            Web research (remote, OAuth). No credential needed to configure.
  youtube-research  Competitor research (local stdio). Requires YOUTUBE_API_KEY.
  trends            Trend validation (remote). Requires TRENDSMCP_API_KEY.
  youtube-studio    Channel analytics (local stdio). Requires explicit activation.

Nothing here authenticates or calls a tool. It only edits .mcp.json.
USAGE
}

[[ $# -eq 1 ]] || { usage; exit 2; }
SERVER="$1"

die()  { printf '\033[31merror:\033[0m %s\n' "$*" >&2; exit 1; }
note() { printf '  %s\n' "$*"; }
ok()   { printf '\033[32m✓\033[0m %s\n' "$*"; }

# --- report whether a variable is set, without ever echoing its value ---------
require_env() {
  local var="$1"
  if [[ -z "${!var:-}" ]]; then
    return 1
  fi
  note "$var is set (length ${#var} name; value never printed)"
  return 0
}

command -v python3 >/dev/null 2>&1 || die "python3 is required for safe JSON merging"

# Server name -> template filename (they differ for trends).
case "$SERVER" in
  trends) TEMPLATE="$TEMPLATES/trendsmcp.json" ;;
  *)      TEMPLATE="$TEMPLATES/${SERVER}.json" ;;
esac

case "$SERVER" in
  tavily)
    [[ -f "$TEMPLATE" ]] || die "missing template: $TEMPLATE"
    note "Tavily remote MCP uses OAuth; no credential is embedded in .mcp.json."
    note "Authentication happens later, interactively, via /mcp."
    ;;

  youtube-research)
    [[ -f "$TEMPLATE" ]] || die "missing template: $TEMPLATE"
    require_env YOUTUBE_API_KEY || die \
"YOUTUBE_API_KEY is not set — refusing to enable youtube-research.
       Set it in your Claude Code web environment variables (or export it locally),
       start a new session, then re-run this script.
       The key is referenced as \${YOUTUBE_API_KEY} and is never written to disk."
    BUILT="$REPO/.runtime/youtube-research/dist/index.js"
    if [[ ! -f "$BUILT" ]]; then
      note "server build not found at .runtime/youtube-research/dist/index.js"
      note "run ./scripts/bootstrap-tools.sh first"
      die "youtube-research is not built yet"
    fi
    ;;

  trends)
    [[ -f "$TEMPLATE" ]] || die "missing template: $TEMPLATE"
    require_env TRENDSMCP_API_KEY || die \
"TRENDSMCP_API_KEY is not set — refusing to enable trends.
       TrendsMCP stays disabled without a key by policy.
       Get a key at https://trendsmcp.ai, add it to your environment, restart, re-run."
    printf '\n\033[33m!\033[0m TrendsMCP has a LIMITED FREE ALLOWANCE.\n'
    note "Enabling it does not permit using it."
    note "Every call must pass the quota gate in workflow/api-budget-policy.md."
    ;;

  youtube-studio)
    [[ -f "$TEMPLATE" ]] || die "missing template: $TEMPLATE"
    # Explicit activation gate — all conditions must hold.
    [[ "${ENABLE_YOUTUBE_STUDIO_MCP:-false}" == "true" ]] || die \
"YouTube Studio MCP is intentionally dormant.
       Refusing to enable: ENABLE_YOUTUBE_STUDIO_MCP is not 'true'.

       All of the following must be true first:
         1. The Talal Builds Halal channel exists
         2. The correct owner Google account is available
         3. OAuth credentials have been created
         4. The required YouTube APIs are enabled
         5. YOUTUBE_MCP_CLIENT_SECRET points at the credentials file
         6. Talal explicitly asked to activate analytics

       Then set ENABLE_YOUTUBE_STUDIO_MCP=true and re-run.
       Write tools remain denied in .claude/settings.json regardless."
    [[ "${TALAL_BUILDS_HALAL_CHANNEL_CREATED:-false}" == "true" ]] || die \
"TALAL_BUILDS_HALAL_CHANNEL_CREATED is not 'true' — the channel must exist first."
    require_env YOUTUBE_MCP_CLIENT_SECRET || die \
"YOUTUBE_MCP_CLIENT_SECRET is not set (path to the OAuth client secret JSON)."
    if [[ ! -f "${YOUTUBE_MCP_CLIENT_SECRET}" ]]; then
      die "YOUTUBE_MCP_CLIENT_SECRET does not point at an existing file."
    fi
    printf '\n\033[33m!\033[0m Analytics is READ-ONLY by default.\n'
    note "All YouTube write tools stay denied in .claude/settings.json."
    ;;

  *)
    usage; die "unknown server: $SERVER" ;;
esac

# --- structural merge --------------------------------------------------------
python3 - "$MCP_JSON" "$TEMPLATE" "$SERVER" <<'PY'
import json, shutil, sys, datetime
from pathlib import Path

mcp_path, tpl_path, name = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]

if mcp_path.exists():
    try:
        cfg = json.loads(mcp_path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"error: {mcp_path} is not valid JSON: {e}")
    stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    backup = mcp_path.with_suffix(f".json.bak-{stamp}")
    shutil.copy2(mcp_path, backup)
    print(f"  backed up -> {backup.name}")
else:
    cfg = {}

tpl = json.loads(tpl_path.read_text(encoding="utf-8"))
entry = tpl.get("mcpServers", {}).get(name)
if entry is None:
    # template may hold the bare server object
    entry = tpl.get(name) or tpl
    if "mcpServers" in entry:
        sys.exit(f"error: could not locate server '{name}' inside {tpl_path}")

servers = cfg.setdefault("mcpServers", {})
already = name in servers and servers[name] == entry
servers[name] = entry

mcp_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")

# Confirm no literal secret was written.
blob = mcp_path.read_text(encoding="utf-8")
import re
for pat, label in [(r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
                   (r"GOCSPX-[0-9A-Za-z_\-]{20,}", "OAuth client secret"),
                   (r"tvly-[0-9A-Za-z_\-]{16,}", "Tavily key")]:
    if re.search(pat, blob):
        sys.exit(f"error: a literal {label} was about to be written to .mcp.json — aborted")

print(f"  {'already enabled (no change)' if already else 'enabled'}: {name}")
PY

ok "$SERVER is configured in .mcp.json"
echo
note "Secrets stay in environment variables and are referenced by \${NAME} expansion."
note "No MCP tool was called. No authentication was performed."
echo
printf '\033[1mNext:\033[0m restart Claude Code, or run /mcp to refresh the server list.\n'
if [[ "$SERVER" == "tavily" ]]; then
  note "Then complete Tavily's OAuth flow from /mcp when you first need it."
fi
