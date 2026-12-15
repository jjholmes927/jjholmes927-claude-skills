---
name: writing-engineering-docs
description: "Draft, restructure or review engineering proposals, RFCs, technical designs and rollout plans. Help readers understand the problem, evaluate the approach and decide what to do next. Use the dedicated formats for PR descriptions and short updates."
---

# Writing engineering docs

**Write in the order a reader needs to understand the decision.** Start with what someone should be able to do, what gets in their way and why it matters. Let readers agree on the problem even if they disagree with the proposed solution.

## Find the right starting point

Who’s reading this and what do they need to decide? If the opening names a tool or describes one bug, ask what we’d still need to solve without the tool or once we’ve fixed the bug.

Use the draft and the current system to explain what works today, where we struggle day to day and why. Ask a question if it makes the gap clearer. “If a bug we fixed two years ago crept back in tomorrow, would our tests catch it?” Say what we know or how we’d find out.

## Keep the author’s voice

Write like an engineer talking a colleague through their thinking. Default to British English, “we” and contractions. On a rewrite, follow the author’s vocabulary, rhythm and level of formality. Fix typos and clarify awkward sentences. Keep the candid bits, especially where they’ve explained what’s frustrating or hard to tell.

Keep agreements and suggestions distinct. “We’ve agreed to test this on real devices. We could start with the phones we already have.” If you’re recommending something, say why, where input would help and what would change your mind.

## Choose the detail the reader needs

Use these as prompts and skip questions the reader can already answer.

- **Proposal or RFC** — What outcome do we want? What would convince us we’d achieved it? For each part, connect what we have, what’s missing, what we’d change and what that would let us prove.
- **Technical design** — Once readers understand the wider problem, walk one case through the proposed change. What does someone do, what happens underneath and what do they see if it goes wrong? Show how we’d check the outcome. What will it cost to maintain? Compare options on the same criteria if the choice is open.
- **Rollout plan** — Explain the order, dependencies and what can happen in parallel. What evidence would make us advance, pause or roll back? Separate the decision needed now from later commitments.

For example, two people can both get a confirmation for the last seat if both check availability before either books. We could have the database enforce one booking per seat per show. Try booking simultaneously. Check there’s one booking, one confirmation and a clear message to the other person that the seat’s gone.

## Make the reasoning easy to scan

- Open longer docs with a short TLDR covering what we’re proposing, why and what’s in scope. Flag any plan this replaces and link to the detail.
- Give each short paragraph one idea. Put bold headings on their own line. **What?** and **Why?** work when they help someone skim. Use tables for comparisons and diagrams for flows.
- Link evidence beside the claim. Explain what a number measures and what it leaves out. Label assumptions and illustrative examples.
- Cut repetition, investigation chronology and file lists first. Keep uncertainty that affects the decision visible. If the audiences differ, put implementation details in an expandable section or linked technical page. Give each detail one home.

## Read it back

Skim the opening and headings. Is the problem clear? Can readers tell what’s agreed, proposed and still open? Can an engineer find the trade-off, failure case and evidence?

Read the rewrite aloud. Would the author say it that way? Check their meaning, qualifications and useful links survived.
