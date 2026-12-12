---
title: Solution write-up
status: draft
---

# Solution write-up

Step 6 · Write up · runs in your own Claude Code, then a Claude Doc · saves `6-writeup.md`
{ .sa-stepline }

## Purpose

Turn the five earlier steps into one document a client can read: the problem, what you recommend, how it works, what it costs and how it stays safe. Every fact in it comes from the client folder, so the write-up never says more than the work behind it.

## When to use it

At the end, once steps 1 to 5 are filled in and you've marked them reviewed. Run it again after you change an earlier step.

## How to use it

The write-up is a Claude Code skill that reads every file in the client folder.

1. Copy the skill into Claude Code, once (skip the clone if you already have the studio repo):

    ```bash
    git clone https://github.com/lulu3202/solution-architect-studio.git
    mkdir -p ~/.claude/skills
    cp -r solution-architect-studio/skills/sa-writeup ~/.claude/skills/
    ```

2. Run it from the studio folder:

    ```text
    /sa-writeup --client monsoon-air
    ```

    It lists any step that isn't marked **Reviewed by you** and asks before going on.

3. Review it as a Claude Doc: upload `6-writeup.md` to a Claude chat and ask Claude to make it a doc. You can highlight and comment there instead of reading raw Markdown.
4. Fix anything in the earlier step files, not only in the write-up, then run it again, so the files and the write-up agree.

To draft the proposal from the same files, run `/sa-writeup --client monsoon-air --proposal`. It fills in everything in [Proposal and SOW](proposal-and-sow.md) except the fees.

## What it saves

`6-writeup.md` in the client folder, with the headings in [templates/6-writeup.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/6-writeup.md): Summary, The problem, What we recommend, How it works, Key decisions, What it costs, How we keep it safe, Risks and open questions, What it's based on, and Next steps.

## Monsoon Air example

Monsoon Air's write-up recommends a rebooking agent on OCI that offers every passenger a new flight within 15 minutes and books only when they tap Accept. It gives the running cost as an estimate to settle once OCI's own prices are in, and it says plainly that the safety plan covers 5 of the 25 decisions so far. Read the whole file: [examples/monsoon-air/6-writeup.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/6-writeup.md).

## Next step

Draft the [Proposal and SOW](proposal-and-sow.md) for the client to approve.
