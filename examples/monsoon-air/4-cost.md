# 4 · AI Cost Advisor

<!-- Made-up example. Monsoon Air is not a real airline. -->
<!-- Worked out with the AI Cost Advisor's own cost maths and its price list (prices read on 2026-12-07). -->

## Workload

About 8,000 model calls a day, in real time.

- About 1,300 passengers a day on average: 60 cancellations a week, about 150 passengers each.
- About 6 calls per passenger: load the booking, find seats, check the fare rules, make the offer, book, follow up.
- Each call sends about 6,000 input tokens (fare rule passages and the booking) and gets about 400 answer tokens and 1,000 thinking tokens.
- About half the input repeats from call to call, so 50% is cached.

## Capability and speed

Standard capability, with an answer within 10 seconds. The price list has no speed figures yet, so every model was included and speed was left for the trial.

## Recommended model

None yet for the OCI design. Monsoon Air's design uses a chat model hosted on OCI Generative AI (Cohere Command A or a Meta Llama model), and the Cost Advisor's price list doesn't include those yet. Among the models it does list, gpt-6.1-terra with thinking on is the cheapest that fits.

## Monthly cost

$2,436.00 a month with gpt-6.1-terra:

- Uncached input: $720.00
- Cached input: $36.00
- Answers: $480.00
- Thinking: $1,200.00

Thinking is half the bill.

## Models compared

Standard and advanced models, cheapest first, all with thinking on:

1. gpt-6.1-terra: $2,436.00
2. gemini-4-hydrogen: $3,654.00
3. claude-sonnet-5-5: $4,872.00
4. gpt-6.2-sol: $4,872.00
5. gemini-4-neon: $7,308.00
6. claude-opus-5-5: $9,744.00
7. claude-fable-5-2: $19,344.00
8. gpt-6.2-astra: $19,488.00

Left out: gpt-6-luna, claude-haiku-5-5 and gemini-3.5-flash-lite, because they are basic capability only.

## Assumptions

From the Cost Advisor:

- A 30-day month with the same traffic every day.
- Cache-write and cache-storage fees are not included.
- List prices from the Cost Advisor's price list, read on 2026-12-07.
- The same thinking-token count is used for every model. Real use varies, so measure it in a trial.

Our own guesses for Monsoon Air: 6 calls per passenger, and the token counts per call. Check both in the trial on 50 cancellations.

## Busiest day

A bad weather day of 40 cancellations means about 7,200 passengers and about 43,200 calls. With gpt-6.1-terra that is about $438 for the day, or about 1 cent a call.

## What would change the cost

- **Thinking tokens:** halving them to 500 a call saves $600 a month.
- **Calls per passenger:** each extra call per passenger adds about a sixth to the bill.
- **Where the model runs:** OCI Generative AI prices for the OCI-hosted models may be quite different from these.

## Open questions

- Add OCI Generative AI prices for Cohere Command A and the Meta Llama model to the Cost Advisor's price list, then run this again to settle the chat model.
- Measure real tokens per call in the trial before quoting this number to the client.
