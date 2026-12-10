# Value — Method, Schema and Page

Reference for `skills/value/SKILL.md`. Builder:
[`../scripts/build_value.py`](../scripts/build_value.py).

---

## 1. The method in one paragraph

Take the business as it stands (S0). Add one thing at a time, in build order.
After each addition, discount ten-odd years of free cash flow plus an exit
value and write down the net present value. The differences between successive
values are the stairs: what each step adds. Do it again in a weaker and a
stronger market. A step that adds value in every market is safe to build; one
that adds value only in a strong market waits behind a gate until evidence
shows which market you are in. The difference between a gated build and the
best ungated strategy is what that evidence is worth.

## 2. Arithmetic (what the builder does)

For cumulative step *k*, market multiplier *m*, year *y*:

| Line | Formula |
|---|---|
| Revenue | Σ over steps 0…k of `revenue[y]` × (*m* if `scales_with_market` else 1) |
| Costs | Σ of `cost[y]` + `oneoff[y]` + `cost_pct` × that step's revenue |
| EBITDA | Revenue − Costs |
| EBITDA after owner's time | EBITDA − `owner_time` |
| Free cash flow | EBITDA − `tax` × max(EBITDA, 0) — computed for each view |
| Exit value | `exit_multiple` × max(final-year EBITDA after owner's time, 0) |
| NPV | −`entry_cost` + Σ FCF[y] ÷ (1 + `discount`)^y + exit value ÷ (1 + `discount`)^years |
| Peak cash | Lowest point of cumulative undiscounted cash, cash view |

**Strategies.** A: stop at the gate step. B: build every step. C: in each market
case take the best of stopping at the gate or at any later step — it assumes
the market is known before the post-gate build starts. Each is weighted by the
case weights. Tax is simplified (no loss carry-forward); say so if it matters.

## 3. Schema — `value_model.json`

```json
{
  "title": "Subject: value staircase",
  "byline": "Author | Organisation | Date | Draft",
  "question": "The question the staircase answers.",
  "answer": "Three or four sentences, answer first. Written in Phase 3.",
  "currency": "US$", "years": 10, "discount": 0.15, "tax": 0.24,
  "exit_multiple": 3.5, "entry_cost": 100000, "owner_time": 96800,
  "planning_case": 0, "gate_after": "S3",
  "cases": [
    {"name": "Weak", "mult": 0.45, "weight": 0.5,
     "needs": "What must be true", "for": "Evidence for", "against": "Evidence against"}
  ],
  "steps": [
    {"id": "S1", "name": "Web calculator", "short": "Web calc", "requires": ["S0"],
     "revenue": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], "scales_with_market": true,
     "cost": [0, 0, 0, 0, 0, 0, 0, 0, 0, 0], "cost_pct": 0.22,
     "oneoff": [0, 60000, 0, 0, 0, 0, 0, 0, 0, 0],
     "confidence": 0.65, "basis": "Where these numbers come from"}
  ],
  "evidence": [{"fact": "…", "source": "…", "reading": "What it means here"}],
  "addons": [{"idea": "…", "built_on": "…", "payer": "…", "size": "…",
              "confidence": "…", "test": "…", "risk": "…"}],
  "change": ["Fact one.", "Fact two.", "Fact three."],
  "limits": "Standing caveats."
}
```

Arrays have one value per year. `revenue` is stated at market level 1.0.
Case weights sum to 1. `basis` and `confidence` are required on every step.

**The builder refuses to build** when: a step has no basis or no confidence;
a `requires` names a later or unknown step; arrays are the wrong length;
weights do not sum to 1; or `gate_after` is not a step.

**Modelling notes.**
- A step that *replaces* earlier revenue is written as the increment only.
- Costs that step up with customer numbers (a hire at eight customers) are
  written into the yearly `cost` array for the base path; if they should flex
  by market, split the step or state the simplification in `limits`.
- Shared overheads belong to S0.

## 4. Outputs — created once, updated in place

| File | Role |
|---|---|
| `value_model.json` | The single source of truth |
| `value_staircase.html` | The page. Inline CSS and SVG, no script, no network, light and dark themes |
| `value_staircase.xlsx` | Inputs (blue cells), one sheet per market case with a block per step, a Staircase sheet. Formulas throughout; needs `openpyxl` to build and Excel to calculate |

The page's numbers are computed by the builder; the workbook's formulas mirror
them. Change inputs in the JSON and rebuild both, so they never drift apart.

## 5. The page

| # | Region | Budget | Shows |
|---|---|---|---|
| 1 | At a glance | 10 seconds | The answer, four tiles, the waterfall for the planning case |
| 2 | Step by step | 1 minute | Staircase lines by market case; per step: what it adds in each case, its chance, its basis |
| 3 | How to play it | — | Three strategies weighted; DCF for the planning case to the gate |
| 4 | How sure | — | Market cases with weights and evidence, outside facts, add-ons, what would change it |

Encoding: a rise is ▲ and a fall is ▼ as well as a colour; market cases differ
by dash as well as hue; values are labelled on the marks. Design follows the
atlas `design_rules.md` (fixed regions, direct labels, never colour alone) and
the keymaker quality bar, as in `skills/perspective/references/visual_map.md` §5.

## 6. Provenance

The method is ordinary discounted-cash-flow practice arranged as an incremental
"staircase"; no proprietary framework is reproduced. It was first worked through
on a live software-business evaluation in December 2026 and generalised here.
The example files in this folder use an invented subject.
