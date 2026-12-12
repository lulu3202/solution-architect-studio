# 2 · Framework picks

<!-- Made-up example. Monsoon Air is not a real airline. -->

## What we're checking against

An agent on OCI that rebooks passengers and issues vouchers. What matters most: it never books without the passenger's yes, it holds up on a bad weather day, and it's safe to give tools that change bookings.

## Picks

- **How Anthropic's engineers turn ideas into AI agents** (Anthropic). Its 13 steps give the path from prototype to evals, shadow mode and go-live, which this client hasn't done before. [Link](https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents)
- **Well-Architected Framework for Oracle Cloud Infrastructure** (Oracle). Monsoon Air runs on OCI; its reliability and security pillars cover the bad-day load and the booking API keys. [Link](https://docs.oracle.com/en/solutions/oci-best-practices/index.html)
- **OWASP Top 10 for Agentic Applications** (OWASP GenAI Security Project). The agent has tools that change bookings and issue money, so tool misuse is the main risk. [Link](https://genai.owasp.org/owasp-top-10-for-agentic-applications)
- **5-pillar trustworthy agent scorecard** (lulu3202 on GitHub). Scores the design in step 5. [Link](https://github.com/lulu3202/trustworthy-agent-scorecard)

## Checks to run

- Anthropic playbook: write the acceptance criteria and evals before go-live, and run shadow mode on real cancellations.
- OCI Well-Architected, reliability: what happens when the booking system API slows down with 40 cancellations at once?
- OCI Well-Architected, security: are the booking API keys in OCI Vault and limited to the cancelled flight?
- OWASP agentic: can a passenger's message trick the agent into a bigger voucher or another passenger's booking?
- Scorecard: score Design, Control, Recover, Prove and Operate in step 5.

## Not picked

- **AWS Well-Architected lenses:** good questions, but the client is on OCI.
- **NIST AI Risk Management Framework:** a company-wide program; too broad for one pilot. Worth it if Monsoon Air plans more agents.
- **OCI Cloud Adoption Framework:** the client already runs on OCI.
