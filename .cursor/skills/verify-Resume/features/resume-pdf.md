# Resume PDF link and embed

A visitor opens the Resume page, clicks `Open the PDF` or views the embedded PDF.

## Sub-features

- `pdf-exists` the PDF file is present and valid.
- `pdf-link` the README link points at the existing PDF.
- `pdf-embed` the README embed points at the existing PDF.

## How to get to it (user POV)

- Open https://noowxela.github.io/Resume/.

## Driving it with verify-doc

- `$V check`; expect `check-resume: OK`.
- `$V run pdf-page1 -- pdftoppm -png -r 60 -f 1 -l 1 Alex_Woon_Jun_Rong_Resume.pdf /tmp/verify-Resume-evidence/pdf-page1`; view the PNG.

## Gotchas

- The README uses absolute Pages URLs; the check compares the file name only.
- Old resumes were removed in PR #1; do not re-add archive PDFs.
