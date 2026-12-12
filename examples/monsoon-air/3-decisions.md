# 3 · Decision records

<!-- Made-up example. Monsoon Air is not a real airline. -->

## Decision log

1. Use the managed agent service on OCI · Accepted
2. Passengers tap Accept before any booking · Accepted
3. Vouchers over ₹5,000 need a duty manager · Accepted
4. Keep fare rules in Oracle AI Database 26ai · Proposed

## Decision 1

- Context: Monsoon Air has no machine learning team and already runs on OCI.
- Options: OCI Generative AI Agents; our own agent code on Kubernetes; a rules engine.
- We chose: OCI Generative AI Agents.
- Because: it's managed, it has RAG and custom tools built in, and it keeps data on OCI.
- Trade-offs: less control over how the agent plans; tied to the models OCI offers.
- Status: Accepted

## Decision 2

- Context: a wrong booking costs the passenger and the airline, and passengers may not trust an agent.
- Options: book automatically and let passengers change it; offer first and book on Accept.
- We chose: offer first, book only when the passenger taps Accept.
- Because: nobody is booked on a flight they didn't agree to.
- Trade-offs: slower for passengers who don't answer; seats must be held while we wait.
- Status: Accepted

## Decision 3

- Context: duty managers approve every voucher today, which slows everything down.
- Options: approve none; approve all; approve only the costly ones.
- We chose: the agent issues vouchers up to ₹5,000, and a duty manager approves anything over that.
- Because: most vouchers are meals and one-night hotels under that amount.
- Trade-offs: the limit needs a yearly review.
- Status: Accepted

## Decision 4

- Context: the fare rules need vector search, and Monsoon Air already runs Oracle databases.
- Options: Oracle AI Database 26ai with AI Vector Search; a separate vector database.
- We chose: Oracle AI Database 26ai with AI Vector Search.
- Because: no new database to run, and rules sit next to the booking data's access controls.
- Trade-offs: the IT team must upgrade a database first.
- Status: Proposed

## Decision 5
