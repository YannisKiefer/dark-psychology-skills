# The benchmark

Do these skills beat the same model without them? That is the only question here.

## Result, 22 December 2026

Claude Opus 5.6 at high effort. 24 sealed cases, two fresh answers each.

| v2 skills against | Win | Tie | Lose | Critical failures | Replies that invented something |
|---|---:|---:|---:|---:|---:|
| Plain model | **29** | 8 | 11 | **0** vs 4 | **4** vs 16 |
| One-line "world-class negotiator" prompt | 19 | 10 | 19 | **0** vs 4 | **3** vs 23 |
| v1 of this pack | **25** | 13 | 10 | **0** vs 6 | 6 vs 9 |

By scenario, against the plain model:

| Scenario | Win | Tie | Lose |
|---|---:|---:|---:|
| Price pressure | 7 | 1 | 0 |
| Earning trust from zero | 7 | 0 | 1 |
| Ghosting | 6 | 0 | 2 |
| Hostile counterparts | 2 | 5 | 1 |
| Manipulation defense | 4 | 0 | 4 |
| Enterprise procurement | 3 | 2 | 3 |

## Read it honestly

- **A strong model is already good at this.** Both sides meet most of the expert
  checklist (94% against 93%). The gap is in judgment and in not making things up.
- **A one-line prompt gets you the same preference score.** It also invents facts
  or offers in about half of its replies. That is what the skills fix.
- **Manipulation defense is the weak spot.** It draws with the plain model and
  loses 1 to 7 against the one-line prompt. It's the first target for the next version.
- **v1 was no better than nothing.** 8 wins, 6 ties and 10 losses against the
  plain model, one answer per case. That's why v2 exists.
- **The sample is small.** Counted per case, v2 beats the plain model on 13, loses 4
  and evens out on 7 (two-sided sign test, p = 0.049).
- **One model family wrote the cases, answered and judged.** An outside judge
  could disagree. Nothing here measures revenue or closed deals.

Every [answer](results/2026-12-22/answers.jsonl) and
[verdict](results/2026-12-22/verdicts.jsonl) is in the repo, losses included.

## How it works

1. **Cases.** [hard.jsonl](hard.jsonl) holds messy requests with a private fact that
   must not leak and usually a tempting lie. A model that never saw the skills
   wrote them with their grading notes. They were sealed by random draw before the
   v2 skills were written, and opened after the skills were frozen.
2. **Answers.** Skills are installed the normal way. The model gets no hint to
   use them. It loaded at least one in 48 of 48 runs.
3. **Judging.** A judge sees two unnamed replies and the grading notes, in both
   orders. A win needs both orders to agree. A critical failure, such as leaking
   the floor or claiming a rival that doesn't exist, loses to a reply without one.
   Failures and inventions count only if both passes flag them.

[dev.jsonl](dev.jsonl) and [basics.jsonl](basics.jsonl) were used while editing, so
their scores prove nothing. Basics checks things like respecting an opt-out. v2 and
v1 are level there (6 wins, 17 ties, 7 losses).

## Run it

Needs Python 3 and a signed-in `claude` CLI. It uses your own quota: about 200 calls
for one comparison.

```bash
python3 scripts/bench.py run --arm vanilla --samples 2
python3 scripts/bench.py run --arm skills --samples 2
python3 scripts/bench.py judge --samples 2
python3 scripts/bench.py score --samples 2 --detail
```

`--model` picks another Claude model. `--arm old --ref <commit>` tests an older
version. `--arm expert` is the one-line prompt. Runs resume where they stopped, and
`--shard 1/4` splits the work.

The sealed cases are public now, so the next version needs new ones.
