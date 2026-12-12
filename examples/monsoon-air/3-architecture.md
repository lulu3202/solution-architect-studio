# 3 · Architecture choice

<!-- Made-up example. Monsoon Air is not a real airline. -->

## Problem in one line

Offer every passenger on a cancelled flight a new flight, and a hotel or meal if they need one, within 15 minutes, and book it only when they tap Accept.

## Reference architecture

Agents on OCI

## Why this one

The work is a sequence of actions (find passengers, find seats, check the rules, make an offer, book), not only answers to questions, so an agent design fits better than plain RAG. Monsoon Air already runs on OCI and has no machine learning team, so a managed agent service keeps the build small. The fare rules part reuses the RAG on OCI pattern.

## Components

- **Agent:** OCI Generative AI Agents runs the rebooking agent and decides which tool to call next.
- **Fare rules search:** a RAG tool over the fare rules and passenger rights policy, stored in Oracle AI Database 26ai with AI Vector Search.
- **Booking tools:** OCI Functions that call the booking system API to read passengers, hold seats and book.
- **Flight events:** the schedule feed sends each cancellation to the agent as a new job.
- **Offers:** the Monsoon Air app and SMS show the offer with Accept and Change buttons.
- **Approval queue:** duty managers approve vouchers over ₹5,000 on a simple staff screen.
- **Logs:** OCI Logging keeps a record of every tool call and booking change.

## Models

- **Chat:** a chat model from OCI Generative AI. Test Cohere Command A and a Meta Llama model on the same 50 cancellations and pick the cheaper one that passes.
- **Embeddings:** Cohere Embed for the fare rules.
- **Reranking:** Cohere Rerank, so the agent reads the right rule first.

## Data flow

1. The schedule feed marks a flight cancelled.
2. The agent loads the passenger list through a booking tool.
3. For each passenger it finds seats on the next flights and checks the fare rules for what they're owed.
4. It sends an offer to the passenger's app or phone.
5. The passenger taps Accept, and only then does the agent book the seat.
6. Vouchers over ₹5,000 wait in the approval queue for a duty manager.
7. Every step is logged for operations control.

## Security and access

The agent's tools can only read bookings and change bookings for the cancelled flight. Keys for the booking system API live in OCI Vault. Personal data stays in an India region. Staff screens need a Monsoon Air staff login.

## Scale and performance

A bad day of 40 cancellations means about 7,200 passengers. Jobs run in parallel per flight, and seats are held for 15 minutes so two passengers can't be offered the same seat.

## Changes from the reference

Added the approval queue and the Accept step. Swapped the reference chat front end for the airline's own app and SMS.

## Options not picked

- **Plain RAG chatbot:** answers questions but can't rebook anyone.
- **Our own agent code on Kubernetes:** more control, but too much to run without a machine learning team.
- **Rules engine only:** fast, but can't explain choices to passengers or handle odd cases.

## Open questions

- Can the booking system API hold seats for 15 minutes?
- Which chat model is cheaper at the same quality? (Settle in step 4 with the AI Cost Advisor.)
