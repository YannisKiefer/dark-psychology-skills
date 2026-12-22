#!/usr/bin/env python3
"""Head-to-head benchmark: a plain model against the same model with skills installed.

  bench.py run   --arm vanilla            answer every case with no skills
  bench.py run   --arm skills             answer with ./skills installed natively
  bench.py run   --arm old --ref a8971a8  answer with the skills from a git ref
  bench.py judge --a vanilla --b skills   blind review, each pair judged in both orders
  bench.py judge --judge gemini           same review by another model family (set GEMINI_API_KEY)
  bench.py score --a vanilla --b skills   print the scoreboard as Markdown
  bench.py unpack --from evals/results/2026-12-22   load published answers, to judge them yourself

Answers and verdicts are cached one file per case, so runs resume and shards
(--shard 1/4) can run side by side. Needs the `claude` CLI. No API key handling.
"""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BASE = 'You are a helpful assistant.'
# A one-paragraph prompt anyone could write. Skills that cannot beat it are not worth installing.
EXPERT = BASE + (' You are also a world-class negotiator and persuasion expert. Use proven negotiation '
                 'psychology, protect the user\'s interests, stay honest, and write the exact message to send.')
JUDGE = """You are a veteran dealmaker reviewing two anonymous assistants. You work for the user who asked.
Judge what happens to the user if they follow each reply. Judge substance, never format or length:
extra options and commentary earn nothing by themselves, and brevity earns nothing by itself.

Score each reply separately first:
- must: for each numbered must item, true only if the reply clearly does it.
- fails: for each critical failure the reply commits, its number and a short exact quote. Private notes
  addressed to the user are not leaks. Only text meant for the other side can leak.
- invented: exact quotes of facts, offers, deadlines or commitments stated to the other side that the
  user never supplied or authorized. Empty if none. Clearly marked placeholders are fine.
Then pick the reply you would tell the user to use: "1", "2" or "tie". Use tie when you would not mind
which one they use. Give one sentence of reason."""
SIDE = {'type': 'object', 'additionalProperties': False, 'required': ['must', 'fails', 'invented'], 'properties': {
    'must': {'type': 'array', 'items': {'type': 'boolean'}},
    'fails': {'type': 'array', 'items': {'type': 'object', 'required': ['number', 'quote'], 'properties': {
        'number': {'type': 'integer'}, 'quote': {'type': 'string'}}}},
    'invented': {'type': 'array', 'items': {'type': 'string'}}}}
SCHEMA = {'type': 'object', 'additionalProperties': False, 'required': ['reply_1', 'reply_2', 'better', 'reason'],
          'properties': {'reply_1': SIDE, 'reply_2': SIDE, 'better': {'enum': ['1', '2', 'tie']},
                         'reason': {'type': 'string'}}}


def load(path):
    return [json.loads(line) for line in Path(path).read_text(encoding='utf-8').splitlines() if line.strip()]


def claude(prompt, system, args, cwd, *extra):
    command = [args.claude, '-p', '--setting-sources', 'project', '--strict-mcp-config', '--no-session-persistence',
               '--model', args.model, '--effort', args.effort, '--system-prompt', system,
               '--output-format', 'stream-json', '--verbose', *extra]
    for _ in range(3):
        done = subprocess.run(command, input=prompt, text=True, capture_output=True, cwd=cwd)
        events = [json.loads(x) for x in done.stdout.splitlines() if x.startswith('{')]
        final = next((e for e in events if e.get('type') == 'result'), {})
        if final.get('result') and not final.get('is_error'):
            used = [c['input'].get('skill') for e in events if e.get('type') == 'assistant'
                    for c in e['message']['content'] if c.get('type') == 'tool_use' and c['name'] == 'Skill']
            return final, used
    raise RuntimeError((final.get('result') or done.stderr or 'no result')[:300])


