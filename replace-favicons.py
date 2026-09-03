"""
replace-favicons.py

Replace the existing SVG data URL favicon in all HTML files with proper
<link rel="icon"> tags pointing to the new favicon files.

For root pages: assets/images/brand/...
For es/ pages:  ../assets/images/brand/...
"""
import os, re, sys

ROOT = r'D:\AI建站\goodshoe-b2b'

# Match the existing SVG data URL favicon line (single line, all on one)
# This pattern matches the old inline favicon
OLD_PATTERN = re.compile(
    r'\s*<link\s+rel="icon"\s+href="data:image/svg\+xml,[^"]+"\s*/>',
    re.IGNORECASE
)

# New favicon tags for root-level pages
NEW_TAGS_ROOT = '''  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="assets/images/brand/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="assets/images/brand/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="assets/images/brand/apple-touch-icon.png">'''

# New favicon tags for es/ subdirectory pages (use ../)
NEW_TAGS_ES = '''  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" sizes="32x32" href="../assets/images/brand/favicon-32x32.png">
  <link rel="icon" type="image/png" sizes="16x16" href="../assets/images/brand/favicon-16x16.png">
  <link rel="apple-touch-icon" sizes="180x180" href="../assets/images/brand/apple-touch-icon.png">'''

# Find all HTML files
files = []
for sub in ['', 'es']:
    d = os.path.join(ROOT, sub)
    for f in sorted(os.listdir(d)):
        if f.endswith('.html'):
            full = os.path.join(d, f)
            files.append((sub, full))

print('Files to update:')
for sub, f in files:
    print(f'  [{sub or "root"}] {os.path.basename(f)}')
print()

for sub, path in files:
    with open(path, 'r', encoding='utf-8') as fh:
        content = fh.read()

    new_tags = NEW_TAGS_ES if sub == 'es' else NEW_TAGS_ROOT

    # Find and replace the old favicon line
    match = OLD_PATTERN.search(content)
    if not match:
        print(f'  SKIP {path}: no old favicon line found')
        continue

    new_content = OLD_PATTERN.sub(new_tags, content, count=1)

    with open(path, 'w', encoding='utf-8') as fh:
        fh.write(new_content)

    print(f'  OK   {path}')

print()
print('Done. Verify with:')
print('  grep -l "favicon-32x32" *.html es/*.html')
