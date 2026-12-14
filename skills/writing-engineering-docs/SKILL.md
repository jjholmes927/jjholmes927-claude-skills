---
name: writing-engineering-docs
description: "Draft, restructure or review engineering proposals, RFCs, technical designs and rollout plans. Help readers understand the problem, evaluate the approach and decide what to do next. Use the dedicated formats for PR descriptions and short updates."
---

# Writing engineering docs

**Write in the order a reader needs to understand the decision.** Start with what someone should be able to do, what gets in their way and why it matters. Let readers agree on the problem even if they disagree with the proposed solution.

## Find the right starting point

Identify who will read this, what they already know and what they need to decide. Use the current system, the author’s draft and the available evidence. Keep their language for the parts they know best, especially the friction people experience day to day.

If the opening names a tool or a project, ask what would still need solving if we dropped that idea. Open with that outcome. Acknowledge what already works, where it stops helping and why the gap matters now.

## Choose the detail the reader needs

Use these as prompts. Give each section a job and skip questions the reader can already answer.

- **Proposal or RFC** — What outcome do we want? What would convince us we’d achieved it? Group the proposal around those questions. For each part, connect what we have, what’s missing, what we’d change and what that would let us prove.
- **Technical design** — Start from the decision the team needs to make. Explain the relevant behaviour of the existing system and why it falls short. Walk one concrete case through the proposed change. Show where it could fail, what it costs to maintain, and how we’d tell whether it worked. Compare credible alternatives on the same criteria when a choice is still open.
- **Rollout plan** — Explain why the work comes in this order. Name dependencies, what can happen in parallel and the evidence needed to advance, hold or reverse each step. Separate the decision requested now from later commitments.

For example, a proposal might open with “Two people can both get a confirmation for the last seat.” A technical design could follow two simultaneous bookings through the existing availability check, explain why both can pass, then show where the proposed system decides who gets the seat. A useful test checks the booking record and what each person was told.

## Make the reasoning easy to scan

- Write like an engineer explaining a decision to a colleague. Use plain language, short paragraphs and headings that tell a story when skimmed. Use a table for comparisons or a diagram for a flow when it makes the explanation clearer.
- Put evidence beside the claim it supports. Explain what a number measures and what it leaves out. Distinguish observations, assumptions, proposals and open questions. Keep examples clearly illustrative.
- Preserve the reasoning when shortening. Cut repeated conclusions, investigation chronology and file inventories first. Keep any uncertainty that could change the decision in the main text.
- Where strategy and implementation have different audiences, keep the decision and rationale together. Put mechanics in an expandable section or a linked technical page if the scope allows. Each detail should have one home.

## Read it back

Skim the opening and headings. Can a new reader explain the problem, why the current approach falls short and what decision is needed? Can an engineer find the trade-off, the failure case and the evidence that would change the recommendation? On a rewrite, check that the author’s intent, factual qualifications and useful links survived.
