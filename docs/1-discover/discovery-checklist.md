---
title: Discovery checklist
status: draft
---

# Discovery checklist

Step 1 · Discover · runs in your browser · saves `1-discovery.md`
{ .sa-stepline }

## Purpose

Capture what the client needs before you design anything: the problem, the users, the data, the limits and the people who decide. Every later step reads this file.

## When to use it

In the first meetings with a client, and again whenever you learn something that changes the picture. Fill in what you know and leave the rest; the open questions are part of the result.

## How to use it

1. Pick or name your client on [Saved work and progress](../my-work/index.md). The form saves to that client.
2. Work down the questions. Short notes are fine.
3. Put anything you still need to ask under **Open questions**.

The form saves as you type, in this browser only. Use the tabs to read it formatted (**Readable view**) or to copy it for Claude (**Markdown for Claude**). **Download PDF** opens your browser's print window, where you can save a PDF.

<form class="sa-form" data-step="discovery">
<label for="discovery-client-and-context">Client and context<span class="sa-hint">Who the client is, what they do, and who you&#x27;re working with.</span></label>
<textarea id="discovery-client-and-context" rows="3" data-heading="Client and context"></textarea>
<label for="discovery-business-problem">Business problem<span class="sa-hint">The problem in their words. What hurts today, and for whom?</span></label>
<textarea id="discovery-business-problem" rows="4" data-heading="Business problem"></textarea>
<label for="discovery-users-and-their-jobs">Users and their jobs<span class="sa-hint">Who will use the solution and what each of them needs to get done.</span></label>
<textarea id="discovery-users-and-their-jobs" rows="3" data-heading="Users and their jobs"></textarea>
<label for="discovery-goals-and-success-measures">Goals and success measures<span class="sa-hint">What good looks like, with a number where you can get one.</span></label>
<textarea id="discovery-goals-and-success-measures" rows="3" data-heading="Goals and success measures"></textarea>
<label for="discovery-current-process-and-systems">Current process and systems<span class="sa-hint">How the work is done today and which systems it touches.</span></label>
<textarea id="discovery-current-process-and-systems" rows="4" data-heading="Current process and systems"></textarea>
<label for="discovery-data-sources">Data sources<span class="sa-hint">Each source: what it holds, where it lives, who owns it, how clean and how sensitive it is.</span></label>
<textarea id="discovery-data-sources" rows="4" data-heading="Data sources"></textarea>
<label for="discovery-volumes-and-performance">Volumes and performance<span class="sa-hint">Users, requests, documents or records, peak load, and how fast answers must come back.</span></label>
<textarea id="discovery-volumes-and-performance" rows="3" data-heading="Volumes and performance"></textarea>
<label for="discovery-security--privacy-and-compliance">Security, privacy and compliance<span class="sa-hint">Rules the solution must follow, personal data involved, and where data may be stored.</span></label>
<textarea id="discovery-security--privacy-and-compliance" rows="3" data-heading="Security, privacy and compliance"></textarea>
<label for="discovery-integrations">Integrations<span class="sa-hint">Systems the solution must read from or write to, and how (API, files, events).</span></label>
<textarea id="discovery-integrations" rows="3" data-heading="Integrations"></textarea>
<label for="discovery-budget-and-constraints">Budget and constraints<span class="sa-hint">Money, skills, approved clouds and tools, and anything that&#x27;s off the table.</span></label>
<textarea id="discovery-budget-and-constraints" rows="3" data-heading="Budget and constraints"></textarea>
<label for="discovery-stakeholders-and-decision-makers">Stakeholders and decision makers<span class="sa-hint">Who decides, who signs, who uses it, and who could block it.</span></label>
<textarea id="discovery-stakeholders-and-decision-makers" rows="3" data-heading="Stakeholders and decision makers"></textarea>
<label for="discovery-risks-and-unknowns">Risks and unknowns<span class="sa-hint">What could sink this, and what you still don&#x27;t know.</span></label>
<textarea id="discovery-risks-and-unknowns" rows="3" data-heading="Risks and unknowns"></textarea>
<label for="discovery-open-questions">Open questions<span class="sa-hint">Questions to take back to the client.</span></label>
<textarea id="discovery-open-questions" rows="3" data-heading="Open questions"></textarea>
</form>

## What it saves

`1-discovery.md` in the client folder, with one section per question above. The same headings are in [templates/1-discovery.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/1-discovery.md), so a file written by hand or by Claude loads straight back into this form.

## Monsoon Air example

Monsoon Air, a made-up airline, wants every passenger on a cancelled flight to get a rebooking offer within 15 minutes. Discovery found about 60 cancellations a week with up to 180 passengers each, fare rules spread across 400 pages of PDFs, and a firm rule that nobody is booked without saying yes. Read the whole file: [examples/monsoon-air/1-discovery.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/1-discovery.md).

## Next step

Step 2, Research: find recent papers with the [Paper finder](../2-research/paper-finder.md), then choose frameworks with [Framework picks](../2-research/framework-picks.md).
