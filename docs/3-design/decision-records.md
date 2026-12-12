---
title: Decision records
status: draft
---

# Decision records

Step 3 · Design · runs in your browser · saves `3-decisions.md`
{ .sa-stepline }

## Purpose

Write down each design choice that matters, what you weighed and why you chose it. When someone asks "why did we do it this way?" months later, the answer is here.

## When to use it

Whenever you make a choice that's hard to undo or that someone could reasonably argue against: a cloud service, a model, a human approval step, a data store.

## How to use it

1. Add one line per decision to the **Decision log**, with its status: Proposed, Accepted or Replaced.
2. Fill in one box per decision, using the shape shown in the empty box.
3. When a decision is replaced, keep it and change its status, so the history stays readable.

The form saves as you type, in this browser only. Use the tabs to read it formatted (**Readable view**) or to copy it for Claude (**Markdown for Claude**). **Download PDF** opens your browser's print window, where you can save a PDF.

<form class="sa-form" data-step="decisions">
<label for="decisions-decision-log">Decision log<span class="sa-hint">One line per decision: number, what you decided, and its status (Proposed, Accepted or Replaced).</span></label>
<textarea id="decisions-decision-log" rows="4" data-heading="Decision log"></textarea>
<label for="decisions-decision-1">Decision 1<span class="sa-hint">Context, options, what you chose and why, trade-offs, status.</span></label>
<textarea id="decisions-decision-1" rows="6" data-heading="Decision 1" placeholder="- Context: &#10;- Options: &#10;- We chose: &#10;- Because: &#10;- Trade-offs: &#10;- Status: Proposed"></textarea>
<label for="decisions-decision-2">Decision 2<span class="sa-hint">Same shape as Decision 1.</span></label>
<textarea id="decisions-decision-2" rows="6" data-heading="Decision 2" placeholder="- Context: &#10;- Options: &#10;- We chose: &#10;- Because: &#10;- Trade-offs: &#10;- Status: Proposed"></textarea>
<label for="decisions-decision-3">Decision 3<span class="sa-hint">Same shape as Decision 1.</span></label>
<textarea id="decisions-decision-3" rows="6" data-heading="Decision 3" placeholder="- Context: &#10;- Options: &#10;- We chose: &#10;- Because: &#10;- Trade-offs: &#10;- Status: Proposed"></textarea>
<label for="decisions-decision-4">Decision 4<span class="sa-hint">Leave empty if you don&#x27;t need it.</span></label>
<textarea id="decisions-decision-4" rows="4" data-heading="Decision 4" placeholder="- Context: &#10;- Options: &#10;- We chose: &#10;- Because: &#10;- Trade-offs: &#10;- Status: Proposed"></textarea>
<label for="decisions-decision-5">Decision 5<span class="sa-hint">Leave empty if you don&#x27;t need it.</span></label>
<textarea id="decisions-decision-5" rows="4" data-heading="Decision 5" placeholder="- Context: &#10;- Options: &#10;- We chose: &#10;- Because: &#10;- Trade-offs: &#10;- Status: Proposed"></textarea>
</form>

## What it saves

`3-decisions.md` in the client folder. The same headings are in [templates/3-decisions.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/3-decisions.md).

## Monsoon Air example

Monsoon Air records four decisions: use the managed agent service on OCI, book only after the passenger taps Accept, send vouchers over ₹5,000 to a duty manager, and keep the fare rules in Oracle AI Database 26ai. Read the whole file: [examples/monsoon-air/3-decisions.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/3-decisions.md).

## Next step

Step 4, Cost: estimate what the design costs to run with the [AI Cost Advisor](../4-cost/cost-advisor.md).
