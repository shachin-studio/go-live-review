# Group 6: Supply chain (S01–S05)

Most of an app is other people's code: packages, CDN scripts, build tools, CI actions. OWASP's 2025 Top 10 moved software supply chain failures to #3. AI coding tools add a new risk: they sometimes suggest packages that don't exist, and attackers register those names ("slopsquatting"). Known-vulnerability scanning is A17; this group covers trust in what you install and run.

---

### S01 Lockfile committed and versions pinned
Applies: always (when the project installs packages) · Default: 🟠
Why: Without a lockfile, every install can pull newer versions, including a compromised release published an hour ago. Builds stop being reproducible.
Check: a lockfile (`package-lock.json`, `pnpm-lock.yaml`, `yarn.lock`, `poetry.lock`, `uv.lock`, `Pipfile.lock`, `Cargo.lock`, `go.sum`) is committed and used in CI (`npm ci`, not `npm install`); Docker base images use a fixed tag or digest, not `latest`.
Fix: commit the lockfile, install with the frozen or `ci` command, pin image tags.

### S02 Every package is real and trustworthy
Applies: always (when the project installs packages) · Default: 🔴 if a package looks fake or typosquatted, else 🟡
Why: AI assistants invent plausible package names; attackers publish malware under those names and under typos of popular ones (`reqeusts`, `lodahs`). One bad install can steal every secret on the machine and in CI.
Check: for each direct dependency, especially ones added recently or by an AI: does it exist on the official registry; is it the well-known package (publisher, weekly downloads, repository link, age); is it spelled exactly like the real one; is it actually used in the code? Flag tiny, brand-new or unmaintained packages doing sensitive jobs (auth, crypto, payments).
Fix: remove unused and doubtful packages, replace them with well-known ones or the standard library, and check names on the registry before installing anything an AI suggests.

### S03 Third-party scripts are pinned and verified
Applies: site · Default: 🟠 (🔴 on pages with login, payments or admin power)
Why: A `<script src="https://cdn…/lib@latest">` or an unpinned major version (`@5`) runs whatever the CDN serves today. If the package or CDN is compromised, that code runs with full access to your users' sessions, and on an admin page with the admin's power.
Check: external `<script>` and `<link>` tags point to exact versions; use `integrity` (Subresource Integrity) and `crossorigin` where the file is static; check the list of third-party scripts on sensitive pages (admin, checkout, login); check the CSP allows only those hosts (A14).
Fix: pin exact versions with SRI hashes, self-host critical scripts, keep sensitive pages free of non-essential third-party scripts, and restrict them with a page-specific CSP.

### S04 Install scripts and dependency count under control
Applies: always (when the project installs packages) · Default: 🟡
Why: Packages can run code at install time (`postinstall`) on your laptop and in CI. Every extra dependency is another maintainer you trust.
Check: direct dependencies with install scripts; dependencies that duplicate each other or the standard library; very large dependency trees for simple projects.
Fix: drop what you don't need; consider `--ignore-scripts` (or pnpm's allowlist of built dependencies) and allow scripts only for packages that need them; review new dependencies before adding them.

### S05 CI/CD pipeline security
Applies: always (when CI/CD or deploy automation exists) · Default: 🟠
Why: The pipeline holds deploy keys and can publish to production. A compromised action, an over-powered token or secrets exposed to pull requests from strangers is a direct path to your users.
Check: third-party CI actions pinned to a commit SHA or trusted version; workflow tokens use least privilege (`permissions:` set, read-only by default); secrets aren't available to workflows triggered by forks (`pull_request_target` used carefully); the default branch is protected (no force pushes, required checks); deploy credentials are scoped to one project.
Fix: pin actions, set minimal `permissions`, protect the main branch, and scope deploy tokens narrowly.
