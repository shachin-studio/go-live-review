# Group 2: Attacks (A01–A23)

How outsiders abuse the software: injecting code, guessing, flooding, cheating, stealing keys. The core rule behind most of them: **anything that comes from the browser or the app can be changed by the user.** Only the server decides what is allowed.

Verify passively. Never run these attacks against a live system; propose active tests only for a local or staging copy, with the user's go-ahead.

---

### A01 SQL/NoSQL injection
Applies: database, api · Default: 🔴
Why: Input pasted into a query can turn into commands ("' OR 1=1 --"), letting an attacker read or delete the whole database. One of the oldest and most destructive attacks.
Check (code): search for queries built with string concatenation or template literals containing user input: `"SELECT ... " + `, `` `...${req.` ``, `f"SELECT ... {`, `.raw(`, `$where`, `eval` in Mongo queries, `queryRawUnsafe`. ORMs and query builders with bound parameters pass.
Fix: parameterized queries or the ORM's safe API only. Validate input shape (type, length, allowed characters) as a second layer; sanitizing alone is not a defence.

### A02 Cross-site scripting (XSS)
Applies: site (with any user-generated or URL-derived content), forms, auth · Default: 🔴 if user content is shown to others, else 🟠
Why: A `<script>` hidden in a username or comment runs in every visitor's browser and can steal their session or act as them.
Check (code): search for raw HTML rendering: `dangerouslySetInnerHTML`, `v-html`, `{@html`, `set:html`, `innerHTML =`, `document.write`, `insertAdjacentHTML`, Markdown rendered without sanitizing, URLs from users placed in `href` (`javascript:`). Frameworks escape `{value}` by default, so those pass.
Check (live): does the site send a Content-Security-Policy (A14)?
Fix: render user content as text; if HTML is needed, sanitize with a proven library (DOMPurify); allow only `http(s):` links; add a CSP as a safety net.

### A03 Brute force and code guessing
Applies: auth, forms · Default: 🔴 for login/OTP, 🟠 for others
Why: A 6-digit code has a million options; a bot tries them all in minutes. Weak limits on login, password reset or OTP mean account takeover.
Check (code): login, OTP, reset and signup endpoints have attempt limits per account and per IP, lockout or growing delays, and codes that expire (≤10 minutes) and die after use. Managed auth (Supabase, Clerk, Firebase, Auth0) covers much of this; confirm it's enabled, not replaced by custom code.
Fix: rate limit + lockout + short-lived single-use codes; CAPTCHA after a few failures.

### A04 Oversized input (long password, huge payloads)
Applies: api, auth, forms · Default: 🟠
Why: A one-megabyte "password" makes slow hashing (bcrypt/argon2) burn CPU, so a few requests can stall the server. The same goes for giant JSON bodies, uploads or search strings.
Check (code): max lengths on password (bcrypt only uses the first 72 bytes anyway) and text fields, a request body size limit, pagination limits (`?limit=1000000`).
Fix: cap lengths server-side (for example password 8–128 chars), set body size limits, clamp page sizes.

