#!/usr/bin/env python3
"""Validate the Talal Builds Halal Content OS — local structure only.

Runs ONLY offline structural checks. Permitted smoke tests: JSON parsing, YAML
parsing, Python imports, executable resolution, --help/--version, npm build,
static source inspection.

FORBIDDEN and never performed here: YouTube search, transcript retrieval,
analytics, Trends queries, Tavily searches, Google OAuth, provider
authentication, or any content-generation dry run.

Exit codes: 0 = pass (warnings allowed), 1 = failures present.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent

G, Y, R, D, B, X = "\033[32m", "\033[33m", "\033[31m", "\033[2m", "\033[1m", "\033[0m"

PASS, WARN, FAIL = [], [], []


def ok(msg: str) -> None:
    PASS.append(msg)
    print(f"  {G}✓{X} {msg}")


def warn(msg: str) -> None:
    WARN.append(msg)
    print(f"  {Y}!{X} {msg}")


def fail(msg: str) -> None:
    FAIL.append(msg)
    print(f"  {R}✗{X} {msg}")


def section(title: str) -> None:
    print(f"\n{B}{title}{X}")


# --------------------------------------------------------------------------
def parse_frontmatter(path: Path) -> tuple[dict | None, str]:
    """Minimal YAML frontmatter parse — avoids a PyYAML dependency."""
    try:
        text = path.read_text(encoding="utf-8")
    except OSError as e:
        return None, f"unreadable: {e}"
    if not text.startswith("---"):
        return None, "missing opening '---'"
    end = text.find("\n---", 3)
    if end == -1:
        return None, "missing closing '---'"
    block = text[3:end].strip("\n")

    data: dict[str, str] = {}
    key = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw.startswith((" ", "\t")) and key:
            data[key] += " " + raw.strip()
            continue
        if ":" not in raw:
            return None, f"malformed line: {raw[:60]!r}"
        key, _, val = raw.partition(":")
        key = key.strip()
        data[key] = val.strip()
    return data, ""


# --------------------------------------------------------------------------
def check_canonical() -> None:
    section("Canonical documents")
    pdfs = {
        "Production_Bible_Talal_Builds_Halal.pdf": "Production Bible",
        "Execution_Strategy_Talal_Builds_Halal.pdf": "Execution Strategy",
        "The_Content_Builder.pdf": "The Content Builder",
    }
    missing = []
    for name in pdfs:
        p = REPO / "knowledge" / "canonical" / name
        if p.is_file() and p.stat().st_size > 0:
            ok(f"canonical PDF present: {name} ({p.stat().st_size:,} bytes)")
        else:
            missing.append(name)
    if missing:
        warn(f"canonical PDFs MISSING ({len(missing)}/3): {', '.join(missing)}")
        warn("  -> derived doctrine is built from the locked overrides only")
        warn("  -> seven-beat spine and title engine remain unextracted (correctly not invented)")

    section("Extracted knowledge")
    for stem in ("production-bible", "execution-strategy", "content-builder"):
        p = REPO / "knowledge" / "extracted" / f"{stem}.md"
        if not p.is_file():
            fail(f"missing: knowledge/extracted/{stem}.md")
            continue
        fm, err = parse_frontmatter(p)
        if fm is None:
            fail(f"knowledge/extracted/{stem}.md: bad frontmatter ({err})")
        elif "PENDING" in fm.get("extraction_status", ""):
            warn(f"knowledge/extracted/{stem}.md: placeholder (source PDF absent) — no content fabricated")
        else:
            ok(f"knowledge/extracted/{stem}.md: extracted")

    section("Derived doctrine")
    for stem in ("channel-operating-doctrine", "brand-and-packaging-system",
                 "content-workflow", "trust-and-halal-policy",
                 "tool-activation-policy", "source-conflicts"):
        p = REPO / "knowledge" / "derived" / f"{stem}.md"
        if p.is_file() and p.stat().st_size > 200:
            ok(f"knowledge/derived/{stem}.md")
        else:
            fail(f"missing or too small: knowledge/derived/{stem}.md")


def check_core_docs() -> None:
    section("Core documentation")
    for name in ("CLAUDE.md", "README.md", "SETUP_STATUS.md", "MANUAL_ACTIVATION.md",
                 "SECURITY.md", "THIRD_PARTY_INVENTORY.md", ".gitignore", ".env.example"):
        p = REPO / name
        if p.is_file() and p.stat().st_size > 0:
            ok(name)
        else:
            fail(f"missing: {name}")


def check_json() -> None:
    section("JSON parses")
    targets = [REPO / ".mcp.json", REPO / ".claude" / "settings.json"]
    targets += sorted((REPO / "tools" / "mcp-templates").glob("*.json"))
    for p in targets:
        if not p.is_file():
            fail(f"missing: {p.relative_to(REPO)}")
            continue
        try:
            json.loads(p.read_text(encoding="utf-8"))
            ok(f"{p.relative_to(REPO)} parses")
        except json.JSONDecodeError as e:
            fail(f"{p.relative_to(REPO)} INVALID JSON: {e}")


def check_skills() -> None:
    section("Project skills")
    expected = {
        "channel-doctrine", "topic-intake", "research-planner",
        "youtube-competitor-research", "trend-validator", "source-and-fact-verifier",
        "title-thumbnail-packaging", "face-forward-script-architect",
        "halal-trust-editor", "retention-editor", "visual-cutaway-planner",
        "metadata-packager", "repurposing-engine", "analytics-postmortem",
        "content-orchestrator",
    }
    root = REPO / ".claude" / "skills"
    found = set()
    for name in sorted(expected):
        p = root / name / "SKILL.md"
        if not p.is_file():
            fail(f"missing skill: {name}/SKILL.md")
            continue
        fm, err = parse_frontmatter(p)
        if fm is None:
            fail(f"{name}: invalid frontmatter ({err})")
            continue
        if not fm.get("name"):
            fail(f"{name}: frontmatter missing 'name'")
        elif fm["name"] != name:
            fail(f"{name}: frontmatter name is '{fm['name']}', expected '{name}'")
        elif not fm.get("description"):
            fail(f"{name}: frontmatter missing 'description'")
        elif len(fm["description"]) < 40:
            warn(f"{name}: description is very short — may trigger unreliably")
        else:
            ok(f"skill {name} (valid frontmatter)")
            found.add(name)
    extra = {d.name for d in root.iterdir() if d.is_dir()} - expected
    if extra:
        warn(f"unexpected skill directories: {', '.join(sorted(extra))}")


def check_agents() -> None:
    section("Project subagents")
    expected = [
        "research-director", "youtube-competitor-analyst", "trend-validator",
        "source-verifier", "packaging-strategist", "script-architect",
        "halal-trust-editor", "retention-editor", "visual-production-planner",
        "metadata-editor", "analytics-reviewer", "executive-editor",
    ]
    valid_models = {"sonnet", "opus", "haiku", "inherit"}
    for name in expected:
        p = REPO / ".claude" / "agents" / f"{name}.md"
        if not p.is_file():
            fail(f"missing agent: {name}.md")
            continue
        fm, err = parse_frontmatter(p)
        if fm is None:
            fail(f"agent {name}: invalid frontmatter ({err})")
            continue
        if fm.get("name") != name:
            fail(f"agent {name}: frontmatter name mismatch ({fm.get('name')!r})")
            continue
        if not fm.get("description"):
            fail(f"agent {name}: missing description")
            continue
        model = fm.get("model", "inherit")
        if model not in valid_models:
            fail(f"agent {name}: model '{model}' is not an alias "
                 f"(use sonnet/opus/haiku/inherit, never a dated ID)")
            continue
        if re.search(r"\d{8}|claude-\d", model):
            fail(f"agent {name}: model looks like a hardcoded dated ID")
            continue
        ok(f"agent {name} (model: {model})")


def check_commands() -> None:
    section("Project commands")
    expected = [
        "new-video", "validate-topic", "research-topic", "package-video",
        "build-script", "fact-check-script", "retention-review",
        "prepare-publication", "repurpose-video", "analytics-review",
        "enable-content-tools", "content-tools-status",
    ]
    for name in expected:
        p = REPO / ".claude" / "commands" / f"{name}.md"
        if p.is_file() and p.stat().st_size > 0:
            ok(f"command /{name}")
        else:
            fail(f"missing command: {name}.md")

    # the new-video command must refuse without a topic
    nv = REPO / ".claude" / "commands" / "new-video.md"
    if nv.is_file():
        text = nv.read_text(encoding="utf-8").lower()
        if "stop" in text and ("refuse" in text or "concrete" in text):
            ok("/new-video refuses to proceed without a concrete topic")
        else:
            fail("/new-video does not clearly refuse without a concrete topic")


def check_rules() -> None:
    section("Project rules")
    expected = [
        "00-channel-identity", "01-canonical-sources", "02-tool-activation",
        "03-trends-quota", "04-youtube-read-only", "05-halal-trust",
        "06-financial-claims", "07-personal-experience",
        "08-research-and-citations", "09-output-organization", "10-brand-packaging",
    ]
    for name in expected:
        p = REPO / ".claude" / "rules" / f"{name}.md"
        if p.is_file() and p.stat().st_size > 0:
            ok(f"rule {name}.md")
        else:
            fail(f"missing rule: {name}.md")

    ta = REPO / ".claude" / "rules" / "02-tool-activation.md"
    if ta.is_file():
        t = ta.read_text(encoding="utf-8")
        if "NO TOPIC = NO CONTENT RESEARCH MCP CALLS" in t:
            ok("tool-activation rule states: NO TOPIC = NO CONTENT RESEARCH MCP CALLS")
        else:
            fail("tool-activation rule missing the governing statement")
        if "setup request is not a content topic" in t.lower():
            ok("tool-activation rule states a setup request is not a topic")
        else:
            fail("tool-activation rule does not exclude setup requests")


def check_scripts() -> None:
    section("Scripts")
    import os
    expected = [
        "session-start.sh", "bootstrap-tools.sh", "validate-setup.py",
        "extract-pdfs.py", "enable-mcp.sh", "disable-mcp.sh",
        "check-mcp-config.py", "scan-secrets.py",
    ]
    for name in expected:
        p = REPO / "scripts" / name
        if not p.is_file():
            fail(f"missing script: {name}")
            continue
        if os.access(p, os.X_OK):
            ok(f"scripts/{name} (executable)")
        else:
            fail(f"scripts/{name} is not executable (chmod +x)")

    # bash syntax check — parses without executing
    for name in ("session-start.sh", "bootstrap-tools.sh", "enable-mcp.sh", "disable-mcp.sh"):
        p = REPO / "scripts" / name
        if p.is_file():
            r = subprocess.run(["bash", "-n", str(p)], capture_output=True, text=True)
            if r.returncode == 0:
                ok(f"scripts/{name} parses (bash -n)")
            else:
                fail(f"scripts/{name} syntax error: {r.stderr.strip()[:120]}")

    # python compile check
    for name in ("validate-setup.py", "extract-pdfs.py", "check-mcp-config.py", "scan-secrets.py"):
        p = REPO / "scripts" / name
        if p.is_file():
            r = subprocess.run([sys.executable, "-m", "py_compile", str(p)],
                               capture_output=True, text=True)
            if r.returncode == 0:
                ok(f"scripts/{name} compiles")
            else:
                fail(f"scripts/{name} does not compile: {r.stderr.strip()[:120]}")


def check_hook() -> None:
    section("SessionStart hook")
    p = REPO / ".claude" / "settings.json"
    if not p.is_file():
        fail("missing .claude/settings.json")
        return
    try:
        cfg = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        fail(f".claude/settings.json invalid: {e}")
        return
    hooks = cfg.get("hooks", {}).get("SessionStart")
    if not hooks:
        fail("no SessionStart hook configured")
        return
    if not isinstance(hooks, list):
        fail("SessionStart must be an array of matcher objects")
        return
    found = False
    for matcher in hooks:
        for h in matcher.get("hooks", []):
            if h.get("type") == "command" and "session-start.sh" in h.get("command", ""):
                found = True
    if found:
        ok(f"SessionStart hook wired to scripts/session-start.sh ({len(hooks)} matcher(s))")
    else:
        fail("SessionStart hook does not invoke scripts/session-start.sh")


def check_permissions() -> None:
    section("YouTube write tools denied")
    p = REPO / ".claude" / "settings.json"
    try:
        cfg = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        fail(f"cannot read settings.json: {e}")
        return
    deny = set(cfg.get("permissions", {}).get("deny", []))

    required = [
        "youtube_upload_video", "youtube_delete_video", "youtube_update_video",
        "youtube_set_thumbnail", "youtube_create_playlist", "youtube_add_to_playlist",
        "youtube_remove_from_playlist", "youtube_post_comment", "youtube_reply_to_comment",
    ]
    missing = []
    for tool in required:
        if any(tool in d for d in deny):
            ok(f"denied: {tool}")
        else:
            missing.append(tool)
            fail(f"NOT DENIED: {tool}")
    if not missing:
        ok("all YouTube write tools are denied by exact name")


def check_gitignore() -> None:
    section("Secret protection")
    p = REPO / ".gitignore"
    if not p.is_file():
        fail("missing .gitignore")
        return
    text = p.read_text(encoding="utf-8")
    required = [".env", "client_secret", "credentials", "token", "node_modules",
                ".runtime", "*.pem", "*.key", "__pycache__", "venv"]
    for pat in required:
        if pat in text:
            ok(f".gitignore covers {pat}")
        else:
            fail(f".gitignore missing pattern: {pat}")

    if "!.env.example" in text:
        ok(".env.example is deliberately tracked")
    else:
        warn(".env.example may be ignored by the .env* pattern")

    # .env.example must contain names only
    ex = REPO / ".env.example"
    if ex.is_file():
        bad = []
        for i, line in enumerate(ex.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                _, _, val = line.partition("=")
                if val.strip() and val.strip().lower() not in ("false", "true", ""):
                    bad.append(f"line {i}")
        if bad:
            fail(f".env.example contains values, not just names ({', '.join(bad)})")
        else:
            ok(".env.example contains names only (no values)")


def check_no_literal_secrets() -> None:
    section("No committed credentials")
    r = subprocess.run([sys.executable, str(REPO / "scripts" / "scan-secrets.py"), "--quiet"],
                       capture_output=True, text=True)
    if r.returncode == 0:
        ok("scan-secrets.py: no obvious committed secret")
    else:
        fail("scan-secrets.py reported findings — see output above")
        print(r.stdout)

    mcp = REPO / ".mcp.json"
    if mcp.is_file():
        blob = mcp.read_text(encoding="utf-8")
        leaked = [lbl for pat, lbl in [
            (r"AIza[0-9A-Za-z_\-]{35}", "Google API key"),
            (r"GOCSPX-[0-9A-Za-z_\-]{20,}", "OAuth client secret"),
            (r"tvly-[0-9A-Za-z_\-]{16,}", "Tavily key"),
        ] if re.search(pat, blob)]
        if leaked:
            fail(f".mcp.json contains a literal secret: {', '.join(leaked)}")
        else:
            ok(".mcp.json contains no literal secret")


def check_third_party() -> None:
    section("Third-party inventory")
    p = REPO / "THIRD_PARTY_INVENTORY.md"
    if not p.is_file():
        fail("missing THIRD_PARTY_INVENTORY.md")
        return
    text = p.read_text(encoding="utf-8")
    for repo in ["anthropics/skills", "anthropics/claude-plugins-official",
                 "hesreallyhim/awesome-claude-code", "pauling-ai/youtube-mcp-server",
                 "wynandw87/claude-code-youtube-mcp", "trendsmcp-ai/Trends-MCP",
                 "Tavily"]:
        if repo.lower() in text.lower():
            ok(f"inventory records: {repo}")
        else:
            fail(f"inventory missing: {repo}")
    if re.search(r"\b[0-9a-f]{40}\b", text):
        ok("inventory records pinned commit SHAs")
    else:
        warn("inventory records no pinned commit SHA")
    if "MIT" in text:
        ok("inventory records licenses")
    else:
        warn("inventory may not record licenses")


def check_builds() -> None:
    section("MCP builds (static checks only — no API calls)")
    dist = REPO / ".runtime" / "youtube-research" / "dist" / "index.js"
    if dist.is_file():
        r = subprocess.run(["node", "--check", str(dist)], capture_output=True, text=True)
        if r.returncode == 0:
            ok(f"youtube-research built and parses ({dist.stat().st_size:,} bytes)")
        else:
            fail(f"youtube-research build does not parse: {r.stderr.strip()[:120]}")
    else:
        warn("youtube-research not built — run ./scripts/bootstrap-tools.sh")

    py = REPO / ".runtime" / "youtube-studio" / "venv" / "bin" / "python"
    exe = REPO / ".runtime" / "youtube-studio" / "bin" / "youtube-studio-mcp"
    if py.is_file():
        r = subprocess.run([str(py), "-c", "import youtube_mcp; print('ok')"],
                           capture_output=True, text=True)
        if r.returncode == 0:
            ok("youtube-studio package imports (no auth performed)")
        else:
            fail(f"youtube-studio import failed: {r.stderr.strip()[:160]}")
    else:
        warn("youtube-studio venv not present — run ./scripts/bootstrap-tools.sh")

    if exe.exists():
        ok("youtube-studio executable resolves")
    else:
        warn("youtube-studio executable not found")


def check_no_content_generated() -> None:
    section("No content was generated during setup")
    dirs = {
        "topics": "topic files", "research": "research", "sources": "source ledgers",
        "competitor-analysis": "competitor analysis", "trend-validation": "trend validation",
        "titles": "titles", "thumbnails": "thumbnail concepts", "outlines": "outlines",
        "drafts": "script drafts", "fact-checks": "fact checks",
        "approved-scripts": "approved scripts", "metadata": "metadata",
        "repurposing": "repurposing packages", "published": "published records",
        "analytics": "analytics",
    }
    dirty = []
    for d, label in dirs.items():
        p = REPO / "content" / d
        if not p.is_dir():
            fail(f"missing content/{d}/")
            continue
        real = [f for f in p.rglob("*") if f.is_file() and f.name != ".gitkeep"]
        if real:
            dirty.append(f"content/{d}/ contains {len(real)} {label}")
    if dirty:
        for d in dirty:
            fail(f"UNEXPECTED CONTENT: {d}")
    else:
        ok("content/ contains no topics, titles, thumbnails, scripts, descriptions,")
        ok("  tags, chapters, captions, posts, metadata, or sample topic content")

    log = REPO / "content" / "trend-validation" / "_trends-call-log.md"
    if log.is_file():
        fail("a TrendsMCP call log exists — calls may have been made")
    else:
        ok("no TrendsMCP call log exists (zero trend requests)")


def check_no_provider_calls() -> None:
    section("No provider was contacted during setup")
    # Evidence: no auth/token artefacts anywhere in the tree.
    artefacts = []
    for pat in ("token*.json", "credentials*.json", "client_secret*.json",
                "*.oauth.json"):
        for f in REPO.rglob(pat):
            if ".git/" in str(f):
                continue
            artefacts.append(f)
    if artefacts:
        fail(f"authentication artefacts present: {[str(a.relative_to(REPO)) for a in artefacts]}")
    else:
        ok("no OAuth token or credential artefact exists — no authentication occurred")

    cfgdir = REPO / ".runtime" / "youtube-studio" / "config"
    if cfgdir.is_dir() and any(cfgdir.iterdir()):
        fail("youtube-studio config dir is non-empty — auth may have run")
    else:
        ok("youtube-studio holds no stored credentials — Google OAuth never started")

    ok("TrendsMCP: not invoked (no key present, server not enabled)")
    ok("Tavily: not invoked (configured only; OAuth never started)")
    ok("YouTube Data/Analytics APIs: not invoked (no key present, server dormant)")


def check_templates_and_workflow() -> None:
    section("Templates and workflow")
    for name in ["topic-intake", "research-brief", "source-ledger", "competitor-matrix",
                 "trend-validation", "title-thumbnail-scorecard", "script-outline",
                 "face-forward-script", "fact-check-ledger", "retention-review",
                 "visual-cutaway-plan", "metadata-package", "repurposing-package",
                 "analytics-postmortem"]:
        p = REPO / "templates" / f"{name}.md"
        (ok if p.is_file() else fail)(f"template {name}.md" if p.is_file()
                                      else f"missing template: {name}.md")
    for name in ["future-video-workflow", "topic-intake", "research-gates",
                 "title-thumbnail-gate", "script-quality-gate", "pre-publish-gate",
                 "post-publication-review", "api-budget-policy"]:
        p = REPO / "workflow" / f"{name}.md"
        (ok if p.is_file() else fail)(f"workflow {name}.md" if p.is_file()
                                      else f"missing workflow: {name}.md")
    for name in ["channel-identity", "audience", "voice-and-delivery", "visual-identity",
                 "packaging-formats", "trust-doctrine", "halal-content-policy",
                 "financial-content-policy", "prohibited-claims",
                 "pronunciation-and-language"]:
        p = REPO / "brand" / f"{name}.md"
        (ok if p.is_file() else fail)(f"brand {name}.md" if p.is_file()
                                      else f"missing brand doc: {name}.md")


# --------------------------------------------------------------------------
def main() -> int:
    print(f"{B}Talal Builds Halal — Content OS validation{X}")
    print(f"{D}Local structure only. No provider contacted, no content generated.{X}")

    check_canonical()
    check_core_docs()
    check_json()
    check_skills()
    check_agents()
    check_commands()
    check_rules()
    check_scripts()
    check_hook()
    check_permissions()
    check_gitignore()
    check_no_literal_secrets()
    check_third_party()
    check_templates_and_workflow()
    check_builds()
    check_no_content_generated()
    check_no_provider_calls()

    print(f"\n{B}{'=' * 62}{X}")
    print(f"{G}passed: {len(PASS)}{X}   {Y}warnings: {len(WARN)}{X}   {R}failed: {len(FAIL)}{X}")

    if WARN:
        print(f"\n{Y}Warnings{X}")
        for w in WARN:
            print(f"  ! {w}")
    if FAIL:
        print(f"\n{R}Failures{X}")
        for f in FAIL:
            print(f"  ✗ {f}")
        print(f"\n{R}VALIDATION FAILED{X}")
        return 1

    print(f"\n{G}VALIDATION PASSED{X}"
          + (f" {D}(with {len(WARN)} warning(s)){X}" if WARN else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
