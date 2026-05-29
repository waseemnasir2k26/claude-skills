---
name: cv-tailor
version: 1.1.0
description: |
  CV/resume builder tailored per job post. Reads JD → reframes your
  profile (agency founder, AI/n8n/Shopify/CRO/automation) toward role-specific
  keywords → renders ATS-safe PDF via headless Chrome. Output PDF named after the
  job post title (e.g. "Ecom AI.pdf"), saved to Desktop under cv-<company>-<date>/.

  Bakes in personal defaults: name, contact, location, languages, GitHub, base
  experience bullets. Each run only tweaks framing/keywords for the target JD.

  ATS-safe by default: single column, no tables, comma-separated skill lists,
  text-extractable, no Chrome header/footer pollution.

  Trigger when user says: "make me a CV", "resume for this job", "tailored CV",
  "/cv-tailor", pastes a job description and asks for a resume/CV, or references
  applying to a specific role.
license: MIT
compatibility: claude-code
allowed-tools:
  - Read
  - Write
  - Edit
  - Bash
  - AskUserQuestion
---

# CV Tailor — Reusable Template Edition

Goal: ATS-safe, JD-tuned PDF resume. Renamed to job title. One run = one tailored CV.

## Inputs

User provides:
1. **Job description** (full JD text — required)
2. **Job title** (extract from JD if not given — used for PDF filename)
3. **Company name** (extract from JD — used for folder name)

If JD missing, ask: "Paste full JD. I'll handle title + company extraction."

## Outputs

Folder: `C:\Users\info\Desktop\cv-<company-slug>-YYYY-MM-DD\`
- `resume.html` — editable source
- `<Job Title>.pdf` — ATS-safe, filename = JD title (special chars: `&` → `and`, strip `/\:*?"<>|`)

## Personal Defaults (DO NOT CHANGE without explicit ask)

Load from `profile.json`:
- Name: Your Name
- Email: you@example.com
- Phone / WhatsApp: +00 000 000 0000
- Location: Your Country citizen, based Your City, Country (GMT+0)
- Availability: Remote / Hybrid / Relocation
- LinkedIn: linkedin.com/in/your-handle
- GitHub: github.com/your-github-handle
- Web: yoursite.example.com
- Languages: English (fluent), plus any additional languages
- Base experience: Your Agency founder Jan 2022 – Present (see `profile.json` for full bullet bank)

## Build Process

### Step 1 — Parse JD

Extract:
- Job title (verbatim, for filename)
- Company name (for folder)
- Top 8-12 required skills/tools (keyword density target)
- Domain (DTC/ecom, CX/support, AI infra, marketing, dev, etc.)
- Key responsibilities (3-5 phrases worth mirroring)

### Step 2 — Pick framing angle

Match JD to one of these positioning slants:
- **Ecom/Shopify/CRO** → lead with Meta Pixel+CAPI, autonomous-copywriter PDP, Etsy empire, DTC wellness funnels
- **CX/Automation/Support** → lead with logistics-client chatbot, social-content engine, healthcare LMS onboarding
- **AI Infra/Agents/MCP** → lead with Claude Agent SDK packages, MCP server productization, AEO Citation Monitor
- **Generative AI / ML / GenAI Engineer** → lead with Multi-Agent productization (tiered pricing), MCP Server productization (tiered pricing), RAG productization (tiered pricing). Reframe AEO Monitor as **data flywheel**. Reframe logistics-client bot + autonomous-copywriter as **multi-agent systems**. If healthcare JD → pull the healthcare LMS forward as healthcare-adjacent proof.
- **SEO/Content/AEO** → lead with AEO Citation Monitor, autonomous-copywriter, content engine
- **Generalist marketing** → blend ecom + AI workflows + CRO

### Step 3 — Reframe bullets

Keep all base facts true. Reorder + reword to match JD vocabulary:
- If JD says "Shopify Plus" → use "Shopify Plus" not just "Shopify"
- If JD says "PDP" → use "PDP" not "product page"
- If JD says "n8n, Make, Zapier" → list in same order
- Mirror their phrases (CRO discipline / customer ops / programme delivery / etc.)

### Step 4 — Render HTML

Use `templates/resume.html` as base. Fill placeholders:
- `{{ROLE_TITLE}}` — job title or "<Domain> Specialist"
- `{{SUMMARY}}` — 4-5 sentence JD-tuned summary
- `{{SKILLS_BLOCKS}}` — 5-7 `<p><strong>Category:</strong> comma-list</p>` blocks
- `{{EXPERIENCE_BULLETS}}` — 7-9 reordered bullets from `profile.json` bullet bank
- `{{PROGRAMMES_OR_WORKFLOWS}}` — 5 bullet items (NOT a table — ATS-unsafe)
- `{{FIT_LIST}}` — 5-7 "Why I fit this role" bullets directly addressing JD requirements

### Step 5 — Render PDF

