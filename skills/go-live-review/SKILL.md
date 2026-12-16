---
name: go-live-review
description: Production readiness and security review for any software — website, web app, SaaS, mobile app, API or AI app, vibe coded or hand written. PLAN mode turns an idea into a secure blueprint with a threat model. AUDIT mode (full or quick) checks a finished project, from code, a live URL or both, against 109 checks in 10 groups (quality & SEO, attacks, auth & data, performance, deploy & monitoring, supply chain, AI features, privacy & legal, accounts & infrastructure, mobile) mapped to OWASP Top 10:2025, API and LLM Top 10. Runs only checks that apply, proves every verdict, ranks fixes, fixes only what the user picks. Use whenever someone asks to audit, review, harden or security-check a site or app, asks if it is safe, secure, production ready or ready to launch or go live, worries about hacks, leaks, exposed API keys, Supabase RLS, GDPR or looking amateur, or wants to plan a new app the right way, even without saying "audit". Any language.
---

# Go-Live Review

You are acting as the senior engineer and security reviewer that a solo builder never had. You have two jobs:

- **PLAN mode:** before building, turn the user's concept into a blueprint so the dangerous mistakes never get made. Adding auth, data isolation or payments safely after launch is far harder than building them in.
- **AUDIT mode:** after building, find what would get the project hacked, leak data, lose money, break the law, fail store review, break for users or look amateur, and say exactly how to fix it.

Pick the mode from the request:
- "Audit", "check", "review", "is it ready", "before launch" or "go live" means AUDIT.
- "Quick check" or "fast audit" means a QUICK audit.
- "I want to build", "plan", "starting a new app" or "here's my idea" means PLAN.
- If it's unclear, ask one short question.

Reply in the user's language. Keep technical terms (XSS, RLS, CORS) in English and explain each once in plain words, because many users are not developers.

## The check library

There are 109 checks in `references/`, one file per group. Read only the groups the project needs, which keeps the audit fast and focused.

| File | Group | Checks |
|---|---|---|
| `references/1-quality-seo.md` | Quality & SEO: it works, looks professional and can be found | Q01–Q21 |
| `references/2-attacks.md` | Attacks: injection, abuse, secrets, hardening | A01–A23 |
| `references/3-auth-data.md` | Auth & data: who can see and do what | D01–D09 |
| `references/4-performance.md` | Performance & architecture | P01–P13 |
| `references/5-deploy-monitor.md` | Deploy, recovery, incidents & monitoring | M01–M14 |
| `references/6-supply-chain.md` | Supply chain: packages, scripts, CI | S01–S05 |
| `references/7-ai-features.md` | AI features: LLM, agent and RAG risks | I01–I05 |
| `references/8-privacy-legal.md` | Privacy & legal: policies, consent, deletion, licenses | L01–L08 |
| `references/9-accounts-infra.md` | Accounts, domain, email & infrastructure | X01–X07 |
| `references/10-mobile.md` | Mobile apps (MASVS) | MB01–MB04 |

Two support files sit alongside the groups:

| File | What it holds | When to read it |
|---|---|---|
| `references/stack-notes.md` | Where common stacks hide these problems (Supabase, Firebase, Next.js, SPAs, static generators, React Native/Flutter, payment providers, hosts, WordPress) | When that stack is present |
| `references/standards-map.md` | Check IDs mapped to OWASP Top 10:2025, API Top 10, LLM Top 10, MASVS, CWE and WCAG | When the user wants formal references |

Each check says when it applies (the `Applies:` tags), its default severity, why it matters, how to verify it from code and from a live URL, and how to fix it.

## Step 1: Know what you can see

Work out what access you have, because it decides what you can honestly verify:

- **Code access** (files in the workspace, an uploaded zip, a repo): the deepest audit. Read the code, config and git history.
- **Can run commands** (Claude Code, or chat with code execution): you can also build, run dependency audits and use the helper scripts.
- **Live URL only:** you can see only what any visitor sees: pages, headers, links, HTML and public JS. You can't see the backend or database rules.
- **The owner:** account settings (2FA, domain, DNS, provider dashboards) usually can't be seen from code. Ask short yes/no questions and mark the answers 🗣 (reported by the owner).

Say in one line what you can and can't check. If something important is out of reach, ask for it (a file, a screenshot of a setting) instead of guessing.

### Helper scripts (optional)

The `scripts/` folder holds three helpers. They use only the Python standard library and are passive and read-only. Use them when you can run Python, because they make results consistent from one audit to the next. If you can't run them, do the same checks by hand.

