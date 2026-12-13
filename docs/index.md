# llms-txt-geo-skill — Zero-API-Key llms.txt v2.1 Generator & 2026 AI GEO Auditor

> Free, zero-API-key local llms.txt v2.1 generator and 17-check dual-dimension AI crawler GEO auditor for GitHub Pages, Hugo, Astro, Vite, Next.js, and Docusaurus. Replaces deprecated Firecrawl llmstxt-generator.

llms-txt-geo-skill — Zero-API-Key llms.txt v2.1 Generator & 2026 AI GEO Auditor Release v0.2.1 · December 9, 2026 llmstxt.org v2.1 & Lighthouse 13.3+ Ready

# Make static sites legible to every AI engine.

A zero-API-key, local Python replacement for the deprecated Firecrawl generator. Build strict `llms.txt` v2.1 files, strip HTML chrome noise, and audit the 17 crawler signals that govern ChatGPT, Claude, Perplexity, and Google AI Overviews.

Explore 17 Checks $ python3 scripts/llms_geo.py --fix Copy $0 External API keys or cloud quotas 70%+ HTML noise stripped to clean Markdown 17 Dual-dimension AI GEO diagnostics Dual Audit llms.txt v2.1 robots.txt Live Probe saas-oss publisher AI Search Citation (60%) 10068 → 100 Agentic & Docs (40%) 10021 → 100

```
[FIXED] AI_SEARCH_CRAWLERS_ALLOWED: Unblocked OAI-SearchBot & PerplexityBot
[FIXED] LLMS_TXT_EXISTS: Built UTF-8 (no BOM) llms.txt v2.1 + .md companions

Token Noise : HTML ~623 tok → Clean MD ~187 tok (Saved 70.0%)
Ctx Budget  : llms.txt ~124 tok (0.097% of 128K window)
Checks      : PASSED (16) · BLOCKERS (0) · Policy: saas-oss (ai-train=yes, search=yes)
```

```
# PulseCLI

> PulseCLI compiles Markdown into static sites with zero runtime overhead.

Base URL: https://demo-docs.example.dev/

## Core Pages
- [PulseCLI - Local Static Docs Engine](index.md): Covers Overview, Quickstart, Architecture.

## Guides
- [Quickstart Guide](guides/quickstart.md): Install PulseCLI and deploy to GitHub Pages in 2 minutes.

## API Reference
- [CLI Reference](api/cli.md): Complete list of flags, exit codes, and JSON output schemas.
```

```
```

```
$ python3 scripts/llms_geo.py --check-live

[200 OK] OAI-SearchBot     → text/markdown (Markdown for Agents active)
[200 OK] Claude-SearchBot  → text/html (Static readable, 0 WAF blocks)
[200 OK] PerplexityBot     → text/html (Static readable, 0 WAF blocks)
[200 OK] Googlebot         → text/html (Canonical & JSON-LD verified)
[200 OK] /llms.txt         → text/markdown; charset=utf-8 (No SPA 200 HTML trap)
```

Python 3.8+ stdlib only · Zero pip install Windows / macOS / Linux First-Principles Architecture

## Designed around how AI engines actually retrieve.

Empirical 2026 crawl data shows that publishing `llms.txt` alone does not earn search citations if your `robots.txt` or CDN WAF silently blocks search bots. We separate visibility into two calibrated dimensions.

01 / CITATION LAYER (60%)

### Four-tier 2026 crawler governance

Separates AI search indexers (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) from model training bots (`GPTBot`, `ClaudeBot`, `CCBot`) and emits `Content-Signal` directives tailored to SaaS/OSS or publishers.

02 / AGENTIC LAYER (40%)

### Strict llmstxt.org v2.1 compliance

Generates UTF-8 (no BOM) `llms.txt` with `Base URL:` relative link resolution, drops deprecated `## Optional` headers, injects `rel="describedby"` tags, and builds `llms-full.txt` plus per-page `.md` companions.

03 / LIVE DIAGNOSTICS

### Multi-bot WAF & SPA trap probe

Simulates real search crawler user-agents with `Accept: text/markdown` to catch Cloudflare Bot Fight Mode `403` blocks and single-page-app `200 OK` HTML catch-all responses on `/llms.txt`.

GitHub Pages Astro Hugo Vite / React Next.js Export Docusaurus VitePress MkDocs Jekyll Eleventy Benchmark

## Built to replace deprecated API-gated generators.

No Firecrawl key, no OpenAI billing, and no Supabase setup. Everything runs deterministically on your local repository or inside GitHub Actions.

Capability Firecrawl `llmstxt-generator` Generic Online Tools llms-txt-geo-skill v0.2.1 API Keys & Cost 3 keys required (Deprecated) Paywalled / rate-limited $0 · 100% Local Specification Legacy v1 (`## Optional`) Unvalidated templates Strict v2.1 (`Base URL:`, no BOM) HTML Noise Stripping Cloud LLM scraping Raw text dump Removes sidebars/TOC/cookies + Token % AI Crawler Audit None None 17-check Dual-Dimension Score + WAF probe CI/CD Gate Not supported Manual copy-paste `--fail-under 85` GitHub Action Clarity & Evidence

## Frequently asked questions.

Does llms-txt-geo-skill require any API key or pip install?

No. Every script uses Python 3.8+ standard library only. You can run audits, generate `llms.txt` v2.1, and export skeleton JSON for your host AI agent completely offline.

Should I choose the saas-oss or publisher crawler policy?

For open-source tools, developer docs, and SaaS products, choose `saas-oss` so both AI search bots and model training crawlers recall your brand. For blogs or media publishers, choose `publisher` to allow live search citations while opting out of training.

How does it help with Chrome Lighthouse 13.3+ Agentic Browsing?

Lighthouse Agentic Browsing checks whether `/llms.txt` serves cleanly without server errors or SPA HTML fallbacks. Our `--check-live` probe verifies HTTP 200 status, `text/markdown` or `text/plain` headers, and zero UTF-8 BOM.
