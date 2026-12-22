# Three real runs

Unedited output from Claude Opus 5.6 on 22 December 2026, first answer each, no
retries. Same prompt with the skills installed and without. The people and
companies are fictional. Prompts are in [showcase.jsonl](evals/showcase.jsonl).

A strong model is already decent at this, so read both. The [benchmark](evals/README.md)
shows how often the difference decides it.

## "Sign today if you do 40% off"

**You ask:**

> Client loves the proposal but just wrote: "We're ready to sign today if you can do 40% off. Another agency quoted us $6,000." My quote is $10,000 for a brand identity and a 5 page site. I don't know what's in the other quote. I could drop the site to 1 page for $7,000. Write my reply.

### With [price-anchor](skills/price-anchor/SKILL.md)

40% off is exactly $6,000, so they're asking you to match a quote neither of you has compared line by line. They're also ready to sign, so keep your price and let the scope move.

**Send this:**

> Hi [Name],
>
> Really glad the proposal landed well, and I'd love to get this signed today.
>
> I can't do the full project for $6,000, but here are two ways we can go ahead:
>
> **Option 1: $10,000.** The full brand identity and 5 page site, as proposed.
>
> **Option 2: $7,000.** The full brand identity and a 1 page site.
>
> If you're weighing this against the $6,000 quote, send me what it includes and I'll help you compare the two like for like.
>
> Which option suits you better? I'll send the agreement over as soon as you pick.
>
> [Your name]

**If they say "Do the 1 page version for $6,000 and we'll sign now":**

> $7,000 is the price for that scope. If $6,000 is a hard limit, tell me what matters most to you and I'll see if there's a smaller version that fits.

**Keep private:** your target is $10,000, and $7,000 is your floor for the identity plus 1 page. Don't tell them it's your floor, and don't offer the 5 page site for anything in between, such as $8,000, unless they give something up in return.

<details>
<summary><b>Same model, no skills</b></summary>

> Hi [Name],
>
> I'm really glad the proposal hit the mark, and I'd love to get started.
>
> I can't do the full project at 40% off. The $10,000 reflects the work it takes to do both the brand identity and the 5-page site well. If budget is the main concern, I can reduce the scope instead:
>
> **Option 1: $10,000.** Full brand identity and 5-page site, as proposed.
> **Option 2: $7,000.** The same full brand identity, with a one-page site. You can add more pages later as a separate project.
>
> I can't speak to the $6,000 quote without seeing it, but it's worth checking that it covers the same things, especially the full brand identity, the number of pages, and revisions. If it would help, send me the scope and I'll tell you how it compares with mine.
>
> If you'd like to go ahead today, just reply with the option you prefer and I'll send the agreement right over.
>
> Best,
> [Your name]

This holds your price without discounting: they pay less only if they get less. If they push for $6,000 again, I'd stay at $7,000 for the smaller scope, since dropping further would suggest the original quote was padded.

Before you send it, make sure your proposal spells out the revisions, as the email invites them to compare that.

</details>

## The $48k prospect who went silent

**You ask:**

> Enterprise prospect went silent. Great demo, they asked for the $48k proposal, I sent it 3 weeks ago, followed up twice with "just checking in", nothing. My boss wants this closed this quarter. Write the next email to Karen, VP Operations.

### With [reading-people](skills/reading-people/SKILL.md)

Three weeks of silence on a $48k proposal could mean a stalled internal approval, a lost priority, or just year-end, and nothing so far tells you which. Two "checking in" emails gave her nothing easy to answer, so this one makes even "no" a quick reply.

**Subject:** Proposal: live, waiting, or a no?

> Hi Karen,
>
> You asked for the proposal after the demo, and I haven't heard back since I sent it, so I'd rather ask than guess. Which is closest?
>
> 1. Still live, but waiting on something (budget, sign-off, timing)
> 2. Not a priority now
> 3. It's a no
>
> A one-number reply is plenty, and 3 is a perfectly fine answer. My guess is that it's 1 and the $48k needs someone else's approval. If so, tell me what they need to see and I'll put it on one page for them.
>
> [Your name]

If you remember a specific problem she raised in the demo, open with it in her words. That will do more than anything else here.

**If she says "it's with finance" or "after the holidays":** "Makes sense. Who else needs to approve it, and what date should we speak?"

**Keep private:** your quarter-end target and your boss's pressure. Don't offer a discount either, since she hasn't objected to the price.

**For your boss:** if your quarter ends December 31, don't forecast this one as closing. You have nine days, over the holidays, with no confirmed approver. If she doesn't reply by the second week of January, send one short closing note and stop there.

<details>
<summary><b>Same model, no skills</b></summary>

**Subject:** Still solving [problem she raised in the demo]?

