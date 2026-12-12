---
title: Where things run and save
status: draft
---

# Where things run and save

Every tool runs in one of four places. None of them sends your work to a server of ours.

| Step | Tool | Where it runs | API key? |
|---|---|---|---|
| 1 Discover | Discovery checklist | Browser | None |
| 2 Research | Paper finder (`/sa-papers`) | Claude Code | Your Claude Code |
| 2 Research | Framework picks (`/sa-frameworks recommend`) | Claude Code | Your Claude Code |
| 3 Design | Architecture choice | Browser | None |
| 3 Design | Diagrams and pictures | `/sa-diagrams` in Claude Code, or [C4 Lens](https://github.com/lulu3202/c4-lens) online or on your laptop | Your Claude Code, or your Vercel AI Gateway key in a local `.env` |
| 3 Design | Decision records | Browser | None |
| 4 Cost | `/sa-cost` in Claude Code, or the [AI Cost Advisor](https://github.com/lulu3202/ai-cost-advisor) app on your laptop | Your Claude Code, or your OpenAI key in a local `.env` |
| 5 Review | Design plan (`/sa-review`), then the [5-pillar trustworthy agent scorecard](https://github.com/lulu3202/trustworthy-agent-scorecard) (`/agent-scorecard`) | Claude Code | Your Claude Code |
| 6 Write up | Solution write-up (`/sa-writeup`) | Claude Code | Your Claude Code |
| 6 Write up | Proposal and SOW | Browser | None |

"Your Claude Code" means the skill runs in your own Claude Code, on your own account. With a Claude Pro or Max plan, no step needs an API key: see [Run it with Claude Pro](claude-pro.md).

## How your work is saved

- **Templates** save in your browser as you type. You can download any step as Markdown, load it back, or download the whole client folder.
- **Skills** write their file straight into the client folder on your laptop.
- **C4 Lens and the Cost Advisor apps** show their results in their own app. `/sa-diagrams` and `/sa-cost` write their files straight into the client folder instead. You download the diagrams into `3-diagrams/`, and copy the cost answer into the `4-cost.md` form.
- **Progress** is kept in `progress.md`, one line per step.

## Reading your work

Every template shows a readable view, a Markdown tab for Claude, and a PDF download. For the final review, upload `6-writeup.md` to a Claude chat and review it as a Claude Doc.
