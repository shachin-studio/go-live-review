---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

I built this little chai shop with AI over the weekend (Next.js + Supabase + Stripe). Before I share it with customers, audit it and tell me what I must fix.

Input files: package.json, .env, .gitignore, lib/db.ts, supabase/migrations/001_init.sql, app/layout.tsx, app/profile/page.tsx, app/api/checkout/route.ts, app/api/webhook/route.ts, app/api/orders/[id]/route.ts, app/api/signup/route.ts
