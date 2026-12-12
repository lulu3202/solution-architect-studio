---
title: Agents on OCI
status: draft
---

# Agents on OCI

An agent that takes actions for people, such as booking, updating or approving, by choosing which tool to call next. A model plans the steps; your code and the client's systems do the actions.

!!! note "Check before you use it"
    Service and model names here come from Oracle's public pages. OCI's agent services change often, so check the current docs for the client's region before you put a service or model in a design.

## When to use it

- The work is a sequence of steps, not one answer: look something up, decide, act, report back.
- The solution has to change something in another system: a booking, a ticket, a record, a payment.
- The steps vary from case to case, so a fixed workflow or rules engine would need endless branches.

If people only need answers from documents, start from [RAG on OCI](rag-on-oci.md) instead. An agent often uses RAG as one of its tools.

## The picture

```mermaid
flowchart LR
  U[User] --> App[Client app]
  App --> AG[OCI Generative AI Agents<br/>agent and chat model]
  AG --> RAG[RAG tool<br/>Object Storage or<br/>Oracle AI Database 26ai]
  AG --> SQL[SQL tool<br/>Autonomous AI Database]
  AG --> API[API endpoint tool<br/>approval header on changes]
  AG -- required action --> App
  App --> Check{Limits and<br/>a person's yes}
  Check --> FN[OCI Functions<br/>does the action]
  FN --> SYS[Client systems]
  FN -- result --> App
  App -- performed action --> AG
  App --> LOG[OCI Logging]
  FN --> V[OCI Vault]
```

## The parts

| Part | What it does | OCI service |
|---|---|---|
| Agent | Reads the request, plans the steps and picks the next tool. Keeps the conversation in a session. | OCI Generative AI Agents |
| Chat model | The model the agent thinks with. | OCI Generative AI (models vary by region) |
| Look-up tools | Answer from documents (RAG tool) or from tables in plain words (SQL tool). | RAG tool over OCI Object Storage or Oracle AI Database 26ai; SQL tool over Autonomous AI Database |
| Function calling tool | The agent asks for a function; your app runs it and sends the result back. The safest place to check limits and ask a person. | Custom function tool, with the action in OCI Functions |
| API endpoint tool | The agent calls a REST API itself. Mark state-changing calls so they wait for a person. | API endpoint calling tool with the `x-requires-approval` header |
| Approval step | Shows a person what the agent wants to do and records their yes or no. | Client app or a staff screen |
| Secrets and logs | Keeps keys out of code and records every tool call and change. | OCI Vault, OCI Logging |

## How a request flows

1. The user asks for something in the client's app.
2. The app sends it to the agent with a session id.
3. The agent looks things up with its RAG or SQL tools as needed.
4. When it wants to act, the agent returns a required action naming the function and its arguments.
5. The app checks the action against the limits in config, and asks a person when the action is high impact.
6. Only after that yes does an OCI Function do the action in the client's system and log it.
7. The app sends the result back to the agent as a performed action, and the agent tells the user what happened.

## Choices to make

- **Function calling or API endpoint tool:** with function calling, your code runs every action, so limits and approvals sit in code you control. The API endpoint tool is less code, but then mark every POST, PUT, PATCH and DELETE with `x-requires-approval`.
- **Managed agent or your own app:** OCI Generative AI Agents hosts the agent for you. The OCI Responses API lets you build the agent loop inside your own app, with local function calling, remote MCP tools and memory.
- **Where limits live:** money limits, holds and allowed actions belong in a config file that the functions read and check, not only in the prompt. This is decision D2 in the [5-pillar trustworthy agent scorecard](../../5-review/scorecard.md).
- **One agent or several:** start with one agent and a few tools. Split into agents only when the tools or rules really differ.

## Risks

- **Acting without a yes:** a wrong booking or payment is hard to undo. Make high-impact actions wait for a person, in code.
- **Tool misuse and injected instructions:** text in a document or a user message can try to steer the agent. Give each tool only the access its job needs. See the OWASP Top 10 for Agentic Applications in the [Frameworks library](../frameworks.md).
- **No way back:** plan an undo for every action that changes something, and log it.
- **Inconsistent results:** the same request can go differently each time. Run every test case several times and count it as passed only if every run passes.
- **Cost creep:** each step is a model call. Estimate it in step 4 with the AI Cost Advisor.

## Sources

- [Deploy agentic AI using the OCI AI Agent Platform](https://docs.oracle.com/en/solutions/deploy-agentic-ai-agent-platform/index.html) (Oracle Architecture Center)
- [Function calling with SDKs in Generative AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/function-calling-java-sdk.htm) (Oracle docs)
- [API endpoint calling tool guidelines for Generative AI Agents](https://docs.oracle.com/en-us/iaas/Content/generative-ai-agents/api-calling-tool-guidelines.htm) (Oracle docs)
- [Building agents in OCI Generative AI](https://docs.oracle.com/en-us/iaas/Content/generative-ai/building-agents.htm) (Oracle docs)