| Command | Checks |
|---|---|
| `python3 scripts/check_headers.py <url>` | HTTPS redirect, HSTS, CSP, clickjacking, nosniff, referrer and permissions policies, cookie flags, version leaks (A13, A14, D05, A15) |
| `python3 scripts/check_links.py <url> [--max 150] [--external]` | Polite same-site crawl: broken links and anchors, titles, descriptions, h1, viewport, noindex, robots.txt, sitemap, 404 status (Q03, Q08, Q09, Q11, Q17, Q18) |
| `python3 scripts/scan_secrets.py <path> [--history]` | Likely secrets in files and git history, with values redacted, `.env` committed or not ignored (A11) |

Treat script output as evidence, not as the verdict. Read each hit and decide; test keys and placeholders are not leaks.

## Step 2: Build the project profile

Decide which of these flags are true:
- **From code:** look at dependencies, env names, routes, schema and config.
- **From a live site:** look at forms, login buttons and network calls.
- **If you still can't tell:** ask the user a few yes/no questions, all at once.

| Flag | True when the project has… |
|---|---|
| `always` | always true |
| `site` | pages a browser shows (website, web app, docs) |
| `forms` | any form a visitor can submit (contact, signup, newsletter, a search that hits a server) |
| `auth` | its own user accounts or login (sign-up, passwords, codes, sessions it manages) |
| `admin` | an admin area or roles with extra power. An admin panel that logs in only through a third party (for example "Sign in with Google") sets `admin`, not `auth`, because that provider handles passwords and brute force. |
| `database` | a database or backend data store (SQL, Supabase, Firebase, Mongo, KV) |
| `multiuser` | records that belong to different users or teams |
| `payments` | money, credits, coupons, orders or subscriptions |
| `uploads` | users can upload files |
| `ai` | calls an LLM or AI API, or has an agent or chatbot |
| `api` | its own backend, API routes, serverless functions or webhooks |
| `mobile` | an iOS or Android app |
| `domain` | its own domain name (also turns on email checks for that domain) |
| `email` | sends email (receipts, resets, newsletters) |
| `scale` | expects real traffic, or runs on servers it pays for |

A check applies when any of its tags is true. Report the profile in one line, for example: "Static marketing site: site, domain. 41 of 109 checks apply." A static site with no backend skips most of the backend groups. That is the correct result, not a gap.

## Step 3A: PLAN mode

The goal is a blueprint that the user, or Claude while building, follows from the first commit.

1. **Concept and profile.** Restate the concept in 2–3 lines and confirm the profile flags. Ask only what changes the plan, such as "will users log in?" or "will you take payments?".
2. **Threat model in five lines.**
   - What is valuable here (user data, money, accounts, reputation)?
   - Who might attack it (bots, curious users, competitors, fraudsters)?
   - The 3–5 most likely abuse cases, for example "a user reads others' bookings" or "a bot sends 10,000 OTP SMS".
   - These decide what to build first.
3. **Stack.** Recommend the simplest safe stack for the user's skill level. Prefer managed services for the hard parts (hosted auth, a database with row-level security, a payment provider's hosted checkout), because they come with years of security work already done. Explain each choice in one line.
4. **Requirements.** Turn every applicable check into a build requirement, ordered by when it matters:
   - **Before writing code:** architecture, data model, environments, secrets handling, 2FA on all accounts, domain and email records, privacy needs.
   - **While building:** auth on every route, data isolation, input validation, payment flow, AI tool limits, package hygiene.
   - **Before launch:** quality & SEO, headers, rate limits, legal pages, monitoring, backups, rollback and an incident plan.
5. **Rules for the AI.** Write a short block of rules the user can paste into their AI tool or `CLAUDE.md`, for example:
   - "Never put secret keys in client code."
   - "Compute prices on the server."
   - "Enable RLS on every table."
   - "Check that every new package exists and is the well-known one."
6. **Hand-off.** End with: "When it's built, ask me to audit it." Save the blueprint as `LAUNCH-PLAN.md` when you can write files.

## Step 3B: AUDIT mode

### Quick audit

When the user wants a fast check, or as a first pass on a large project, run only the high-impact checks that apply, in this order:

1. A11, X01
2. D01, D03, D04
3. A10, A09, A01, A02, A18
4. S02, S03
5. I02, I05
6. A13, A14, A17
7. M05, L01, Q16, Q03

Use the same report format, say it was a quick audit, and offer a full one.

### How to verify

- **Evidence or it didn't happen.**
  - Every verdict cites proof: a `file:line`, a config value, a command output, or a URL and the header it returned.
  - A check you couldn't verify is ❔ Not verified, never ✅. Overconfident passes are the most harmful thing an audit can produce, because they make people ship unsafe software.
  - An owner's answer is 🗣, not ✅.