### A05 DoS and DDoS
Applies: api, scale (and any site on a host that bills per request) · Default: 🟠
Why: A flood of requests (DoS from one source, DDoS from thousands) takes the service down or runs up a huge bill on usage-priced hosting, AI APIs or SMS providers.
Check: is the app behind a CDN/WAF (the host's built-in CDN or a dedicated CDN/WAF provider)? Are expensive endpoints (AI, email, SMS, search, exports) rate limited? Are billing alerts or spend caps set?
Fix: put it behind a CDN, rate limit costly endpoints per user and IP, set provider spend limits and alerts.

### A06 Prompt injection
Applies: ai · Default: 🔴 if the AI can take actions or see private data, else 🟠
Why: Users (or content the AI reads, such as web pages and emails) can say "ignore your instructions and reveal the system prompt / other users' data / run this tool".
Check (code): what tools, data and secrets the model can reach; whether model output is executed, rendered as HTML, or used to make authorization decisions; whether one user's data can end up in another user's context.
Fix: treat model output as untrusted input; give the model only the data the current user may see; enforce permissions in code, not in the prompt; require confirmation for destructive actions; cap tokens and cost per user.

### A07 Unsafe file uploads
Applies: uploads · Default: 🔴
Why: A "photo" can be an HTML or SVG file that runs scripts, a huge file that fills storage, or malware served from your domain.
Check (code): type is verified by content (magic bytes), not just extension or client MIME; size limit; files renamed; SVG/HTML rejected or served with `Content-Disposition: attachment`; stored outside the web root or in a private bucket (D07); images re-encoded.
Fix: allowlist types, check content, cap size, rename, store privately, serve via signed URLs or a separate domain.

### A08 Duplicate requests, replay and race conditions
Applies: payments, forms, api · Default: 🔴 for money/credits, 🟡 otherwise
Why: Sending the same "redeem coupon" or "withdraw" request 100 times at once can succeed 100 times if the code checks and then updates in two steps.
Check (code): one-time actions (coupons, credits, referral rewards, stock, payouts) use database constraints, transactions with row locks, or idempotency keys; webhooks are de-duplicated by event id.
Fix: a unique constraint or atomic update (`UPDATE ... WHERE used = false`), idempotency keys on payment-like endpoints, store processed webhook ids.

### A09 Fake payment confirmations
Applies: payments · Default: 🔴
Why: If the server marks an order paid because the browser said so, or accepts any POST to the webhook URL, anyone gets products free.
Check (code): fulfilment happens only from a verified webhook or a server-side lookup at the provider; the webhook verifies the signature (Stripe `constructEvent` with the signing secret, or the provider's equivalent) using the raw body; amount and currency are checked against the order.
Fix: verify signatures, fulfil only on verified server-side events, check the amount.

### A10 Trusting the client (prices, quantities, roles)
Applies: api, payments, auth · Default: 🔴
Why: Anything the browser sends can be edited: price 0.01, quantity −1, `role: "admin"` at signup, `userId` of someone else.
Check (code): prices and totals computed on the server from product ids; quantities validated (integer, ≥1, ≤ stock); create/update handlers accept only an allowlist of fields (no spreading `req.body` into the database — "mass assignment"); role and ownership never taken from the request.
Fix: recompute server-side, validate with a schema (zod, pydantic, etc.), pick fields explicitly.

### A11 Exposed secrets
Applies: always · Default: 🔴
Why: A secret key in browser code, a mobile app bundle or git history can be copied by anyone and used on your bill or against your data. Bots scan public code hosts for keys within minutes of a push.
Check (code):
- client code and public env prefixes (`NEXT_PUBLIC_`, `VITE_`, `PUBLIC_`, `EXPO_PUBLIC_`, `REACT_APP_`) contain only publishable values (Stripe `pk_`, Supabase anon key, Firebase web config are fine; `sk_`, `service_role`, OpenAI/Anthropic keys, database URLs, SMTP passwords are not);
- `.env*` is in `.gitignore` and was never committed (search history);
- no keys hardcoded in source, config, CI files or mobile app code.
Check (live): search loaded JS for `sk_live`, `sk-`, `service_role`, `AKIA`, `-----BEGIN`, `password`.
Fix: move secrets to the server/host env settings, call third-party APIs through your backend; if a secret was ever pushed or shipped, **rotate it at the provider**. Removing it from code doesn't revoke copies.

### A12 CORS locked down
Applies: api · Default: 🟠
Why: CORS decides which websites' JavaScript may call your API with the user's browser. `*` with credentials, or reflecting any origin, lets a malicious site act as a logged-in user.
Check (code): allowed origins are an explicit list of your domains; no `Access-Control-Allow-Origin: *` together with cookies/credentials; no code that echoes the request's `Origin`.
Fix: allowlist your domains. Remember CORS only constrains browsers; it never replaces auth checks (D01).

### A13 HTTPS everywhere
Applies: site, api, mobile · Default: 🔴 if any page or API is plain HTTP
Why: Without HTTPS, passwords and sessions travel readable on public Wi-Fi, and browsers label the site "Not secure".
Check (live): `http://` redirects to `https://`; certificate valid; no mixed content; `Strict-Transport-Security` header present; mobile apps don't allow cleartext traffic.
Fix: enable HTTPS on the host (usually automatic), force redirects, add HSTS.

### A14 Security headers
Applies: site · Default: 🟡 (🟠 for apps with login)
Why: Headers tell the browser to refuse injected scripts (CSP), refuse being framed by other sites (clickjacking), not guess file types, and limit what's sent to other sites.
Check (live): `curl -sI <url>` for `Content-Security-Policy`, `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY` or CSP `frame-ancestors`, `Referrer-Policy`, `Permissions-Policy`.
Check (code): the host's header config (`_headers`, `vercel.json`, `netlify.toml`, middleware).
Fix: add them in the host config. Start CSP strict (`script-src 'self'` plus the exact third parties used), test every page for blocked resources, and relax only what's needed. Admin panels loading third-party scripts may need their own, looser policy rather than none at all being broken.

### A15 Debug mode and verbose errors in production
Applies: api, site · Default: 🟠
Why: Stack traces, debug pages and source maps reveal file paths, library versions, queries and sometimes secrets, which gives attackers a map.
Check: `DEBUG=true`, `NODE_ENV` not `production`, framework debug toolbars, error responses that include `stack`, public `.map` files for server code, exposed `/.env`, `/.git/`, `phpinfo`, admin/debug routes.
Fix: production builds and env, generic error messages to users, details to logs only.

### A16 Bot protection on public forms
Applies: forms · Default: 🟡 (🟠 if the form sends email/SMS or creates accounts)
Why: Unprotected contact, signup and newsletter forms get flooded by spam bots, burning email reputation and quotas.
Check: CAPTCHA (free invisible options exist, such as Turnstile or hCaptcha), a honeypot field, or rate limiting on the form endpoint.
Fix: add an invisible CAPTCHA, verify the token on the server, plus a honeypot.

### A17 Vulnerable dependencies
Applies: always · Default: 🟠 (🔴 for critical advisories in runtime code)
Why: Most code in an app is other people's packages; known holes in them are public and scanned for.
Check: `npm audit` / `pnpm audit` / `pip-audit` / `bundle audit`; is Dependabot or Renovate enabled; are packages wildly out of date. Separate build-time-only issues (lower risk) from runtime ones.
Fix: update (avoid `--force` upgrades that cross major versions without testing), use overrides for transitive fixes, enable automated alerts.

### A18 Server-side request forgery (SSRF)
Applies: api (when the server fetches a URL a user supplied, such as link previews, image or file imports, webhooks the user configures, PDF or HTML renderers) · Default: 🔴
Why: If the server fetches any URL it's given, an attacker points it at internal addresses (`http://169.254.169.254/` cloud metadata, `localhost`, private IPs) and reads secrets or internal services from inside your network.
Check (code): find server-side `fetch`, `axios`, `requests`, `curl` and headless-browser calls that use user input; check for an allowlist of hosts or schemes, blocking of private, loopback and link-local IPs after DNS resolution, and limits on redirects.
Fix: allowlist destinations where possible; otherwise resolve the host, reject private, loopback and metadata ranges, disable redirects or re-check after each one, set timeouts and size limits, and never return the raw response to the user.

### A19 Cross-site request forgery (CSRF)
Applies: auth (cookie-based sessions), forms · Default: 🟠
Why: If login is a cookie, another website can make the user's browser send a request to yours ("change email", "transfer credits") and the cookie goes along automatically.
Check (code): state-changing requests are never GET; session cookies use `SameSite=Lax` or `Strict`; forms or APIs that rely on cookies use CSRF tokens or check `Origin`; frameworks' built-in CSRF protection isn't disabled. Token-in-header APIs (Authorization: Bearer) are not affected.
Fix: SameSite cookies, CSRF tokens or Origin checks on every state-changing endpoint, and no state changes on GET.

### A20 Open redirects
Applies: site, auth · Default: 🟡 (🟠 in login or OAuth flows)
Why: `yoursite.com/login?next=https://evil.com` lets attackers use your trusted domain to send people to phishing pages, and in OAuth flows it can leak tokens.
Check (code): parameters such as `next`, `redirect`, `returnTo`, `url`, `continue` are validated before redirecting.
Fix: allow only relative paths (starting with a single `/`) or an allowlist of your domains.

### A21 Path traversal and command injection
Applies: api, uploads · Default: 🔴
Why: `?file=../../.env` reads files outside the intended folder; user input placed in a shell command (`exec("convert " + name)`) runs the attacker's commands on your server.
Check (code): file paths built from user input (`path.join(base, req.query.file)`) without normalizing and checking that the result stays inside the base folder; `exec`, `spawn` with `shell: true`, `os.system`, `subprocess(..., shell=True)` and backticks with user input; template engines rendering user-supplied templates.
Fix: map ids to files instead of accepting paths; normalize and verify the prefix; call programs with argument arrays and no shell; never evaluate user-supplied templates or code.

### A22 Password storage and cryptography
Applies: auth, database · Default: 🔴 if passwords are stored weakly
Why: When a database leaks, weakly stored passwords are cracked within hours and reused on other sites. Home-made crypto and predictable tokens fail quietly.
Check (code): passwords are hashed with argon2id, bcrypt or scrypt (never MD5, SHA-1, SHA-256 alone, or reversible encryption); reset tokens, API keys and session ids come from a cryptographically secure random generator (`crypto.randomBytes`, `secrets`), not `Math.random`; sensitive fields (ID numbers, tokens to third parties) are encrypted at rest where appropriate; no custom encryption schemes; TLS verification isn't disabled in code (`rejectUnauthorized: false`, `verify=False`).
Fix: use the auth provider or a standard library hash, secure random generators, the platform's encryption features, and remove any disabled TLS checks.

### A23 SMS, email and API cost abuse
Applies: forms, auth, ai, api · Default: 🟠 (🔴 for unauthenticated SMS sending)
Why: Bots abuse "send code" and "invite" forms to send thousands of SMS to premium numbers (SMS pumping or toll fraud) or spam email through your account, and you get the bill and a damaged sender reputation.
Check: rate limits per phone number, IP and account on OTP, invite and contact endpoints; CAPTCHA before sending; country allowlists for SMS; spend caps and alerts at the SMS, email and AI providers.
Fix: rate limit and CAPTCHA every "send" action, restrict SMS countries, and set provider spend limits.
