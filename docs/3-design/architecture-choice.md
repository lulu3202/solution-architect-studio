---
title: Architecture choice
status: draft
---

# Architecture choice

Step 3 · Design · runs in your browser · saves `3-architecture.md`
{ .sa-stepline }

## Purpose

Pick a starting design for the client, say why it fits, and write down what you changed. Starting from a reference architecture keeps you from designing from a blank page.

## When to use it

After discovery, once you know the problem, the data and the limits. Come back to it when a decision record changes the design.

## How to use it

1. Read the reference architectures in the [Library](../library/reference-architectures/index.md) and pick the closest one.
2. Fill in the form, starting with the problem in one line.
3. Write each choice that people might argue about as a [decision record](decision-records.md).

The form saves as you type, in this browser only. Use the tabs to read it formatted (**Readable view**) or to copy it for Claude (**Markdown for Claude**). **Download PDF** opens your browser's print window, where you can save a PDF.

<form class="sa-form" data-step="architecture">
<label for="architecture-problem-in-one-line">Problem in one line<span class="sa-hint">The problem this design solves, in one sentence.</span></label>
<textarea id="architecture-problem-in-one-line" rows="2" data-heading="Problem in one line"></textarea>
<label for="architecture-reference-architecture">Reference architecture<span class="sa-hint">Which starting design you used: RAG on OCI, Agents on OCI, Data pipeline on OCI, or your own.</span></label>
<input type="text" id="architecture-reference-architecture" data-heading="Reference architecture" list="sa-refarch-options">
<label for="architecture-why-this-one">Why this one<span class="sa-hint">Why this reference fits the problem, linked to what discovery found.</span></label>
<textarea id="architecture-why-this-one" rows="3" data-heading="Why this one"></textarea>
<label for="architecture-components">Components<span class="sa-hint">Each part of the design and what it does. One line per part.</span></label>
<textarea id="architecture-components" rows="5" data-heading="Components"></textarea>
<label for="architecture-models">Models<span class="sa-hint">Which model does each job (chat, embeddings, reranking) and why.</span></label>
<textarea id="architecture-models" rows="3" data-heading="Models"></textarea>
<label for="architecture-data-flow">Data flow<span class="sa-hint">How a request moves through the design, step by step.</span></label>
<textarea id="architecture-data-flow" rows="4" data-heading="Data flow"></textarea>
<label for="architecture-security-and-access">Security and access<span class="sa-hint">Who can reach what, where keys live, and how data is protected.</span></label>
<textarea id="architecture-security-and-access" rows="3" data-heading="Security and access"></textarea>
<label for="architecture-scale-and-performance">Scale and performance<span class="sa-hint">How the design meets the volumes and speed from discovery.</span></label>
<textarea id="architecture-scale-and-performance" rows="3" data-heading="Scale and performance"></textarea>
<label for="architecture-changes-from-the-reference">Changes from the reference<span class="sa-hint">What you added, removed or swapped, and why.</span></label>
<textarea id="architecture-changes-from-the-reference" rows="3" data-heading="Changes from the reference"></textarea>
<label for="architecture-options-not-picked">Options not picked<span class="sa-hint">Other designs you considered and why they lost.</span></label>
<textarea id="architecture-options-not-picked" rows="3" data-heading="Options not picked"></textarea>
<label for="architecture-open-questions">Open questions<span class="sa-hint">What still needs an answer before building.</span></label>
<textarea id="architecture-open-questions" rows="2" data-heading="Open questions"></textarea>
<datalist id="sa-refarch-options"><option value="RAG on OCI"><option value="Agents on OCI"><option value="Data pipeline on OCI"><option value="Own design"></datalist>
</form>

## What it saves

`3-architecture.md` in the client folder. The same headings are in [templates/3-architecture.md](https://github.com/lulu3202/solution-architect-studio/blob/main/templates/3-architecture.md).

## Monsoon Air example

Monsoon Air's agent has to act, not only answer questions, so the design starts from [Agents on OCI](../library/reference-architectures/agents-on-oci.md) and reuses the [RAG on OCI](../library/reference-architectures/rag-on-oci.md) pattern for the fare rules. Passengers tap Accept before any booking, and vouchers over ₹5,000 wait for a duty manager. Read the whole file: [examples/monsoon-air/3-architecture.md](https://github.com/lulu3202/solution-architect-studio/blob/main/examples/monsoon-air/3-architecture.md).

## Next step

Draw the design with [C4 Lens](diagrams.md), then record the choices in [Decision records](decision-records.md).