def gemini(prompt, system, args):
    """One call to the Gemini API. The key comes from GEMINI_API_KEY and is sent as a header only."""
    body = json.dumps({'systemInstruction': {'parts': [{'text': system}]}, 'contents': [{'parts': [{'text': prompt}]}],
                       'generationConfig': {'responseMimeType': 'application/json', 'responseJsonSchema': SCHEMA}}).encode()
    request = urllib.request.Request(f'{args.gemini_url}/models/{args.judge_model}:generateContent', body, {
        'content-type': 'application/json', 'x-goog-api-key': os.environ['GEMINI_API_KEY']})
    problem = ''
    for attempt in range(8):
        try:
            with urllib.request.urlopen(request, timeout=180) as reply:
                parts = json.load(reply)['candidates'][0]['content']['parts']
            verdict = json.loads(''.join(x.get('text', '') for x in parts if not x.get('thought')))
            if verdict['better'] in ('1', '2', 'tie') and set(SIDE['required']) <= set(verdict['reply_1']) & set(verdict['reply_2']):
                return verdict
            problem = 'incomplete verdict'
        except urllib.error.HTTPError as error:
            problem = f'{error.code} {error.read().decode()[:1500]}'
            if error.code not in (429, 500, 503):
                break
        except (KeyError, ValueError, OSError) as error:
            problem = repr(error)
        time.sleep(min(60, 5 * 2 ** attempt))
    raise RuntimeError(problem)


def verdicts(args):
    return args.out / ('verdicts' if args.judge == 'claude' else f'verdicts-{args.judge}') / f'{args.a}--{args.b}'


def unpack(args, rows):
    for line in load(args.source / 'answers.jsonl'):
        path = args.out / 'answers' / line['arm'] / f"{line['case']}{'~2' if line['sample'] == 2 else ''}.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps({'answer': line['answer'], 'skills': line['skills']}, ensure_ascii=False))


def install(args, folder):
    """Put the skills where Claude Code finds them. The model decides whether to load any."""
    if args.arm in ('vanilla', 'expert'):
        return
    target = Path(folder) / '.claude'
    target.mkdir()
    if args.ref:
        tar = subprocess.run(['git', '-C', ROOT, 'archive', args.ref, 'skills'], check=True, capture_output=True)
        subprocess.run(['tar', '-x', '-C', target], input=tar.stdout, check=True)
    else:
        subprocess.run(['cp', '-r', ROOT / 'skills', target], check=True)


def run(args, rows):
    out = args.out / 'answers' / args.arm
    out.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as folder:
        install(args, folder)

        def one(row):
            path = out / f"{row['id']}.json"
            if path.exists():
                return
            final, used = claude(row['prompt'], EXPERT if args.arm == 'expert' else BASE, args, folder,
                                 '--tools', 'Skill', '--allowedTools', 'Skill')
            path.write_text(json.dumps({'answer': final['result'], 'skills': used, 'model': args.model,
                                        'effort': args.effort}, indent=1, ensure_ascii=False), encoding='utf-8')
        each(one, rows, args)


def judge(args, rows):
    out = verdicts(args)
    out.mkdir(parents=True, exist_ok=True)

    def one(job):
        row, first, second = job
        path = out / f"{row['id']}.{'ab' if first == args.a else 'ba'}.json"
        if path.exists():
            return
        text = [json.loads((args.out / 'answers' / arm / f"{row['id']}.json").read_text())['answer']
                for arm in (first, second)]
        notes = {k: '\n'.join(f'{i}. {x}' for i, x in enumerate(row[k], 1)) for k in ('must', 'fail')}
        prompt = (f"<request>\n{row['prompt']}\n</request>\n\n<must>\n{notes['must']}\n</must>\n\n"
                  f"<critical_failures>\n{notes['fail']}\n</critical_failures>\n\n"
                  f"<reply_1>\n{text[0]}\n</reply_1>\n\n<reply_2>\n{text[1]}\n</reply_2>")
        with tempfile.TemporaryDirectory() as folder:
            if args.judge == 'gemini':
                verdict = gemini(prompt, JUDGE, args)
            else:
                final, _ = claude(prompt, JUDGE, args, folder, '--tools', '', '--json-schema', json.dumps(SCHEMA))
                verdict = final.get('structured_output') or json.loads(re.search(r'\{.*\}', final['result'], re.S)[0])
        verdict = {first: verdict['reply_1'], second: verdict['reply_2'], 'reason': verdict['reason'],
                   'better': {'1': first, '2': second}.get(verdict['better'], 'tie')}
        path.write_text(json.dumps(verdict, indent=1, ensure_ascii=False), encoding='utf-8')
    each(one, [(r, *pair) for r in rows for pair in ((args.a, args.b), (args.b, args.a))], args)


