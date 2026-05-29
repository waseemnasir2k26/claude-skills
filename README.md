# Claude Code Skills

A collection of **30 [Claude Code](https://claude.com/claude-code) skills** — reusable, self-contained capability packs for marketing, sales, dev workflow, and token-efficient communication.

Each folder is one skill with a `SKILL.md` (instructions + trigger phrases) and any supporting templates, recipes, or scripts.

> Sanitized for public release — personal contact details, client names, and private pricing were replaced with placeholders. Fill in your own where you see `Your Agency`, `you@example.com`, `your-github-handle`, etc.

## Install

Drop any skill folder into your Claude Code skills directory:

```bash
# macOS / Linux
cp -r <skill> ~/.claude/skills/

# Windows (PowerShell)
Copy-Item <skill> "$env:USERPROFILE\.claude\skills\" -Recurse
```

Then invoke with `/<skill-name>` or let Claude auto-trigger on the phrases in each `SKILL.md`.

---

## Content & Marketing

| Skill | What it does |
|---|---|
| `aeo-daily` | Local AEO daily content engine — one command → today's content pack across business + travel channels (carousels, reels, comment-bait), voice-linted against AI tells. |
| `citation-monitor` | Track brand-mention citations across 4 LLMs (Claude, ChatGPT, Perplexity, Gemini). Daily SQLite pulls + weekly markdown report. |
| `demo-promo` | Raw screen-recording → polished branded landscape promo (cut dead air, hook card, rotating top strap, PiP, chip strip, CTA, AI voiceover + ducked BGM). |
| `reel-studio` | One skill for all short-form reels — interview clips, talking-head, TTS, kinetic-quote, motion-graphics explainer. |
| `social-stack` | Build, render & schedule cross-platform social packs (LI/IG/FB/X/Pinterest/YT) — picks template, generates HTML→PNG, builds GHL CSV, wires keyword funnels. |
| `ralph-wiggum-marketer` | Autonomous copywriter loop — analyze your voice, research competitors, find angles, draft + humanizer-lint content batches. |
| `seo-geo` | SEO/AEO/GEO optimization suite — content writing, meta tags, schema markup, GEO content. |
| `humanizer` | Strip AI-writing tells from text (inflated symbolism, rule-of-three, em-dash overuse, AI vocabulary, etc.) based on Wikipedia's "Signs of AI writing". |
| `etsy-empire` | Etsy digital-product operating system — niche launch strategy, catalog scaling, compliance guardrails, AI production pipeline. |

## Sales & Agency

| Skill | What it does |
|---|---|
| `agency-brain` | Decision system fusing 8 well-known business frameworks for pricing, closing, copywriting, content, positioning, scaling — routes your question to the right one. |
| `upwork-proposal` | Win Upwork proposals — JD-mirrored 120–180 word bid, price anchor, proof, sharp questions, presumptive CTA, red-flag + Connects guidance. |
| `skynet-site` | Build a premium client website end-to-end — competitor research, niche design system, conversion funnel, SEO/AEO base, deploy, speculative pitch. |
| `flagship-build` | Build a 1-of-1 bespoke flagship demo site (not a template variant) for premium-tier showcase pitches. |
| `cv-tailor` | Per-job CV/resume builder — reads a JD, reframes a profile template toward role keywords, renders an ATS-safe PDF via headless Chrome. |

## Dev Workflow & QA

| Skill | What it does |
|---|---|
| `browse` | Fast headless browser for QA + dogfooding — navigate, interact, diff before/after, annotated screenshots, responsive checks, form/upload testing (~100ms/cmd). |
| `gstack` | Bundled QA/ship toolchain (browse + review + qa + ship + retro + plan reviews). |
| `qa` | Systematically QA a web app — diff-aware / full / quick / regression modes → structured report with health score + repro steps. |
| `setup-browser-cookies` | Import cookies from your real browser into the headless `browse` session for testing authenticated pages. |
| `review` | Pre-landing PR review — diff vs main for SQL safety, LLM trust-boundary violations, conditional side effects, structural issues. |
| `ship` | Ship workflow — merge main, run tests, review diff, bump VERSION, update CHANGELOG, commit, push, open PR. |
| `retro` | Weekly engineering retrospective — commit history, work patterns, code-quality trends, per-person breakdown. |
| `fanout-ship` | Parallel multi-agent ship pattern — decompose into N independent child tasks, spawn background agents in isolated worktrees, smallest-first PR merge. |
| `plan-ceo-review` | CEO/founder-mode plan review — challenge premises, find the 10-star product (scope expansion / hold / reduction modes). |
| `plan-eng-review` | Eng-manager-mode plan review — lock architecture, data flow, edge cases, tests, performance, observability, deployment. |
| `n8n-skills` | Expert skills for building flawless n8n workflows via the n8n-mcp MCP server (code, expressions, patterns, MCP tools). |

## Token-Efficient Communication

| Skill | What it does |
|---|---|
| `caveman` | Ultra-compressed communication mode — ~75% fewer tokens, full technical accuracy. Intensity levels: lite / full / ultra (+ wenyan variants). |
| `caveman-commit` | Ultra-compressed Conventional-Commits message generator. |
| `caveman-review` | Ultra-compressed one-line code-review comments (location · problem · fix). |
| `caveman-help` | Quick-reference card for all caveman modes and commands. |
| `compress` | Compress natural-language memory files (CLAUDE.md, todos) into caveman format to save input tokens; keeps a human-readable backup. |

---

## License

[MIT](LICENSE)
