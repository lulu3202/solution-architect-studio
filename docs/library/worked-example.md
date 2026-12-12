---
title: Worked example · Monsoon Air
status: draft
---

# Worked example · Monsoon Air

One client taken through all six steps, so you can see what each step saves and how the next one uses it. Monsoon Air is a made-up airline; the papers and frameworks are real.

**The brief:** when a flight is cancelled, passengers queue for hours to be rebooked. Monsoon Air wants every passenger to get a new flight, and a hotel or meal if they need one, within 15 minutes.

## The six steps at a glance

```mermaid
flowchart TD
  D["1 Discover<br/>60 cancellations a week,<br/>offer within 15 minutes"] --> R["2 Research<br/>4 airline agent papers,<br/>4 frameworks"]
  R --> G["3 Design<br/>Agents on OCI,<br/>book only on Accept"]
  G --> C["4 Cost<br/>about $2,436 a month,<br/>OCI prices still to add"]
  C --> V["5 Review<br/>5 of 25 decisions planned,<br/>first gap D2"]
  V --> W["6 Write up<br/>write-up and a<br/>one-airport pilot"]
```

## 1 Discover

The discovery checklist sets the goals everything else is measured against: an offer within 15 minutes, 70% of passengers accepting the first offer, and desk queues cut by half. It also finds the problems that come back later: the fare rules PDFs disagree, and the booking system API may not cope with 40 cancellations at once.

Read [1-discovery.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/1-discovery.md).

## 2 Research

The paper finder found τ-bench and three later papers that test airline agents with booking tools and written policies. They change the plan: run every test several times, score each step, and clean up the fare rules before testing. The framework picks are Anthropic's agent playbook, OCI Well-Architected, the OWASP agentic Top 10 and the 5-pillar trustworthy agent scorecard.

Read [2-papers.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/2-papers.md) and [2-frameworks.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/2-frameworks.md).

## 3 Design

The agent has to act, so the design starts from [Agents on OCI](reference-architectures/agents-on-oci.md) and uses [RAG on OCI](reference-architectures/rag-on-oci.md) for the fare rules. Four decisions are recorded, including that passengers tap Accept before any booking and that vouchers over ₹5,000 need a duty manager.

Read [3-architecture.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/3-architecture.md), [3-decisions.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/3-decisions.md) and the [diagrams](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/3-diagrams/README.md).

## 4 Cost

About 8,000 model calls a day. On the AI Cost Advisor's price list, the cheapest model that fits costs $2,436 a month, with a bad weather day at about $438. The design uses an OCI-hosted model whose prices aren't on that list yet, so this stays an estimate.

Read [4-cost.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/4-cost.md).

## 5 Review

The design plan check finds 5 of the scorecard's 25 decisions already planned. The first gap is D2: the voucher limit and seat hold are only written down, not enforced in code.

Read [5-scorecard.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/5-scorecard.md).

## 6 Write up

The write-up pulls all of this into one document for the client, and the proposal offers a pilot at one airport: prepare, build, test on 50 past cancellations, shadow mode, then go live with duty managers watching. Fees are left to the architect.

Read [6-writeup.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/6-writeup.md) and [6-proposal.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/6-proposal.md).

## Where it stands

Monsoon Air's [progress.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/progress.md) shows steps 1 to 5 reviewed. The diagrams are still a Draft, because they were drawn by hand rather than with C4 Lens, and both step 6 files are Drafts waiting for review.
