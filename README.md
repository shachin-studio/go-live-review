# Go-Live Review

[![validate](https://github.com/shachin-studio/go-live-review/actions/workflows/validate.yml/badge.svg)](https://github.com/shachin-studio/go-live-review/actions/workflows/validate.yml) [![Latest release](https://img.shields.io/github/v/release/shachin-studio/go-live-review)](https://github.com/shachin-studio/go-live-review/releases/latest) [![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A free skill for Claude that acts as the senior engineer and security reviewer most solo builders and vibe coders never had.

- **Plan mode:** before you build, it turns your idea into a blueprint with a short threat model. Security, data safety, speed and polish are then built in from day one.
- **Audit mode:** after you build, it checks your project against **109 checks in 10 groups** and tells you exactly what to fix first. A **quick audit** runs about 20 of the highest-impact checks.

It works for any kind of software: static sites, dynamic sites, web apps and SaaS, mobile apps, APIs and AI apps. The checks are mapped to OWASP Top 10:2025, the OWASP API Security Top 10, the OWASP Top 10 for LLM Applications, MASVS, CWE and WCAG 2.2.

[বাংলায় পড়ুন ↓](#বাংলা)

## What it checks

| Group | Checks | Examples |
|---|---|---|
| 1. Quality & SEO | 21 | mobile layout, broken links, titles and share previews, robots and sitemap, analytics, cross-browser, accessibility |
| 2. Attacks | 23 | SQL injection, XSS, brute force, exposed keys, fake payments, SSRF, CSRF, open redirects, path traversal, SMS and email cost abuse |
| 3. Auth & data | 9 | auth on every API route, IDOR, row-level security, admin protection, tokens, password reset, social login setup |
| 4. Performance & architecture | 13 | CDN, caching, N+1 queries, indexes, Core Web Vitals, JavaScript weight |
| 5. Deploy & monitoring | 14 | CI/CD, tests, environments, backups and rollback, error tracking, uptime alerts, incident plan, fail closed, protected previews |
| 6. Supply chain | 5 | lockfiles, hallucinated or fake packages, pinned third-party scripts, install scripts, CI security |
| 7. AI features | 5 | secrets in prompts, tool permissions, model output as untrusted input, cross-user leaks in RAG, usage limits |
| 8. Privacy & legal | 8 | privacy policy, consent, data deletion and export, PII in logs, terms and refunds, licenses, age limits |
| 9. Accounts & infrastructure | 7 | 2FA everywhere, least privilege, domain lock, dangling DNS, SPF/DKIM/DMARC, open ports, safe AI coding tools |
| 10. Mobile | 4 | secure storage, deep links, WebViews, store rules and permissions |

It only runs the checks that apply. A one-page site isn't told to add load balancers; an app with logins and payments gets every check that matters.

## How it works

1. **Profiles the project.** It works out the type of software and whether it has forms, logins, a database, payments, uploads, AI, a custom domain or email.
2. **Runs only the checks that apply.** It reads code, config, git history and the live site, depending on what it can access, and asks you short yes/no questions about account settings it can't see.
3. **Proves every verdict.**
   - Each result cites a `file:line`, a command output or a URL.
   - Anything it can't see is marked "not verified", never "pass".
   - Your answers are marked "reported by owner".
4. **Ranks the fixes.**
   - 🔴 Critical: you can be hacked, leak data or lose money.
   - 🟠 High: a real risk, a legal or store blocker, or clearly broken for users.
   - 🟡 Medium: polish, performance or resilience.
5. **Fixes only what you pick.** It doesn't change anything during the audit.

### Optional helper scripts

These scripts use only the Python standard library and are read-only. Claude runs them when it can; without them, it does the same checks by hand.

| Script | What it checks |
|---|---|
| `scripts/check_headers.py <url>` | security headers, HTTPS redirect, cookie flags |
| `scripts/scan_secrets.py <path> --history` | leaked keys in files and git history (redacted) |
| `scripts/check_links.py <url>` | broken links, page titles and descriptions, robots.txt, sitemap, 404 page |

### Safety rules it follows

- It never attacks your live site. Checks there are passive only, such as reading headers and following links.
- It never prints a full secret it finds. It shows the first 4 characters and where the secret is, then tells you to rotate it.
- It replies in the language you write in.

Stack notes cover where common tools hide these problems: Supabase, Firebase, Next.js, Vite SPAs, static site generators, Expo/React Native/Flutter, AI SDKs, Stripe and other payment providers, popular hosts, WordPress, Shopify and Webflow.

## Install

### Claude apps (claude.ai, desktop, mobile)

1. Download [`go-live-review.zip`](go-live-review.zip).
2. Go to **Settings → Capabilities → Skills → Upload skill** and choose the zip. Turn on code execution if your plan asks for it.
3. In any chat, ask something like:
   - "Is my site ready to go live? https://…"
   - "Here's my project zip, run a go-live review"
   - "Quick security check of my app"
   - "I want to build a booking app, plan it with me"

### Claude Code

**Option A: install as a plugin.** Run these two commands inside Claude Code:

```
/plugin marketplace add shachin-studio/go-live-review
```

```
/plugin install go-live-review@shachin-studio
```

**Option B: copy the skill folder.**

On macOS or Linux, first clone the repository:

```bash
git clone https://github.com/shachin-studio/go-live-review /tmp/glr
```

Then copy the skill into your skills folder:

```bash
mkdir -p ~/.claude/skills && cp -r /tmp/glr/skills/go-live-review ~/.claude/skills/
```

On Windows, download the zip and extract it into `%USERPROFILE%\.claude\skills\`, so that the file ends up at `.claude\skills\go-live-review\SKILL.md`.

To use the skill for one project only (and share it with your team through git), put the folder in that project's `.claude/skills/` instead.

Then start Claude Code in your project and type `/go-live-review`, or just say "audit this project before launch".

## Repository layout

```
skills/go-live-review/
├── SKILL.md                  workflow: plan mode, full and quick audit, report format, safety rules
├── references/
│   ├── 1-quality-seo.md      Q01–Q21
│   ├── 2-attacks.md          A01–A23
│   ├── 3-auth-data.md        D01–D09
│   ├── 4-performance.md      P01–P13
│   ├── 5-deploy-monitor.md   M01–M14
│   ├── 6-supply-chain.md     S01–S05
│   ├── 7-ai-features.md      I01–I05
│   ├── 8-privacy-legal.md    L01–L08
│   ├── 9-accounts-infra.md   X01–X07
│   ├── 10-mobile.md          MB01–MB04
│   ├── stack-notes.md        where common stacks hide these problems
│   └── standards-map.md      check IDs mapped to OWASP, MASVS, CWE and WCAG
├── scripts/                  optional helpers: headers, secrets, links
└── evals/                    test cases: an insecure shop, an AI support bot, a plan request, a static page
```

The demo apps in `evals/` are deliberately insecure, and their "keys" are fake. Don't deploy them.

To run the test cases with Claude Code, go to `skills/go-live-review` and run:

```bash
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash
```

## Limits

- An audit is only as deep as what Claude can see. With only a URL, backend rules can't be checked, and the report says so.
- This skill finds common, well-known problems. It doesn't replace a professional penetration test for apps that hold sensitive data or money.
- Privacy and legal findings are not legal advice.

## Contributing

Found a check that's missing, or a false alarm? Open an [issue](https://github.com/shachin-studio/go-live-review/issues/new/choose) or a pull request. [CONTRIBUTING.md](CONTRIBUTING.md) explains how checks are written.

Found a security problem in the skill itself? Please report it privately, as described in [SECURITY.md](SECURITY.md).

## Changelog

- **1.1.0:**
  - Renamed from Software Launch Audit.
  - Grew from 66 to 109 checks. New groups: supply chain, AI features, privacy & legal, accounts & infrastructure, and mobile.
  - Added a quick audit, a threat model in plan mode, OWASP mapping and helper scripts.
- **1.0.0:** First release.

## License

MIT. Use it, share it and adapt it freely.

---

## বাংলা

**Go-Live Review** হলো Claude-এর জন্য একটা ফ্রি স্কিল। যারা AI দিয়ে (ভাইব কোডিং করে) ওয়েবসাইট বা অ্যাপ বানান, তাদের জন্য এটা একজন অভিজ্ঞ সিনিয়র ইঞ্জিনিয়ার আর সিকিউরিটি রিভিউয়ারের মতো কাজ করে।

- **প্ল্যান মোড:** বানানো শুরুর আগে আপনার আইডিয়া থেকে একটা নকশা বানায়। এতে ছোট একটা ঝুঁকির তালিকাও থাকে: কী রক্ষা করতে হবে, কে আক্রমণ করতে পারে।
- **অডিট মোড:** বানানো শেষ হলে **১০৯টা পয়েন্টে** (১০টা ভাগে) যাচাই করে, আর বলে দেয় কোনটা আগে ঠিক করতে হবে।
- **কুইক অডিট:** সবচেয়ে জরুরি প্রায় ২০টা পয়েন্ট দ্রুত দেখে।

স্ট্যাটিক সাইট, ডাইনামিক সাইট, ওয়েব অ্যাপ, মোবাইল অ্যাপ, AI অ্যাপ, সব ধরনের সফটওয়্যারে চলে। পয়েন্টগুলো OWASP-এর মতো আন্তর্জাতিক মানের সাথে মেলানো।

### ১০টা ভাগ

1. কোয়ালিটি ও SEO
2. আক্রমণ থেকে সুরক্ষা
3. লগইন ও ডেটা
4. গতি ও কাঠামো
5. ডিপ্লয় ও মনিটরিং
6. সাপ্লাই চেইন (প্যাকেজ আর বাইরের স্ক্রিপ্ট)
7. AI ফিচার
8. প্রাইভেসি ও আইন
9. অ্যাকাউন্ট, ডোমেইন ও ইমেইল
10. মোবাইল অ্যাপ

### কীভাবে কাজ করে

1. প্রথমে প্রজেক্টটা চেনে: কী ধরনের সফটওয়্যার, আর এতে ফর্ম, লগইন, ডেটাবেস, পেমেন্ট, আপলোড, AI, নিজের ডোমেইন বা ইমেইল আছে কিনা।
2. ১০৯টার মধ্যে **শুধু প্রযোজ্য পয়েন্টগুলো** যাচাই করে।
3. প্রতিটা ফলের সাথে প্রমাণ দেয়।
   - যা দেখতে পারেনি, তাকে "যাচাই করা যায়নি" লেখে, কখনো আন্দাজে "ঠিক আছে" বলে না।
   - আপনার মুখের উত্তরকে "মালিকের কথা অনুযায়ী" লেখে।
4. সমস্যাগুলো তিন মাত্রায় সাজায়:
   - 🔴 জরুরি
   - 🟠 গুরুত্বপূর্ণ
   - 🟡 ভালো হয়
5. আপনি যেগুলো বেছে দেবেন, শুধু সেগুলোই ঠিক করে।

**যা কখনো করে না:**
- লাইভ সাইটে আক্রমণ করে পরীক্ষা
- কোনো গোপন key পুরোটা লেখা

আপনি যে ভাষায় প্রশ্ন করবেন, সেই ভাষায় উত্তর দেয়।

### বসানোর নিয়ম

**Claude chat-এ (claude.ai বা অ্যাপ):**
1. [`go-live-review.zip`](go-live-review.zip) ডাউনলোড করুন।
2. **Settings → Capabilities → Skills → Upload skill**-এ ZIP ফাইলটা দিন।
3. চ্যাটে লিখুন, যেমন "আমার সাইট লাইভ করার জন্য রেডি কিনা দেখো" বা "নতুন অ্যাপের প্ল্যান করে দাও"।

**Claude Code-এ:**
- **সবচেয়ে সহজ:** ওপরের দুইটা `/plugin` কমান্ড চালান।
- **অথবা:** `skills/go-live-review` ফোল্ডারটা `~/.claude/skills/`-এ কপি করুন।

এরপর প্রজেক্টে `/go-live-review` লিখুন, অথবা শুধু বলুন "লঞ্চের আগে এই প্রজেক্ট অডিট করো"।

### সীমাবদ্ধতা

- Claude যতটুকু দেখতে পায়, অডিট ততটুকুই গভীর হয়। শুধু লিংক দিলে ভেতরের কোড বা ডেটাবেস যাচাই করা যায় না।
- টাকা বা সংবেদনশীল ডেটা আছে এমন অ্যাপের ক্ষেত্রে এটা পেশাদার নিরাপত্তা পরীক্ষার (penetration test) বিকল্প না।
- প্রাইভেসি আর আইনের পরামর্শগুলো আইনি পরামর্শ না।
