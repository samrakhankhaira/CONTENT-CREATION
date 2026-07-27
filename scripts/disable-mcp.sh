#!/usr/bin/env bash
# Disable a project-scoped MCP server by removing it from .mcp.json.
#
#   ./scripts/disable-mcp.sh <tavily|youtube-research|trends|youtube-studio|--all>
#
# Idempotent, backs up before mutation, never prints secrets, never calls a tool.
# Use this to cut off a compromised integration immediately.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
MCP_JSON="$REPO/.mcp.json"

usage() {
  cat <<'USAGE'
usage: ./scripts/disable-mcp.sh <server|--all>

servers: tavily | youtube-research | trends | youtube-studio
  --all   remove every configured MCP server (emergency cut-off)

Removing a server from .mcp.json stops Claude Code from starting it.
It does NOT revoke the credential — see SECURITY.md for rotation.
USAGE
}

[[ $# -eq 1 ]] || { usage; exit 2; }
TARGET="$1"

die()  { printf '\033[31merror:\033[0m %s\n' "$*" >&2; exit 1; }
note() { printf '  %s\n' "$*"; }
ok()   { printf '\033[32m✓\033[0m %s\n' "$*"; }

case "$TARGET" in
  tavily|youtube-research|trends|youtube-studio|--all) ;;
  -h|--help) usage; exit 0 ;;
  *) usage; die "unknown server: $TARGET" ;;
esac

command -v python3 >/dev/null 2>&1 || die "python3 is required for safe JSON editing"

if [[ ! -f "$MCP_JSON" ]]; then
  ok "no .mcp.json present — nothing to disable"
  exit 0
fi

python3 - "$MCP_JSON" "$TARGET" <<'PY'
import json, shutil, sys, datetime
from pathlib import Path

mcp_path, target = Path(sys.argv[1]), sys.argv[2]

try:
    cfg = json.loads(mcp_path.read_text(encoding="utf-8"))
except json.JSONDecodeError as e:
    sys.exit(f"error: {mcp_path} is not valid JSON: {e}")

servers = cfg.get("mcpServers", {})

if target == "--all":
    removed = sorted(servers.keys())
    cfg["mcpServers"] = {}
else:
    removed = [target] if target in servers else []
    servers.pop(target, None)

if not removed:
    print(f"  not enabled (no change): {target}")
    sys.exit(0)

stamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
backup = mcp_path.with_suffix(f".json.bak-{stamp}")
shutil.copy2(mcp_path, backup)
print(f"  backed up -> {backup.name}")

mcp_path.write_text(json.dumps(cfg, indent=2) + "\n", encoding="utf-8")
for r in removed:
    print(f"  disabled: {r}")
PY

ok "done"
echo
note "No credential was revoked. To fully cut off access, rotate the key —"
note "see SECURITY.md → 'Revoking and rotating credentials'."
echo
printf '\033[1mNext:\033[0m restart Claude Code, or run /mcp to refresh the server list.\n'
