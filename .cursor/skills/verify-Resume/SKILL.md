---
name: verify-Resume
description: Verify the Resume repo: the resume PDF exists and is valid, the README link and embed point at it, and the PDF renders. Use after replacing the resume PDF or editing README.md.
---

# Verify Resume

`Resume` is a tiny public repo published with GitHub Pages (Jekyll Cayman theme). `README.md` links and embeds `Alex_Woon_Jun_Rong_Resume.pdf` from `https://noowxela.github.io/Resume/`. The user-facing surface is the rendered README page and the PDF itself. History: PR #1 `Fix the broken PDF link and remove old resumes` (2026-12-25).

All commands run from the repo root. The helper is `.cursor/skills/verify-Resume/scripts/verify-doc.py`.

```bash
V=.cursor/skills/verify-Resume/scripts/verify-doc.py
```

Read `features/README.md` first, then the feature file for the behaviour you are proving.

## Launch

```bash
$V launch --evidence /tmp/verify-Resume-evidence
```

- No server. `launch` creates the evidence dir and records HEAD.

## Doctor

```bash
$V doctor
```

Read-only. Checks `launch` ran, `python3` exists, and `README.md` exists.

## Drive

```bash
$V check                                          # python3 scripts/check-resume.py
$V render README.md readme                        # README as a reader sees it (embed may show blank: PDF embeds do not render in headless screenshots)
$V run pdf-info -- pdfinfo Alex_Woon_Jun_Rong_Resume.pdf
$V run pdf-page1 -- pdftoppm -png -r 60 -f 1 -l 1 Alex_Woon_Jun_Rong_Resume.pdf /tmp/verify-Resume-evidence/pdf-page1
```

## Evidence

- Evidence goes to the `--evidence` directory (default `/tmp/verify-Resume-evidence`), outside any scratch dir, so cleanup keeps it.
- Proof standard: exercise the real user path, capture the command, its stdout/stderr and exit code, and the resulting state.
- Save `check.txt`, the README render, `pdfinfo` output and a PNG of page 1 of the PDF.
- The live Pages URL is not required; the check verifies the linked file name exists in the repo.

## Cleanup

```bash
$V cleanup
```

Removes scratch state and the state file; evidence is kept.

## Helpers

- `.cursor/skills/verify-Resume/scripts/verify-doc.py` — executable helper. Commands: `launch`, `doctor`, `check`, `render`, `run`, `evidence`, `cleanup`, `status`.
