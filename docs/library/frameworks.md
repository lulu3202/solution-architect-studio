---
title: Frameworks and playbooks
status: draft
---

# Frameworks and playbooks

The frameworks and playbooks the studio checks designs against. [Framework picks](../2-research/framework-picks.md) chooses the ones that fit each client, and `/sa-frameworks update` checks this list for newer versions.

Every entry has the same parts, so the skill and the agent can read it: who publishes it, what it covers, when to use it and its link.

## The library

### How Anthropic's engineers turn ideas into AI agents

- **From:** Anthropic
- **Kind:** Playbook
- **Covers:** 13 steps in five phases: prioritize, discover and design, build and evaluate, go live, sustain. Includes acceptance criteria, evals, production shadow mode and go-live sign-off.
- **Use it for:** taking an agent from idea to production, and checking the plan has evals and shadow mode before go-live.
- **Link:** https://claude.com/resources/articles/how-anthropics-engineers-turn-ideas-into-ai-agents

### Building effective agents

- **From:** Anthropic
- **Kind:** Playbook
- **Covers:** when to use a simple workflow and when to use an agent, and the common patterns (prompt chaining, routing, parallel work, orchestrator and workers, evaluator and optimizer).
- **Use it for:** checking a design isn't more complex than the problem needs.
- **Link:** https://www.anthropic.com/engineering/building-effective-agents

### Well-Architected Framework for Oracle Cloud Infrastructure

- **From:** Oracle
- **Kind:** Cloud framework
- **Covers:** five pillars: security and compliance, reliability and resilience, performance and cost optimization, operational efficiency, and distributed cloud.
- **Use it for:** any design that runs on OCI.
- **Link:** https://docs.oracle.com/en/solutions/oci-best-practices/index.html

### OCI Cloud Adoption Framework

- **From:** Oracle
- **Kind:** Cloud framework
- **Covers:** how an organization plans and runs its move to OCI: strategy, landing zones, governance and operations.
- **Use it for:** clients who are new to OCI or moving workloads onto it.
- **Link:** https://docs.oracle.com/en-us/iaas/Content/cloud-adoption-framework

### AWS Well-Architected Generative AI Lens

- **From:** Amazon Web Services
- **Kind:** Cloud framework
- **Covers:** the Well-Architected pillars applied to generative AI workloads, across the life of a model-based application.
- **Use it for:** generative AI designs on AWS, or as a second checklist for any cloud.
- **Link:** https://docs.aws.amazon.com/wellarchitected/latest/generative-ai-lens/generative-ai-lens.html

### AWS Well-Architected Agentic AI Lens

- **From:** Amazon Web Services
- **Kind:** Cloud framework
- **Covers:** the Well-Architected pillars applied to agents that plan and use tools. Announced with other AI lenses in late 2025.
- **Use it for:** agent designs on AWS, or as a second checklist for agents on any cloud.
- **Link:** https://aws.amazon.com/blogs/architecture/architecting-for-ai-excellence-aws-launches-three-well-architected-lenses-at-reinvent-2025

### NIST AI Risk Management Framework

- **From:** US National Institute of Standards and Technology
- **Kind:** Risk and governance
- **Covers:** four functions (govern, map, measure, manage) for AI risk across an organization, with a generative AI profile.
- **Use it for:** clients building an AI governance program, or regulated clients who ask for one.
- **Link:** https://www.nist.gov/itl/ai-risk-management-framework

### OWASP Top 10 for LLM Applications

- **From:** OWASP GenAI Security Project
- **Kind:** Security
- **Covers:** the ten most common security risks in LLM applications, such as prompt injection and leaking sensitive data.
- **Use it for:** any design where a model reads user input or private data.
- **Link:** https://genai.owasp.org/initiative/owasp-top-10-for-llm-and-genai/

### OWASP Top 10 for Agentic Applications

- **From:** OWASP GenAI Security Project
- **Kind:** Security
- **Covers:** the top risks for agents that take actions, such as tool misuse, goal hijacking and too much access.
- **Use it for:** any agent with tools that change data, send messages or spend money.
- **Link:** https://genai.owasp.org/owasp-top-10-for-agentic-applications

### 5-pillar trustworthy agent scorecard

- **From:** lulu3202 on GitHub
- **Kind:** Scorecard
- **Covers:** five pillars for trustworthy agents, scored in step 5 of the studio.
- **Use it for:** every agent design, in the Review step.
- **Link:** https://github.com/lulu3202/trustworthy-agent-scorecard

## Adding a framework

Run `/sa-frameworks update` in Claude Code. It checks each link above, suggests new frameworks with their sources, and shows you the changes before anything is saved. You can also add an entry by hand in the same shape.
