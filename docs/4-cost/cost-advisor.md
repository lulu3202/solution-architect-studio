---
title: AI Cost Advisor
status: draft
---

# AI Cost Advisor

Step 4 · Cost · runs in Claude Code (`/sa-cost`) or on your laptop with the [AI Cost Advisor](https://github.com/lulu3202/ai-cost-advisor) · saves `4-cost.md`

## Purpose

Find the cheapest model that can do the job and what it costs a month, with the assumptions written down. A client will ask "what will this cost to run?" in the first meeting, and this gives you a number you can explain.

## When to use it

After the design, once you know the jobs the model does and the volumes from discovery. Run it again when the volumes or the model choice change.

## How to use it

### With Claude Code, on your Claude Pro plan

`/sa-cost` needs no key. Claude Code works out the workload, and the AI Cost Advisor's own price list and maths do the pricing, so you get the same numbers as the app. Clone the [AI Cost Advisor](https://github.com/lulu3202/ai-cost-advisor) and install the skill once, as [Run it with Claude Pro](../claude-pro.md) shows. Then:

```text
/sa-cost --client monsoon-air --advisor ~/ai-cost-advisor
```

1. It reads `1-discovery.md` and `3-architecture.md` and shows the workload it worked out, with where each number came from.
2. Correct the workload. It prices nothing until you say it's right.
3. It ranks every model that fits, cheapest first, and saves `4-cost.md` with the headings below.

### With the AI Cost Advisor app

The AI Cost Advisor is a separate app that runs on your laptop. It needs [uv](https://docs.astral.sh/uv/) and your own OpenAI API key.

1. Set it up and start it:

    ```bash
    git clone https://github.com/lulu3202/ai-cost-advisor.git
    cd ai-cost-advisor
    cp .env.example .env      # then add your OpenAI key to .env
    uv run --env-file .env uvicorn advisor.web:main_app --factory
    ```

2. Open `http://localhost:8000` and describe the use case in one line, with the volume. For example: "Airline rebooking agent, 8,000 calls a day".
3. Check the workload it suggests (calls a day, tokens per call, cache, real time or batch) and correct it before it prices anything.
4. Copy the ranking, the cost breakdown and the assumptions into the form below.

The form saves as you type, in this browser only. The Cost Advisor keeps its own quotes on your laptop, and your key stays in its `.env` file.

Its prices are copied by hand into its `pricing.json`, with the date each was read. Check that date before you quote a number to a client.

<form class="sa-form" data-step="cost">
<label for="cost-workload">Workload<span class="sa-hint">Calls a day, input, answer and thinking tokens per call, how much input repeats (cache), real time or batch.</span></label>
<textarea id="cost-workload" rows="4" data-heading="Workload"></textarea>
<label for="cost-capability-and-speed">Capability and speed<span class="sa-hint">Basic, standard or advanced, and how fast an answer must come back.</span></label>
<textarea id="cost-capability-and-speed" rows="2" data-heading="Capability and speed"></textarea>
<label for="cost-recommended-model">Recommended model<span class="sa-hint">The model the Cost Advisor ranks cheapest that fits, with thinking on or off.</span></label>
<textarea id="cost-recommended-model" rows="2" data-heading="Recommended model"></textarea>
<label for="cost-monthly-cost">Monthly cost<span class="sa-hint">The total and its parts: uncached input, cached input, answers, thinking.</span></label>
<textarea id="cost-monthly-cost" rows="3" data-heading="Monthly cost"></textarea>
<label for="cost-models-compared">Models compared<span class="sa-hint">Every model that fits, cheapest first, with its monthly cost. Add the ones left out and why.</span></label>
<textarea id="cost-models-compared" rows="5" data-heading="Models compared"></textarea>
<label for="cost-assumptions">Assumptions<span class="sa-hint">Copy the Cost Advisor's assumptions, plus your own guesses about the workload.</span></label>
<textarea id="cost-assumptions" rows="4" data-heading="Assumptions"></textarea>
<label for="cost-busiest-day">Busiest day<span class="sa-hint">What the worst day from discovery costs.</span></label>
<textarea id="cost-busiest-day" rows="2" data-heading="Busiest day"></textarea>
<label for="cost-what-would-change-the-cost">What would change the cost<span class="sa-hint">The two or three numbers that move the bill most.</span></label>
<textarea id="cost-what-would-change-the-cost" rows="3" data-heading="What would change the cost"></textarea>
<label for="cost-open-questions">Open questions<span class="sa-hint">What still needs checking before you quote this number.</span></label>
<textarea id="cost-open-questions" rows="2" data-heading="Open questions"></textarea>
</form>

## What it saves

`4-cost.md` in the client folder. The same headings are in [templates/4-cost.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/4-cost.md).

`/sa-cost` writes the file straight into the client folder. The Cost Advisor app has no command for that yet, so with the app you copy its answer into the form, then download or save the file from here.

## Monsoon Air example

Monsoon Air makes about 8,000 model calls a day. On the Cost Advisor's price list, the cheapest standard model is gpt-6.1-terra at $2,436 a month, and thinking tokens are half of that. Monsoon Air's design uses models hosted on OCI Generative AI, which the price list doesn't include yet, so the final model choice stays open until those prices are added. Read the whole file: [examples/monsoon-air/4-cost.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/4-cost.md).

## Next step

Step 5, Review: check the design with the [5-pillar trustworthy agent scorecard](../5-review/scorecard.md).
