#!/usr/bin/env python3
"""Find likely secrets in a project folder and, optionally, its git history.

Usage: python3 scan_secrets.py [path] [--history]
Values are always redacted to their first 4 characters. Standard library only.
"""
import os
import re
import subprocess
import sys

PATTERNS = {
    "AWS access key": r"AKIA[0-9A-Z]{16}",
    "Stripe secret key": r"sk_live_[0-9a-zA-Z]{16,}",
    "Stripe restricted key": r"rk_live_[0-9a-zA-Z]{16,}",
    "OpenAI key": r"sk-(?:proj-)?[A-Za-z0-9_-]{20,}",
    "Anthropic key": r"sk-ant-[A-Za-z0-9_-]{20,}",
    "GitHub token": r"(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}",
    "Slack token": r"xox[baprs]-[A-Za-z0-9-]{10,}",
    "Google API key": r"AIza[0-9A-Za-z_-]{35}",
    "Private key": r"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    "Database URL with password": r"(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis)://[^:\s/]+:[^@\s]{3,}@",
    "Supabase service role in public var": r"(?:NEXT_PUBLIC|VITE|PUBLIC|EXPO_PUBLIC|REACT_APP)_[A-Z_]*SERVICE_ROLE[A-Z_]*\s*[=:]",
    "Secret in public env var": r"(?:NEXT_PUBLIC|VITE|EXPO_PUBLIC|REACT_APP)_[A-Z_]*(?:SECRET|PRIVATE|PASSWORD|OPENAI|ANTHROPIC)[A-Z_]*\s*[=:]",
    "Generic secret assignment": r"(?i)(?:secret|password|passwd|api_?key|token)\s*[=:]\s*['\"][^'\"\s]{12,}['\"]",
}
SKIP_DIRS = {".git", "node_modules", "dist", "build", ".next", ".venv", "venv", "__pycache__", ".turbo", "coverage", "vendor"}
SKIP_FILES = {"package-lock.json", "pnpm-lock.yaml", "yarn.lock", "poetry.lock", "Cargo.lock", "go.sum"}
COMPILED = [(n, re.compile(p)) for n, p in PATTERNS.items()]


def redact(s):
    return s[:4] + "…" if len(s) > 4 else "…"


def scan_text(text, where):
    hits = []
    for i, line in enumerate(text.splitlines(), 1):
        if len(line) > 2000:
            continue
        for name, rx in COMPILED:
            m = rx.search(line)
            if m:
                hits.append(f"{where}:{i}  {name}  [{redact(m.group(0))}]")
    return hits


def scan_tree(root):
    hits, env_files = [], []
    for d, dirs, files in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, root)
            if f.startswith(".env") and not f.endswith((".example", ".sample", ".template")):
                env_files.append(rel)
            if f in SKIP_FILES or os.path.getsize(p) > 1_000_000:
                continue
            try:
                with open(p, encoding="utf-8") as fh:
                    hits += scan_text(fh.read(), rel)
            except (UnicodeDecodeError, OSError):
                pass
    return hits, env_files


def git(root, *args):
    return subprocess.run(["git", "-C", root, *args], capture_output=True, text=True, errors="replace").stdout


def scan_history(root):
    hits = []
    added = git(root, "log", "--all", "--diff-filter=A", "--name-only", "--format=")
    for f in sorted(set(added.split())):
        name = os.path.basename(f)
        if name.startswith(".env") and not name.endswith((".example", ".sample", ".template")):
            hits.append(f"history  .env file was committed: {f}")
    patch = git(root, "log", "-p", "--all", "--no-color", "--", ".", ":!*.lock", ":!package-lock.json", ":!pnpm-lock.yaml", ":!yarn.lock")
    commit, path = "", ""
    for line in patch.splitlines():
        if line.startswith("commit "):
            commit = line[7:15]
        elif line.startswith("+++ b/"):
            path = line[6:]
        elif line.startswith("+") and not line.startswith("+++") and len(line) < 2000:
            for name, rx in COMPILED:
                m = rx.search(line)
                if m:
                    hits.append(f"commit {commit} {path}  {name}  [{redact(m.group(0))}]")
    return sorted(set(hits))


def gitignore_covers_env(root):
    out = subprocess.run(["git", "-C", root, "check-ignore", "-q", ".env"], capture_output=True)
    return out.returncode == 0


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    root = os.path.abspath(args[0] if args else ".")
    hits, env_files = scan_tree(root)
    print(f"Scanned {root}")
    for e in env_files:
        print(f"ENV   {e} exists locally (must never be committed)")
    if os.path.isdir(os.path.join(root, ".git")):
        print(f"{'PASS' if gitignore_covers_env(root) else 'FAIL'}  .env is ignored by git")
    for h in hits:
        print(f"HIT   {h}")
    if "--history" in sys.argv and os.path.isdir(os.path.join(root, ".git")):
        for h in scan_history(root):
            print(f"HIST  {h}")
    print(f"\n{len(hits)} possible secret(s) in files. Review each: test keys and placeholders are fine; real ones must move to server-side env settings and be rotated.")
