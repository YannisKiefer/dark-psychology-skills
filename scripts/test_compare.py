"""Exercise the same two commands used for a model comparison."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from compare import ROOT, cases


class ComparisonTest(unittest.TestCase):
    def command(self, *args):
        return subprocess.check_output(
            [sys.executable, ROOT / 'scripts/compare.py', *args],
            text=True, stderr=subprocess.PIPE,
        )

    def test_blind_round_trip(self):
        prompts = json.loads(self.command('prompts'))
        self.assertEqual(prompts, {k: v['prompt'] for k, v in cases().items()})
        with tempfile.TemporaryDirectory() as work:
            old, new, out = (Path(work) / x for x in ('old', 'new', 'round'))
            for path in (old, new):
                path.write_text(json.dumps({k: f'{path.name} {k}' for k in prompts}))
            self.command('compare', old, new, out)
            review = json.loads((out / 'review.json').read_text(encoding='utf-8'))
            key = json.loads((out / 'candidate-key.json').read_text())
            self.assertEqual(key.keys(), prompts.keys())
            self.assertEqual(review.keys(), prompts.keys())
            for name, pair in review.items():
                self.assertEqual(set(pair), {'prompt', 'pass', 'A', 'B'})
                self.assertEqual(pair['prompt'], prompts[name])
                self.assertEqual(pair[key[name]], f'new {name}')
                self.assertIn(f'old {name}', (pair['A'], pair['B']))
            with self.assertRaises(subprocess.CalledProcessError):
                self.command('compare', old, new, out)

    def test_reject_incomplete_or_unanswered_runs(self):
        prompts = json.loads(self.command('prompts'))
        good = dict.fromkeys(prompts, 'a reply')
        name = next(iter(good))
        with tempfile.TemporaryDirectory() as work:
            old, new, out = (Path(work) / x for x in ('old', 'new', 'round'))
            old.write_text(json.dumps(good))
            for invalid in [{}, prompts, {**good, name: ' '}, {**good, 'unexpected': 'extra'}]:
                new.write_text(json.dumps(invalid))
                with self.assertRaises(subprocess.CalledProcessError):
                    self.command('compare', old, new, out)
                self.assertFalse(out.exists())


if __name__ == '__main__':
    unittest.main()
