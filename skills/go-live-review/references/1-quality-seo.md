# Group 1: Quality & SEO (Q01–Q21)

Whether the product works and looks professional. These rarely get anyone hacked, but they decide whether a visitor trusts it in the first ten seconds and whether search engines and link previews show it properly. For mobile apps, read "page" as "screen" and skip the web-only checks (Q08–Q10).

Each check lists, in order:
- **Applies:** the profile tags that switch it on
- **Severity:** its default severity
- **Why:** why it matters
- **Check:** how to verify it
- **Fix:** how to fix it

---

### Q01 Mobile layout without sideways scroll
**Applies:** site, mobile · **Severity:** 🟠

**Why:** Most visitors are on phones. A page that scrolls sideways or cuts off text looks broken.

**Check:**
- **Code:** Look for a viewport meta tag (`width=device-width, initial-scale=1`), fixed widths in px on large containers, `100vw` used together with a scrollbar, and long unbroken strings such as URLs and emails without `overflow-wrap`.
- **Live:** Open the page at 375px and 768px wide. Compare `document.documentElement.scrollWidth` with `clientWidth`. Any difference means sideways scroll.

**Fix:**
- Use fluid widths (`max-width`, `%`, `min()`, `clamp()`).
- Add `overflow-wrap: anywhere` on long text.
- Find the element that overflows rather than hiding it with `overflow-x: hidden` on `body`, which masks the bug and can break sticky elements.

### Q02 Working mobile navigation
**Applies:** site, mobile · **Severity:** 🟠

**Why:** If the menu can't be opened on a phone, half the site is unreachable.

**Check:**
- A menu toggle exists below the desktop breakpoint.
- It opens and closes, and closes after a link is tapped.
- It can be reached by keyboard and has `aria-expanded`.
- The page behind it doesn't scroll while it is open.

**Fix:** Use a button element (not a div), toggle `aria-expanded`, and trap or close the menu correctly.

### Q03 No broken links
**Applies:** site · **Severity:** 🟠

**Why:** Broken links, especially in the nav, footer and call-to-action buttons, look careless and lose leads. They also hurt SEO.

**Check:**
- **Code:** Collect every `href` and `src` and confirm internal targets exist in the build output.
- **Live:** Crawl the internal links and expect a 200 response. Check external links too, accepting the occasional 403 from sites that block bots.
- Check footer and social links one by one; they are the most often forgotten.

**Fix:** Correct the targets, remove dead links, and add redirects for moved pages.

### Q04 Every button does something
**Applies:** site, mobile · **Severity:** 🟠

**Why:** A button that does nothing is the most obvious "unfinished" signal.

**Check:**
- Search for `href="#"`, empty `onClick`, `TODO` handlers, and buttons without a type inside forms.
- Click every primary call to action on the live site.

**Fix:** Wire each button to a real action or remove it. Links that navigate should be `<a>`; actions should be `<button>`.

### Q05 Logo links to home
**Applies:** site · **Severity:** 🟡

**Why:** Visitors expect it. It is a small thing, but its absence feels off.

**Check:** The header logo is wrapped in a link to `/` and has an accessible name.

**Fix:** Wrap the logo in `<a href="/" aria-label="<Brand> home">`.

### Q06 Phone numbers are tappable
**Applies:** site, mobile · **Severity:** 🟡

**Why:** On a phone, a number you can't tap is friction between the visitor and a sale.

**Check:** Phone numbers use `tel:+<country code><number>`, and WhatsApp links use `https://wa.me/<number>`.

**Fix:** Add the links, using the full international format.

### Q07 Emails are tappable
**Applies:** site · **Severity:** 🟡

**Why:** Same as Q06.

**Check:** Email addresses use `mailto:`. A "copy" button is a nice extra.

**Fix:** Add `mailto:` links. Spam-scraping of a public business email is a minor concern compared with lost leads.

### Q08 Unique page titles
**Applies:** site · **Severity:** 🟠

**Why:** The title is the tab name and the headline in Google results. Duplicate or default titles ("Vite App", "Home") waste the most valuable SEO line.

**Check:**
- Every page has a `<title>` that is unique and descriptive, about 50–60 characters.
- No framework default titles remain.

**Fix:** Generate the title per page, in the pattern "Page topic · Brand".

### Q09 Meta descriptions and share previews
**Applies:** site · **Severity:** 🟡

**Why:** The description is the snippet in search results. The Open Graph tags decide how the link looks on WhatsApp, LinkedIn and X.

**Check:** Every page has:
- a unique `meta name="description"` of about 140–160 characters
- `og:title`, `og:description` and `og:image` (an absolute URL, about 1200×630, JPG or PNG), plus `twitter:card`
- Some platforms don't reliably show WebP or AVIF share images, so a WebP `og:image` is 🟡
- a canonical URL

**Fix:** Add per-page values, with a sensible site-wide fallback.

### Q10 Favicon and app icons
**Applies:** site · **Severity:** 🟡

**Why:** A missing favicon shows a blank or default icon in tabs and bookmarks, which looks amateur.

**Check:**
- The favicon (SVG or 32px PNG) and the `apple-touch-icon` (180px) exist and load.
- A web manifest exists if the app is installable.

**Fix:** Add the icons and link them in `<head>`.

### Q11 Custom 404 page
**Applies:** site · **Severity:** 🟡

**Why:** The default host error page looks broken. A branded 404 with a link home keeps the visitor.

**Check:**
- Request a nonsense path.
- Expect a custom page that returns status 404. A "soft 404" (status 200) confuses search engines.
- For SPAs, check the host's rewrite rules.