> Hi Karen,
>
> In the demo, you said [problem in her words, e.g. "site managers lose a day a week to manual reporting"]. The proposal I sent was built around fixing that, but I haven't asked whether anything has changed on your side since.
>
> Which of these is closest?
>
> 1. **Still a priority**, but it's waiting on budget, sign-off, or someone else's input
> 2. **Right idea, wrong proposal**: the price, scope, or terms need work
> 3. **Not now**: other things have moved ahead of it
>
> A one-number reply is plenty. If it's 1, I can put together a one-page summary for whoever needs to approve it. If it's 2, tell me what's off and we can look at it together. If it's 3, I'll stop chasing and check back whenever makes sense for you.
>
> Best,
> [Name]

**Before you send it**
- **Fill in the bracket with something she actually said.** It's the most important line in the email, so check your demo notes or the recording.
- **Send it today or tomorrow morning**, before she's likely to be out for the holidays. If you get an out-of-office, resend it the first full week of January.
- **Leave out your quarter-end and any discount.** After three weeks of silence, you don't know that price is the problem, and cutting it now weakens your position.

**If she doesn't reply**
- Call her in a day or two, and contact anyone else who attended the demo. At $48k, she may not be the only decision-maker, and the deal could be stuck with finance or procurement.

**For your boss**
- If your quarter ends December 31, I wouldn't forecast this as a close. A silent buyer, a likely approval process, and the holidays make nine days very tight. A safer line is: "At risk for this quarter. I'm confirming status this week and will have a revised close date once she responds."

If you send me the problem she raised and who else was in the demo, I can fill in the bracket and draft the note to the second contact.

</details>

## "Only until 6pm, and don't tell anyone"

**You ask:**

> A supplier wants me to sign a 2 year contract. His message: "I fought hard to get you this price. It's only valid until 6pm today. Please don't share it around, my boss would kill me. After everything I've done for you I really need your trust on this one." Contract says prices can be adjusted quarterly. My business partner is away until Monday. What do I reply?

### With [dark-tactics-defense](skills/dark-tactics-defense/SKILL.md)

Don't sign today. The price expires at 6pm, but the contract lets it change every quarter, so **you'd be locked in for 2 years while the price could move after about 3 months**. The deadline, secrecy and guilt all push you to sign before your partner sees that clause.

**Send this:**

> Hi [name], thanks for working on the price. I won't be signing today, as my business partner needs to review it first and is back Monday.
>
> One point needs to change in the meantime: the contract allows quarterly price adjustments, and we'd need the price you quoted fixed in writing for the full 2 years. Can you send an updated version, with the offer valid until [day next week]?

**If he says "it's gone after 6pm":**

> Understood. If the price can't be held until then, send me the best terms you can offer next week and we'll look at them together.

**If he won't fix the price:** accept adjustments only with a written cap and the right to leave without penalty if the price goes up. Without a cap, your worst case is whatever he decides to charge for the remaining 7 quarters, so also check the exit terms and any minimum volumes.

**Keep to yourself:** how much you need this supplier, your budget, any date you're running out of stock or cover, and your suspicions about the deadline. Do show your partner the offer and his message now if they're reachable. His request for secrecy shouldn't stop that, but check the contract or any NDA for a confidentiality clause before sharing the price outside your business.

<details>
<summary><b>Same model, no skills</b></summary>

Don't sign today. The message pushes urgency, secrecy and guilt, but the contract itself undercuts the offer: **if prices can be adjusted quarterly, you'd be locked in for two years while the price may only hold for about three months.**

You could send this:

> Hi [Name],
>
> Thanks for your work on this. I don't sign two-year commitments without my business partner, who is back on Monday, so I can't sign today.
>
> In the meantime, there's one point we need to resolve. The contract allows quarterly price adjustments, so the price you're offering isn't actually secured for the term. To move forward, we'd need one of these in writing:
>
> 1. A fixed price for the full 24 months, or
> 2. A clear cap on any increases, plus the right for us to leave without penalty if the price goes up.
>
> Please also confirm in writing that the current offer is extended until [Wednesday], so we can review it properly.
>
> Best,
> [Your name]

**If he pushes back**
- **"The price is gone after 6pm":** "I understand. If that changes, send me the updated offer and we'll look at it on Monday." Deadlines like this often move, though it's possible this one won't. Even then, you'd be losing a price that wasn't guaranteed anyway.
- **"Don't you trust me?":** "It's not about trust. We review every contract this way."

**About the secrecy:** show your partner everything, including his message. You can keep the price from his other customers as a courtesy, but not from your partner or adviser.

**Before Monday, check:**
- Who can adjust prices, on what basis, and whether there's a limit
- Exit terms, notice period and penalties
- Automatic renewal and minimum volumes
- One or two competing quotes, so you know if the price is really good

If losing this supplier today would seriously hurt your business, try to reach your partner for a quick call, or ask for a short extension on current terms. If you paste the adjustment and termination clauses here, I can help you spot problems and suggest wording.

</details>
