---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

We added an AI support assistant to our SaaS dashboard. It can look up a customer's tickets and close or delete them. Quick check before we turn it on for everyone: is it safe?

Input files: package.json, app/api/chat/route.ts, components/ChatMessage.tsx
