---
title: Framework picks
status: draft
---

# Framework picks

Step 2 · Research · runs in your own Claude Code · saves `2-frameworks.md`
{ .sa-stepline }

## Purpose

Choose the three to five frameworks and playbooks this client's design should be checked against, and turn them into specific questions for the Design, Cost and Review steps.

## When to use it

After discovery, before you design. Run it again if the design changes cloud or adds tools that act on their own.

## How to use it

Framework picks is a Claude Code skill that reads the [Frameworks library](../library/frameworks.md).

1. Copy the skill into Claude Code, once (skip the clone if you did it for the paper finder):

    ```bash
    git clone https://github.com/lulu3202/solution-architect-studio.git
    mkdir -p ~/.claude/skills
    cp -r solution-architect-studio/skills/sa-frameworks ~/.claude/skills/
    ```

2. Run it from the studio folder, so it can read the library:

    ```text
    /sa-frameworks recommend --client monsoon-air
    ```

3. To check the library for newer versions and new frameworks, run `/sa-frameworks update`. It shows you every change before saving anything.

## What it saves

`2-frameworks.md` in the client folder, with the headings in [templates/2-frameworks.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/2-frameworks.md): What we're checking against, Picks, Checks to run, and Not picked.

## Monsoon Air example

Monsoon Air's picks are Anthropic's agent playbook, Oracle's Well-Architected Framework for OCI, the OWASP Top 10 for Agentic Applications and the 5-pillar scorecard. The checks include whether a passenger's message could trick the agent into a bigger voucher. Read the whole file: [examples/monsoon-air/2-frameworks.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/2-frameworks.md).

## Next step

Step 3, Design: start with [Architecture choice](../3-design/architecture-choice.md).
