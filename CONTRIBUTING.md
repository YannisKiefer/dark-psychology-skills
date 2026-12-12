# Contributing

Would your advice still work if you explained it to the other person?

Start with a conversation where the current skill falls short. Replace
real people, businesses and amounts with fictional ones. Add a case in
[evals/cases.jsonl](evals/cases.jsonl) with a unique ID, primary skill
(or `null` for unrelated tasks), prompt and observable pass criteria.

Edit the smallest useful part. Keep each skill usable on its own. Use
original wording, plain English, a concrete example and a limit on when
the advice helps. Give every example enough context to justify its claims.

Keep `skills/<name>/SKILL.md` at 120 lines or fewer. Use two plain YAML fields
in order, `name` matching the folder and `description` starting with
“Use this when”. Include a title and at least two sections. For a new skill,
update the router, README count and table, and llms.txt.

Run `python3 scripts/lint.py` and `python3 scripts/test_compare.py` from the repo root. Follow [the comparison
guide](IMPROVE.md) and include the failing example, revised reply and
anything that got worse. Keep private transcripts out of Git.
