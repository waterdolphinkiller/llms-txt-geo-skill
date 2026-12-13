# llms-txt-geo-skill — Free llms.txt Generator & Static Site Generator SEO Auditor

![AI GEO Score](./assets/ai-geo-score-badge.svg)
![Zero API Key](https://img.shields.io/badge/API%20Key-None%20($0)-2563eb)
![Spec](https://img.shields.io/badge/llms.txt-v2.1%20(Nov%202026)-7c3aed)

A zero-API-key **llms.txt generator free** local alternative to the deprecated Firecrawl `llmstxt-generator`, built for **GitHub Pages, Lovable, Cursor, and Claude Code** teams who need real **static site generator SEO** and 2026 AI crawler diagnostics without cloud quotas or `pip install`.

### 1. Install as an AI Agent Skill (Claude Code · Cursor · Codex · Gemini CLI)

```bash
npx skills add waterdolphinkiller/llms-txt-geo-skill
```

### 2. Online Workbench & Repository

- **Live Showcase**: https://waterdolphinkiller.github.io/llms-txt-geo-skill/
- **Repository**: https://github.com/waterdolphinkiller/llms-txt-geo-skill
- **License**: MIT · **Runtime**: Python 3.8+ (standard library only, Windows / macOS / Linux)

| Capability | **`llms-txt-geo-skill` (Free)** | **Paid / API Tools (Firecrawl)** | **Manual Config** |
| --- | --- | --- | --- |
| **API Keys & Cost** | **$0 (100% local Python stdlib)** | 3 paid API keys (Deprecated) | Free, high labor |
| **`llms.txt` v2.1 Spec** | **Auto `Base URL:`, no BOM, `.md` links** | Legacy v1 (`## Optional`) | Easy to break H1/links |
| **AI Crawler & WAF Audit** | **17 checks + live 403/SPA trap probe** | None | Blind to WAF 403 |
| **Setup Time** | **30 seconds (`--fix`)** | Env + billing setup | Hours per rebuild |

![Before and After Terminal Comparison](./assets/before-after-terminal.svg)

## Free llms.txt Generator (Zero-API-Key Firecrawl `llmstxt-generator` Replacement)

Searching for an **llms.txt generator online free** or a local replacement after Firecrawl deprecated `llmstxt-generator` (540 stars) and gated self-hosting behind `FIRECRAWL_API_KEY`, `OPENAI_API_KEY`, and `SUPABASE_KEY`?

`llms-txt-geo-skill` scans your local build directory (`dist/`, `build/`, `out/`, `_site/`, `public/`, `docs/`, or `.`), strips sidebar, TOC, breadcrumb, and cookie-banner HTML noise (saving 70%+ tokens), and generates:

- `llms.txt` — strict `llmstxt.org` v2.1 format (UTF-8 without BOM, `Base URL:`, descriptive H2 sections, verified local links)
- `llms-full.txt` — concatenated clean Markdown for coding agents and RAG workflows
- Per-page `.md` companions + automatic `<link rel="describedby">` and `<link rel="alternate" type="text/markdown">` injection

```bash
python3 scripts/llms_geo.py --demo                          # Instant multi-page preview
python3 scripts/llms_geo.py --fix --full --md-companions    # Generate everything locally ($0)
```

## Fix: `/llms.txt` Returns HTTP 200 HTML Instead of Plain Text (SPA Catch-All Trap)

Single-page apps built with **Lovable, Vite, React, or Next.js** frequently rewrite unknown paths to `index.html` with `HTTP 200 OK` and `Content-Type: text/html`. That silently breaks coding agents and fails **Chrome Lighthouse 13.3+ Agentic Browsing** checks.

Run the built-in live probe to verify HTTP status, `Content-Type`, and raw body headers:

```bash
python3 scripts/llms_geo.py --check-live
```

- **FAIL**: `/llms.txt` returns `text/html` or `<!doctype html>`
- **PASS**: `/llms.txt` returns `HTTP 200` with `text/markdown` or `text/plain` and zero UTF-8 BOM

## Fix: ChatGPT, Claude & Perplexity Not Citing Your Site (AI Crawler Blocked in `robots.txt` or WAF 403)

Publishing `llms.txt` alone does **not** earn citations in ChatGPT Search, Claude Search, Perplexity, or Google AI Overviews if `robots.txt` or Cloudflare Bot Fight Mode blocks search crawlers.

`llms-txt-geo-skill` separates AI bots by **job** instead of vendor name and probes your live origin as `OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`, and `Googlebot` (with `Accept: text/markdown`):

- `--policy saas-oss` *(recommended for open-source tools, developer docs, SaaS)*: Allows AI search crawlers **and** training crawlers (`GPTBot`, `ClaudeBot`, `Google-Extended`) so models recall your product even in non-search prompts. Emits `Content-Signal: ai-train=yes, search=yes, ai-input=yes`.
- `--policy publisher` *(recommended for blogs & media)*: Allows AI search & citation crawlers while opting out of model training. Emits `Content-Signal: ai-train=no, search=yes, ai-input=yes`.

```bash
python3 scripts/llms_geo.py --fix --policy saas-oss
python3 scripts/llms_geo.py --fix --policy publisher
```

## Fix: UTF-8 BOM & Deprecated `## Optional` Errors in `llms.txt` v2.1

Strict Markdown parsers fail when Windows editors save `llms.txt` with a UTF-8 BOM (`EF BB BF`) ahead of `# Project Name`, and the November 2026 **v2.1 spec** dropped the legacy `## Optional` magic section in favor of ordinary descriptive H2 headings plus `Base URL: https://.../`.

`llms-txt-geo-skill` automatically checks and fixes:

- `LLMS_TXT_NO_BOM` — guarantees clean UTF-8 without BOM
- `LLMS_TXT_BASE_URL` — adds `Base URL:` so relative links stay valid offline and in raw GitHub mirrors
- `LLMS_TXT_LINKS_RESOLVE` — verifies every local link exists on disk (zero hallucinated paths)
- `LLMS_TXT_NO_LEGACY_OPTIONAL` — flags deprecated v1 `## Optional` sections

## Static Site Generator SEO & GEO Persistence (GitHub Pages, Hugo, Astro, Vite, Next.js, Docusaurus)

Files generated inside build folders (`dist/`, `out/`, `build/`, `_site/`) get wiped on the next deploy unless placed in the right static directory. `llms-txt-geo-skill` auto-detects your framework and prints the exact persistence rule:

| Framework / Host | Static Folder | Build Output | Recommended Command |
| --- | --- | --- | --- |
| **GitHub Pages** | Repo root or `docs/` | Same | Commit `llms.txt`, `robots.txt`, `.nojekyll` |
| **Lovable / Vite / Astro / Next.js** | `public/` | `dist/` or `out/` | Run `--fix` in `postbuild` or copy to `public/` |
| **Hugo / Docusaurus** | `static/` | `public/` or `build/` | Copy to `static/` or run in CI |
| **VitePress / MkDocs / Jekyll / Eleventy** | `docs/public/` / root | `_site/` / `site/` | Add passthrough copy or CI step |

## Two-Step Zero-API-Key Refinement for Cursor & Claude Code

When running inside **Cursor, Claude Code, Gemini, or Windsurf**, export compact page skeletons (H1/H2/H3 headings, code languages, token counts) so your host agent can rewrite ultra-dense factual descriptions at **$0 external API cost**:

```bash
python3 scripts/llms_geo.py --skeleton-json
```

## Dual-Dimension Scoring (17 Checks), README Badge & CI Gate

Scores are weighted by 2026 empirical evidence: **AI Search Citation Readiness (60%)** + **Agentic & Docs Readiness (40%)**. Generate a README badge or enforce a minimum score in GitHub Actions:

```bash
python3 scripts/llms_geo.py --fix --badge assets/ai-geo-score-badge.svg
python3 scripts/llms_geo.py --fail-under 85
```

## Static-Site & Vibe-Coding SEO/GEO Suite (5-Step Lifecycle)

These five local-first tools cover the complete lifecycle from source code to Google & AI search indexing:

| Step | Lifecycle Layer | Skill Repository | Live Browser Workbench | Install Single Skill |
| :--- | :--- | :--- | :--- | :--- |
| **01** | **Code & SPA Layer** (Lovable / Bolt / v0 / Vite) | [vibe-coding-seo-skill](https://github.com/waterdolphinkiller/vibe-coding-seo-skill) | [Open X-Ray Tool](https://waterdolphinkiller.github.io/vibe-coding-seo-skill/) | `npx skills add waterdolphinkiller/vibe-coding-seo-skill` |
| **02** | **Hosting Layer** (GitHub Pages / `.nojekyll` / `/repo/`) | [github-pages-seo-skill](https://github.com/waterdolphinkiller/github-pages-seo-skill) | [Open CLI Builder](https://waterdolphinkiller.github.io/github-pages-seo-skill/) | `npx skills add waterdolphinkiller/github-pages-seo-skill` |
| **03** | **Schema & Canonical Layer** (JSON-LD `@graph` / `robots.txt`) | [json-ld-schema-skill](https://github.com/waterdolphinkiller/json-ld-schema-skill) | [Open CanonLD Studio](https://waterdolphinkiller.github.io/json-ld-schema-skill/) | `npx skills add waterdolphinkiller/json-ld-schema-skill` |
| **04** | **AI Discovery Layer** (`llms.txt` v2.1 / GEO / WAF) | **[llms-txt-geo-skill](https://github.com/waterdolphinkiller/llms-txt-geo-skill) (You are here)** | [Open GEO Workbench](https://waterdolphinkiller.github.io/llms-txt-geo-skill/) | `npx skills add waterdolphinkiller/llms-txt-geo-skill` |
| **05** | **Search Console & CI Gate** (GSC `Table.csv` / BOM / `action.yml`) | [gsc-indexing-fix-skill](https://github.com/waterdolphinkiller/gsc-indexing-fix-skill) | [Open GSC Doctor](https://waterdolphinkiller.github.io/gsc-indexing-fix-skill/) | `npx skills add waterdolphinkiller/gsc-indexing-fix-skill` |

**Install All 5 Skills at Once (Hub & Claude Code Marketplace):**

```bash
npx skills add waterdolphinkiller/seo-geo-skills --all -g
```

Explore more local-first open-source developer tools by **[waterdolphinkiller](https://github.com/waterdolphinkiller)** at **[waterdolphinkiller.github.io](https://waterdolphinkiller.github.io/)**.

## License

MIT — see [LICENSE](LICENSE).
