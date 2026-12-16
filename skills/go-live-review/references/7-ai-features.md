# Group 7: AI features (I01–I05)

For products that call an LLM: chatbots, assistants, agents, AI search (RAG) and generators. Prompt injection itself is A06; this group covers the rest of the OWASP Top 10 for LLM Applications (2025). The rule behind all of them: **treat the model like an untrusted user with a fast typing speed.** Anything it can see may leak; anything it can do may be triggered by someone else's words.

---

### I01 No secrets in prompts, and assume prompts leak
Applies: ai · Default: 🟠 (🔴 if keys or passwords are in the prompt)
Why: System prompts can be extracted with clever questions. If a prompt contains API keys, internal URLs, other customers' details or the "real" business rules, assume users will see them.
Check: system and developer prompts, tool descriptions and few-shot examples contain no secrets, credentials, personal data or private business logic; security doesn't depend on the prompt staying hidden ("never reveal X" is not a control).
Fix: keep secrets in server code and pass only what the current user may see; enforce rules in code, not in the prompt.

### I02 Limited agency: the AI can only do what's safe
Applies: ai (with tools, function calling, agents, or any action the model can trigger) · Default: 🔴 if it can delete, pay, send or change permissions without confirmation
Why: An agent with broad tools ("run SQL", "send email", "call any URL", "issue refund") can be talked into using them, by the user or by text hidden in a document or web page it reads.
Check: list every tool or action the model can trigger; each one runs with the current user's permissions (never a service account with access to everything); destructive or costly actions (delete, payment, mass email, role change) need explicit human confirmation; tool inputs are validated like any API input; there's a cap on the number of steps and calls.
Fix: give minimal, narrow tools (for example "get my orders" instead of "run SQL"), check permissions inside each tool, add a confirmation step for impactful actions, and log every tool call.

### I03 Model output is handled as untrusted
Applies: ai · Default: 🔴 if output is executed or rendered as HTML, else 🟠
Why: Model output can contain HTML, scripts, Markdown images that leak data through their URLs, SQL or shell commands, whether by mistake or through injection. Passing it straight into a browser, database or shell recreates XSS, injection and data exfiltration.
Check: output rendered with escaping or sanitizing (no raw HTML); Markdown images and links from the model restricted to trusted hosts; output never `eval`'d, executed or concatenated into queries or commands; structured output validated against a schema before use.
Fix: sanitize and escape, restrict image and link domains, validate JSON output with a schema, and treat generated code as a suggestion that needs review.

### I04 No data leaks between users (context, memory, RAG)
Applies: ai, multiuser · Default: 🔴
Why: AI features often pull documents, chat history or "memories" into the prompt. If retrieval isn't filtered by user or team, one customer's question can surface another customer's data. Logs of prompts can also become a store of personal data.
Check: vector or search queries filter by tenant and permissions before retrieval (not after generation); conversation memory is per user; uploaded files are only retrievable by their owner; prompt and response logs are protected, kept for a limited time and free of secrets; data sent to the AI provider matches the privacy policy, and training on your data is off where needed.
Fix: put tenant and owner filters into every retrieval query, separate indexes or namespaces per tenant for sensitive data, limit log retention, and choose provider settings that don't train on your data.

### I05 Usage and cost limits
Applies: ai · Default: 🟠 (🔴 if an anonymous user can trigger unlimited paid calls)
Why: AI calls cost money per token. Without limits, one script (or one curious user) can run up a large bill in a night, or slow the service for everyone.
Check: per-user and per-IP rate limits; maximum input size and output tokens; daily or monthly quotas per plan; spend limits and alerts at the AI provider; anonymous access limited or behind CAPTCHA.
Fix: add quotas and rate limits in the backend, cap tokens per request, set provider budgets with alerts, and require sign-in for expensive features.
