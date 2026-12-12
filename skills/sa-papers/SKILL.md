---
name: sa-papers
description: Find recent research papers on arXiv for a client's topic and save the useful ones to 2-papers.md in the client folder. Use when the user runs /sa-papers, or asks for the latest papers or research on what they are designing.
---

# /sa-papers

Step 2 · Research · Paper finder. Saves `2-papers.md` in the client folder.

## How it's called

```text
/sa-papers <topic> [--client <client folder>] [--category <arXiv category>]
```

- With no topic, read the client's `1-discovery.md` and take the topic from **Business problem**. Say in one line which topic you chose.
- With no client folder, use the folder the user is in if it has a `progress.md`; otherwise ask which client.

## Steps

1. Run `fetch_arxiv.py`, which sits in the same folder as this file (`skills/sa-papers/` in the studio repo, `~/.claude/skills/sa-papers/` once installed). It needs no key and makes two requests, three seconds apart:

   ```bash
   python ~/.claude/skills/sa-papers/fetch_arxiv.py "<topic words>" --max 15
   ```

   If the topic has more than four words, keep the four that matter most. If fewer than three papers come back, drop a word and run it once more.
   If it says it couldn't reach arXiv, tell the user and stop. Don't fill in papers another way.
2. Read the title and summary of every paper returned. Keep five to eight that bear on the client's design. Prefer recent papers, but keep an older one if it's the standard work on the topic.
3. Write `2-papers.md` with exactly the headings in `templates/2-papers.md`, in the same order:
   - **Topic:** one line.
   - **Search used:** the words, the category if any, and how many papers came back.
   - **Papers:** one line each: **title** (first author's last name, year), what it found in one sentence, why it matters for this client, and its arXiv abstract link.
   - **What this means for the design:** three to five things to do differently because of these papers.
   - **Gaps:** what the papers don't answer.
4. In `progress.md`, set the Paper finder row to `Draft`.
5. Tell the user in two or three lines what you saved and the one finding that matters most.

## Rules

- Only list papers the script returned, with the link it returned. Never write a paper, author, number or link from memory.
- arXiv papers are preprints and may not be peer reviewed. Say so when a finding is surprising.
- Keep the summaries in your own words. Don't copy abstracts.
- Never put client names or private details into the search. Search the topic only.
- If the script can't reach arXiv, say so and stop. Don't fill the file from memory.
