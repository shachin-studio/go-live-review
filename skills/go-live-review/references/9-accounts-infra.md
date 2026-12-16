# Group 9: Accounts, domain & infrastructure (X01–X07)

The real keys to a product are not in the code but in the accounts around it: code host, hosting, DNS and domain registrar, database, payment provider, email, AI keys, and the AI coding tools themselves. One taken-over account defeats every check in the code. Most of these can't be verified from code; ask the user short yes/no questions and mark the answers as "reported by owner", not ✅.

---

### X01 2FA on every critical account
Applies: always · Default: 🔴
Why: Password reuse and phishing are the most common way small products get hacked. With 2FA, a stolen password alone is useless.
Check (ask the user): 2FA (authenticator app or passkey, not SMS where avoidable) is on for the code host, hosting or cloud, domain registrar and DNS, database dashboard, payment provider, email (the account that can reset all the others), app store accounts and AI provider accounts; recovery codes are stored safely; no shared logins.
Fix: turn on 2FA everywhere, starting with email and the domain registrar; use a password manager; replace shared logins with individual accounts.

### X02 Least-privilege access and offboarding
Applies: always (any team, freelancer or agency access) · Default: 🟠
Why: Former freelancers with admin rights, everyone as "owner", and long-lived personal tokens are common paths in, and hard to trace afterwards.
Check (ask, and check code-host settings where visible): who has admin or owner roles on each service; whether access for people who left was removed; whether API tokens and deploy keys are scoped to one project and have an expiry; whether access is reviewed periodically.
Fix: give each person the lowest role that works, remove stale users and tokens, use per-project scoped tokens, and review access every quarter.

### X03 Domain protected and renewing
Applies: site, email (any custom domain) · Default: 🟠
Why: An expired domain or a hijacked registrar account means someone else controls your website and email, including password resets for every other account.
Check (ask): auto-renew on with a valid card; registrar lock (transfer lock) enabled; 2FA on the registrar (X01); WHOIS contact email is one you monitor; DNSSEC where the registrar supports it.
Fix: enable auto-renew and transfer lock, renew for several years, and keep registrar contact details current.

### X04 No dangling DNS records (subdomain takeover)
Applies: site (any custom domain) · Default: 🟠
Why: A DNS record pointing to a service you no longer use (an old hosting project, storage bucket or SaaS) can be claimed by someone else, who then serves content on your subdomain, steals cookies or phishes.
Check: list DNS records (from the DNS dashboard, or by looking up common subdomains); check each CNAME or A record still points to something you own; look for old `staging.`, `blog.` and `shop.` records.
Fix: delete records for services you stopped using, and remove DNS records before deleting the service they point to.

### X05 Email authentication: SPF, DKIM and DMARC
Applies: any custom domain, and always when the product sends email · Default: 🟠
Why: Without these records anyone can send email "from" your domain to phish your customers, and your real emails (receipts, password resets) land in spam. Gmail and Yahoo now require them for bulk senders.
Check: `TXT` records for SPF (`v=spf1 … -all` or `~all`, one record only), DKIM for each sending service, and DMARC (`_dmarc` with at least `p=none` plus a report address, moving to `quarantine` or `reject`); domains that never send email publish `v=spf1 -all` and a DMARC reject policy.
Fix: add the records your email providers give you, start DMARC at `p=none`, check the reports, then tighten it.

### X06 No exposed servers, ports or consoles
Applies: api, database, scale (anything beyond a managed static or serverless host) · Default: 🔴 if a database or admin console is open to the internet
Why: Databases (Postgres, MySQL, Mongo, Redis, Elasticsearch), admin panels, debug dashboards and SSH with passwords are scanned and attacked within minutes of going online.
Check: database ports aren't publicly reachable, or they need TLS and strong credentials with an IP allowlist; no default passwords; SSH uses keys, not passwords; the firewall allows only needed ports; cloud storage, snapshots and consoles aren't public; OS and runtime get security updates.
Fix: put databases on private networks, use firewalls or allowlists, use key-only SSH, turn on automatic security updates, or move to managed services.

### X07 AI coding tools set up safely
Applies: always (when the project was or is built with AI coding agents) · Default: 🟠 (🔴 if an agent has unrestricted access to production)
Why: AI agents run commands, read files and connect to services (MCP servers, plugins). Text in a repo, issue or web page can steer them (prompt injection), and auto-approve modes can turn one bad suggestion into a deleted database or a leaked key.
Check (ask, and check repo config): agents don't have production database credentials or deploy keys in their environment; destructive commands need approval; installed MCP servers, plugins and extensions come from trusted sources and have minimal scopes; secrets were never pasted into AI chats (rotate if they were); agent rule files (`CLAUDE.md`, `.cursorrules`, `AGENTS.md`) contain no secrets.
Fix: give agents development or staging credentials only, keep approval on for destructive actions, remove unused MCP servers and plugins, and rotate any secret that has been shared in a chat.
