---
title: Home
status: draft
---

<div class="sa-hero" markdown="0">
<svg class="sa-hero__art" viewBox="0 0 400 220" preserveAspectRatio="xMaxYMax meet" aria-hidden="true"><circle cx="270" cy="120" r="54" fill="#f8a266"></circle><path d="M0 170c60-40 120-46 190-18s130 30 210-14v82H0z" fill="#e8adb3"></path><path d="M0 196c80-26 150-24 220 0s120 18 180-6v30H0z" fill="#b37a87"></path><circle cx="120" cy="70" r="7" fill="none" stroke="#ffffff" stroke-width="2"></circle><circle cx="150" cy="40" r="5" fill="none" stroke="#ffffff" stroke-width="2"></circle><circle cx="96" cy="34" r="4" fill="none" stroke="#ffffff" stroke-width="2"></circle></svg>
<div class="sa-hero__text">
<p class="sa-eyebrow">Free and open source</p>
<h1>Your toolkit for AI solution design</h1>
<p>Templates, research, frameworks, a trust scorecard and a cost advisor, from the first client call to the proposal.</p>
<a class="md-button md-button--primary" href="1-discover/discovery-checklist/">Start with discovery</a>
<a class="md-button" href="library/worked-example/">Walk through the example</a>
</div>
</div>

<div class="sa-cards" markdown="0">
<a class="sa-card" href="1-discover/discovery-checklist/"><span class="sa-card__count sa-tint--teal">6</span><span class="sa-card__title">Templates</span><span class="sa-card__text">Fill in on the site, from discovery to the proposal. Saves as you type.</span><span class="sa-card__badge sa-tint--teal">No key</span></a>
<a class="sa-card" href="2-research/paper-finder/"><span class="sa-card__count sa-tint--plum">5</span><span class="sa-card__title">Claude Code skills</span><span class="sa-card__text">Find the newest papers, pick frameworks, check the design, score an agent and compile the write-up.</span><span class="sa-card__badge sa-tint--plum">Your Claude Code</span></a>
<a class="sa-card" href="3-design/diagrams/"><span class="sa-card__count sa-tint--blue">1</span><span class="sa-card__title">Diagrams and pictures</span><span class="sa-card__text">C4 Lens turns the problem into C4 diagrams you review, then exports the pictures.</span><span class="sa-card__badge sa-tint--blue">C4 Lens</span></a>
<a class="sa-card" href="4-cost/cost-advisor/"><span class="sa-card__count sa-tint--peach">1</span><span class="sa-card__title">AI Cost Advisor</span><span class="sa-card__text">Pick the cheapest model for a workload and draft a quote.</span><span class="sa-card__badge sa-tint--peach">Your laptop</span></a>
<a class="sa-card" href="library/worked-example/"><span class="sa-card__count sa-tint--blue">3</span><span class="sa-card__title">Library</span><span class="sa-card__text">A worked example, reference architectures, and frameworks and playbooks. Read anytime.</span><span class="sa-card__badge sa-tint--blue">No key</span></a>
<a class="sa-card" href="where-things-run/"><span class="sa-card__count sa-tint--cream">0</span><span class="sa-card__title">Accounts</span><span class="sa-card__text">No sign-up and no server. The site is free on GitHub Pages.</span><span class="sa-card__badge sa-tint--cream">Free</span></a>
</div>

## The six steps

Each step saves one file into that client's folder.

<div class="sa-steps" markdown="0">
<a class="sa-step" href="1-discover/discovery-checklist/"><span class="sa-step__n">1</span><span class="sa-step__name">Discover</span><span class="sa-step__tools">Discovery checklist</span><span class="sa-step__file">1-discovery.md</span></a>
<a class="sa-step" href="2-research/paper-finder/"><span class="sa-step__n">2</span><span class="sa-step__name">Research</span><span class="sa-step__tools">Paper finder, framework picks</span><span class="sa-step__file">2-papers.md, 2-frameworks.md</span></a>
<a class="sa-step" href="3-design/architecture-choice/"><span class="sa-step__n">3</span><span class="sa-step__name">Design</span><span class="sa-step__tools">Architecture choice, diagrams, decision records</span><span class="sa-step__file">3-architecture.md, 3-diagrams/, 3-decisions.md</span></a>
<a class="sa-step" href="4-cost/cost-advisor/"><span class="sa-step__n">4</span><span class="sa-step__name">Cost</span><span class="sa-step__tools">AI Cost Advisor</span><span class="sa-step__file">4-cost.md</span></a>
<a class="sa-step" href="5-review/scorecard/"><span class="sa-step__n">5</span><span class="sa-step__name">Review</span><span class="sa-step__tools">5-pillar trustworthy agent scorecard</span><span class="sa-step__file">5-scorecard.md</span></a>
<a class="sa-step" href="6-write-up/solution-write-up/"><span class="sa-step__n">6</span><span class="sa-step__name">Write up</span><span class="sa-step__tools">Solution write-up, proposal and SOW</span><span class="sa-step__file">6-writeup.md, 6-proposal.md</span></a>
</div>

## Do I need an API key?

No, not for the website. It never holds or asks for a key.

- **Templates** run in your browser.
- **Skills** run in your own Claude Code.
- **C4 Lens and the AI Cost Advisor** run with your own Vercel or OpenAI key, kept in a local `.env` file.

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
