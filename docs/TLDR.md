# tldr — The 10-Second Decision Block

> Response-format mode: the work runs at full depth, then every reply closes with a horizontal rule and a bottom line the reader can act on in 10 seconds — without reading anything above it.

**Version:** v1.0.0 | **Family:** decision · Tier 1 | **Triggers:** `/tldr` · `/coeus:tldr` · `"tldr mode"` · `"bottom line mode"` · `"give me the bottom line"` · `"10-second answer"`

---

## The Problem It Solves

When you run everything through Claude — strategy, hiring, finance, legal — the bottleneck stops being the model and becomes *you, reading the model*.

The obvious fixes fail:

1. **"Be concise" kills quality.** The model must think and write at full length — that is how it gets the answer right. Shortening the work shortens the thinking.
2. **Summaries stack.** One summary is fine; twenty summaries are a reading job again. You need decisions fast *and* the full record on hand when a call looks wrong.

tldr changes neither the work nor its length. It changes where your eyes land.

## What Every Reply Looks Like

```
[the full work — complete, at whatever length it needs]

---

## Vendor comparison for the Q3 migration — recommendation ready

| Vendor | Cost/yr | Lock-in | Verdict |
|---|---|---|---|
| A | $84k | none | recommended |
| B | $61k | 3-yr term | cheaper, riskier |

You now have: a scored comparison of all 3 quotes, saved to vendors.md.

Calls you may want to change:
1. Weighted exit-cost at 2x annual fees
2. Excluded Vendor C (no SOC 2)

Not checked: Vendor B's uptime SLA claim — no public record found.

Your call: accept the 3-year lock-in to save $23k/yr?
My pick: no — pay for Vendor A's flexibility.
Or: negotiate B down to a 1-year term first.
```

## The Rules

| # | Rule | Detail |
|---|---|---|
| 1 | **Full work first** | The entire job, as long as it needs. Every small reversible call made autonomously. Blocked on missing context? Ask *before* the work, never mid-way. |
| 2 | **Draw the line** | One horizontal rule after the work. Everything below is the bottom line. |
| 3 | **10 seconds, standalone** | Full-word heading; one visual or table (never a paragraph); what you now have; up to 3 numbered changeable calls; every failure or unverified item. |
| 4 | **One decision max** | At most one `Your call:` + `My pick:` + `Or:`. Nothing needs you? A single `Next:` line. |

## Persistence

Stays on for every reply in the session until you say `"stop tldr"` or `"normal mode"`. The switch-off is confirmed in one line.

## How It Relates to Its Neighbours

| Skill | What it changes | Boundary |
|---|---|---|
| **tldr** | The *close* of every reply | Full depth kept; a decision block is appended |
| **caveman** | The *voice* of the whole reply | Compresses everything; stacks cleanly with tldr — caveman above the line, tldr below it |
| **minto** | The *structure* of a document deliverable | For memos, reports, decks — not chat replies |

## Provenance

Re-implemented from the published prompt in Ruben Hassid's *"tldr: I am paid to read Claude"* (How to AI, Substack, 27 November 2026). The functional labels — `Your call:`, `My pick:`, `Or:`, `Next:` — are kept verbatim; everything else is restated in Coeus's own words. No third-party files were downloaded or bundled.

---

Go back to the [Main README](../README.md).
