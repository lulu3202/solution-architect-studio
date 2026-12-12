---
name: sa-diagrams
description: Draw a client's C4 System Context and Container diagrams from 3-architecture.md as Mermaid, after the user accepts each proposed part, and save them to 3-diagrams/README.md in the client folder. Needs no API key, so it runs on a Claude Pro or Max plan. Use when the user runs /sa-diagrams, or asks for C4 or architecture diagrams of a client's design.
argument-hint: "[--client <client folder>]"
---

# /sa-diagrams

Step 3 · Design · Diagrams and pictures. Saves `3-diagrams/README.md` in the client folder.

```text
/sa-diagrams [--client <client folder>]
```

This does C4 Lens's job inside Claude Code, with no Vercel AI Gateway key. Like C4 Lens, it keeps what the files state apart from what you propose, and nothing is drawn until the user has accepted or rejected each proposal.

- With no client folder, use the folder the user is in if it has a `progress.md`; otherwise ask which client.

## Steps

1. Read the client's `3-architecture.md`. Read `1-discovery.md` and `3-decisions.md` if they exist. If `3-architecture.md` is missing, say that step 3's architecture choice comes first and stop.
2. List the parts of the model in three groups: **People** (who uses it), **Systems** (what it talks to outside), **Containers** (the main parts inside it). Mark each one:
   - **Stated:** the files name it. Quote the few words that name it.
   - **Proposed:** you think it's needed but the files don't name it. Say why in a few words.
   Do the same for each connection between parts, with what passes along it.
3. Ask the user to accept or reject each **Proposed** part and connection, and to correct anything wrong. Don't draw until they've answered.
4. Write `3-diagrams/README.md` in this shape, using only Stated and accepted parts:

   ````markdown
   # 3 · Diagrams and pictures

   <!-- Drawn by /sa-diagrams from 3-architecture.md. -->

   ## System Context

   ```mermaid
   flowchart LR
       P([Person]) -->|what they do| S[The system]
       S -->|what passes| X[Outside system]
   ```

   ## Container

   ```mermaid
   flowchart LR
       A[Container<br/>technology] --> B[Container<br/>technology]
   ```

   ## Parts

   | Part | Kind | Stated or accepted |
   |---|---|---|
   ````

   - People are rounded (`([...])`), systems and containers are boxes (`[...]`).
   - Label every arrow with what passes along it, in a few words.
   - Under each container's name, give its technology on a second line (`<br/>`), as `3-architecture.md` names it.
   - Keep each diagram under about 12 boxes. Leave out detail that a client wouldn't follow.
5. In `progress.md`, set the diagrams row to `Draft`.
6. Tell the user in one or two lines what you drew, and that GitHub and the studio's site both show Mermaid as pictures. If they want SVG or PNG files too, they can paste the same parts into C4 Lens.

## Rules

- Add nothing the user didn't accept. A rejected part stays out, even if you still think it's needed; mention it once under **Parts**.
- Keep the same names as `3-architecture.md`, so the diagram, the write-up and the scorecard match.