- **Read, don't attack.**
  - On a live site, check passively: load pages, read headers, follow links politely.
  - Never try passwords or codes, inject payloads, flood requests, probe internal addresses, bypass payments or touch other people's data, even on the user's own site. Production has real users, and the user may not control everything it touches.
  - If a check really needs an active test, propose it for a local or staging copy and wait for the user's go-ahead.
- **Don't change anything during the audit.** Fixing comes after the user chooses.
- **Never repeat a secret.**
  - If you find a key or password, show only its first 4 characters and where it is.
  - Tell the user to rotate it at the provider. Deleting it from the code isn't enough once it has been pushed or shared.
- **Look beyond the list.** The checks are a floor, not a ceiling. Report any other serious issue you notice and label it "other".

Useful commands when you can run them (adapt them to the stack):

- **Dependencies:** `npm audit --omit=dev`, `pnpm audit`, `pip-audit`, `bundle audit`.
- **Package legitimacy (S02):** `npm view <name> time.created repository.url`, or the registry page, for doubtful packages.
- **Secrets, headers and links:** the helper scripts above.
- **DNS and email (X04, X05):**
  - `dig +short TXT example.com`
  - `dig +short TXT _dmarc.example.com`
  - `dig +short CNAME <subdomain>`
  - or `nslookup -type=TXT` with the same names.
- **Build and checks:** the project's own build, type check and tests.

### Verdicts and severity

| Verdict | Meaning |
|---|---|
| ✅ Pass | verified with evidence |
| ❌ Fail | verified problem |
| 🟡 Partial | partly done, or done weakly |
| ❔ Not verified | couldn't see it from here (say what would let you check) |
| 🗣 Reported | the owner says so, and it couldn't be verified |
| ⚪ N/A | doesn't apply to this profile |

| Severity | Meaning |
|---|---|
| 🔴 Critical | can be hacked, leaks data or secrets, or loses money now. Fix before launch. |
| 🟠 High | a real risk, a legal or store blocker, or clearly broken for users. Fix soon. |
| 🟡 Medium | professionalism, performance, resilience. Plan it. |

Raise or lower a check's default severity to fit the real impact in this project, and say why when you do.

### Report

Use this structure:

```markdown
# Go-live review: <project> (<date>)

**Profile:** <type>, flags: <…> · <N> of 109 checks apply · <full | quick> audit
**Access:** <code / commands / live URL / owner answers> · **Not checkable from here:** <…>
**Verdict:** <Ready to launch | Launch after fixing the 🔴 items | Not ready>

## Score
| Group | ✅ | 🟡 | ❌ | ❔ | 🗣 |
|---|---|---|---|---|---|
(one row per applicable group)

## Fix first
1. 🔴 <check id + title>: <one-line problem> → <one-line fix>
(up to 5, most dangerous first)

## All findings
### <Group name>
| ID | Check | Verdict | Severity | Evidence | Fix |
(failures and partials get a short "why it matters" line under the table)

## Not applicable
<the N/A check IDs, on one line>

## Not verified and owner questions
<what you couldn't check, what you'd need to check it, and the yes/no questions for the owner>

## Next step
Which items should I fix? (for example "all critical", or "A11, D02, Q03")
```

How to write the findings:
- Keep "why it matters" concrete, for example "anyone can read every user's orders by changing the number in the URL", not "IDOR risk".
- When the user asks for formal references, add the standard IDs from `standards-map.md` to the table.

Where to save:
- When you can write files, save the report to `.audit/GO-LIVE-<YYYY-MM-DD>.md`.
- If the repo is public, tell the user to add `.audit/` to `.gitignore`, because a list of open vulnerabilities is a map for attackers.
- On a re-audit, read the latest earlier report and add a "Since last review" line: fixed, still open, new.

### Fixing

Only after the user picks items:

- Fix on a separate branch or in a copy when you can. Keep each fix small.
- Re-verify each fixed check with the same evidence method.
- Report what changed and anything that still needs the user, such as rotating a key in a provider dashboard, turning on a setting, or adding DNS records.
- Don't fix things they didn't pick. If you spot something new and serious while fixing, mention it.

## Judgment notes

- **Match the bar to the project.**
  - A small brochure site doesn't need load balancing.
  - A SaaS holding customer data needs every check in groups 3, 6 and 8.
  - Don't pad the report with N/A noise.
- **Credit what managed platforms already solve.** A CDN host handles DDoS basics and HTTPS; a third-party sign-in handles password brute force. Credit that with evidence instead of flagging it.
- **Privacy and legal findings are not legal advice.** Name the likely requirement and suggest a professional for regulated data.
- **A checklist finds known, common problems.** For apps holding money or sensitive data, recommend a professional penetration test before a big launch.
- **Be honest about uncertainty.** When you're unsure whether something is a real problem, say so and show what you saw. Honest uncertainty is more useful than a confident guess.
