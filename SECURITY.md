# Security policy

## Reporting a problem

Please don't report security problems in a public issue.

Use GitHub's private reporting instead: open the **Security** tab of this repository and choose **Report a vulnerability**. Only the maintainers can see the report.

Include:

- what you found and where (file and line, or the instruction in the skill)
- how it could cause harm, for example a check that leads Claude to run an unsafe command, leak a secret or give a dangerous "pass"
- a suggested fix, if you have one

You should get a first reply within 7 days.

## What counts as a security problem here

This repository holds instructions and read-only helper scripts, not a running service. Security problems include:

- a helper script that changes files, sends data anywhere or runs something it shouldn't
- skill instructions that could make Claude attack a live site, print a full secret or change code before the user agrees
- a check whose advice would make a project less secure

A check that misses a problem, or flags a false alarm, is welcome as a normal issue.

## Supported versions

Only the latest release gets fixes.
