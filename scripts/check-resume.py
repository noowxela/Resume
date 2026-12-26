#!/usr/bin/env python3
"""Checks for the Resume repo: the PDF exists, is a real PDF, and every README link/embed to a PDF resolves."""
import re, sys
from pathlib import Path
errors = []
readme = Path('README.md').read_text()
pdfs = sorted(Path('.').glob('*.pdf'))
if not pdfs: errors.append('repo root: no resume PDF found')
for p in pdfs:
    if p.read_bytes()[:5] != b'%PDF-': errors.append(f'{p}: not a PDF (missing %PDF- header)')
refs = re.findall(r'(?:href|src)="([^"]+\.pdf)"|\]\(([^)\s]+\.pdf)\)', readme)
refs = [a or b for a, b in refs]
if not refs: errors.append('README.md: no link to a resume PDF')
for ref in refs:
    name = ref.rstrip('/').split('/')[-1]
    if ref.startswith('http') and 'noowxela.github.io/Resume/' not in ref and 'github.com/noowxela/Resume' not in ref:
        continue
    if not Path(name).exists():
        errors.append(f'README.md: links to {ref} but {name} is not in the repo (history: "Fix the broken PDF link and remove old resumes")')
if errors:
    print(f'check-resume: {len(errors)} problem(s)')
    for e in errors: print('  - ' + e)
    sys.exit(1)
print(f'check-resume: OK ({len(pdfs)} PDF(s), {len(refs)} README reference(s))')
