# Resume agent notes

Public resume page on GitHub Pages.

## Verification and guardrails

Before claiming a change is done, prove it with `.cursor/skills/verify-Resume/SKILL.md` (evidence in `/tmp/verify-Resume-evidence/`).

| Rule | Enforced by |
| --- | --- |
| The resume PDF exists at the repo root and is a real PDF | `python3 scripts/check-resume.py`, run in CI |
| Every README link/embed to a PDF points at a file in the repo (history: PR #1 fixed a broken PDF link) | `python3 scripts/check-resume.py`, run in CI |
