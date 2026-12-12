#!/usr/bin/env python3
"""Check this pack's two-line metadata, routes, indexes and evaluation coverage."""
import re
import sys
from collections import Counter

from compare import ROOT, cases

errors = []
skills = {}
for folder in sorted((ROOT / 'skills').iterdir()):
    name = folder.name
    path = folder / 'SKILL.md'
    if not path.is_file():
        errors.append(f'{name}: missing SKILL.md')
        continue
    text = path.read_text(encoding='utf-8')
    skills[name] = text
    if len(name) > 64 or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name):
        errors.append(f'{name}: invalid directory name')
    # Deliberately narrower than YAML. Keep metadata plain and portable.
    match = re.match(r'---\nname: ([^\n]+)\ndescription: (Use this when [^\n]+)\n---\n', text)
    if not match or match[1] != name:
        errors.append(f'{name}: check frontmatter, name and "Use this when ..." description')
        continue
    description = match[2]
    if len(description) > 1024 or re.search(r':(\s|$)|\s#|\t', description):
        errors.append(f'{name}: invalid plain description')
    body = text[match.end():].strip()
    if not body.startswith('# ') or len(re.findall(r'^## .+', body, re.M)) < 2:
        errors.append(f'{name}: expected a title and at least two sections')
    if len(text.splitlines()) > 120:
        errors.append(f'{name}: exceeds 120 lines')


def check_index(label, actual, expected):
    counts = Counter(actual)
    for name in sorted(set(counts) | set(expected)):
        if counts[name] != int(name in expected):
            errors.append(f'{label}: check entry for {name} (found {counts[name]})')


readme = (ROOT / 'README.md').read_text(encoding='utf-8')
llms = (ROOT / 'llms.txt').read_text(encoding='utf-8')
if 'deal-router' not in skills or f'skills-{len(skills)}-blue' not in readme:
    errors.append('README skill count mismatch or missing router')
check_index('README', re.findall(r'^\| \[([\w-]+)\]\(skills/\1/SKILL\.md\)', readme, re.M), skills)
prefix = 'https://github.com/YannisKiefer/dark-psychology-skills/blob/main/skills/'
check_index('llms.txt', re.findall(r'^- \[([\w-]+)\]\(' + re.escape(prefix) +
                                  r'\1/SKILL\.md\)', llms, re.M), skills)
routes = re.findall(r'^\| [^|]+ \| ([a-z0-9-]+) \|', skills.get('deal-router', ''), re.M)
check_index('deal-router', routes, skills.keys() - {'deal-router'})
rows = cases()
targets = {row['skill'] for row in rows.values()}
if targets != set(skills) | {None}:
    errors.append(f'Check evaluation coverage: {targets ^ (set(skills) | {None})}')

if errors:
    sys.exit('\n'.join(f'FAIL {error}' for error in errors))
print(f'OK: {len(skills)} skills, {len(routes)} routes, {len(rows)} evaluation cases (structure only)')
