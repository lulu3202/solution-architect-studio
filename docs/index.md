---
title: Home
status: draft
---

# Solution Architect Studio

Six steps take you through one client engagement, from the first call to the proposal. Each step saves one file into that client's folder.

## The six steps

| Step | What you do | Saves |
|---|---|---|
| **1 Discover** | Work through the [discovery checklist](1-discover/discovery-checklist.md) | `1-discovery.md` |
| **2 Research** | Find [recent papers](2-research/paper-finder.md) and [pick frameworks](2-research/framework-picks.md) | `2-papers.md`, `2-frameworks.md` |
| **3 Design** | [Choose an architecture](3-design/architecture-choice.md), [draw C4 diagrams](3-design/diagrams.md), [record decisions](3-design/decision-records.md) | `3-architecture.md`, `3-diagrams/`, `3-decisions.md` |
| **4 Cost** | Estimate model costs with the [AI Cost Advisor](4-cost/cost-advisor.md) | `4-cost.md` |
| **5 Review** | Check the design, then the code, with the [5-pillar trustworthy agent scorecard](5-review/scorecard.md) | `5-scorecard.md` |
| **6 Write up** | Compile the [solution write-up](6-write-up/solution-write-up.md) and the [proposal and SOW](6-write-up/proposal-and-sow.md) | `6-writeup.md`, `6-proposal.md` |

## Do I need an API key?

No, not for the website. It never holds or asks for a key.

- **Templates** run in your browser.
- **Skills** run in your own Claude Code.
- **Diagrams and costs** run in Claude Code too, with `/sa-diagrams` and `/sa-cost`. Or use the C4 Lens and AI Cost Advisor apps with your own Vercel or OpenAI key.

With a Claude Pro or Max plan, no step needs a key. See [Run it with Claude Pro](claude-pro.md).

See [Where things run and save](where-things-run.md) for the details.

## One folder per client

Every client gets one folder with the same files. `progress.md` marks each step **Not started**, **Draft** or **Reviewed by you**. The [worked example](library/worked-example.md) takes Monsoon Air, a made-up airline, through every step.

```text
monsoon-air/
├── progress.md
├── 1-discovery.md
├── 2-papers.md
├── 2-frameworks.md
├── 3-architecture.md
├── 3-diagrams/
├── 3-decisions.md
├── 4-cost.md
├── 5-scorecard.md
├── 6-writeup.md
└── 6-proposal.md
```

## Next round: the Solution architect agent

Once the six steps are finished and tried by hand, the Solution architect agent will read `progress.md`, run the same steps, and stop at each **Draft** for your review.
