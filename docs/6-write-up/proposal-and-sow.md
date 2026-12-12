---
title: Proposal and SOW
status: draft
---

# Proposal and SOW

Step 6 · Write up · runs in your browser · saves `6-proposal.md`
{ .sa-stepline }

## Purpose

Turn the recommendation into a proposal and statement of work (SOW) the client can approve: what you'll do, what you won't, what they get, who does what and how they'll know it's done.

## When to use it

After the [solution write-up](solution-write-up.md), once the client agrees with the recommendation and asks what it takes to build.

## How to use it

1. Start from a draft: run `/sa-writeup --client <client folder> --proposal` in Claude Code and load `6-proposal.md` on the [Saved work and progress](../my-work/index.md) page. Or fill in the form below from scratch.
2. Check every section against the write-up and the earlier step files.
3. Fill in **Commercials** yourself. The skill never writes fees.
4. Use **Download PDF** for a copy you can send, after you've reviewed it.

The form saves as you type, in this browser only. Use the tabs to read it formatted (**Readable view**) or to copy it for Claude (**Markdown for Claude**).

<form class="sa-form" data-step="proposal">
<label for="proposal-client">Client<span class="sa-hint">Who the proposal is for, and who signs it off on their side.</span></label>
<textarea id="proposal-client" rows="2" data-heading="Client"></textarea>
<label for="proposal-background">Background<span class="sa-hint">The problem in the client's words, from discovery.</span></label>
<textarea id="proposal-background" rows="3" data-heading="Background"></textarea>
<label for="proposal-objectives">Objectives<span class="sa-hint">What the work will achieve, with the success measures from discovery.</span></label>
<textarea id="proposal-objectives" rows="3" data-heading="Objectives"></textarea>
<label for="proposal-in-scope">In scope<span class="sa-hint">What we will do.</span></label>
<textarea id="proposal-in-scope" rows="4" data-heading="In scope"></textarea>
<label for="proposal-out-of-scope">Out of scope<span class="sa-hint">What we won't do, so nobody assumes it.</span></label>
<textarea id="proposal-out-of-scope" rows="3" data-heading="Out of scope"></textarea>
<label for="proposal-deliverables">Deliverables<span class="sa-hint">What the client gets at the end, one line each.</span></label>
<textarea id="proposal-deliverables" rows="4" data-heading="Deliverables"></textarea>
<label for="proposal-approach-and-phases">Approach and phases<span class="sa-hint">What happens in each phase and what it hands over.</span></label>
<textarea id="proposal-approach-and-phases" rows="4" data-heading="Approach and phases"></textarea>
<label for="proposal-roles-and-responsibilities">Roles and responsibilities<span class="sa-hint">Who does what, on both sides.</span></label>
<textarea id="proposal-roles-and-responsibilities" rows="3" data-heading="Roles and responsibilities"></textarea>
<label for="proposal-assumptions">Assumptions<span class="sa-hint">What has to be true for this plan and price to hold.</span></label>
<textarea id="proposal-assumptions" rows="3" data-heading="Assumptions"></textarea>
<label for="proposal-acceptance-criteria">Acceptance criteria<span class="sa-hint">How the client decides each deliverable is done.</span></label>
<textarea id="proposal-acceptance-criteria" rows="3" data-heading="Acceptance criteria"></textarea>
<label for="proposal-commercials">Commercials<span class="sa-hint">Fees and who pays for running costs. Fill this in yourself.</span></label>
<textarea id="proposal-commercials" rows="2" data-heading="Commercials"></textarea>
<label for="proposal-risks">Risks<span class="sa-hint">The main risks to the work, and how we handle each.</span></label>
<textarea id="proposal-risks" rows="3" data-heading="Risks"></textarea>
<label for="proposal-next-steps">Next steps<span class="sa-hint">What happens once the client says yes.</span></label>
<textarea id="proposal-next-steps" rows="2" data-heading="Next steps"></textarea>
</form>

## What it saves

`6-proposal.md` in the client folder. The same headings are in [templates/6-proposal.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/6-proposal.md).

## Monsoon Air example

Monsoon Air's proposal covers a pilot on one airport's cancellations: build the agent, test it on 50 past cancellations, run it in shadow mode, then go live with the duty managers watching. It leaves out partner airlines and refunds, and the pilot's fees are left for the architect to fill in. Read the whole file: [examples/monsoon-air/6-proposal.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/6-proposal.md).

## Next step

Mark every step reviewed on [Saved work and progress](../my-work/index.md), then download the client folder.
