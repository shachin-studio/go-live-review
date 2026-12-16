# Contributing

Thanks for helping make Go-Live Review better. Most contributions are one of these:

- **A missing check:** a common way websites or apps get hacked, leak data or break that the skill doesn't cover.
- **A false alarm:** a check that flags something that isn't really a problem.
- **A better fix:** clearer or safer advice for an existing check.
- **Stack notes:** where a popular framework or service hides one of these problems.

Open an issue first for anything bigger than a wording change, so we can agree on it before you write it.

## How checks are written

Each check lives in one file in `skills/go-live-review/references/` and has:

- **Applies:** which project flags turn it on (`site`, `auth`, `database` and so on, listed in `SKILL.md`)
- **Severity:** its default severity
- **Why:** what goes wrong, in plain words, with a real-world example if there is one
- **Check:** how to verify it from code and from a live URL, passively
- **Fix:** how to fix it

Rules:

- **Universal:** don't tie a check to one product unless that product is the whole point. Put product-specific detail in `stack-notes.md`.
- **Passive:** a check must never ask Claude to attack a live site, guess passwords or touch other people's data.
- **Evidence:** say what proof a pass needs, so nobody gets a pass by guesswork.
- **Mapped:** when a standard applies (OWASP, CWE, WCAG, MASVS), add the check to `standards-map.md`.
- **Numbered:** new checks take the next free ID in their group. Update the count in `SKILL.md` and `README.md`.

## Before you open a pull request

1. Run `python3 scripts/validate.py` from the repository root.
2. If you changed anything inside `skills/go-live-review/` except `evals/`, rebuild the zip with `python3 scripts/validate.py --build-zip`.
3. If you can, run the test cases with Claude Code:

   ```bash
   cd skills/go-live-review && claude plugin eval . --scaffold --allow-tools Write,Edit,Bash
   ```

By contributing you agree that your work is released under the MIT license and that you follow the [code of conduct](CODE_OF_CONDUCT.md).
