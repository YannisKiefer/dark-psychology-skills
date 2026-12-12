# Dark Psychology Skills

**13 free AI agent skills for honest sales and negotiation.** Give your agent
a conversation and the terms you can actually offer. Get a short reply,
a question worth asking, or a reason to say nothing.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
![Skills](https://img.shields.io/badge/skills-13-blue)
[![Format](https://img.shields.io/badge/format-SKILL.md-green)](https://agentskills.io/specification)

> **Buyer** · “Can I get the bulk price for two stores?”
>
> **You** · “Two stores cost $800. The bulk rate starts at three, so
> three would be $960 total. If you only need two, stick with two.”

That last sentence matters. A lower price per store would cost this buyer
$160 more.

<img src="assets/banner.jpg?v=5" alt="" width="100%"/>

## Try it

Install with the [skills CLI](https://github.com/vercel-labs/skills).
Select all 13 in your agent, or start with just **deal-router**.

```bash
npx skills add YannisKiefer/dark-psychology-skills
```

Using a chat window? Paste [deal-router](skills/deal-router/SKILL.md)
and try this prompt. Replace the sample facts with your own.

> Use deal-router. A buyer asks, “Can I get the bulk price for two stores?”
> We charge $400 per store, or $320 each for three or more booked together.
> Draft one reply. Don't send it.

Give the relevant history, including corrections and contact preferences.
Remove names and private details. Keep your limits separate from the buyer's
words. See [more conversations](EXAMPLES.md).

## Pick a skill

| Skill | When to use it |
|---|---|
| [deal-router](skills/deal-router/SKILL.md) | Decide what to do next in a live conversation |
| [cold-outreach](skills/cold-outreach/SKILL.md) | Write a relevant first message |
| [discovery-power](skills/discovery-power/SKILL.md) | Find the question that would change your offer |
| [trust-from-zero](skills/trust-from-zero/SKILL.md) | Show evidence a skeptic can check |
| [price-anchor](skills/price-anchor/SKILL.md) | Quote the whole cost and compare options |
| [risk-reversal](skills/risk-reversal/SKILL.md) | Explain who pays if a trial works or fails |
| [objection-slayer](skills/objection-slayer/SKILL.md) | Address a competing bid, delay or missing feature |
| [reading-people](skills/reading-people/SKILL.md) | Interpret an ambiguous reply without guessing intent |
| [client-archetypes](skills/client-archetypes/SKILL.md) | Adapt the same offer for a different reader |
| [frame-control](skills/frame-control/SKILL.md) | Hold a boundary under pressure |
| [walk-away-power](skills/walk-away-power/SKILL.md) | Decline a deal cleanly |
| [operator-mindset](skills/operator-mindset/SKILL.md) | Review a draft before sending |
| [dark-tactics-defense](skills/dark-tactics-defense/SKILL.md) | Spot pressure, hidden costs and false deadlines |

## FAQ

**Why “dark psychology”?** The pack studies pressure tactics so you can
recognize and resist them. Our filter is simple. Would the move still
work if you explained it to the other person?

**Which agents can use it?** The files use the Agent Skills format.
The installer supports Claude Code, Codex, Cursor and OpenCode.
Each file also stands alone as plain Markdown.

**Does it close more deals?** We don't have conversion data. The
[practice cases](evals/cases.jsonl) check decisions, accuracy and tone.
A good outcome can be an informed no.

**Can I use it commercially?** Yes. Keep the [MIT license](LICENSE)
with copies or substantial portions.

[Sources](SOURCES.md) · [Contributing](CONTRIBUTING.md) · [Test a new model](IMPROVE.md)

Built by [Yannis Kiefer](https://github.com/YannisKiefer), founder of
[EcomBrain](https://ecombrain.io/?utm_source=github&utm_medium=dark-psychology-skills&utm_campaign=oss&utm_content=readme-footer).
