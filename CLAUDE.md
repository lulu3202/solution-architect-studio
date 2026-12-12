# CLAUDE.md

Rules for Claude Code in this repo. Read the build rules first. They come before everything else.

## Build rules

1. **Workflow first, agent second.** Build every tool as a step you run by hand. Run the whole workflow on one example and finalize it. Only then build the Solution architect agent, which runs those same steps.
2. **One file shape.** Each template and each skill writes one Markdown file with fixed headings. The site, the skills and the agent all read and write that same file.
3. **One folder per client.** All files for an engagement live in that client's folder.
4. **Every step can be called.** Each step is a template or a Claude Code skill, so the agent can run it later without changes.

## The six steps and their files

| Step | Tool | Saves |
|---|---|---|
| 1 Discover | Discovery checklist | `1-discovery.md` |
| 2 Research | Paper finder (`/sa-papers`) | `2-papers.md` |
| 2 Research | Framework picks (`/sa-frameworks recommend`) | `2-frameworks.md` |
| 3 Design | Architecture choice | `3-architecture.md` |
| 3 Design | Diagrams and pictures (`/sa-diagrams` or C4 Lens) | `3-diagrams/` |
| 3 Design | Decision records | `3-decisions.md` |
| 4 Cost | AI Cost Advisor (`/sa-cost` or the app) | `4-cost.md` |
| 5 Review | 5-pillar trustworthy agent scorecard: design plan (`/sa-review`), then code review (`/agent-scorecard`) | `5-scorecard.md` |
| 6 Write up | Solution write-up (`/sa-writeup`) | `6-writeup.md` |
| 6 Write up | Proposal and SOW | `6-proposal.md` |

Every client folder also has `progress.md`, which marks each step `Not started`, `Draft` or `Reviewed by you`. The agent reads it and stops at each `Draft`.

## Folder rules

- `docs/` is the website. Step pages go in `docs/1-discover/` to `docs/6-write-up/`; reading material goes in `docs/library/`.
- `templates/` holds one Markdown file per template, with the same headings as its browser form.
- `skills/` holds the studio's own Claude Code skills: `sa-papers`, `sa-frameworks`, `sa-diagrams`, `sa-cost`, `sa-review`, `sa-writeup`.
- `examples/monsoon-air/` is the seeded example, a made-up airline. Every file in a client folder is filled in there.
- The AI Cost Advisor, the scorecard and C4 Lens live in their own repos. Link to them; never copy their code here.
- C4 Lens and the Cost Advisor apps have no command that saves into a client folder yet. Their step pages say how to download or copy the result. `/sa-diagrams` and `/sa-cost` do the same jobs in Claude Code with no API key and save straight into the folder.
- `/sa-cost` loads the Cost Advisor's `costs.py` and price list from the user's own clone. It never copies them here and never calculates a cost itself.
- `5-scorecard.md` uses the scorecard's 25 short names, in order D1 to O5. A design plan marks each Planned, Not planned or N/A and never gives a score. `tests/test_scorecard_plan.py` checks the names.

## Browser saving

- `docs/assets/studio-core.js` holds the steps list, the file shape, `progress.md` and the zip writer. Keep the steps list in step with the table above; a test checks it.
- `docs/assets/studio.js` saves templates in the browser (localStorage key `sa-studio:v1`, one entry per client) and draws the Saved work and progress page.
- A template is a `<form class="sa-form" data-step="<step id>">` whose fields carry `data-heading="<heading>"`. Each heading becomes a `## <heading>` section in the step's file, in form order, so the browser form and the repo template file always share the same headings.
- Every form gets three tabs, Write, Readable view and Markdown for Claude, plus Download PDF (the browser's print window). The readable view uses `renderMarkdown` in `studio-core.js`, which escapes everything first.

## Templates and examples

- `templates/<file>` and `examples/monsoon-air/<file>` use exactly the headings of the browser form, in the same order. Steps without a form (skills and other tools) still have a template, and their example matches it. `tests/test_templates.py` checks both.
- A skill writes its file with exactly the headings of its template, and sets its row in `progress.md` to `Draft`.
- Every entry in `docs/library/frameworks.md` has From, Kind, Covers, Use it for and Link. `tests/test_frameworks_library.py` checks this.
- Hints in a template file go in HTML comments (`<!-- ... -->`). They are dropped when a file is loaded or shown.
- Diagrams in pages use Mermaid fences (```` ```mermaid ````).

## Page shape

- Every page starts with front matter that has `title` and `status` (`draft`, `tried` or `stable`). `scripts/check_pages.py` enforces this in CI.
- Every step page has these sections, in this order: Purpose, When to use it, How to use it, What it saves, Monsoon Air example, Next step.

## Never in this repo

- API keys or `.env` files. The website never holds or asks for a key.
- Real client details, or anything from Oracle. Only made-up examples go here.
- Dates or timelines in plans and build notes.

## Checks before a pull request

```bash
uv run ruff check .
uv run pytest
node --test "tests/js/*.test.mjs"
uv run python scripts/check_pages.py
uv run zensical build --clean
```