```bash
mkdir -p "/c/Users/info/Desktop/cv-<company>-<date>/"
"/c/Program Files/Google/Chrome/Application/chrome.exe" \
  --headless=new --disable-gpu --no-sandbox --no-pdf-header-footer \
  --user-data-dir="C:\tmp\cpdf-<company>" \
  --print-to-pdf="C:\Users\info\Desktop\cv-<company>-<date>\<Job Title>.pdf" \
  "file:///C:/Users/info/Desktop/cv-<company>-<date>/resume.html"
rm -rf "C:\tmp\cpdf-<company>"
```

`--no-pdf-header-footer` is REQUIRED — without it Chrome prints date/time + file URL on every page (ATS pollution).
`--user-data-dir` REQUIRED — Chrome refuses headless print without isolated profile (exit code 21 otherwise).

### Step 6 — Verify

After render:
1. `ls -la` the output folder to confirm PDF size > 50KB
2. Extract text via pypdf for first 300 chars — confirm no `file:///` or timestamp leak
3. Print final paths + 3-bullet "what changed vs default" summary

## ATS Rules (HARD)

- NO tables (use bullets)
- NO icons / images / SVG
- NO multi-column layout
- NO PDF header/footer (Chrome flag)
- Single font family (system-ui stack)
- Comma-separated skills under labeled categories
- Standard section headings (SUMMARY, CORE SKILLS, EXPERIENCE, etc.)
- Date format: `Mon YYYY – Present` (e.g. `Jan 2022 – Present`)
- Filename: job title verbatim, special chars sanitized

## Filename Sanitization

```
& → and
/ \ : * ? " < > | → -
Strip leading/trailing spaces
Max 80 chars
```

## Cover Letter (When To Auto-Generate)

**Auto-emit cover letter if ANY of:**
- JD comes from off-LinkedIn ATS (Workday, Greenhouse, Lever, company careers site)
- User explicitly asks
- JD requires "Apply" via external link (vs LinkedIn Easy Apply)
- Role is FT salaried + senior (vs gig/part-time)
- Healthcare / regulated / enterprise company (medical devices, banks, gov, etc.)

**Skip cover letter if:**
- LinkedIn Easy Apply (most won't read it)
- Fiverr / Upwork (use `/upwork-proposal` instead)
- Recruiter spam template post

**Filename:** `<Job Title> - Cover Letter.pdf` in same folder as CV.

**Format:** ~250-350 words, structured as:
1. **Subject line:** `Re: <Job Title> — <Company> <Location>`
2. **Opening (1 sentence):** what you do + why JD matches
3. **3 numbered/bulleted proof points** — concrete shipped wins matching JD top requirements
4. **Honest gap acknowledgement (1 paragraph)** — if stack mismatch, name it, frame as "30-60 day ramp on team standards." Builds trust vs glossing over.
5. **Relocation / availability sentence** if the role is on-site / in another region
6. **Closing CTA:** offer call OR speculative micro-deliverable (e.g. "happy to ship a small spec MCP-server prototype if helpful")
7. **Signature:** name + email + phone

**Tone:** confident, gap-honest, mission-aware (mirror company mission — e.g. a medical-devices company = patient outcomes, a DTC brand = speed-to-market).

## ATS Gap-Acknowledgement Pattern

When JD requires stack you don't have (e.g. .NET, AWS Lambda, PyTorch), DON'T:
- Lie about it
- Skip the topic
- Pad with adjacent tech hoping ATS keyword-matches

DO:
- Add one bullet under "Why I Fit This Role" titled `<Stack> gap acknowledged`
- Name the gap honestly
- Show the closest adjacent skill you have (TypeScript ↔ C#, Vercel ↔ AWS, API-level LLM ↔ PyTorch)
- Frame ramp time ("30-60 day ramp on team standards")
- Pivot to fundamentals you DO have

This is judged better by senior hiring managers than puffery.

## What NOT to do

- Don't invent skills not in profile.json
- Don't fabricate metrics — only use ones already in bullet bank
- Don't change personal defaults (name/email/phone/location) without explicit ask
- Don't write tables — bullets only
- Don't skip the `--no-pdf-header-footer` flag
- Don't reuse `--user-data-dir` across parallel renders (race condition)

## Memory hooks

If user gives new personal detail (new email, phone change, new GitHub, new languages) → update `profile.json`.

## Changelog

- **1.1.0** — Added `generative_ai` + `healthcare` bullet bank angles. Added GenAI/ML/Engineer angle to step-2 framing list (lead with Multi-Agent + MCP + RAG productization; data flywheel reframe). Added cover-letter auto-trigger rules (off-LinkedIn ATS / FT senior / regulated industry). Added ATS Gap-Acknowledgement Pattern — never lie about stack mismatch; name gap, show adjacent skill, frame ramp time. Added `templates/cover-letter.html`. Battle-tested on a Generative AI Engineer role.
- **1.0.0** — Initial release. CV-only output. Bullet bank by ecom/ai/cx/delivery angles. ATS-safe Chrome headless render. Battle-tested on CX AI & Automation Lead and Ecom AI roles.
