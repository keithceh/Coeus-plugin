# Value — The Value Staircase

> "If we add these things, in this order, is it worth it — and where should we stop?" Each added service or feature is one stair; each stair shows what that step adds to net present value, in more than one market.

**Version:** v1.0.0 | **Family:** decision · Tier 1 | **Triggers:** `/coeus:value` · `"value staircase"` · `"value waterfall"` · `"NPV by step"` · `"what does each service add"` · `"does adding this make it viable"`

---

## The Problem It Solves

A business plan usually arrives as one number: the NPV of everything, in the market the author hopes for. That hides the two things a decision needs:

1. **Which parts earn their keep.** A plan can be positive overall while two of its five services lose money.
2. **What happens in a weaker market.** A step that pays in a strong market can destroy value in a weak one — and you rarely know which market you are in when you start building.

Value takes the plan apart, prices it one step at a time in several markets, and shows where to stop and wait for evidence.

## What You Get — One Page and One Workbook

![An example value staircase: the answer, four tiles, the waterfall and the staircase by market](../assets/value-staircase.webp)

*An invented example (`skills/value/references/example_value_model.json`). Open `example_value_staircase.html` beside it to see the full page.*

| Read for | You see |
|---|---|
| **10 seconds** | The answer in a few sentences, four numbers, and a waterfall: what each step adds in the planning case — ▲ adds, ▼ removes |
| **1 minute** | The staircase by market case, and for each step what it adds, the chance it delivers, and where its numbers come from |
| **The rest** | Three strategies weighted — stop at the gate, build everything, gated build — the discounted cash flow, how sure we are, other revenue ideas, and what would change the picture |

The page is a single self-contained HTML file (no script, no network). The workbook is formula-driven: change a blue input and everything recalculates. Both are built from `value_model.json` by `skills/value/scripts/build_value.py`.

## How a Run Works

| Phase | What happens |
|---|---|
| **1 · Frame** | The base as it stands (S0), the steps in build order, two views (cash, owner paid), at least three market cases, the gate |
| **2 · Model** | Write `value_model.json`, run the builder. Nothing is computed by hand |
| **3 · Read the stairs** | Falling stairs, steps that change sign between markets, what the gate is worth, the owner-paid view, exit dependence, peak cash |
| **4 · Confidence and what else** | A weight per market and a chance per step — judgement, labelled as such; add-on revenue kept out of the NPV |
| **5 · Deliver** | The page and the workbook; in chat, only the answer and the numbers that carry it |

## The Ideas That Matter

| Idea | Why it matters |
|---|---|
| **Stairs, not a total** | Shows which additions earn their keep |
| **Cash view and owner-paid view** | A business that only works when the owner is unpaid is a side business; the page says so |
| **Planning case = the weakest supported market** | Plans built on the hoped-for market fail quietly |
| **The gate** | Steps that pay only in a strong market wait until evidence shows the market. The gated strategy's lead is what that evidence is worth |
| **A basis on every number** | The builder refuses a step without one. "Planning assumption" is allowed; silence is not |

## How It Relates to Its Neighbours

| Skill | Question it answers | Returns |
|---|---|---|
| **value** | What is each added step worth, and where should we stop? | A staircase with numbers and their sources |
| **perspective** | What are all the angles on this, and do they survive attack? | A map of angles with verdicts |
| **llm-council** / **ep-council** | Should we do it? | A verdict and a premortem |
| **minto** | How do I write this up? | An answer-first structure |

A typical sequence: value for the numbers, perspective for what the numbers leave out, a council to decide, minto to write it up.

## Hard Rules

- **Every number has a basis.**
- **Never compute by hand** — numbers come from the built files.
- **Both views, always.**
- **Weights are judgement** and are labelled so.
- **Add-ons stay out of the NPV** until promoted to a step with a basis.
- **No decision.** Value says what the stairs are worth, not whether to climb.

## Limits

Tax is simplified (no loss carry-forward). Costs that step up with customer numbers sit on the base path unless a step is split. The gated strategy assumes the market is known before the later build starts. Details: `skills/value/references/value_model.md`.

---

Go back to the [Main README](../README.md).
