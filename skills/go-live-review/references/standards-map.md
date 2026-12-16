# Standards map

How each check lines up with well-known standards, so findings can be cross-referenced and nothing major is missed. Cite the IDs in a report when the user asks for formal references or a compliance-style audit; leave them out for a plain-language audit.

The standards and their abbreviations:
- **T:** OWASP Top 10:2025
  - A01 Broken Access Control
  - A02 Security Misconfiguration
  - A03 Software Supply Chain Failures
  - A04 Cryptographic Failures
  - A05 Injection
  - A06 Insecure Design
  - A07 Authentication Failures
  - A08 Software or Data Integrity Failures
  - A09 Security Logging and Alerting Failures
  - A10 Mishandling of Exceptional Conditions
- **API:** OWASP API Security Top 10:2023
- **LLM:** OWASP Top 10 for LLM Applications 2025
- **MASVS:** OWASP Mobile Application Security Verification Standard
- **CWE:** MITRE Common Weakness Enumeration

If a newer edition of a standard exists, prefer it and say which edition you used.

| Check | Maps to |
|---|---|
| A01 SQL/NoSQL injection | T A05 · CWE-89, CWE-943 |
| A02 XSS | T A05 · CWE-79 |
| A03 Brute force | T A07 · API2 · CWE-307 |
| A04 Oversized input | T A06 · API4 · CWE-770 |
| A05 DoS / DDoS | API4 · CWE-400 |
| A06 Prompt injection | LLM01 |
| A07 File uploads | T A06 · CWE-434 |
| A08 Duplicates and race conditions | T A06 · API6 · CWE-362 |
| A09 Fake payment confirmations | T A08 · CWE-345 |
| A10 Trusting the client | T A06, A01 · API3 · CWE-602, CWE-915 |
| A11 Exposed secrets | T A04, A02 · CWE-798, CWE-200 |
| A12 CORS | T A02 · API8 · CWE-942 |
| A13 HTTPS | T A04 · CWE-319 |
| A14 Security headers | T A02 · CWE-1021, CWE-693 |
| A15 Debug and verbose errors | T A02, A10 · CWE-209, CWE-489 |
| A16 Bot protection on forms | API6 · CWE-799 |
| A17 Vulnerable dependencies | T A03 · CWE-1395 |
| A18 SSRF | T A01 · API7 · CWE-918 |
| A19 CSRF | T A01 · CWE-352 |
| A20 Open redirect | T A01 · CWE-601 |
| A21 Path traversal and command injection | T A01, A05 · CWE-22, CWE-78, CWE-1336 |
| A22 Password storage and crypto | T A04, A07 · CWE-916, CWE-327, CWE-338, CWE-295 |
| A23 SMS, email and API cost abuse | API4, API6 · CWE-799 |
| D01 Auth on every endpoint | T A01 · API5 · CWE-862 |
| D02 Admin protection | T A01, A07 · API5 · CWE-285 |
| D03 IDOR | T A01 · API1 · CWE-639 |
| D04 Database-level isolation (RLS, rules) | T A01 · API1 · CWE-284 |
| D05 Sessions and tokens | T A07 · API2 · CWE-613, CWE-1004 |
| D06 Password reset and verification | T A07 · CWE-640, CWE-204 |
| D07 Private storage | T A01, A02 · CWE-552 |
| D08 Audit log | T A09 · CWE-778 |
| D09 OAuth / social login | T A07 · API2 · CWE-601, CWE-287 |
| P04, P05, P08 | API4 (resource use) |
| P11 API design | API3, API9 · CWE-213 |
| M01–M04 Version control, CI/CD, tests, environments | T A08 (integrity of builds), A02 (separate configs) |
| M05 Backups and rollback | T A10 (resilience) |
| M06 Error handling | T A10 · CWE-755 |
| M07 Logging | T A09 · CWE-532 (no secrets in logs) |
| M08 Error tracking, M09 Monitoring, M10 Alerts | T A09 · CWE-778 |
| M11 Security review before launch | T A06 (secure design) |
| M12 Incident response | T A09 |
| M13 Failure handling | T A10 · API10 · CWE-636, CWE-754 |
| M14 Protected previews and staging | T A02 · API9 |
| S01 Lockfile and pinning | T A03, A08 · CWE-1357 |
| S02 Real, trusted packages | T A03 · LLM03 · CWE-1357 |
| S03 Pinned third-party scripts (SRI) | T A03, A08 · CWE-829, CWE-353 |
| S04 Install scripts and dependency count | T A03 · CWE-1357 |
| S05 CI/CD security | T A03, A08 · CWE-1395 |
| I01 Secrets in prompts | LLM07 · LLM02 |
| I02 Limited agency | LLM06 |
| I03 Output handling | LLM05 · T A05 |
| I04 Cross-user leaks (context, RAG) | LLM02, LLM08 |
| I05 Usage and cost limits | LLM10 · API4 |
| L01–L08 Privacy and legal | GDPR, CCPA/CPRA, ePrivacy, COPPA, PCI DSS (scope), app store rules, as stated in each check |
| X01 2FA everywhere | T A07 · CWE-308 |
| X02 Least privilege | T A01 · CWE-269 |
| X03 Domain protection, X04 Dangling DNS | T A02 · CWE-350 (related) |
| X05 SPF, DKIM, DMARC | T A02 (email spoofing) |
| X06 Exposed servers and consoles | T A02 · CWE-1188, CWE-521 |
| X07 AI coding tool hygiene | LLM01, LLM06 · T A03 |
| MB01 Secure storage | MASVS-STORAGE · CWE-312 |
| MB02 Deep links and components | MASVS-PLATFORM · CWE-926, CWE-939 |
| MB03 WebViews | MASVS-PLATFORM · CWE-749 |
| MB04 Store compliance and permissions | MASVS-PRIVACY, MASVS-RESILIENCE |
| Q21 Accessibility | WCAG 2.2 AA |

Quality, SEO and performance checks (Q01–Q20, P01–P03, P06–P10, P12–P13) are good practice and Core Web Vitals; no security standard applies.
