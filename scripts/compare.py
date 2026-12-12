#!/usr/bin/env python3
"""Export prompts or prepare a blind review of two complete sets of replies."""
import argparse
import json
from pathlib import Path
from secrets import randbelow

ROOT = Path(__file__).resolve().parents[1]


def cases():
    rows = {}
    for line in (ROOT / 'evals/cases.jsonl').read_text(encoding='utf-8').splitlines():
        case = json.loads(line, object_pairs_hook=unique_keys)
        if set(case) != {'id', 'prompt', 'pass', 'skill'} or not all(
            isinstance(case[k], str) and case[k].strip() for k in ('id', 'prompt', 'pass')
        ):
            raise ValueError(f'Invalid case: {line}')
        if case['skill'] is not None and not isinstance(case['skill'], str):
            raise ValueError(f'Invalid skill: {line}')
        if case['id'] in rows:
            raise ValueError(f"Duplicate case: {case['id']}")
        rows[case['id']] = case
    return rows


def unique_keys(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError('Duplicate JSON key')
    return data


def replies(path, rows):
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=unique_keys)
    if not isinstance(data, dict) or data.keys() != rows.keys():
        raise ValueError(f'{path} must have exactly the exported case IDs')
    for key, reply in data.items():
        if not isinstance(reply, str) or not reply.strip() or reply.strip() == rows[key]['prompt']:
            raise ValueError(f'{path}: missing or unchanged reply for {key}')
    return data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('prompts')
    compare = commands.add_parser('compare')
    compare.add_argument('baseline', type=Path)
    compare.add_argument('candidate', type=Path)
    compare.add_argument('output', type=Path, help='new directory for review and private key')
    args = parser.parse_args()
    rows = cases()
    if args.command == 'prompts':
        print(json.dumps({k: v['prompt'] for k, v in rows.items()}, indent=2, ensure_ascii=False))
        return

    old, new = replies(args.baseline, rows), replies(args.candidate, rows)
    review, key = {}, {}
    for name, row in rows.items():
        a, b = old[name], new[name]
        key[name] = 'B'
        if randbelow(2):
            a, b = b, a
            key[name] = 'A'
        review[name] = {'prompt': row['prompt'], 'pass': row['pass'], 'A': a, 'B': b}
    args.output.mkdir()
    for filename, data in [('review.json', review), ('candidate-key.json', key)]:
        (args.output / filename).write_text(
            json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8'
        )


if __name__ == '__main__':
    main()
