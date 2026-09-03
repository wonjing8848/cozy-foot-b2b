"""
fix-favicon-newlines.py (v3)

The previous regex was too specific. The new version just finds the first
occurrence of <link rel="icon" and ensures there's a newline immediately
before it (after whatever tag precedes it).
"""
import os, re

ROOT = r'D:\AI建站\goodshoe-b2b'

files = []
for sub in ['', 'es']:
    d = os.path.join(ROOT, sub)
    for f in sorted(os.listdir(d)):
        if f.endswith('.html'):
            files.append(os.path.join(d, f))

# Match: any closing tag (/> or >) followed by 2+ spaces then <link rel="icon"
# Replace with the closing tag, a newline, 2 spaces, then <link rel="icon"
PATTERN = re.compile(
    r'((?:/>|>))\s{2,}(<link\s+rel="icon")',
)

for path in files:
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()

    new_content, n = PATTERN.subn(r'\1\n  \2', content)

    if n > 0:
        with open(path, 'w', encoding='utf-8') as fh:
            fh.write(new_content)
        print(f'  OK   {os.path.relpath(path, ROOT)} (fixed {n})')
    else:
        print(f'  skip {os.path.relpath(path, ROOT)} (already formatted or pattern not found)')
