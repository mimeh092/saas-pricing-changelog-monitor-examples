# SaaS Pricing & Changelog Diff Monitor — Companion Examples

Ready-to-use **Python**, **n8n (Bearer auth)**, and **Apify MCP Server** examples for the public Actor:

**[SaaS Pricing & Changelog Diff Monitor (RSS + MCP)](https://apify.com/oriented_dot/saas-pricing-changelog-monitor)**

## What This Actor Does
- Tracks public **SaaS pricing pages** and **changelogs/release notes** (HTML up to `6 MB`, Markdown, and native **RSS/Atom** feeds) with zero headless browser overhead.
- Extracts **multi-tag prices** (`$29/mo`, `$1,200/mo`, `1 200 €/mois`, `$0.004`) and computes stateful SHA-256 diffs inside your own Apify Key-Value Store (`stateStoreName`).
- Sets `changed: true` **only** on `changeType === "modified"` (`baseline`, `unchanged`, and `error` all return `changed: false` — preventing Slack/n8n alert storms).
- Security & compliance by design: anti-SSRF protection with manual redirect checks, polite `1.5s` per-domain delay, `respectRobotsTxt: true` by default, zero login/CAPTCHA bypass, and **$0 error fees** on PPE.

## Files Included
| File | Purpose |
| :--- | :--- |
| `call_actor.py` | Minimal Python client snippet using `apify-client` |
| `n8n_workflow.json` | Importable 4-node n8n workflow (`Schedule Trigger` → `HTTP Request` with `Authorization: Bearer` → `IF changed === true` → `Slack`) |
| `mcp_config.json` | Official hosted Streamable HTTP (`https://mcp.apify.com`) and local `stdio` (`@apify/actors-mcp-server`) MCP configs |

## Quick Start (Python)
```bash
pip install apify-client
export APIFY_TOKEN="your_token_here"
python call_actor.py
```

On Windows PowerShell 5.1:
```powershell
pip install apify-client; $env:APIFY_TOKEN="your_token_here"; python call_actor.py
```

## Quick Start (n8n)
1. Import `n8n_workflow.json` into n8n.
2. Add your `APIFY_TOKEN` as an environment variable (never put `?token=` in URL query parameters).
3. Replace the target URLs in the HTTP Request body and connect your Slack channel credential.
4. For **`> 40` URLs**, switch to async `POST .../runs` + Apify webhook (`run-sync-get-dataset-items` caps at 300 s).

## Quick Start (Apify MCP Server)
Copy the snippet from `mcp_config.json` into Claude Desktop, Claude Code, or Cursor. Recommended for on-demand checks of **1–5 URLs** with `emitUnchanged: false`, `includeFullText: false`, and `maxTotalChargeUsd` set in `callOptions`.

## Tip for Changelogs
Pass direct RSS/Atom feed URLs when available (e.g., `https://github.blog/changelog/feed/` is **51 KB vs. 887 KB HTML — 94% smaller**).

## Honest Limitations
- Public HTML, Markdown, and RSS/Atom only (no Playwright screenshots in V1; SPA JS shells return `error: "Requires JS rendering (SPA shell)"` without charge).
- Websites running live A/B copy tests may legitimately report `modified`.
- No login, paywall, WAF, or CAPTCHA bypass.

## License
MIT
