# Stack notes

Where common stacks hide the problems in the check library. Read only the sections for the stacks you detect. Detection hints are in brackets.

## Supabase  [`@supabase/supabase-js`, `SUPABASE_URL`, `supabase/` folder]
Common in apps from Lovable, Bolt and v0.
- **D04:** RLS must be on for every table in `public` (and any exposed schema).
  - Check migrations or SQL for `enable row level security`.
  - Look for missing policies and `using (true)` on private tables.
  - Policies must compare `auth.uid()` with an owner column.
- **A11:**
  - The anon key is meant to be public.
  - The `service_role` key bypasses RLS. It must never appear in client code or any `*_PUBLIC_*` variable.
- **D07:** Storage buckets marked `public: true` expose every file. Check the storage policies too.
- **D01:** Edge functions verify the JWT, unless they are deployed with `--no-verify-jwt` for a reason such as webhooks. If so, check how they authenticate.
- **A03:** Auth rate limits and email confirmation are dashboard settings. You can't see them from code, so mark them ❔ unless config shows them.

## Firebase  [`firebase`, `firestore.rules`, `storage.rules`, `firebase.json`]
- **D04 / D07:**
  - Rules with `allow read, write: if true;` are wide open.
  - Rules with `if request.time < timestamp.date(...)` (test mode) are open until they expire.
  - Rules must check `request.auth != null` and ownership: `request.auth.uid == resource.data.userId`.
- **A11:** The web config (apiKey and the rest) is public by design. Admin SDK service-account JSON must never be in the client or the repo.
- **A05:** Turn on App Check to limit abuse from scripts.

## Next.js  [`next`]
- **A11:** Anything in `NEXT_PUBLIC_*` ends up in the browser bundle.
- **D01:**
  - Server actions and route handlers (`app/api/**/route.ts`) are public endpoints. Each one needs its own auth check.
  - A `middleware.ts` `matcher` that misses paths leaves them unprotected.
  - Middleware alone is not enough; check in the handler too.
- **A02:** Look for `dangerouslySetInnerHTML`.
- **A14:** Headers are set in `next.config.js` `headers()` or in middleware.
- **P03:** Check `revalidate` and the caching of `fetch` with user data. Don't cache personal responses.

## Vite / React / Vue / Svelte SPAs  [`vite`, `react-scripts`]
- **A11:** `VITE_*` and `REACT_APP_*` values are shipped to the browser. An SPA has no server to hide secrets, so any secret key here is exposed. Calls that need secrets go through a backend or serverless function.
- **A10:** All "logic" in an SPA can be edited by the user. Any rule that matters must be enforced by the backend or by database rules.
- **Q11:** SPA rewrites often return `index.html` with status 200 for unknown paths, which makes a soft 404.

## Static site generators  [`@11ty/eleventy`, `hugo`, `jekyll`, `gatsby`, `docusaurus`, `hexo`]
- Usually profile `site` only, with no backend. Most of groups 2–4 are N/A. Focus on group 1, plus A11, A13, A14, A17 and M01–M05.
- Inline `style=""` attributes and assets inlined as `data:` URLs may need `style-src 'unsafe-inline'` and `font-src data:` / `img-src data:` in the CSP. Test the CSP in a real browser on every page.
- A git-based CMS on an `/admin` page signs in through the git host. Check that its app or token has the smallest possible scope, that 2FA is on, and whether its script is loaded from a third party without a pinned version (supply-chain risk).

## Expo / React Native / Flutter  [`expo`, `react-native`, `pubspec.yaml`]
- **A11:** Everything in the app bundle can be extracted, including `EXPO_PUBLIC_*`, `.env` values compiled in, and hardcoded keys. Treat the app like a browser: no secrets.
- **A13:** Android `usesCleartextTraffic` and iOS `NSAllowsArbitraryLoads` should be off.
- **MB01 / D05:** Store tokens in secure storage (`expo-secure-store`, Keychain/Keystore), not AsyncStorage.
- **MB02–MB04:** Also run the rest of `10-mobile.md`: deep links, WebViews, store permissions and compliance.
- **P11:** Old app versions stay installed for months. APIs need versioning or backward compatibility, and a forced-update path for critical fixes.
- **Group 1:** Read "page" as "screen".
  - Q08–Q10 become store listing quality instead: icon, screenshots, privacy policy URL.
  - Store review requires a privacy policy and account deletion when the app has accounts (L01, L04).

## Stripe and other payment providers  [`stripe`, `@stripe/stripe-js`, `lemonsqueezy`, `paddle`, `razorpay`, `sslcommerz`, `bkash`]
- **A09:** The webhook handler must verify the signature using the raw request body: `stripe.webhooks.constructEvent(rawBody, sig, secret)`. Parsing the JSON first breaks verification. Some code then skips it, which is the bug.
- **A10:** Create Checkout Sessions or PaymentIntents on the server from price ids stored on the server. Never accept the amount from the client.
- **A08:** Store processed `event.id`s, because providers retry webhooks. Use idempotency keys when creating charges.
- **M04:** Use test keys (`sk_test_`) outside production, and live keys only in production env settings.

## AI and LLM apps  [`openai`, `@anthropic-ai/sdk`, `ai`, `langchain`, `llamaindex`, vector DB clients]
- **I01 / A11:** AI provider keys belong on the server only. A key in a `*_PUBLIC_*` variable or a mobile bundle lets anyone spend your money.
- **I01:** Don't put secrets, other users' data or internal URLs in system prompts. Assume users can read the prompt.
- **I02:** Tools the model can call (send email, delete, pay, run code, fetch URLs) need user confirmation for anything destructive, and the server must check the user's own permissions, not the model's.
- **I03:** Model output rendered with `dangerouslySetInnerHTML`, `v-html`, `innerHTML` or unescaped markdown is XSS. Output used in SQL, shell or file paths is injection.
- **I04:** Vector store queries must filter by user or tenant on the server.
- **I05 / A23:** Per-user rate limits, max tokens per request and a provider spending cap.

- **Vercel:**
  - Headers go in `vercel.json` or `next.config.js`.
  - Instant rollback.
  - Preview deploys are public by default; enable Deployment Protection for private previews.
- **Netlify and similar static hosts:** `_headers`, `_redirects` or a config file, deploy previews, rollback. Test header rules locally with the host's CLI when it has one.
- **M14:** Preview and staging URLs are public unless protected; they often run with production data or debug on.
- **GitHub Pages:** You can't set custom headers. Use a `<meta http-equiv="Content-Security-Policy">` tag, which doesn't support `frame-ancestors`, or put a CDN in front.
- **A single VPS (DigitalOcean, EC2):**
  - You own everything: OS updates, firewall, TLS renewal, backups, process restarts.
  - Check those, or recommend a managed platform.

## WordPress, Shopify, Webflow
- The platform covers much of groups 2–3. Focus on:
  - Plugin and app updates (A17)
  - Admin accounts with 2FA (D02, X01)
  - Unused plugins removed
  - Form spam protection (A16)
  - Backups (M05)
  - Group 1 and page speed (P06, Q13)
- **WordPress:**
  - Hide or limit `xmlrpc.php`.
  - Limit login attempts.
  - Don't use the username "admin".
