# tools/youtube-research/

**Deliberately empty.**

The YouTube competitor-research MCP (`wynandw87/claude-code-youtube-mcp`) has **no license file
upstream**, so its source is **never vendored into this repository** — redistribution rights are
undefined.

It is installed instead into the git-ignored runtime cache:

```
.runtime/youtube-research/
```

Install or rebuild it with:

```bash
./scripts/bootstrap-tools.sh
```

Pinned commit: `47efbaabeec54af3fa09a57dedb9e748b6ed987d`

See `THIRD_PARTY_INVENTORY.md` §4 for the full security assessment, including the inspected
`postinstall` hook and the `install:claude` script that this project deliberately never runs.
