---
title: 5-pillar trustworthy agent scorecard
status: draft
---

# 5-pillar trustworthy agent scorecard

Step 5 · Review · runs in your own Claude Code · saves `5-scorecard.md`
{ .sa-stepline }

## Purpose

Check the design against the 25 decisions of the five pillars (Design, Control, Recover, Prove, Operate) before anyone builds it, then score the real code once it exists. The rule is the one from the [scorecard](https://github.com/lulu3202/trustworthy-agent-scorecard): a rule that lives only in the prompt doesn't count.

## When to use it

Twice in an engagement:

- **Design plan:** after steps 3 and 4, before building. There's no code yet, so each decision is marked Planned, Not planned or N/A, with where in the code it will live.
- **Code review:** once the agent is built. The scorecard reads the code and gives each decision Yes, Partial, No or N/A, with the `file:line` that proves it.

## How to use it

### First time: install both skills

The scorecard lives in its own repo. The design plan check is a Studio skill. Copy both into Claude Code once:

```bash
git clone https://github.com/lulu3202/trustworthy-agent-scorecard.git
git clone https://github.com/lulu3202/solution-architect-studio.git
mkdir -p ~/.claude/skills
cp -r trustworthy-agent-scorecard/skills/agent-scorecard ~/.claude/skills/
cp -r solution-architect-studio/skills/sa-review ~/.claude/skills/
```

### Design plan, before code

Run it from the studio folder:

```text
/sa-review --client monsoon-air
```

It reads `3-architecture.md`, `3-decisions.md` and `4-cost.md`, and writes `5-scorecard.md` with the headings below. It never gives a score, because a plan isn't code. Its first gap is the first decision the design doesn't cover yet.

### Code review, once the agent is built

Open Claude Code in the agent's own repo and run:

```text
/agent-scorecard
```

Copy the score and first fix into **Code review** below. To keep the whole scorecard, ask Claude Code to save it as `5-scorecard-code.md` in the client folder. The scorecard never edits the repo it reviews.

You can also fill in or correct the form yourself. It saves as you type, in this browser only.

<form class="sa-form" data-step="scorecard">
<label for="scorecard-agent">Agent<span class="sa-hint">What the agent does, its tools, and which tools change things.</span></label>
<textarea id="scorecard-agent" rows="2" data-heading="Agent"></textarea>
<label for="scorecard-stage">Stage<span class="sa-hint">Design plan (before code) or Code review (after /agent-scorecard).</span></label>
<input type="text" id="scorecard-stage" data-heading="Stage">
<label for="scorecard-design">Design<span class="sa-hint">D1 to D5, one line each: Planned, Not planned or N/A, and where in code.</span></label>
<textarea id="scorecard-design" rows="5" data-heading="Design"></textarea>
<label for="scorecard-control">Control<span class="sa-hint">C1 to C5, one line each.</span></label>
<textarea id="scorecard-control" rows="5" data-heading="Control"></textarea>
<label for="scorecard-recover">Recover<span class="sa-hint">R1 to R5, one line each.</span></label>
<textarea id="scorecard-recover" rows="5" data-heading="Recover"></textarea>
<label for="scorecard-prove">Prove<span class="sa-hint">P1 to P5, one line each.</span></label>
<textarea id="scorecard-prove" rows="5" data-heading="Prove"></textarea>
<label for="scorecard-operate">Operate<span class="sa-hint">O1 to O5, one line each.</span></label>
<textarea id="scorecard-operate" rows="5" data-heading="Operate"></textarea>
<label for="scorecard-first-gap">First gap<span class="sa-hint">The first decision that isn't Planned, in order D1 to O5, as a change to the design.</span></label>
<textarea id="scorecard-first-gap" rows="3" data-heading="First gap"></textarea>
<label for="scorecard-code-review">Code review<span class="sa-hint">Once the agent is built: the score and first fix from /agent-scorecard. Not run yet, otherwise.</span></label>
<textarea id="scorecard-code-review" rows="2" data-heading="Code review"></textarea>
<label for="scorecard-not-checked">Not checked<span class="sa-hint">What this review couldn't check.</span></label>
<textarea id="scorecard-not-checked" rows="2" data-heading="Not checked"></textarea>
</form>

## What it saves

`5-scorecard.md` in the client folder. The same headings are in [templates/5-scorecard.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/5-scorecard.md). The 25 decisions use the scorecard's own short names, so the plan and the later code review line up row by row.

## Monsoon Air example

Monsoon Air's design plan covers 5 of the 25 decisions, mostly the passenger's Accept, the duty manager's approval and the logs. The first gap is D2: the ₹5,000 voucher limit and the seat hold are only in the decision records, so nothing in code stops the agent going past them. Most of Recover, Prove and Operate isn't in the design yet, which is normal for a first design and is what this check is for. Read the whole file: [examples/monsoon-air/5-scorecard.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/5-scorecard.md).

## Next step

Step 6, Write up: compile the [solution write-up](../6-write-up/solution-write-up.md), then the [proposal and SOW](../6-write-up/proposal-and-sow.md).
