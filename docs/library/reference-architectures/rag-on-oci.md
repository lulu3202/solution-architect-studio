---
title: RAG on OCI
status: draft
---

# RAG on OCI

Answer questions from a client's own documents, with a link to the source of every answer. RAG means retrieval-augmented generation: find the right passages first, then let a model write the answer from them.

!!! note "Check before you use it"
    Service and model names here come from Oracle's public pages. Models and regions change often, so check Oracle's current model list for the client's region before you put a model in a design.

## When to use it

- People ask questions whose answers sit in documents: policies, manuals, contracts, tickets.
- Answers must show where they came from.
- The documents change, and retraining a model each time isn't practical.

It isn't enough on its own when the solution must take actions. Start from Agents on OCI then, and use this design for the part that looks things up.

## The picture

```mermaid
flowchart LR
  subgraph Load["Loading documents"]
    D[Documents] --> OS[OCI Object Storage]
    OS --> F[OCI Functions<br/>split into chunks]
    F --> E1[OCI Generative AI<br/>embedding model]
    E1 --> V[(Oracle AI Database 26ai<br/>AI Vector Search)]
  end
  subgraph Ask["Answering a question"]
    U[User] --> G[OCI API Gateway]
    G --> A[App or OCI Functions]
    A --> E2[Embedding model]
    E2 --> V
    V --> R[Rerank model]
    R --> C[OCI Generative AI<br/>chat model]
    C --> A
    A --> U
  end
```

## The parts

| Part | What it does | OCI service |
|---|---|---|
| Document store | Keeps the original files and their versions. | OCI Object Storage |
| Loader | Splits documents into passages and sends them to be embedded. | OCI Functions, or the managed loading in OCI Generative AI Agents |
| Embedding model | Turns each passage and each question into numbers, so similar meanings sit close together. | OCI Generative AI (Cohere Embed models) |
| Vector store | Finds the passages closest to the question. | Oracle AI Database 26ai with AI Vector Search |
| Reranker | Puts the most useful passages first. Optional, but it often improves answers. | OCI Generative AI (Cohere Rerank models) |
| Chat model | Writes the answer from the passages and cites them. | OCI Generative AI (Cohere, Meta Llama, Google Gemini, OpenAI gpt-oss or xAI Grok models, by region) |
| Front door | Checks who is calling and limits traffic. | OCI API Gateway with OCI Identity and Access Management |
| Secrets and logs | Keeps keys out of code and records what happened. | OCI Vault, OCI Logging |

## How a question flows

1. The user asks a question in the client's app.
2. The app turns the question into an embedding.
3. AI Vector Search returns the closest passages, filtered to what this user may see.
4. The reranker keeps the best few.
5. The chat model writes an answer from those passages only, with a link to each source.
6. The app shows the answer and logs the question, the passages used and the answer.

## Choices to make

- **Managed or built by hand:** OCI Generative AI Agents has a RAG tool that handles loading and searching for you. Building with Functions gives more control over chunking and filters.
- **Where vectors live:** Oracle AI Database 26ai keeps vectors next to the client's other data and its access rules. A separate vector database is one more thing to run.
- **Shared or dedicated models:** on-demand models are cheapest to start. A dedicated AI cluster gives steady speed and keeps capacity for one client.
- **Chunk size and overlap:** test a few sizes on real questions before you settle.

## Risks

- **Out-of-date documents** give confident, wrong answers. Name an owner for every source.
- **Access leaks:** a passage a user may not see can end up in their answer. Filter in the search, not after it.
- **No answer found:** the model should say it doesn't know rather than guess.
- **Cost creep:** long passages and big models add up. Estimate it in step 4 with the AI Cost Advisor.

## Sources

- [Offered pretrained foundational models in Generative AI](https://docs.oracle.com/iaas/Content/generative-ai/chat-models.htm) (Oracle docs)
- [RAG tool Oracle Database guidelines for Generative AI Agents](https://docs.oracle.com/iaas/Content/generative-ai-agents/oracle-db-guidelines.htm) (Oracle docs)
- [Deploy agentic AI using the OCI AI Agent Platform](https://docs.oracle.com/en/solutions/deploy-agentic-ai-agent-platform/index.html) (Oracle Architecture Center)
- [Deploy multicloud generative AI RAG](https://docs.oracle.com/en/solutions/oci-multicloud-genai-rag/) (Oracle Architecture Center)
