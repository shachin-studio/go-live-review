# Group 4: Performance & architecture (P01–P13)

Speed, cost and how the pieces fit. Match the bar to the project: a small brochure site needs a fast CDN and light pages, not load balancers. Flag over-engineering too — needless servers, databases or microservices are cost and attack surface.

---

### P01 Hosting fits the project
Applies: always · Default: 🟡
Why: The wrong host means needless cost, slowness or a single fragile server. Static sites belong on static/CDN hosts; apps on managed platforms unless there's a reason not to.
Check: what runs where; is there a server that could be static; free-tier limits the project will hit; region close to users and data.
Fix: move static parts to a static/CDN host; pick regions near users and the database.

### P02 CDN in front
Applies: site, api · Default: 🟡
Why: A CDN serves copies from cities near each visitor (faster) and absorbs traffic spikes and basic attacks.
Check (live): response headers show a CDN (`cf-ray`, `x-vercel-cache`, `x-nf-request-id`, `x-amz-cf-id`, `via`); static assets served from it.
Fix: use the host's CDN or put a CDN in front.

### P03 Caching
Applies: site, api · Default: 🟡
Why: Not re-sending or re-computing the same thing makes pages fast and bills small.
Check (live): fingerprinted assets (`/assets/app.3f9a.js`) have `Cache-Control: public, max-age=31536000, immutable`; HTML is short-lived or revalidated; API responses that are the same for everyone are cached; nothing private is cached publicly (`Cache-Control: private` on user data).
Fix: long cache for hashed assets, short/revalidating for HTML, `private`/`no-store` for personal responses, server or CDN cache for expensive shared queries.

### P04 Database call count (N+1)
Applies: database · Default: 🟠
Why: Fetching a list and then one query per item turns 1 query into 100+, making pages slow and costly as data grows.
Check (code): queries inside loops / `.map(async …)`, ORM lazy-loading in lists, the same query repeated per request.
Fix: joins/`include`, batch `WHERE id IN (...)`, select only needed columns, paginate.

### P05 Indexes
Applies: database · Default: 🟠 (once tables pass a few thousand rows)
Why: Without an index, every lookup scans the whole table; with one, it's near instant. Too many indexes slow writes.
Check: columns used in `WHERE`, `JOIN`, `ORDER BY` and foreign keys (especially `user_id`, `created_at`, slugs, emails) have indexes; RLS policy columns are indexed; no unique fields without unique indexes.
Fix: add indexes for the real query patterns, not every column.

### P06 Latency and Core Web Vitals
Applies: site, api, mobile · Default: 🟡 (🟠 if clearly slow)
Why: Slow pages lose visitors and rank lower. Rough targets: LCP < 2.5 s, INP < 200 ms, CLS < 0.1 on a mid-range phone; typical API responses < 300 ms.
Check: Lighthouse/PageSpeed if available; otherwise page weight (JS, CSS, images, fonts), render-blocking scripts, third-party script count, server response time; app startup time on mobile.
Fix: cut JS, defer third parties, self-host and subset fonts, optimize images (Q13), move slow work off the request path.

### P07 Load balancing
Applies: scale · Default: 🟡
Why: Spreading traffic across several instances keeps the app up when one dies or traffic spikes. Managed/serverless platforms do this for you.
Check: is there one hand-managed server with no failover? Health checks configured?
Fix: prefer managed/serverless; otherwise at least two instances behind a load balancer with health checks.

### P08 Scaling and limits
Applies: scale · Default: 🟡
Why: Growth should cost more money, not cause outages. Hidden ceilings: DB connection limits (serverless + Postgres), free-tier quotas, single-region bottlenecks, unbounded queues.
Check: connection pooling for serverless DB access; known plan limits; background jobs for slow work; what breaks at 10× traffic.
Fix: pooling (pgBouncer/Supavisor/Prisma Accelerate), queues for slow tasks, plan upgrades before limits, spend alerts.

### P09 Data model and database design
Applies: database · Default: 🟠
Why: The data model is the hardest thing to change later. Missing ownership columns, no constraints, or everything in one JSON blob cause security and data bugs forever.
Check: every user-owned table has an owner column; foreign keys and NOT NULL/unique constraints exist; money stored as integer minor units or decimal (not float); timestamps in UTC; migrations tracked in code; backups enabled (see M05).
Fix: add constraints and ownership columns now; use migrations.

### P10 Backend and system architecture
Applies: api, scale · Default: 🟡
Why: Clear boundaries (UI → API → data, with secrets and rules on the server) make the app safer and easier to change. Over-split systems (microservices for a solo project) multiply failure points.
Check: business rules live on the server, not only in the client; one source of truth per piece of data; third-party calls with secrets go through the backend; no needless moving parts.
Fix: move rules server-side, simplify, document the architecture in a short diagram or README section.

### P11 API design
Applies: api · Default: 🟡
Why: Predictable APIs are easier to secure and use: consistent errors, validation and pagination.
Check: request validation on every endpoint; consistent status codes and error shape; pagination on lists; versioning if mobile apps depend on it (old app versions stay in the wild); no over-fetching of private fields in responses.
Fix: schema validation, a standard error format, paginate, return only needed fields.

### P12 Storage for files and media
Applies: uploads, site · Default: 🟡
Why: Large files in the repo or the database bloat builds and backups; object storage plus a CDN is cheaper and faster.
Check: big media in git, base64 files in the DB, no lifecycle/cleanup for temp files.
Fix: object storage (R2, S3, Supabase Storage) behind a CDN; keep the repo lean.

### P13 Front end weight
Applies: site, mobile · Default: 🟡
Why: Every kilobyte of JavaScript must be downloaded, parsed and run on the visitor's phone. Heavy bundles and many third-party scripts are the usual reason a site feels slow even on good connections. (Accessibility is Q21.)
Check: total JS shipped per page (aim for under ~200 KB compressed on content sites); large libraries used for small jobs; duplicate libraries; third-party tags (chat widgets, trackers) loaded on every page; unused CSS; app bundle size and startup time on mobile.
Fix: remove or replace heavy dependencies, split code per route, load third parties late or on interaction, purge unused CSS.
