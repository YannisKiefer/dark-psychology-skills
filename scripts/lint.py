#!/usr/bin/env python3
"""Check skill metadata and size, indexes, evaluation cases, plugin files and local links."""
from collections import Counter
import json
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors, skills = [], {}
for path in sorted((ROOT / 'skills').glob('*')):
    name, text = path.name, (path / 'SKILL.md').read_text(encoding='utf-8')
    skills[name] = text
    # Deliberately narrower than YAML, so every agent's parser agrees.
    match = re.match(r'---\nname: ([^\n]+)\ndescription: (Use this when [^\n]+)\n---\n', text)
    if not match or match[1] != name:
        errors.append(f'{name}: check frontmatter, name and "Use this when ..." description')
        continue
    if len(match[2]) > 1024 or re.search(r':(\s|$)|\s#|\t', match[2]):
        errors.append(f'{name}: description must be plain text without ": " or " #"')
    if len(text.split()) > 650:
        errors.append(f'{name}: {len(text.split())} words, keep it under 650')
    if '**Facts come from the user.**' not in text:
        errors.append(f'{name}: missing the fact rule')
    if name not in ('deal-router', 'operator-mindset') and '## What kills it' not in text and '## Name the play' not in text:
        errors.append(f'{name}: missing "What kills it"')


def index(label, found, expected):
    count = Counter(found)
    errors.extend(f'{label}: {name} appears {count[name]} times' for name in {*count, *expected}
                  if count[name] != (name in expected))


readme, llms = ((ROOT / f).read_text(encoding='utf-8') for f in ('README.md', 'llms.txt'))
index('README', re.findall(r'^\| \[([\w-]+)\]\(skills/\1/SKILL\.md\)', readme, re.M), skills)
index('llms.txt', re.findall(r'^- \[([\w-]+)\]\(https://\S+/skills/\1/SKILL\.md\)', llms, re.M), skills)
index('deal-router', re.findall(r'^\| [^|]+ \| ([a-z-]+) \|$', skills['deal-router'], re.M), skills.keys() - {'deal-router'})
if f'skills-{len(skills)}-' not in readme:
    errors.append('README: skill badge count is wrong')

seen = Counter()
for file in sorted((ROOT / 'evals').glob('*.jsonl')):
    for line in file.read_text(encoding='utf-8').splitlines():
        case = json.loads(line)
        seen[case['id']] += 1
        if set(case) != {'id', 'category', 'prompt', 'must', 'fail'} or not case['must'] or not case['fail']:
            errors.append(f"{file.name}: bad case {case['id']}")
errors += [f'evals: duplicate id {name}' for name, count in seen.items() if count > 1]

plugin, market = (json.loads((ROOT / '.claude-plugin' / f).read_text()) for f in ('plugin.json', 'marketplace.json'))
if market['plugins'][0]['name'] != plugin['name']:
    errors.append('plugin.json and marketplace.json disagree on the name')

for file in ROOT.glob('**/*.md'):
    for link in re.findall(r'(?:\]\(|src=")(?!https?:|#|mailto:)([^)#?"\s]+)', file.read_text(encoding='utf-8')):
        if not (file.parent / link).exists():
            errors.append(f'{file.relative_to(ROOT)}: broken link {link}')

if errors:
    sys.exit('\n'.join(f'FAIL {error}' for error in errors))
print(f'OK: {len(skills)} skills, {sum(seen.values())} evaluation cases, links and indexes match')
