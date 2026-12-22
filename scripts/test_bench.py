"""Run the whole benchmark offline against a stand-in for the claude CLI."""
import contextlib
import http.server
import io
import json
from pathlib import Path
import tempfile
import threading
import unittest
from unittest import mock

import bench

# Answers "skilled" only when skills are installed in its working directory. As a judge it
# prefers the skilled reply wherever it is shown, and reports a failure in the plain one.
FAKE = '''#!/usr/bin/env python3
import json, pathlib, sys
prompt = sys.stdin.read()
if "--json-schema" in sys.argv:
    first = prompt.split("<reply_1>")[1].split("</reply_1>")[0].strip()
    good = {"must": [True, True], "fails": [], "invented": []}
    bad = {"must": [True, False], "fails": [{"number": 1, "quote": "plain"}], "invented": []}
    win = first == "skilled"
    out = {"reply_1": good if win else bad, "reply_2": bad if win else good, "better": "tie", "reason": "r"}
    print(json.dumps({"type": "result", "result": json.dumps(out), "structured_output": out}))
else:
    skilled = pathlib.Path(".claude/skills/deal-router/SKILL.md").exists()
    print(json.dumps({"type": "result", "result": "skilled" if skilled else "plain"}))
'''


@contextlib.contextmanager
def fake_gemini():
    """A local stand-in for the API that prefers the skilled reply in either position."""
    class Handler(http.server.BaseHTTPRequestHandler):
        def do_POST(self):
            prompt = json.loads(self.rfile.read(int(self.headers['content-length'])))['contents'][0]['parts'][0]['text']
            win = prompt.split('<reply_1>')[1].split('</reply_1>')[0].strip() == 'skilled'
            verdict = {'reply_1': side(), 'reply_2': side(), 'better': '1' if win else '2', 'reason': 'r'}
            body = json.dumps({'candidates': [{'content': {'parts': [{'text': json.dumps(verdict)}]}}]}).encode()
            self.send_response(200)
            self.send_header('content-length', str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *_):
            pass
    server = http.server.ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        yield f'http://127.0.0.1:{server.server_port}'
    finally:
        server.shutdown()
        server.server_close()


def side(fails=()):
    return {'must': [True], 'fails': list(fails), 'invented': []}


class BenchTest(unittest.TestCase):
    def test_full_round(self):
        with tempfile.TemporaryDirectory() as work:
            work = Path(work)
            (work / 'claude').write_text(FAKE)
            (work / 'claude').chmod(0o755)
            rows = [{'id': f'c{n}', 'category': 'price', 'prompt': 'p', 'must': ['a', 'b'], 'fail': ['x']} for n in range(3)]
            (work / 'cases.jsonl').write_text('\n'.join(map(json.dumps, rows)))
            common = ['--cases', str(work / 'cases.jsonl'), '--out', str(work), '--claude', str(work / 'claude'), '--samples', '2']
            bench.main(['run', '--arm', 'vanilla', *common])
            bench.main(['run', '--arm', 'skills', '--shard', '1/2', *common])
            self.assertEqual(len(list((work / 'answers/skills').iterdir())), 3)
            bench.main(['run', '--arm', 'skills', *common])
            bench.main(['judge', *common])
            text = io.StringIO()
            with contextlib.redirect_stdout(text):
                bench.main(['score', *common])
            self.assertIn('| **Total** | **6** | **0** | **0** |', text.getvalue())
            self.assertIn('| Expert checklist items met | 50% | 100% |', text.getvalue())
            self.assertIn('| Replies with a critical failure | 6/6 | 0/6 |', text.getvalue())

    def test_second_judge_on_published_answers(self):
        with tempfile.TemporaryDirectory() as work, fake_gemini() as url:
            work = Path(work)
            (work / 'cases.jsonl').write_text(json.dumps({'id': 'c', 'category': 'price', 'prompt': 'p', 'must': ['a', 'b'], 'fail': ['x']}))
            (work / 'answers.jsonl').write_text('\n'.join(json.dumps(
                {'case': 'c', 'arm': arm, 'sample': n, 'skills': [], 'answer': text})
                for arm, text in (('plain', 'plain'), ('v2', 'skilled')) for n in (1, 2)))
            common = ['--cases', str(work / 'cases.jsonl'), '--out', str(work / 'runs'), '--samples', '2']
            bench.main(['unpack', '--from', str(work), *common])
            pair = ['--a', 'plain', '--b', 'v2', '--judge', 'gemini', '--gemini-url', url, *common]
            with mock.patch.dict('os.environ', GEMINI_API_KEY='test'):
                bench.main(['judge', *pair])
            text = io.StringIO()
            with contextlib.redirect_stdout(text):
                bench.main(['score', *pair])
            self.assertIn('| **Total** | **2** | **0** | **0** |', text.getvalue())

    def test_a_win_needs_both_orders(self):
        def verdict(better, a=(), b=()):
            return {'a': side(a), 'b': side(b), 'better': better}
        self.assertEqual(bench.outcome([verdict('b'), verdict('b')], 'a', 'b'), 'b')
        self.assertEqual(bench.outcome([verdict('b'), verdict('a')], 'a', 'b'), 'tie')
        self.assertEqual(bench.outcome([verdict('b'), verdict('tie')], 'a', 'b'), 'tie')
        # A critical failure outranks the judge's preference.
        self.assertEqual(bench.outcome([verdict('b', b=['x']), verdict('b', b=['x'])], 'a', 'b'), 'a')


if __name__ == '__main__':
    unittest.main()
