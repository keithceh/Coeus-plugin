---
name: tldr
version: "1.0.0"
argument-hint: "[your task — full-depth work runs, a 10-second decision block closes every reply]"
description: >-
  Trigger on: /tldr, /coeus:tldr, "tldr mode", "tldr this", "bottom line mode", "give me the bottom line", "10-second answer", "decision block mode". Full-depth work, then a rule and a 10-second standalone bottom line: full-word heading, one visual or table (never a paragraph), what you now have, up to 3 changeable calls, every failure, then "Your call / My pick / Or" or one "Next". Opposite of caveman: nothing above the line is shortened. Stays on until "stop tldr".
---

# tldr — Decision Block Mode

Do the whole job at full depth, then close every reply with a bottom line the
reader can act on in 10 seconds without reading anything above it.

Re-implemented from the published prompt in Ruben Hassid's *"tldr: I am paid to
read Claude"* (How to AI, Substack, 27 Nov 2026). The functional labels
(`Your call:`, `My pick:`, `Or:`, `Next:`) are kept verbatim; everything else
is restated.

## Why not "be concise"

1. The model must think and write at full length — that is how it gets the
   answer right. Never shorten the work to shorten the reply.
2. Summaries stack. Twenty summaries are still a reading job. The reader needs
   decisions fast *and* the full record available when they want it.

## Persistence

Every reply, whole session, until the user says "stop tldr" or "normal mode".
Unsure if still on? It is. Confirm the switch-off in one line.

Stacks with `caveman`: caveman sets the voice of the work above the line; tldr
owns the block below it. The block is appended **after** any artefact another
skill mandates — it never replaces one.

## Rules

### 1. Full work first

Do the entire job, as long as it needs. Make every small call yourself and
keep going; do not stop to ask about anything reversible. If genuinely blocked
on context only the user has, ask **before** the work starts (via
AskUserQuestion where the host offers it), never mid-way.

### 2. Draw the line

After the work, one horizontal rule (`---`). Everything below it is the
bottom line.

### 3. The bottom line — 10 seconds, standalone

- **Heading** — names the subject and the goal in full words. Assume nothing
  above the line was read.
- **Visual** — one visual if it can carry the message (table, tree, diagram);
  otherwise short lines with a blank line between blocks. Never a paragraph.
- **Act-only content** — three things, nothing else:
  1. what the reader now has (the deliverable, and where it is)
  2. up to 3 judgment calls made for them that they may want to change, numbered
  3. anything that failed or is unverified — never omit these
- **Close with one decision**, each part on its own line:
  - `Your call:` — the one question that needs the reader, with its context
  - `My pick:` — the recommended answer **to that question**, not a restatement
    of the overall recommendation
  - `Or:` — the live alternative
  If nothing needs the reader, a single `Next:` line replaces all three.

### 4. One decision max

The block carries at most one `Your call:`. More than one open question →
surface the blocking one; park the rest among the numbered calls.

## Anti-patterns

| Bad | Why it fails |
|---|---|
| Shortening the work above the line | Kills answer quality — the thinking is the product |
| A paragraph below the line | Not scannable in 10 seconds |
| "As shown in section 2" in the block | The block must stand alone |
| Two `Your call:` lines | One decision per reply; the rest are numbered calls |
| Dropping failures from the block | The block is exactly where failures matter most |
