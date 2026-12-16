# Group 8: Privacy & legal (L01–L08)

What the law and app stores expect when you collect data, take payments or use other people's work. This is not legal advice: name the likely requirement, point to the gap, and suggest a professional review for regulated industries (health, finance, children) or large user bases. Rules differ by country. Mention GDPR (EU, UK) and CCPA/CPRA (California) as common baselines, and local laws where the user's country is known.

---

### L01 Privacy policy matches reality
Applies: site, mobile (whenever any personal data is collected, including analytics, forms and email) · Default: 🟠
Why: A missing policy blocks app store approval and ad accounts, and a policy that doesn't match what the product really does (undisclosed trackers, sharing, AI providers) is worse than none.
Check: a privacy policy is linked from every page footer and app settings; it names the data collected, why, the third parties it goes to (analytics, hosting, email, payment, AI providers), how long it's kept, users' rights and a contact; compare it with the trackers, SDKs and providers actually in the code.
Fix: write or update the policy from the real data flows, and update it whenever a new tool is added.

### L02 Consent for cookies and tracking where required
Applies: site, mobile (with analytics, ads, pixels or session recording) · Default: 🟠 (for EU, UK or California audiences), else 🟡
Why: In the EU and UK, non-essential cookies and trackers need opt-in consent before they load. Pixels and session replay also capture personal data. Regulators and ad platforms both check this.
Check: tracking scripts don't load before consent where consent is required; "reject" is as easy as "accept"; the choice is remembered and can be changed; Google Consent Mode or an equivalent is set when Google tags are used; mobile apps request App Tracking Transparency on iOS when tracking across apps.
Fix: use a consent manager or a simple custom banner that blocks tags until consent, wire tags to consent signals, or choose cookieless analytics where possible.

### L03 Collect less, keep it shorter
Applies: forms, database, auth · Default: 🟡 (🟠 for sensitive data: IDs, health, financial, children's data)
Why: Data you don't hold can't leak. Many apps collect fields "just in case" and keep everything forever, which multiplies breach impact and legal duties.
Check: each collected field has a purpose; sensitive fields are avoided or protected; there's a retention rule (for example "delete inactive accounts after 2 years", "purge logs after 30 days"); test and old data are cleaned up.
Fix: remove unneeded fields, define retention periods, and automate deletion.

### L04 Users can delete and export their data
Applies: auth, mobile · Default: 🟠 (🔴 for mobile apps with accounts: app stores require in-app account deletion)
Why: Apple and Google require apps with sign-up to offer account deletion inside the app. GDPR and similar laws give users rights to access, correct, export and delete their data.
Check: an in-app or self-serve way to delete the account and its data (including in third-party tools such as email lists and analytics where feasible); a way to request a data export; a documented process for answering requests within legal deadlines.
Fix: add a delete-account flow that removes or anonymizes the data, an export option or request form, and a contact for privacy requests.

### L05 Personal data stays out of logs, URLs and third parties
Applies: api, site, mobile · Default: 🟠
Why: Emails, phone numbers, tokens and IDs leak through URLs (into analytics, referrer headers and server logs), error trackers, session replays and support tools, often unnoticed.
Check: no personal data or tokens in URLs or query strings; logs, error tracking and session replay mask inputs and personal fields; analytics events don't include emails or names; data sent to third parties matches the privacy policy.
Fix: move personal data to request bodies, enable masking in logging and replay tools, scrub event payloads, and review what each integration receives.

### L06 Terms, refund policy and business identity
Applies: payments, auth · Default: 🟠 (payment providers and app stores often require these)
Why: Payment processors, app stores and consumer law expect clear terms, a refund or cancellation policy, pricing with taxes, and who the business is. Missing pages cause failed reviews, chargebacks and frozen payouts.
Check: Terms of Service, refund or cancellation policy and a contact or business address are linked near checkout and in the footer; subscription terms (renewal, cancellation) are shown before purchase; card data never touches your servers (use hosted checkout or tokenized fields, PCI DSS scope).
Fix: publish the pages, show key terms at checkout, and use the provider's hosted payment components.

### L07 Licenses for code, fonts, images and AI-generated assets
Applies: always · Default: 🟡 (🟠 for commercial products that ship copyleft code)
Why: Copied code, fonts, stock photos and icons have licenses. Some forbid commercial use, require attribution, or (GPL/AGPL) require sharing your source. AI-generated images or text may still reproduce protected work or trademarks.
Check: dependency licenses (flag GPL/AGPL in closed-source products, and "no license" code copied from the internet); font licenses allow web or app embedding; images and icons have a source and license; attribution is given where required; no third-party logos or trademarks used without permission.
Fix: replace or license problem assets, add an attributions page if needed, and keep a simple record of asset sources.

### L08 Age and sensitive-audience rules
Applies: auth, forms (when children or sensitive groups may use it) · Default: 🟡 (🔴 for products aimed at children, or handling health or financial data)
Why: Children's data (COPPA in the US, GDPR-K and the UK Age Appropriate Design Code), health data and financial data carry strict extra rules.
Check: the intended audience and minimum age are stated; products for children have parental consent and no behavioral ads; health or financial data is identified and handled with the stricter rules that apply where the users live.
Fix: set and enforce a minimum age, or design for the stricter regime; get professional advice for regulated data.
