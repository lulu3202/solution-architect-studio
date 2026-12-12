---
title: Diagrams and pictures
status: draft
---

# Diagrams and pictures

Step 3 · Design · runs in Claude Code (`/sa-diagrams`) or [C4 Lens](https://github.com/lulu3202/c4-lens) · saves `3-diagrams/`

## Purpose

Turn the design into two C4 diagrams that a client can follow: a System Context diagram (who and what the system talks to) and a Container diagram (the main parts inside it). C4 Lens keeps what you stated apart from what it proposes, and you accept or reject each proposal before anything can be exported.

## When to use it

After the [architecture choice](architecture-choice.md), once the components and data flow are written down. Draw again when a decision record changes the design.

## How to use it

### With Claude Code, on your Claude Pro plan

`/sa-diagrams` needs no key. Install the skill once, as [Run it with Claude Pro](../claude-pro.md) shows, then open Claude Code in the folder that holds your client folders:

```text
/sa-diagrams --client monsoon-air
```

1. It reads `3-architecture.md` and lists every person, system and container, marked **Stated** (the file names it) or **Proposed** (its own idea).
2. Accept or reject each proposal and correct anything wrong.
3. It draws a System Context and a Container diagram in Mermaid and saves them to `3-diagrams/README.md`. GitHub and this site show them as pictures.

### With the C4 Lens app

C4 Lens is a separate app. It needs a [Vercel AI Gateway](https://vercel.com/docs/ai-gateway) key to propose a model, and Graphviz to draw it.

1. Use the online demo, or run it on your laptop:

    ```bash
    git clone https://github.com/lulu3202/c4-lens.git
    cd c4-lens
    python -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    cp .env.example .env    # then add your AI_GATEWAY_API_KEY to .env
    streamlit run app.py
    ```

    You also need Graphviz on your laptop (`brew install graphviz` on a Mac). The online demo link is in the [C4 Lens README](https://github.com/lulu3202/c4-lens#quality-and-deployment).

2. Paste in the problem, the components and the data flow from `3-architecture.md`, then press **Generate architecture**.
3. Accept or reject each proposed person, system and container, and correct anything wrong.
4. Press **Approve reviewed architecture**. The download buttons only appear after this.
5. Download the three files into the client's `3-diagrams/` folder.

Your key stays in your own `.env` file. The Studio website never sees it.

## What it saves

A `3-diagrams/` folder in the client folder. `/sa-diagrams` saves `README.md` with both diagrams in Mermaid. C4 Lens downloads three files:

| File | What it is |
|---|---|
| `c4-context.svg` | The System Context diagram |
| `c4-container.png` | The Container diagram |
| `c4-model.json` | The approved model, which C4 Lens and the agent can read back |

C4 Lens has no command that saves straight into the client folder yet, so you download its files yourself. `3-diagrams/` is the one step that is a folder of pictures, not a Markdown file.

## Monsoon Air example

These two diagrams show what C4 Lens draws for Monsoon Air. They were drawn by hand for this page from `3-architecture.md`, not by C4 Lens. The same diagrams are in [examples/monsoon-air/3-diagrams/](https://github.com/lulu3202/solution-architect-studio/tree/main/examples/monsoon-air/3-diagrams).

**System Context**

```mermaid
flowchart LR
    P([Passenger]) -->|taps Accept or Change| R[Monsoon Air rebooking agent]
    D([Duty manager]) -->|approves vouchers over ₹5,000| R
    S[Schedule feed] -->|cancelled flight| R
    R -->|reads passengers, holds and books seats| B[Booking system]
    R -->|sends offers| M[Monsoon Air app and SMS]
```

**Container**

```mermaid
flowchart LR
    S[Schedule feed] --> A[Rebooking agent<br/>OCI Generative AI Agents]
    A --> F[Fare rules search<br/>Oracle AI Database 26ai]
    A --> T[Booking tools<br/>OCI Functions]
    T --> B[Booking system API]
    A --> O[Offers<br/>app and SMS]
    A --> Q[Approval queue<br/>staff screen]
    A --> L[Logs<br/>OCI Logging]
```

## Next step

Record the choices people might argue about in [Decision records](decision-records.md).
