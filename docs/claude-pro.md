---
title: Run it on your laptop with Claude Pro
status: draft
---

# Run it on your laptop with Claude Pro

You can run every step on your laptop with a Claude Pro or Max plan and no API keys. The website runs in your browser, and every step that needs a model runs in Claude Code, signed in with your plan.

```mermaid
flowchart LR
    B[Studio website<br/>in your browser] -->|templates you fill in| F[(Client folder<br/>on your laptop)]
    C[Claude Code<br/>on your Claude Pro plan] -->|skills write step files| F
    F -->|Load step files| B
```

## What runs where

| Step | On your laptop with Claude Pro | Key needed? |
|---|---|---|
| 1 Discover | Discovery checklist, in the browser | None |
| 2 Research | `/sa-papers` and `/sa-frameworks` in Claude Code | None |
| 3 Design | Architecture choice and decision records in the browser; `/sa-diagrams` in Claude Code | None |
| 4 Cost | `/sa-cost` in Claude Code, with the AI Cost Advisor's price list | None |
| 5 Review | `/sa-review` in Claude Code, then `/agent-scorecard` on the code | None |
| 6 Write up | `/sa-writeup` in Claude Code; proposal and SOW in the browser | None |

`/sa-diagrams` and `/sa-cost` do the jobs of C4 Lens and the AI Cost Advisor app, so you don't need their Vercel or OpenAI keys. The apps still work if you'd rather use them.

## Set it up once

1. **Sign Claude Code in with your plan.** Install [Claude Code](https://code.claude.com/docs/en/setup), run `claude`, then type `/login` and choose your Claude account with a subscription, not an Anthropic Console account. Type `/status` to check that it shows your plan.

    If an `ANTHROPIC_API_KEY` is set on your laptop, Claude Code uses that key and bills it instead of your plan. Remove it from your shell profile and open a new terminal.

2. **Get the studio and the AI Cost Advisor's price list.** The Cost Advisor is only used for its price list and maths, so it needs no key.

    ```bash
    git clone https://github.com/lulu3202/solution-architect-studio.git
    git clone https://github.com/lulu3202/ai-cost-advisor.git
    ```

3. **Install the studio's skills** into Claude Code:

    ```bash
    mkdir -p ~/.claude/skills
    cp -r solution-architect-studio/skills/* ~/.claude/skills/
    ```

    For the code review in step 5, install the [5-pillar trustworthy agent scorecard](https://github.com/lulu3202/trustworthy-agent-scorecard) as its README says.

4. **Start the website on your laptop.** It needs [uv](https://docs.astral.sh/uv/):

    ```bash
    cd solution-architect-studio
    uv run zensical serve
    ```

    Open the address it prints. The [online site](https://lulu3202.github.io/solution-architect-studio/) works the same way, and saves in your browser either way.

## Run one client

1. Make a folder for the client, such as `clients/monsoon-air/`, and open Claude Code in it.
2. Fill in the discovery checklist on the website, then download it into the folder.
3. Run the skills in order, reviewing each file before the next:

    ```text
    /sa-papers
    /sa-frameworks recommend
    /sa-diagrams
    /sa-cost --advisor ~/ai-cost-advisor
    /sa-review
    /sa-writeup
    ```

    Fill in the architecture choice and decision records on the website between `/sa-frameworks` and `/sa-diagrams`.

4. On [Saved work and progress](my-work/index.md), press **Load step files** to see every step together and mark each one reviewed.

## How much of your plan it uses

Each skill run counts toward your plan's usage limits, like any other Claude Code work. `/sa-writeup` reads every step file, so it uses the most. You can see how much is left in your Claude settings, under Usage.