**Fix:** Add a `404` page. Make sure SPA rewrites don't return 200 for everything.

### Q12 Current copyright year
**Applies:** site · **Severity:** 🟡

**Why:** "© 2021" in 2026 suggests an abandoned business.

**Check:** Look for a hardcoded year in the footer. A year computed at build time is fine if the site rebuilds at least yearly; say so.

**Fix:** Compute the year. On static sites it is computed at build, so an occasional rebuild keeps it current.

### Q13 Compressed, right-sized images
**Applies:** site, mobile · **Severity:** 🟡 (🟠 if the hero image is over 500 KB)

**Why:** Images are usually most of a page's weight and the main reason a site is slow on phones.

**Check:**
- Flag images over 300 KB, and images much larger than their displayed size.
- Flag images not in WebP or AVIF.
- Look for missing `width` and `height` (which cause layout shift) and missing `loading="lazy"` below the fold.

**Fix:**
- Convert to WebP or AVIF and serve responsive sizes (`srcset` or the framework's image component).
- Lazy-load images below the fold. Don't lazy-load the hero image.

### Q14 Success feedback
**Applies:** forms, auth, payments · **Severity:** 🟠

**Why:** If submitting a form shows nothing, people submit it five times or leave thinking it failed.

**Check:** Every form and action shows a clear confirmation, either a message or a redirect, and disables the button while sending.

**Fix:** Add pending, success and failure states to every submit.

### Q15 Helpful error messages
**Applies:** forms, auth, payments, api · **Severity:** 🟠

**Why:** Users need to know what went wrong and how to recover. Error messages must also not leak internals (see A15).

**Check:**
- Validation errors appear next to the field.
- Network failures show a retry option.
- No raw stack traces or "undefined" text appear.

**Fix:** Map errors to plain-language messages. Log the details on the server, not on screen.

### Q16 No placeholder or template text
**Applies:** always · **Severity:** 🟠

**Why:** Leftovers like "Lorem ipsum", "Your Company", "example@email.com", "Coming soon" or fake testimonials destroy trust instantly.

**Check:**
- Search code and content for `lorem`, `ipsum`, `placeholder`, `example.com`, `your name`, `TODO`, `FIXME`, `John Doe`, `123-456` and `test@`.
- Check the visible text on the live site.

**Fix:** Replace the text with real content or remove the section. Never invent testimonials, numbers or client logos.

### Q17 No dead navigation
**Applies:** site, mobile · **Severity:** 🟡

**Why:** Menu items that lead to empty pages, "coming soon" pages or sections that no longer exist make the product look unfinished.

**Check:**
- Every nav and footer item leads to real content.
- Anchor links (`#section`) point to existing ids.

**Fix:** Remove or hide unfinished items until they are ready.

### Q18 Search engine basics
**Applies:** site · **Severity:** 🟡

**Why:** Search engines need a map and permission to crawl. A forgotten `noindex`, or a `robots.txt` with `Disallow: /`, can make a site invisible on Google for months without anyone noticing.

**Check:**
- `robots.txt` exists and doesn't block the real site.
- A `sitemap.xml` lists the real pages and is referenced in `robots.txt`.
- No production page carries `noindex` by accident.
- Structured data (JSON-LD) is valid where useful: Organization, Person, Product, FAQ, Article.

**Fix:** Generate the sitemap at build time, reference it in `robots.txt`, and remove stray `noindex`. Validate structured data with a rich results test.

### Q19 Analytics and conversion tracking work
**Applies:** site, mobile (when the owner wants to measure results) · **Severity:** 🟡

**Why:** Launching without working measurement means flying blind: no idea which pages, ads or features bring customers. Broken tracking is very common after redesigns.

**Check:**
- The analytics tag loads once (not twice) on every page.
- Key actions (sign-up, purchase, contact) fire events.
- Tracking respects consent where required (L02).
- The CSP allows the analytics domains, or the tags are silently blocked.

**Fix:**
- Install analytics in one place.
- Define 3–5 key events and test each in the tool's debug view.
- Align the tags with consent and CSP.

### Q20 Works across browsers and devices
**Applies:** site, mobile · **Severity:** 🟠 (if a key flow breaks), else 🟡

**Why:** A layout or feature that works in desktop Chrome can break in iPhone Safari, which is a large share of mobile visitors. Common culprits are date inputs, `100vh`, newer CSS, and autoplay or clipboard rules.

**Check:**
- Test the key flows in Safari on iOS, Chrome on Android, and desktop Chrome, Safari, Firefox and Edge.
- Check dark mode if the OS setting can affect the design.
- Check sensible behavior on slow connections.

**Fix:**
- Use feature detection and fallbacks.
- Use `dvh`/`svh` instead of `100vh` on mobile.
- Test real devices or a device-testing service before launch.

### Q21 Accessibility (WCAG 2.2 AA)
**Applies:** site, mobile · **Severity:** 🟡 (🟠 where the law requires accessibility, for example public services or EU e-commerce under the European Accessibility Act)

**Why:** About 1 in 6 people have a disability. Accessible products reach more customers, rank better and avoid legal risk.

**Check:**
- The whole site can be used with the keyboard alone, with a visible focus.
- Form fields have labels.
- Images have meaningful `alt` text.
- Text contrast is at least 4.5:1.
- Buttons and links have accessible names, and touch targets are at least 24×24px.
- Heading order is logical, with one `h1` per page.
- `lang` is set.
- Motion respects `prefers-reduced-motion`.
- Errors are announced to screen readers.

**Fix:**
- Fix semantics first (real buttons, labels, headings).
- Then fix contrast and focus.
- Test with the keyboard and a screen reader for the key flows.
