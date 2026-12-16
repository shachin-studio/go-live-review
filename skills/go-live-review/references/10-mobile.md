# Group 10: Mobile apps (MB01–MB04)

Extra checks for iOS and Android apps, based on the OWASP Mobile Application Security Verification Standard (MASVS). The app's backend still gets groups 2–5. The core idea: **the app runs on the attacker's phone.** Anything in it can be read, changed or replayed, so the server must not trust it. Stack-specific hints for React Native, Expo and Flutter are in `stack-notes.md`.

---

### MB01 Sensitive data stored securely on the device
Applies: mobile · Default: 🟠 (🔴 for tokens or passwords in plain storage)
Why: Plain storage (AsyncStorage, SharedPreferences, UserDefaults, plain files and SQLite) can be read on rooted or jailbroken devices, from backups and by debugging tools.
Check: tokens, credentials and personal data are stored in the Keychain (iOS) or Keystore-backed storage (Android), or wrappers like `expo-secure-store`; no sensitive data in logs (`console.log`, `print`, Logcat); screenshots or app-switcher previews of sensitive screens are hidden where needed; cache and backup rules exclude sensitive files.
Fix: move secrets to secure storage, strip logs from release builds, and exclude sensitive data from backups.

### MB02 Deep links and app components are safe
Applies: mobile · Default: 🟠
Why: Custom URL schemes can be claimed by other apps, and exported Android components can be launched by any app. Deep links that perform actions or carry tokens without checks become a way in.
Check: Universal Links (iOS) and App Links (Android) are used for login and payment returns instead of custom schemes; deep link parameters are validated and never perform sensitive actions without confirmation; Android `exported` activities, services and receivers are deliberate and protected; OAuth redirects in apps use PKCE (D09).
Fix: switch to verified links, validate parameters, require confirmation for actions, and set `exported="false"` unless needed.

### MB03 WebViews are locked down
Applies: mobile (with WebViews or hybrid screens) · Default: 🟠 (🔴 if a JavaScript bridge is exposed to untrusted content)
Why: A WebView that loads arbitrary URLs with JavaScript bridges enabled lets a web page call native functions, so XSS on the web becomes control of the app.
Check: WebViews load only your own HTTPS domains (navigation is restricted); JavaScript bridges (`addJavascriptInterface`, `postMessage` handlers) expose minimal functions and check the origin; file access is disabled unless needed; untrusted links open in the system browser.
Fix: allowlist WebView origins, minimize and validate bridge calls, disable file access, and send external links to the browser.

### MB04 Store compliance and permissions
Applies: mobile · Default: 🟠 (store rejection blocks launch)
Why: App Store and Play reviews reject apps for missing privacy details, unexplained permissions and missing account deletion. Over-asking for permissions also lowers install rates.
Check: only needed permissions are requested, each with a clear purpose string and asked in context; App Store privacy "nutrition labels" and the Play Data safety form match reality (L01); account deletion exists (L04); third-party SDKs and their data collection are declared; minimum OS versions and target API levels meet store rules; release builds have debugging disabled and code minification on (Android R8 or ProGuard).
Fix: remove unneeded permissions, write purpose strings, align the store declarations with the real SDKs, and fix the release build settings.
