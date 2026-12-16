# Software Launch Audit

A free skill for Claude that acts as the senior engineer most solo builders and vibe coders never had.

- **Plan mode:** before you build, it turns your idea into a blueprint, so security, data safety, speed and polish are built in from day one.
- **Audit mode:** after you build, it checks your project against **66 checks in 5 groups** and tells you exactly what to fix first.

It works for any kind of software: static sites, dynamic sites, web apps and SaaS, mobile apps and APIs.

[বাংলায় পড়ুন ↓](#বাংলা)

## What it checks

| Group | Checks | Examples |
|---|---|---|
| 1. Quality & SEO | 17 | mobile layout, broken links and buttons, titles and descriptions, share previews, 404 page, placeholder text |
| 2. Attacks | 17 | SQL injection, XSS, brute force, exposed API keys, fake payments, prompt injection, file uploads, security headers |
| 3. Auth & data | 8 | auth on every API route, IDOR, row-level security, admin protection, tokens, password reset |
| 4. Performance & architecture | 13 | CDN, caching, N+1 queries, indexes, Core Web Vitals, data model |
| 5. Deploy & monitoring | 11 | CI/CD, testing, environments, backups and rollback, error tracking, uptime alerts |

It only runs the checks that apply. A one-page site isn't told to add load balancers; an app with logins and payments gets every check that matters.

## How it works

1. **Profiles the project.** It works out the type of software and whether it has forms, logins, a database, payments, uploads or AI.
2. **Runs only the checks that apply,** reading code, config, git history and the live site, depending on what it can access.
3. **Proves every verdict.** Each result cites a `file:line`, a command output or a URL. Anything it can't see is marked "not verified", never "pass".
4. **Ranks the fixes.**
   - 🔴 Critical: you can be hacked, leak data or lose money.
   - 🟠 High: a real risk, or clearly broken for users.
   - 🟡 Medium: polish, performance or resilience.
5. **Fixes only what you pick.** It doesn't change anything during the audit.

### Safety rules it follows

- It never attacks your live site. Checks there are passive only, such as reading headers and following links.
- It never prints a full secret it finds. It shows the first 4 characters and where the secret is, then tells you to rotate it.
- It replies in the language you write in.

Stack notes cover the places common tools hide these problems: Supabase, Firebase, Next.js, Vite SPAs, static site generators, Expo/React Native/Flutter, Stripe and other payment providers, popular hosts, WordPress, Shopify and Webflow.

## Install

### Claude apps (claude.ai, desktop, mobile)

1. Download [`software-launch-audit.zip`](software-launch-audit.zip).
2. Go to **Settings → Capabilities → Skills → Upload skill** and choose the zip. Turn on code execution if your plan asks for it.
3. In any chat, ask something like:
   - "Audit my site: https://…"
   - "Here's my project zip, audit it"
   - "I want to build a booking app, plan it with me"

### Claude Code

**Option A: install as a plugin.** Run these two commands inside Claude Code:

```
/plugin marketplace add shachin-studio/software-launch-audit
```

```
/plugin install software-launch-audit@software-launch-audit
```

**Option B: copy the skill folder.**

On macOS or Linux:

```bash
git clone https://github.com/shachin-studio/software-launch-audit /tmp/sla
```

```bash
mkdir -p ~/.claude/skills && cp -r /tmp/sla/skills/software-launch-audit ~/.claude/skills/
```

On Windows, download the zip and extract it into `%USERPROFILE%\.claude\skills\`, so that the file ends up at `.claude\skills\software-launch-audit\SKILL.md`.

To use the skill for one project only (and share it with your team through git), put the folder in that project's `.claude/skills/` instead.

Then start Claude Code in your project and type `/software-launch-audit`, or just say "audit this project".

## Repository layout

```
skills/software-launch-audit/
├── SKILL.md                 workflow: plan mode, audit mode, report format, safety rules
├── references/
│   ├── 1-quality-seo.md     Q01–Q17
│   ├── 2-attacks.md         A01–A17
│   ├── 3-auth-data.md       D01–D08
│   ├── 4-performance.md     P01–P13
│   ├── 5-deploy-monitor.md  M01–M11
│   └── stack-notes.md       where common stacks hide these problems
└── evals/                   test cases (a deliberately insecure demo app, a plan request, a static page)
```

The demo app in `evals/` is intentionally insecure, and its "keys" are fake. Don't deploy it.

To run the test cases with Claude Code, go to `skills/software-launch-audit` and run:

```bash
claude plugin eval . --scaffold --allow-tools Write,Edit,Bash
```

## Limits

- An audit is only as deep as what Claude can see. With only a URL, backend rules can't be checked, and the report says so.
- This skill helps you find common, well-known problems. It doesn't replace a professional penetration test for apps that hold sensitive data or money.

## Contributing

Found a check that's missing, or a false alarm? Open an issue or a pull request. Each check lists:

- **Applies:** when the check is relevant
- **Why:** why it matters
- **Check:** how to verify it
- **Fix:** how to fix it
- **Severity:** its default severity

## License

MIT. Use it, share it and adapt it freely.

---

## বাংলা

**Software Launch Audit** হলো Claude-এর জন্য একটা ফ্রি স্কিল। যারা AI দিয়ে (ভাইব কোডিং করে) ওয়েবসাইট বা অ্যাপ বানান, তাদের জন্য এটা একজন অভিজ্ঞ সিনিয়র ডেভেলপারের মতো কাজ করে।

- **প্ল্যান মোড:** বানানো শুরুর আগে আপনার আইডিয়া থেকে একটা নকশা বানায়। এতে নিরাপত্তা, ডেটার সুরক্ষা, গতি আর পেশাদার চেহারা শুরু থেকেই ঠিক থাকে।
- **অডিট মোড:** বানানো শেষ হলে **৬৬টা পয়েন্টে** (৫টা ভাগে) যাচাই করে, আর বলে দেয় কোনটা আগে ঠিক করতে হবে।

স্ট্যাটিক সাইট, ডাইনামিক সাইট, ওয়েব অ্যাপ, মোবাইল অ্যাপ, সব ধরনের সফটওয়্যারে চলে।

### কীভাবে কাজ করে

1. প্রথমে প্রজেক্টটা চেনে: কী ধরনের সফটওয়্যার, আর এতে ফর্ম, লগইন, ডেটাবেস, পেমেন্ট, আপলোড বা AI আছে কিনা।
2. ৬৬টার মধ্যে **শুধু প্রযোজ্য পয়েন্টগুলো** যাচাই করে।
3. প্রতিটা ফলের সাথে প্রমাণ দেয়। যা দেখতে পারেনি, তাকে "যাচাই করা যায়নি" লেখে, কখনো আন্দাজে "ঠিক আছে" বলে না।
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
1. [`software-launch-audit.zip`](software-launch-audit.zip) ডাউনলোড করুন।
2. **Settings → Capabilities → Skills → Upload skill**-এ ZIP ফাইলটা দিন।
3. চ্যাটে লিখুন, যেমন "আমার সাইটটা অডিট করো" বা "নতুন অ্যাপের প্ল্যান করে দাও"।

**Claude Code-এ:**
- **সবচেয়ে সহজ:** ওপরের দুইটা `/plugin` কমান্ড চালান।
- **অথবা:** `skills/software-launch-audit` ফোল্ডারটা `~/.claude/skills/`-এ কপি করুন।

এরপর প্রজেক্টে `/software-launch-audit` লিখুন, অথবা শুধু বলুন "এই প্রজেক্ট অডিট করো"।

### সীমাবদ্ধতা

- Claude যতটুকু দেখতে পায়, অডিট ততটুকুই গভীর হয়। শুধু লিংক দিলে ভেতরের কোড বা ডেটাবেস যাচাই করা যায় না।
- টাকা বা সংবেদনশীল ডেটা আছে এমন অ্যাপের ক্ষেত্রে এটা পেশাদার নিরাপত্তা পরীক্ষার (penetration test) বিকল্প না।
