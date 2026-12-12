---
name: sa-cost
description: Work out a client's model workload and rank the models that fit by monthly cost, using the AI Cost Advisor's own price list and maths, and save 4-cost.md in the client folder. Needs no API key, so it runs on a Claude Pro or Max plan. Use when the user runs /sa-cost, or asks what a client's agent will cost to run.
argument-hint: "[--client <client folder>] [--advisor <AI Cost Advisor folder>]"
---

# /sa-cost

Step 4 · Cost. Saves `4-cost.md` in the client folder.

```text
/sa-cost [--client <client folder>] [--advisor <AI Cost Advisor folder>]
```

This does the AI Cost Advisor's job inside Claude Code. You (Claude) work out the workload, which the Cost Advisor app does with an OpenAI model. The prices and the maths come from the Cost Advisor's own files, so you never calculate a cost yourself. No OpenAI or Anthropic key is needed.

- With no client folder, use the folder the user is in if it has a `progress.md`; otherwise ask which client.
- With no `--advisor`, look for an `ai-cost-advisor` folder next to the studio repo or in the user's home folder. If there isn't one, ask the user to clone https://github.com/lulu3202/ai-cost-advisor and tell you where it is.

## Steps

1. Read the client's `1-discovery.md` and `3-architecture.md`. If `3-architecture.md` is missing, say that step 3 comes first and stop.
2. Work out the workload and show it to the user as a short list, each line with where it came from (a line in a step file, or your guess):
   - calls a day, and how you got there (users or events a day × calls each);
   - input, answer and thinking tokens per call;
   - how much of the input repeats from call to call (cache hit percent);
   - real time or batch, and for real time how many seconds an answer may take;
   - basic, standard or advanced capability.
3. Ask the user to correct the workload. Don't price anything until they say it's right.
4. Run `rank_models.py`, which sits in the same folder as this file (`skills/sa-cost/` in the studio repo, `~/.claude/skills/sa-cost/` once installed):

   ```bash
   python ~/.claude/skills/sa-cost/rank_models.py --advisor <AI Cost Advisor folder> \
     --calls-per-day 8000 --input-tokens 6000 --answer-tokens 400 \
     --thinking-tokens 1000 --cache-hit-percent 50 \
     --mode realtime --capability standard --max-latency-seconds 10
   ```

   It prints JSON: `ranked` (cheapest first), `ask_user_whether_to_include` (models with no speed figures), `left_out` with reasons, and each model's breakdown and assumptions. If `ask_user_whether_to_include` has models, ask the user whether to include them, and if they say yes, run it again with `--include-unbenchmarked`. If it says it couldn't find the Cost Advisor or couldn't price the workload, tell the user what it said and stop.
5. Write `4-cost.md` with exactly the headings in `templates/4-cost.md`, in the same order, using only numbers from the script's output:
   - **Workload** and **Capability and speed:** what the user agreed in step 3.
   - **Recommended model:** the first model in `ranked`, with thinking on or off. If the design names a model the price list doesn't have (for example one hosted on OCI Generative AI), say so and leave the choice open.
   - **Monthly cost:** the total and the four parts from its breakdown.
   - **Models compared:** every ranked model with its monthly cost, then the ones left out and why.
   - **Assumptions:** the script's assumptions, plus your own guesses from step 2.
   - **Busiest day**, **What would change the cost**, **Open questions:** from discovery and the breakdown. For the busiest day, run the script again with that day's calls if discovery gives one.
   - Add a comment under the title: `<!-- Worked out with the AI Cost Advisor's price list (prices read on <date>) by /sa-cost. -->`
6. In `progress.md`, set the cost row to `Draft`.
7. Tell the user in two lines the recommended model, its monthly cost, and the date the prices were read.

## Rules

- Never work out a cost yourself. Every number in `4-cost.md` comes from `rank_models.py`.
- Prices are copied by hand into the Cost Advisor's `pricing.json`. If the price date is more than 60 days old, say so.
- Don't change the Cost Advisor's files.
