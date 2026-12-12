---
title: Data pipeline on OCI
status: draft
---

# Data pipeline on OCI

Bring a client's data in, clean it up in stages, and serve it to reports, models and AI. Most AI projects stall on the data, so this design often comes before RAG or an agent.

!!! note "Check before you use it"
    Service names here come from Oracle's public pages. Check the current docs for the client's region before you put a service in a design.

## When to use it

- The data an AI needs is spread across systems, out of date or messy.
- Data has to be joined, cleaned or reshaped before anyone can trust it.
- New data keeps arriving, in batches or as a stream of changes, and the AI must see it.

If the documents are already clean and in one place, go straight to [RAG on OCI](rag-on-oci.md).

## The picture

```mermaid
flowchart LR
  subgraph In["Bring data in"]
    S1[Databases and apps] --> DI[OCI Data Integration<br/>batch loads]
    S2[Changes as they happen] --> GG[OCI GoldenGate]
    S3[Events] --> ST[OCI Streaming]
    S4[Files] --> UP[Upload]
  end
  subgraph Lake["OCI Object Storage"]
    B[(Bronze<br/>raw)] --> SI[(Silver<br/>cleaned)] --> GO[(Gold<br/>ready to use)]
  end
  DI --> B
  GG --> B
  ST --> B
  UP --> B
  T[OCI Data Integration<br/>or OCI Data Flow] -. cleans and joins .-> SI
  GO --> LH[Oracle Autonomous<br/>AI Lakehouse]
  GO --> VS[(Vector store<br/>for RAG)]
  LH --> USE[Reports, models,<br/>agents and APIs]
  VS --> USE
```

## The parts

| Part | What it does | OCI service |
|---|---|---|
| Batch loads | Copies data from databases, apps and other clouds on a schedule. | OCI Data Integration |
| Change capture | Copies changes as they happen, so the lake stays current. | OCI GoldenGate |
| Event streams | Takes in events and moves them into storage. | OCI Streaming, OCI Service Connector Hub |
| Data lake | Keeps data in three stages: bronze (raw), silver (cleaned) and gold (ready to use). | OCI Object Storage |
| Clean and join | Turns bronze into silver and gold. | OCI Data Integration, or OCI Data Flow (Apache Spark) for big jobs |
| Warehouse | Serves gold data to SQL, reports and models, and can read lake files without copying them. | Oracle Autonomous AI Lakehouse |
| Vector store | Holds embedded passages for RAG and agents. | Oracle AI Database 26ai with AI Vector Search, as in RAG on OCI |
| Catalog and safety | Records what data exists and where it came from, masks personal data, and keeps keys and access rules. | OCI Data Catalog, Oracle Data Safe, OCI Vault, OCI Identity and Access Management, OCI Audit, OCI Logging |

## How data flows

1. Data arrives by batch load, change capture, event stream or file upload, and lands in bronze as it came.
2. Clean and join jobs fix types, remove duplicates and apply business rules, writing silver.
3. Further jobs shape silver into gold tables and passages for a known use.
4. The warehouse serves gold to reports, models and agents. For RAG, gold passages are embedded and loaded into the vector store.
5. The catalog records where each table came from, and Data Safe masks personal data before it leaves the lake.

## Choices to make

- **Batch or real time:** nightly batch loads are simpler and cheaper. Use change capture only when the AI must see changes within minutes.
- **Clean in the lake or in the warehouse:** Data Integration or Data Flow clean data in the lake; transforming inside the warehouse suits teams that know SQL best.
- **How far to go:** not every source needs gold. Build gold only for the data a named use needs.
- **Who owns each source:** name an owner who fixes bad data at its source, not only in the pipeline.

## Risks

- **Garbage in, confident answers out:** AI built on stale or wrong data answers wrongly but sounds sure. Check data quality at each stage.
- **Personal data spreading:** copies multiply in a lake. Mask or drop personal data as early as you can, and keep it in the required region.
- **Pipelines that break quietly:** a failed nightly job leaves the AI on old data. Alert on failures and on data that stops changing.
- **Building the whole platform first:** start with the one source the first use case needs.

## Sources

- [Data platform: data lakehouse](https://docs.oracle.com/en/solutions/oci-curated-analysis/index.html) (Oracle Architecture Center)
- [Build a secure OCI Data Integration environment with pre-built tasks from templates](https://docs.oracle.com/en/solutions/oci-data-integration/index.html) (Oracle Architecture Center)