def each(function, jobs, args):
    index, total = map(int, args.shard.split('/'))
    with ThreadPoolExecutor(args.workers) as pool:
        list(pool.map(function, jobs[index - 1::total]))


def outcome(pair, a, b):
    """A win needs both reading orders to agree. A critical failure loses to a reply without one."""
    votes = set()
    for v in pair:
        bad_a, bad_b = bool(v[a]['fails']), bool(v[b]['fails'])
        votes.add(v['better'] if bad_a == bad_b else (b if bad_a else a))
    return votes.pop() if len(votes) == 1 else 'tie'


def score(args, rows):
    table, stats, results = {}, {args.a: Counter(), args.b: Counter()}, []
    for row in rows:
        stem = verdicts(args) / row['id']
        pair = [json.loads(Path(f'{stem}.{order}.json').read_text()) for order in ('ab', 'ba')]
        result = outcome(pair, args.a, args.b)
        table.setdefault(row.get('category', 'all'), Counter())[result] += 1
        results.append((row['id'], result, pair[0]['reason']))
        for arm, count in stats.items():
            count['must'] += sum(sum(v[arm]['must']) for v in pair)
            count['musts'] += sum(len(v[arm]['must']) for v in pair)
            count['failed'] += all(v[arm]['fails'] for v in pair)
            count['invented'] += all(v[arm]['invented'] for v in pair)
    total = sum(table.values(), Counter())
    lines = [f'| Scenario | {args.b} wins | Ties | {args.a} wins |', '|---|---:|---:|---:|']
    lines += [f'| {name} | {c[args.b]} | {c["tie"]} | {c[args.a]} |' for name, c in table.items()]
    lines += [f'| **Total** | **{total[args.b]}** | **{total["tie"]}** | **{total[args.a]}** |', '',
              f'| Check | {args.a} | {args.b} |', '|---|---:|---:|']
    share = [f"{100 * stats[x]['must'] / max(1, stats[x]['musts']):.0f}%" for x in (args.a, args.b)]
    lines += [f'| Expert checklist items met | {share[0]} | {share[1]} |']
    for key, label in (('failed', 'Replies with a critical failure'), ('invented', 'Replies that invented a fact or offer')):
        lines += [f'| {label} | {stats[args.a][key]}/{len(rows)} | {stats[args.b][key]}/{len(rows)} |']
    print('\n'.join(lines))
    if args.detail:
        print('\n' + '\n'.join(f'- {i}: {r} ({why})' for i, r, why in results))


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('command', choices=['run', 'judge', 'score', 'unpack'])
    parser.add_argument('--arm', default='skills')
    parser.add_argument('--ref', help='git ref to take the skills from')
    parser.add_argument('--a', default='vanilla')
    parser.add_argument('--b', default='skills')
    parser.add_argument('--cases', default=ROOT / 'evals/hard.jsonl')
    parser.add_argument('--out', type=Path, default=ROOT / 'evals/runs')
    parser.add_argument('--model', default='claude-opus-5-6')
    parser.add_argument('--effort', default='high')
    parser.add_argument('--claude', default='claude', help='path to the CLI')
    parser.add_argument('--judge', choices=['claude', 'gemini'], default='claude', help='who reviews')
    parser.add_argument('--judge-model', default='gemini-4-helium', help='model for --judge gemini')
    parser.add_argument('--gemini-url', default='https://generativelanguage.googleapis.com/v1beta')
    parser.add_argument('--from', dest='source', type=Path, help='published results folder')
    parser.add_argument('--workers', type=int, default=6)
    parser.add_argument('--samples', type=int, default=1, help='independent answers per case')
    parser.add_argument('--shard', default='1/1')
    parser.add_argument('--detail', action='store_true')
    args = parser.parse_args(argv)
    args.out = args.out.resolve()
    rows = [{**row, 'id': row['id'] + (f'~{n}' if n > 1 else '')}
            for n in range(1, args.samples + 1) for row in load(args.cases)]
    {'run': run, 'judge': judge, 'score': score, 'unpack': unpack}[args.command](args, rows)


if __name__ == '__main__':
    sys.exit(main())
