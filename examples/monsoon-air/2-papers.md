# 2 · Paper finder

<!-- Made-up client, real papers. Monsoon Air is not a real airline; the papers below are real arXiv papers. -->

## Topic

Testing an agent that rebooks airline passengers by following fare rules and a passenger rights policy.

## Search used

Airline customer service agents that use tools and follow written policies, focused on how to test them. Four papers kept.

## Papers

- **τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** (Yao, 2024). A simulated passenger talks to an agent with booking tools and policy rules, in an airline domain and a retail domain; even strong agents solved fewer than half the tasks and were inconsistent across repeat runs. It's the closest public test to Monsoon Air's agent. [arXiv](https://arxiv.org/abs/2406.12045)
- **τ²-Bench: Evaluating Conversational Agents in a Dual-Control Environment** (Barres, 2025). Adds a setting where the user also acts on the shared system, not only the agent. Monsoon Air's passengers act too, by tapping Accept. [arXiv](https://arxiv.org/abs/2506.07982)
- **Beyond Task Completion: Revealing Corrupt Success in LLM Agents through Procedure-Aware Evaluation** (Cao, 2026). Many "successful" runs in τ-bench's airline domain broke a policy or a rule on the way. Checking only whether the passenger was rebooked would miss these. [arXiv](https://arxiv.org/abs/2603.03116)
- **Policy Loopholes in Agent Evaluation: When Policy Ambiguity Masquerades as Agent Error** (Cao, 2026). Vague or conflicting written policies make airline agent scores unreliable, because more than one action can be right. Monsoon Air's fare rules PDFs disagree in places. [arXiv](https://arxiv.org/abs/2609.14400)

## What this means for the design

- Run every test case several times and count a case as passed only if it passes every time, as τ-bench's pass^k measure does.
- Score the steps, not only the result: right seat, right voucher, Accept before booking, approval over ₹5,000.
- Clean up the conflicting fare rules before building the tests, or the scores will blame the agent for the policy.
- Include test cases where the passenger changes their mind, ignores the offer or taps Accept late.

## Gaps

- No paper measured cost or speed for 40 cancellations at once. Settle that in step 4.
- The papers use simulated passengers. Shadow mode with real cancellations is still needed.
