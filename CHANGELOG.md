# Changelog

## Unreleased

- Run it with Claude Pro: a page that sets up the whole studio on a laptop with a Claude Pro or Max plan and no API keys.
- Step 3: `/sa-diagrams` draws the C4 System Context and Container diagrams in Mermaid from `3-architecture.md`, after you accept or reject each proposed part, and saves `3-diagrams/README.md`. No Vercel key.
- Step 4: `/sa-cost` works out the workload in Claude Code and prices it with the AI Cost Advisor's own price list and maths (`rank_models.py`), then saves `4-cost.md`. No OpenAI key.

## 0.1

- Paper finder: when arXiv can't be reached, the script says so in one line instead of a long error, and the skill stops rather than filling in papers another way.
- Checks: every Monsoon Air step file is loaded and saved again in a test, and must come back the same.
- Library: Agents on OCI and Data pipeline on OCI reference architectures, each with a diagram, parts, flow, choices, risks and Oracle sources; a Worked example page that takes Monsoon Air through all six steps; Monsoon Air's `progress.md`.
- Checks: reference architecture pages must have the design sections in order, and the Monsoon Air example must have a file for every step.
- Step 6, Write up: `/sa-writeup` compiles the step files into `6-writeup.md`, and `--proposal` drafts `6-proposal.md` without fees; a Proposal and SOW form and both templates, with Monsoon Air's write-up and proposal.
- Step 3, Diagrams and pictures: how to draw the C4 diagrams with C4 Lens and save them in `3-diagrams/`, with Monsoon Air's two diagrams.
- Step 4, AI Cost Advisor: how to run it on your laptop, a `4-cost.md` form and template, and a Monsoon Air example worked out with the Cost Advisor's own cost maths.
- Step 5, Review: a design plan check before code (`/sa-review`) using the scorecard's 25 decisions, then `/agent-scorecard` on the built agent; a `5-scorecard.md` form, template and Monsoon Air example.
- Step 2, Research: the Paper finder (`/sa-papers`, with a small arXiv script that needs no key) and Framework picks (`/sa-frameworks recommend` and `update`), each with a template and a Monsoon Air example.
- Library: Frameworks and playbooks, ten entries in one shape that the skill and the agent can read.
- Step 1 and step 3 templates: Discovery checklist, Architecture choice and Decision records, each with a matching file in `templates/` and a filled-in Monsoon Air example in `examples/monsoon-air/`.
- Every template has three tabs (Write, Readable view, Markdown for Claude) and a Download PDF button.
- Library: Reference architectures overview and the RAG on OCI design, with a diagram.
- Checks: a test keeps each form, its template and its example on the same headings; the page check now also checks step page sections.
- Browser saving: templates save as you type, one folder per client; the Saved work and progress page marks steps reviewed, loads step files, and downloads `progress.md` or the whole client folder as a zip.
- Repo set up: README, license, CLAUDE.md with the build rules, the docs site (Home and Where things run and save), and the CI and docs workflows.
