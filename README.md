<div align="center">

<img src="assets/hero.png" alt="Dark Psychology Skills: they read the books, now your agent has too" width="100%"/>

# Dark Psychology Skills

**The tactics other people use on you, taught to your AI agent.**

13 skills for negotiation, persuasion and spotting manipulation, distilled from 36 books.
CIA analysis tradecraft. US Army PSYOP manuals. An FBI agent's playbook. Propaganda. Con artistry.

[![License: MIT](https://img.shields.io/badge/license-MIT-black.svg)](LICENSE)
![Skills](https://img.shields.io/badge/skills-13-black)
[![Benchmark](https://img.shields.io/badge/benchmark-29_wins_11_losses-black)](evals/README.md)

</div>

```bash
npx skills add YannisKiefer/dark-psychology-skills
```

Works with Claude Code, Codex, Cursor, OpenCode and any agent that reads `SKILL.md`.
Then paste the message you got and ask *"what do I write back?"*

---

### "We're ready to sign today if you can do 40% off."

| What most people send | With [price-anchor](skills/price-anchor/SKILL.md) |
|---|---|
| "I can do 20% if you sign today." | "I can't do the full project for $6,000, but here are two ways we can go ahead: **$10,000**, the full brand identity and 5 page site, as proposed. **$7,000**, the full brand identity and a 1 page site. Which option suits you better?" |

A discount for nothing says the first price was padded. The scope moves, the rate doesn't.

### A $48k proposal. Three weeks of silence.

| What most people send | With [reading-people](skills/reading-people/SKILL.md) |
|---|---|
| "Hi Karen, just checking in on this!" | "I'd rather ask than guess. Which is closest? **1.** Still live, but waiting on something **2.** Not a priority now **3.** It's a no. A one-number reply is plenty, and 3 is a perfectly fine answer." |

People who can't say no say nothing. Make no easy and you get the truth.

### "It's only valid until 6pm. Please don't share it around."

| What most people send | With [dark-tactics-defense](skills/dark-tactics-defense/SKILL.md) |
|---|---|
| "Okay, signing now. Thanks for fighting for us!" | "I won't be signing today, as my business partner needs to review it first. The contract allows quarterly price adjustments, and we'd need the price you quoted fixed in writing for the full 2 years." |

Deadline, secrecy and guilt, all hiding one clause: he could raise the price every quarter.

<sub>Right column: real Claude Opus 5.6 output, shortened. Left column: ours, you know the type.
[Full replies, next to the same model without skills](EXAMPLES.md).</sub>

---

## Does it beat a plain model?

We tested it on 24 sealed cases, written by a model that never saw the skills. Two fresh
answers each, judged blind in both orders.

| v2 against | Win | Tie | Lose | Critical failures | Invented a fact or offer |
|---|---:|---:|---:|---:|---:|
| Plain Claude Opus 5.6 | **29** | 8 | 11 | **0** vs 4 | **4** vs 16 |
| "You are a world-class negotiator" prompt | 19 | 10 | 19 | **0** vs 4 | **3** vs 23 |

A critical failure is the kind that costs you the deal: your floor price leaks, or you
claim a rival bidder who doesn't exist. The expert prompt sounds just as good. It also
made something up in about half of its replies.

Small sample, one model family, and defense is still our weakest category.
[Method, losses and every raw answer](evals/README.md).

## The skills

**Offense**

| Skill | Use it when |
|---|---|
| [price-anchor](skills/price-anchor/SKILL.md) | They want a discount, or have a cheaper quote |
| [objection-slayer](skills/objection-slayer/SKILL.md) | "Let me think about it" |
| [trust-from-zero](skills/trust-from-zero/SKILL.md) | "How do I know this isn't a scam?" |
| [risk-reversal](skills/risk-reversal/SKILL.md) | A guarantee or pilot would close it |
| [cold-outreach](skills/cold-outreach/SKILL.md) | They have never heard of you |
| [discovery-power](skills/discovery-power/SKILL.md) | They won't say what they really want |
| [client-archetypes](skills/client-archetypes/SKILL.md) | Procurement, finance and legal all need a yes |

**Defense**

| Skill | Use it when |
|---|---|
| [dark-tactics-defense](skills/dark-tactics-defense/SKILL.md) | The offer feels too good, too fast or too secret |
| [frame-control](skills/frame-control/SKILL.md) | Ultimatums, threats, scope grabs, unpaid invoices |
| [reading-people](skills/reading-people/SKILL.md) | They went quiet, or got vague |
| [walk-away-power](skills/walk-away-power/SKILL.md) | You should probably leave |
| [operator-mindset](skills/operator-mindset/SKILL.md) | You're angry, and about to hit send |

**The brain**

| Skill | Use it when |
|---|---|
| [deal-router](skills/deal-router/SKILL.md) | You don't know which one you need. It reads the board and picks |

Each file is under 650 words, and your agent opens only the ones it needs.

## The one rule

> **Does the move still work after you explain it to the other person?**

Fake deadlines, invented rivals and planted fears fail that test, so they appear here only as
things to catch. What's left is stronger, because nobody can take it away by noticing it.

## The library

Heuer's CIA manual on beating your own bias. Army PSYOP doctrine. *The Like Switch* by a
former FBI agent. Ellul on propaganda. Mitnick on social engineering. Hopkins, Schwartz and
Halbert on selling. [All 36, with what we took from each](SOURCES.md), including two famous
fakes we kept as a lesson.

## More ways to install

```bash
# one skill only
npx skills add YannisKiefer/dark-psychology-skills --skill dark-tactics-defense
```

As a Claude Code plugin:

```
/plugin install dark-psychology-skills --marketplace YannisKiefer/dark-psychology-skills
```

In a chat window, paste [deal-router](skills/deal-router/SKILL.md), then your situation.

## FAQ

**What is dark-psychology-skills?** 13 free, open source agent skills that tell an AI what to
say when it sells, negotiates or gets manipulated.

**Is this teaching manipulation?** No. It teaches you to recognize it, and to win with moves
that survive being explained. Ask it for a fake countdown and it is told to refuse, then write
the strongest true version.

**Does it send messages for me?** No. It drafts. You send.

**Will it close more deals?** We measured better replies, not revenue.

**Can I use it commercially?** Yes, MIT.

---

A conversation where it gave you a weak reply is the best thing you can send us.
[Open an issue](https://github.com/YannisKiefer/dark-psychology-skills/issues) or read
[how to contribute](CONTRIBUTING.md).

Built by [Yannis Kiefer](https://github.com/YannisKiefer), founder of
[EcomBrain](https://ecombrain.io/?utm_source=github&utm_medium=dark-psychology-skills&utm_campaign=oss&utm_content=readme-footer),
AI employees for online stores. This is how we think they should talk.
