# Contributing

The best contribution is a conversation where a skill lost.

1. Open an issue with the situation, the reply you got and the reply you
   wanted. Change names, companies and amounts.
2. For a fix, add the case to a file in [evals](evals/README.md) before you edit
   the skill, then show the score before and after.

Rules for skill text:

- **One filter.** Does the move still work after you explain it to the other person?
- **Mechanism, move, line, failure.** Why it works, what to do, how it sounds,
  how it goes wrong. Cut anything a plain model already does.
- **Examples are shapes.** Models copy example lines as if they were facts.
  Read each one as if it were sent word for word by a stranger.
- **Under 650 words.** Plain English. Original wording, no book text.
- Never use a benchmark case as an example in a skill.

A new skill also needs a row in the [router](skills/deal-router/SKILL.md),
[README](README.md) and [llms.txt](llms.txt). Then run:

```bash
python3 scripts/lint.py
python3 scripts/test_bench.py
```
