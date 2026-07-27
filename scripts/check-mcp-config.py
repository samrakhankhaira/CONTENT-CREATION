#!/usr/bin/env python3
"""Report MCP configuration status without contacting any provider.

Shows, for every known server: whether it is enabled in .mcp.json, whether its
dormant template exists and parses, which credentials it needs, and whether those
credentials are present in the environment.

Credential *presence* is reported. Credential *values* are never printed.
No MCP tool is called. No authentication is performed. No network request is made.
"""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
MCP_JSON = REPO / ".mcp.json"
TEMPLATES = REPO / "tools" / "mcp-templates"

SERVERS = {
    "tavily": {
        "purpose": "Current-web research",
        "class": "B — after a concrete topic",
        "creds": [],
        "note": "Remote MCP, OAuth. No credential embedded; auth is interactive via /mcp.",
    },
    "youtube-research": {
        "purpose": "Competitor research (read-only)",
        "class": "B — after a concrete topic",
        "creds": ["YOUTUBE_API_KEY"],
        "note": "Local stdio server; must be built via scripts/bootstrap-tools.sh.",
    },
    "trends": {
        "purpose": "Trend validation",
        "class": "B — quota-gated, usually skipped",
        "creds": ["TRENDSMCP_API_KEY"],
        "note": "LIMITED FREE ALLOWANCE. Enabling != permission to call.",
    },
    "youtube-studio": {
        "purpose": "Channel analytics (read-only by policy)",
        "class": "C — only after the channel has data AND explicit activation",
        "creds": ["YOUTUBE_MCP_CLIENT_SECRET", "YOUTUBE_API_KEY"],
        "note": "Intentionally dormant. All write tools denied in .claude/settings.json.",
    },
}

GATES = ["ENABLE_YOUTUBE_STUDIO_MCP", "TALAL_BUILDS_HALAL_CHANNEL_CREATED"]

# Server name -> template filename (they differ for trends).
TEMPLATE_NAMES = {"trends": "trendsmcp"}

G, Y, R, D, B = "\033[32m", "\033[33m", "\033[31m", "\033[2m", "\033[1m"
X = "\033[0m"


def load_active() -> tuple[dict, str | None]:
    if not MCP_JSON.exists():
        return {}, None
    try:
        cfg = json.loads(MCP_JSON.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        return {}, f"invalid JSON: {e}"
    return cfg.get("mcpServers", {}), None


def main() -> int:
    print(f"{B}MCP configuration status{X}")
    print(f"{D}Talal Builds Halal Content OS — no provider was contacted{X}\n")

    active, err = load_active()
    if err:
        print(f"{R}.mcp.json {err}{X}")
        return 2

    print(f"{B}Active servers in .mcp.json{X}")
    if active:
        for name in sorted(active):
            print(f"  {G}●{X} {name}")
    else:
        print(f"  {D}(none){X}")
    print()

    problems = 0

    for name, meta in SERVERS.items():
        enabled = name in active
        tpl = TEMPLATES / f"{TEMPLATE_NAMES.get(name, name)}.json"

        if enabled:
            dot, label = f"{G}●{X}", f"{G}enabled{X}"
        else:
            dot, label = f"{Y}○{X}", f"{Y}dormant{X}"

        print(f"{dot} {B}{name}{X} — {label}")
        print(f"    purpose      : {meta['purpose']}")
        print(f"    activation   : {meta['class']}")

        # template health
        if tpl.exists():
            try:
                json.loads(tpl.read_text(encoding="utf-8"))
                print(f"    template     : {G}present, parses{X} "
                      f"({tpl.relative_to(REPO)})")
            except json.JSONDecodeError as e:
                print(f"    template     : {R}INVALID JSON — {e}{X}")
                problems += 1
        else:
            print(f"    template     : {R}MISSING{X} ({tpl.relative_to(REPO)})")
            problems += 1

        # credential presence — never values
        if meta["creds"]:
            for var in meta["creds"]:
                present = bool(os.environ.get(var))
                mark = f"{G}set{X}" if present else f"{Y}absent{X}"
                print(f"    {var:<26} : {mark}")
        else:
            print(f"    credentials  : {D}none required to configure{X}")

        print(f"    {D}{meta['note']}{X}")
        print()

    print(f"{B}Activation gates{X}")
    for var in GATES:
        val = os.environ.get(var, "(unset)")
        safe = val if val in ("true", "false", "(unset)") else "(set)"
        colour = G if safe == "true" else D
        print(f"  {var:<36} = {colour}{safe}{X}")
    print()

    # literal-secret check on the active config
    if MCP_JSON.exists():
        import re
        blob = MCP_JSON.read_text(encoding="utf-8")
        leaks = []
        for pat, label in [
            (r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
            (r"GOCSPX-[0-9A-Za-z_\-]{20,}", "OAuth client secret"),
            (r"tvly-[0-9A-Za-z_\-]{16,}", "Tavily key"),
        ]:
            if re.search(pat, blob):
                leaks.append(label)
        if leaks:
            print(f"{R}!! .mcp.json contains a literal secret: {', '.join(leaks)}{X}")
            print("   Replace it with ${VAR} expansion and rotate the credential.")
            problems += 1
        else:
            print(f"{G}✓{X} .mcp.json contains no literal secret")

    print(f"\n{D}No MCP tool was invoked. No authentication occurred.{X}")
    print(f"{D}Enable:  ./scripts/enable-mcp.sh <server>{X}")
    print(f"{D}Disable: ./scripts/disable-mcp.sh <server>{X}")

    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
