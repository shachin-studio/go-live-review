# Group 3: Auth & data (D01–D09)

Who can see and do what. This is where vibe-coded apps most often fail badly: everything looks fine for the owner, but any logged-in user (or anyone at all) can read or change other people's data. Recommend managed auth (Supabase Auth, Clerk, Firebase Auth, Auth0, Cognito) over hand-rolled login whenever possible.

---

### D01 Every server endpoint checks auth
Applies: api, auth · Default: 🔴
Why: Hiding a button in the UI does nothing; attackers call the API directly. Each route, server action, function and webhook must decide on its own whether this caller is allowed.
Check (code): list every API route / server action / cloud function / RPC. For each: is the session verified on the server, and is the permission (role, ownership) checked before acting? Watch for routes added later, "internal" endpoints, GraphQL resolvers, and middleware matchers that miss paths.
Fix: a shared `requireUser()` / `requireRole()` guard called at the top of every handler; deny by default.

### D02 Admin area properly protected
Applies: admin · Default: 🔴
Why: "Nobody knows the URL" is not protection; `/admin` is the first thing anyone tries. Admin powers must be enforced server-side, and admin accounts are the highest-value target.
Check: admin pages and admin APIs verify an admin role on the server; the role lives in the database or auth provider (not in a client-editable field or localStorage); admin accounts use 2FA; admin pages are `noindex`. Optional extras: an SSO or IP-allowlist gate in front, a separate subdomain.
Fix: server-side role checks on every admin action, 2FA, and an extra gate for high-risk panels.

### D03 Object-level access (IDOR)
Applies: multiuser · Default: 🔴
Why: `/api/orders/105` → change to 106 → someone else's order. Insecure Direct Object Reference is the most common serious bug in multi-user apps.
Check (code): every read/update/delete by id also filters by owner/team (`WHERE id = $1 AND user_id = $session_user`) or checks ownership after loading. Sequential ids make it easier to exploit but random ids (UUIDs) are not a fix on their own.
Fix: scope every query to the current user/team; centralize it in data-access helpers.

### D04 Database-level isolation (RLS / security rules)
Applies: database, multiuser · Default: 🔴
Why: When the browser or app talks to the database directly (Supabase, Firebase), the database rules are the only thing standing between a user and the whole table. RLS off = anyone with the public key can read everything.
Check: Supabase: RLS enabled on every table in exposed schemas, with policies using `auth.uid()`; no `using (true)` on private data; the `service_role` key never in client code. Firebase: Firestore/Storage rules aren't `allow read, write: if true` or "test mode" with an expiry; rules check `request.auth.uid`. Other DBs: the app connects with a least-privilege user.
Fix: enable RLS and write per-table policies (select/insert/update/delete separately); test as two different users.

### D05 Sessions and tokens
Applies: auth · Default: 🟠
Why: Login hands out tokens. Access tokens travel with every request and should be short-lived (minutes) so a stolen one expires fast; refresh tokens are long-lived, used only to get new access tokens, stored safely, and revocable. Tokens in localStorage can be stolen by any XSS.
Check (code): session cookies are `HttpOnly`, `Secure`, `SameSite=Lax/Strict`; access token lifetime is short; refresh tokens rotate and are revoked on logout and password change; JWTs are verified with the right secret/algorithm (never `alg: none`, never decoded without verification); no tokens in URLs.
Fix: prefer the auth provider's defaults or httpOnly cookie sessions; enable refresh-token rotation; revoke on logout/password change.

### D06 Password reset and verification flows
Applies: auth · Default: 🟠
Why: The reset flow is a second login door. Long-lived or reusable links, or messages revealing which emails have accounts, are easy wins for attackers.
Check: reset links/codes expire (≤30–60 minutes) and work once; responses are the same whether or not the email exists ("If an account exists, we sent a link"); reset revokes other sessions; email verification required before sensitive actions; email change requires re-auth.
Fix: short single-use tokens, uniform responses, session revocation.

### D07 Private file storage
Applies: uploads, database · Default: 🔴 for personal or paid files, 🟡 for public media
Why: Public buckets with guessable paths leak invoices, IDs and private photos to anyone who finds or guesses the link.
Check: bucket policies (S3, Supabase Storage, Firebase Storage, R2) are private by default; private files are served via short-lived signed URLs after an ownership check; listing is disabled.
Fix: make buckets private, use signed URLs, keep truly public assets in a separate public bucket.

### D08 Audit log for admin and sensitive actions
Applies: admin, payments, multiuser · Default: 🟡 (🟠 for teams, money or regulated data)
Why: When something goes wrong you need to know who changed what and when — for debugging, for disputes, and to spot a compromised account.
Check: role changes, deletions, refunds, permission changes, exports and logins are recorded with actor, time, target and before/after; logs can't be edited by the actor. If content changes are committed to version control, that history can serve as the audit trail.
Fix: an append-only `audit_log` table or the provider's audit logs; never log secrets or full card data.

### D09 Social login and OAuth configuration
Applies: auth (when "Sign in with Google/GitHub/Apple" or any OAuth/OIDC is used) · Default: 🟠
Why: Small OAuth mistakes hand accounts to attackers: wildcard redirect URIs, missing `state`, trusting an email that the provider hasn't verified, or linking accounts by email automatically.
Check: redirect URIs are exact (no wildcards, no open redirects, see A20); `state` and PKCE are used; ID tokens are verified (signature, audience, expiry); accounts are linked only on a verified email; client secrets stay on the server; the requested scopes are the minimum needed.
Fix: use the auth provider's SDK defaults, register exact redirect URIs, require verified emails, and request minimal scopes.
