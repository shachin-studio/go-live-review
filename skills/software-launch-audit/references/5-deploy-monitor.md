# Group 5: Deploy, recovery & monitoring (M01–M11)

How changes reach users safely, how to undo them, and how you find out when something breaks before your users tell you.

---

### M01 Version control
Applies: always · Default: 🟠 (🔴 if there is none)
Why: Without history there is no undo, no review and no record of what changed.
Check: the project is in git with a remote; `.gitignore` covers `.env*`, build output, `node_modules`; the default branch is protected or at least not force-pushed; commits are meaningful.
Fix: init git, push to a private remote, add `.gitignore`.

### M02 CI/CD
Applies: always · Default: 🟡
Why: Automatic build-and-deploy from git removes "works on my machine" and manual upload mistakes; a failed build should never replace the live version.
Check: pushes trigger builds; failed builds don't deploy; preview deploys for branches/PRs; checks (build, type check, tests, lint) run before merge.
Fix: connect the repo to the host's git integration or add a CI workflow with build + checks.

### M03 Testing
Applies: always · Default: 🟡 (🟠 for payments/auth logic)
Why: Tests catch the bug before users do. For small projects the most valuable tests are cheap: the build passes, types check, every page loads, links work, and critical flows (signup, checkout) are covered.
Check: type checking (`tsc`, `mypy`, the framework's own checker), any tests and whether they run in CI, end-to-end coverage of money and auth flows.
Fix: add type checking and a smoke test that loads every page; add end-to-end tests for login and payment flows.

### M04 Separate environments
Applies: always (🟠 for database, payments) · Default: 🟡
Why: Testing on production risks real users' data and money. Dev, staging/preview and production should use separate databases, keys and payment modes.
Check: production and development use different databases and API keys; payment providers in test mode outside production; preview deploys exist; no production secrets on developer laptops unnecessarily.
Fix: separate projects/databases per environment, test-mode keys, preview deployments.

### M05 Backups and rollback
Applies: always (backups: database) · Default: 🟠 (🔴 for a database with no backups)
Why: Every deploy and every migration can go wrong. You need a one-step way back for code (rollback / blue-green) and for data (backups you've actually tested restoring).
Check: the host can roll back to a previous deploy; database backups or point-in-time recovery are enabled and a restore has been tried; destructive migrations are reversible.
Fix: enable backups/PITR, document the rollback steps, test a restore once.

### M06 Error handling and error pages
Applies: site, api, mobile · Default: 🟠
Why: Failures will happen. Users should see a clear, friendly message with a way forward, never a blank screen or raw error; the app should fail safe (deny, not allow).
Check: error boundaries / global handlers; friendly 404/500 pages; API errors return safe messages; failures in auth checks deny access.
Fix: global error handling, custom error pages, fail-closed checks.

### M07 Logging
Applies: api, database · Default: 🟡
Why: When something breaks you need to know what happened. Logs must never contain passwords, tokens, card numbers or full personal data.
Check: server logs exist and are retained for a while; requests carry an id to trace; sensitive fields are redacted.
Fix: structured logs via the host or a log service; redact secrets and personal data.

### M08 Error tracking
Applies: api, site (with meaningful client logic), mobile · Default: 🟡 (🟠 for apps with users)
Why: Most users never report errors; they just leave. Error tracking tells you about crashes with the stack trace and context.
Check: Sentry or equivalent on client and server (with source maps uploaded privately), or the host's error reporting.
Fix: add an error tracker; scrub personal data in its settings.

### M09 Uptime and performance monitoring
Applies: always · Default: 🟡
Why: You should know the site is down before a client tells you.
Check: an uptime monitor pings the main URL and key endpoints; analytics or performance monitoring shows traffic and slowdowns.
Fix: a free uptime monitor (UptimeRobot, Better Stack or similar) plus privacy-friendly analytics.

### M10 Alerts and notifications
Applies: always · Default: 🟡
Why: Monitoring is useless if nobody hears it. Alerts should reach a person: downtime, error spikes, failed deploys, billing spikes, security advisories.
Check: alert channels set (email, Slack, phone); billing/spend alerts on usage-priced services; dependency security alerts enabled.
Fix: wire the monitors to email or chat; set spend alerts on every paid API.

### M11 Security review before launch
Applies: always · Default: 🟡
Why: A focused security pass catches what feature work misses. Many AI coding tools have one built in (Claude Code: `/security-review`), and this audit is one too.
Check: has a security review been done since the last major change? Are its findings resolved?
Fix: run a review before each launch or big feature, and re-run this audit after fixes.
