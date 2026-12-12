---
title: Paper finder
status: draft
---

# Paper finder

Step 2 · Research · runs in your own Claude Code · saves `2-papers.md`
{ .sa-stepline }

## Purpose

Find the latest research on what you're designing, and turn it into a few things to do differently. Clients trust a design more when it reflects what the field has learned this year, not two years ago.

## When to use it

After discovery, once you know the topic. Run it again before a big review, because new papers come out every week.

## How to use it

The paper finder is a Claude Code skill. It searches arXiv, which is free and needs no key.

1. Copy the skill into Claude Code, once:

    ```bash
    git clone https://github.com/lulu3202/solution-architect-studio.git
    mkdir -p ~/.claude/skills
    cp -r solution-architect-studio/skills/sa-papers ~/.claude/skills/
    ```

2. Open Claude Code in the folder that holds your client folders, and run:

    ```text
    /sa-papers airline rebooking agent --client monsoon-air
    ```

    With no topic, it reads **Business problem** from the client's `1-discovery.md`.

3. Read the result, then load it on [Saved work and progress](../my-work/index.md) with **Load step files** to see it next to your other steps.

The skill only lists papers the search returned, each with its arXiv link, and never searches with client names.

## What it saves

`2-papers.md` in the client folder, with the headings in [templates/2-papers.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/2-papers.md): Topic, Search used, Papers, What this means for the design, and Gaps.

## Monsoon Air example

The search found four papers on testing airline service agents. The biggest lesson: check every step the agent took, not only whether the passenger was rebooked, because many "successful" runs broke a rule on the way. Read the whole file: [examples/monsoon-air/2-papers.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/2-papers.md).

## Next step

Pick the frameworks to check the design against with [Framework picks](framework-picks.md).
