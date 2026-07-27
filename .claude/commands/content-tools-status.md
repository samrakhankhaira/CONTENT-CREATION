---
description: Report MCP configuration, credential presence, and activation gates (no API calls)
---

# Content Tools Status

Report the current state of the content toolchain. **Make no API request, and do not authenticate.**

## Run

```bash
python3 scripts/check-mcp-config.py
```

## Also report

**Toolchain builds**
- `.runtime/youtube-research/dist/index.js` — competitor MCP built?
- `.runtime/youtube-studio/bin/youtube-studio-mcp` — studio MCP installed?
- If either is missing: `./scripts/bootstrap-tools.sh`

**Canonical sources**
- Are the three PDFs in `knowledge/canonical/`?
- Is `knowledge/extracted/` populated, or still placeholders?

**Security**
```bash
python3 scripts/scan-secrets.py
```

**Structure**
```bash
python3 scripts/validate-setup.py
```

## Present as a table

| Server | Enabled | Credential | Activation class | Blocked by |
|---|---|---|---|---|

Then state plainly:

- Which tools are **usable now**
- Which are **dormant**, and exactly what each needs
- Whether any content research has been performed *(the answer at setup was: none)*

## Rules

- **Report credential presence, never values.**
- **Make no API request** — not even to test a connection.
- Do not authenticate.
- Do not suggest a topic or start a workflow.

## Remind

**Enabled ≠ permitted.** No content research runs without a concrete topic. TrendsMCP
additionally requires its quota gate. All YouTube write tools are permanently denied.
