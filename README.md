# Solution Architect Studio

A free, open-source toolkit that walks a solution architect through one client engagement in six steps.

Each step uses one small tool and saves one numbered Markdown file into that client's folder. Because every step writes the same kind of file, the Solution architect agent can run the same steps later.

## The six steps

| Step | What you do | Saves |
|---|---|---|
| 1 Discover | Work through the discovery checklist | `1-discovery.md` |
| 2 Research | Find recent papers and pick frameworks | `2-papers.md`, `2-frameworks.md` |
| 3 Design | Choose an architecture, draw C4 diagrams, record decisions | `3-architecture.md`, `3-diagrams/`, `3-decisions.md` |
| 4 Cost | Estimate model costs with the AI Cost Advisor | `4-cost.md` |
| 5 Review | Score the design with the 5-pillar trustworthy agent scorecard | `5-scorecard.md` |
| 6 Write up | Compile the solution write-up and the proposal | `6-writeup.md`, `6-proposal.md` |

## Where things run

- **Browser:** the templates. Nothing goes to a server and there's no account.
- **Claude Code:** the skills, on your own account.
- **Your laptop:** the [AI Cost Advisor](https://github.com/lulu3202/ai-cost-advisor) app, with your own OpenAI key in a local `.env`, or `/sa-cost` in Claude Code with no key.
- **C4 Lens:** the [diagram app](https://github.com/lulu3202/c4-lens), or `/sa-diagrams` in Claude Code with no key.

With a Claude Pro or Max plan, no step needs an API key. See [Run it with Claude Pro](https://lulu3202.github.io/solution-architect-studio/claude-pro/).

The website never holds or asks for a key.

## Preview the site on your laptop

```bash
uv sync
uv run zensical serve
```

Then open the address it prints.

## Status

The studio is being built step by step. The order and the rules are in [CLAUDE.md](CLAUDE.md).

## License

[MIT](LICENSE)
