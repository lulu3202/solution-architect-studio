# 6 · Solution write-up

<!-- Made-up example. Monsoon Air is not a real airline. Compiled from the other files in this folder. -->

## Summary

When a flight is cancelled, Monsoon Air's passengers queue for hours to be rebooked. We recommend a rebooking agent on OCI that offers every passenger a new flight, and a hotel or meal if they need one, within 15 minutes, and books it only when they tap Accept. On the prices we could check, it costs roughly $2,400 a month in model use, to be settled once OCI's own model prices are in. Before building, we need the fare rules cleaned up and the booking system API tested at bad weather volumes.

## The problem

Staff rebook passengers one by one, so the last passengers wait the longest and many miss the next good flight. Monsoon Air has about 60 cancellations a week, with up to 180 passengers each, and a bad weather day can bring 40 at once.

Success means:

- Every passenger on a cancelled flight gets a rebooking offer within 15 minutes.
- At least 70% of passengers accept the first offer.
- Desk queues during a cancellation drop by half.

## What we recommend

A rebooking agent built on OCI Generative AI Agents, which Monsoon Air can run without a machine learning team. The work is a sequence of actions (find passengers, find seats, check the rules, make an offer, book), so an agent fits better than a chatbot that only answers questions. The fare rules are searched in Oracle AI Database 26ai, next to the booking data's access controls.

## How it works

1. The schedule feed marks a flight cancelled.
2. The agent loads the passenger list through a booking tool.
3. For each passenger, it finds seats on the next flights and checks the fare rules for what they're owed.
4. It sends an offer to the passenger's app or phone.
5. The passenger taps Accept, and only then does the agent book the seat.
6. Vouchers over ₹5,000 wait in an approval queue for a duty manager.
7. Every step is logged for operations control.

The System Context and Container diagrams are in `3-diagrams/`.

## Key decisions

- **Managed agent service on OCI** (accepted): less to run, but less control over how the agent plans, and tied to the models OCI offers.
- **Passengers tap Accept before any booking** (accepted): nobody is booked on a flight they didn't agree to, but seats must be held while we wait.
- **Vouchers over ₹5,000 need a duty manager** (accepted): most meals and one-night hotels go through at once; the limit needs a yearly review.
- **Fare rules in Oracle AI Database 26ai** (proposed): no new database to run, but the IT team must upgrade a database first.

## What it costs

About 8,000 model calls a day. On the AI Cost Advisor's price list, the cheapest model that fits costs $2,436 a month, and a bad weather day costs about $438. Thinking tokens are half the bill.

This is an estimate. The design uses a chat model hosted on OCI Generative AI, and those prices aren't in the Cost Advisor yet. The final figure comes after adding them and measuring real calls in the trial.

## How we keep it safe

We checked the design against the 25 decisions of the 5-pillar trustworthy agent scorecard. Five are already in the design: tools limited to the cancelled flight, a yes before any booking or costly voucher, that yes coming from a person, logs the agent can't touch, and a record of who made each change.

The first gap is that the voucher limit and the seat hold are only written in the decisions. They need to go into a config file that the voucher and hold functions check, so the agent can't go past them. Undo, a trace for each offer, scored tests, daily counts and alerts are still to design. Once the agent is built, its code gets the full scorecard review.

## Risks and open questions

- The fare rules PDFs disagree in places. Revenue management needs to settle them before testing, or the tests will blame the agent for the policy.
- The booking system API may not handle 40 cancellations at once, or hold seats for 15 minutes. The IT lead can answer this.
- Passengers may not trust an offer from an agent. The pilot will show it.
- Can the agent offer seats on partner airlines? The head of customer operations decides.

## What it's based on

- **τ-bench** ([arXiv](https://arxiv.org/abs/2406.12045)) and **τ²-Bench** ([arXiv](https://arxiv.org/abs/2506.07982)): public tests of airline agents with booking tools and policies. They're why every test runs several times and must pass every time.
- **Beyond Task Completion** ([arXiv](https://arxiv.org/abs/2603.03116)) and **Policy Loopholes** ([arXiv](https://arxiv.org/abs/2609.14400)): why the tests check each step, and why the fare rules get cleaned up first.
- **Anthropic's agent playbook** ([link](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)), **Oracle's Well-Architected Framework for OCI** ([link](https://docs.oracle.com/en/solutions/oci-best-practices/index.html)), the **OWASP Top 10 for Agentic Applications** ([link](https://genai.owasp.org/owasp-top-10-for-agentic-applications)) and the **5-pillar trustworthy agent scorecard** ([link](https://github.com/lulu3202/trustworthy-agent-scorecard)).

## Next steps

1. Monsoon Air settles the conflicting fare rules and confirms the booking system API can hold seats.
2. We add OCI's model prices and confirm the running cost.
3. We close the first safety gaps in the design.
4. Monsoon Air approves the proposal for a pilot.
