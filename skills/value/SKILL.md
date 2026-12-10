---
name: value
version: "1.0.0"
argument-hint: "[business or product] [the steps, services or features to add, in order] [optional: path to a model or figures]"
description: >-
  Trigger on: /coeus:value, "value staircase", "value waterfall", "NPV by step", "what does each service add", "does adding this make it viable", "staircase the value". Prices a business step by step: each added service or feature as one stair, its NPV in weak, middle and strong markets, a waterfall, a DCF, weighted strategies with a gate, and stated confidence. Output: one visual page plus a live workbook. Numbers with their sources, not a decision.
---

> Shared rules: confidence markers and hedged voices come from [`_shared/uncertainty_rules.md`](../_shared/uncertainty_rules.md). Apply these whenever this skill emits a judgment, recommendation, or simulated voice.

# Value — The Value Staircase

Value answers one question: *if we add these things, in this order, is it worth
it — and where should we stop?* It prices a business as a staircase. Each step
is one service, feature or segment; each stair shows what that step adds to net
present value, in more than one market. The deliverable is one visual page and
one live workbook, built from one JSON file.

Method, schema and the page live in
[references/value_model.md](references/value_model.md).

---

## Phase 0 — Trigger Gate

**Manual:** `/coeus:value` or any Trigger-on phrase — always fires.

**Auto-fire — all three must hold:**
1. The user asks what a set of additions is worth, step by step, or whether
   adding them makes a business viable.
2. There are at least two orderable steps and some basis for numbers (a model,
   figures, or assumptions the user will state).
3. No neighbouring skill owns the ask (see When NOT To Trigger).

State `Mode: MANUAL` or `Mode: AUTO` in one line when firing.

## Phase 1 — FRAME (top tier, never delegated)

1. **The base (S0).** What exists today with nothing added: its revenue, its
   cost, the price of getting in. S0 is usually negative; show it anyway.
2. **The steps.** List each addition as S1…Sn in the order it would be built —
   cheapest and least dependent first. For each: what it requires, what it
   earns by year, what it costs (running, one-off, share of revenue), whether
   its revenue scales with the market, and **where each number comes from**.
3. **Two views.** Cash view leaves the owner's time out; owner-paid view charges
   it. Always show both: a business that only works unpaid is a different thing.
4. **Market cases.** At least three — weak, middle, strong — as multipliers on
   the customer path, each with what must be true and evidence for and against.
   Name the **planning case**; default to the weakest the evidence supports.
5. **The gate.** The step after which the next build should wait for evidence.
6. **Ask at most two questions**, only for numbers that cannot be found or
   reasonably assumed. Every assumption is labelled as one.

## Phase 2 — MODEL (never by hand)

Write `value_model.json` to the schema, then build:

```bash
python3 skills/value/scripts/build_value.py Outputs/value_model.json
```

The builder computes, for every step and case: revenue, costs, EBITDA, tax,
free cash flow, exit value, NPV in both views, peak cash, and three strategies —
stop at the gate, build everything, gated build. It writes
`value_staircase.html` and, where `openpyxl` is installed, a formula-driven
`value_staircase.xlsx` whose blue cells are the inputs. Never type a computed
number into the JSON or the reply: change an input and rebuild.

Facts about the outside world (market size, prices, demand outlooks) are looked
up and cited in `evidence`; nothing is cited from memory.

## Phase 3 — READ THE STAIRS (top tier)

Before writing the answer, read the result against these and say what you find:

- **Falling stairs.** Any step with a negative increment in the planning case.
  Say what it needs to turn positive (customers, price, a cheaper build).
- **Sign changes across cases.** A step that pays in one market and not another
  belongs behind the gate.
- **The gate's worth.** Gated build minus the better of the other two
  strategies is what waiting for evidence is worth.
- **Owner-paid view.** If it is negative where cash is positive, say so in the
  answer — it is a side business, not a salary.
- **Exit dependence.** If more than half the planning-case NPV is exit value,
  say so.
- **Peak cash** against whatever cap the user has set.

Write the `answer` (three or four sentences, answer first) and rebuild.

## Phase 4 — CONFIDENCE AND WHAT ELSE

- A weight per market case and a chance per step, each with what must be true.
  State plainly that these are judgement, not statistics.
- `addons`: other revenue that could be added, spun off or bolted on — who
  pays, indicative size, first test, main risk. Kept **out** of the NPV.
- `change`: the three facts that would move the picture.

## Phase 5 — DELIVER

The page has four fixed regions: **At a glance** (answer, four tiles, the
waterfall — 10 seconds) · **Step by step** (staircase by market, what each step
adds, its chance and its basis — 1 minute) · **How to play it** (three
strategies, the DCF) · **How sure** (cases, evidence, add-ons, what would change
it). It is readable in 10 minutes or less; the builder prints the reading time.

In the reply: the answer, the two or three numbers that carry it, anything that
contradicts an earlier figure the user holds, and the files. Do not repeat the
tables. Offer `perspective` for the non-financial angles, a council for the
decision, and `minto` to turn the page into a proposal — on request only.

---

## Hard Rules

- **Every number has a basis.** The builder refuses a step with none.
  "Planning assumption" is an acceptable basis; silence is not.
- **Never compute by hand.** Numbers in the reply come from the built files.
- **Steps are incremental and ordered.** A step's revenue and cost are what it
  adds; `requires` may only name earlier steps.
- **Both views, always.** Cash and owner-paid.
- **Weights are judgement** and are labelled so wherever they appear.
- **Add-ons stay out of the NPV** until they are promoted to a step with a basis.
- **Direction is never colour alone** — rises and falls carry a glyph. The page
  is self-contained (no script, no network) and never edited by hand.
- **No decision.** Value says what the stairs are worth, not whether to climb.
- Uncertainty handling per `_shared/uncertainty_rules.md`.

## When NOT To Trigger

- Whether to do the deal, a premortem, a red team → `llm-council`; an upstream
  E&P asset or well valuation → `ep-council`.
- Non-financial angles on the same subject → `perspective`.
- Structuring the write-up → `minto`.
- A single NPV, a loan schedule, or a spreadsheet fix with no steps to compare
  → answer directly or use a spreadsheet skill.
