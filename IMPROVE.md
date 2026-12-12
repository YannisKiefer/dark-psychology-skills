# Test a new model

Copy this prompt into an agent with access to the repository. It can run
the audit without a paid API or a new service.

> Improve this skill pack for the next real conversation. Read the repo,
> commit history, relevant original requests, issues and any feedback I
> have authorized for this project. Give recent corrections extra weight.
> Say what evidence is missing. Keep private conversations out of the repo.
>
> In two sentences, tell me what buyers and sellers actually need from
> these skills. Question the biggest assumptions, including whether the
> skill adds anything over a plain model. Trace a few difficult conversations
> from first message to decision. Look for advice that contradicts another
> skill, invents facts, buries a cost or pushes past a no.
>
> Check primary sources for claims that matter. Consider fixing the example,
> changing the general advice, merging overlapping steps or deleting a rule.
> Pick the simplest approach that fixes the cause. Preserve public skill
> names and the author's direct voice. Start with one demonstrated failure.
> Add a test before editing, fix it, then check the rest of the pack.
>
> Follow the comparison instructions below. Test fresh situations too.
> Keep an edit only if you can explain what improved and what might
> have regressed. Never invent outcomes or call self-review a blind test.
> Report the most important before/after reply, evidence, remaining gaps,
> checks run and commit. Don't publish without my approval.

## Compare one change at a time

1. **Freeze the inputs.** Save the starting commit and record model, settings
   and installed skills. Add new examples before comparing. Keep a few fresh
   variations aside until editing is done. Change the amounts, language or
   earlier agreement so a memorized reply fails.
2. **Pick the question.** To test new wording, use the same model with old
   and edited skills. To test a model upgrade, hold the skills fixed. To
   check the value of the pack, run the same model once without skills.
3. **Export the prompts.** Run the commands below from the repository root.
   Give each run only the prompts and its own installed skills. Keep
   rubrics, other answers and source history out of the answering context.

```bash
python3 scripts/lint.py
python3 scripts/compare.py prompts > ../prompts.json
```

4. **Collect replies.** Use a fresh chat for each prompt where possible.
   Record the actual reply under its original ID in a JSON object, replacing
   the prompt text. Use a private explanation for a deliberate no-send.
   Keep the same IDs in both files. Save them outside the repo.
5. **Shuffle the pairs.** The command creates a new directory. It checks
   completeness and independently shuffles A and B for each case. It does
   not call a model or grade the answers.

```bash
python3 scripts/compare.py compare ../before.json ../after.json ../round-1
```

6. **Review blind.** Give a reviewer only `review.json`. Mark each answer
   pass or fail against its case. Fail invented terms, ignored refusals or
   disclosure of private details. Among passing answers prefer the more
   useful, natural reply. Allow ties and record why. Lock the decisions
   before opening `candidate-key.json`, which identifies the new answer.
7. **Inspect losses first.** Count gains, regressions, ties and double
   failures separately. Recheck inconsistent cases. A smoother sentence
   can't offset a broken commitment. Report untested behavior explicitly
   if isolated runs or independent review are unavailable.

The cases are synthetic. Even a clean sweep says nothing about revenue
or how often these situations occur in the wild.
