---
name: perspective
version: "1.2.0"
argument-hint: "[subject — a business, product, plan or decision] [optional: lens source — article, framework, or named lenses]"
description: >-
  Trigger on: /coeus:perspective, "perspective this", "run perspective", "three lenses", "humanity society industry", "list all the angles", "broaden my perspective", "widen the lens". Goes wide before a decision: lists every angle on a subject through an ordered lens set (default humanity, society, industry), attacks each angle, then adds lenses and losers the frame leaves out. Output: one visual perspective map, readable in 10 minutes. Angles, not a decision.
---

> Shared rules: confidence markers and hedged voices come from [`_shared/uncertainty_rules.md`](../_shared/uncertainty_rules.md). Apply these whenever this skill emits a judgment, recommendation, or simulated voice.

# Perspective — Go Wide, Then Attack Every Angle

Perspective widens the field of view on a subject before anyone decides
anything. It lists every angle through an ordered set of lenses, red-teams each
angle on its own terms, then looks for the lenses and the losers the frame
left out. The deliverable is a **perspective map**, not a recommendation — one
self-contained visual page a reader takes in at a glance and finishes in 10
minutes or less.

Lens definitions, their source and the attack battery live in
[references/lenses.md](references/lenses.md). The page, its schema and its
design sources live in [references/visual_map.md](references/visual_map.md).

---

## Phase 0 — Trigger Gate

**Manual:** `/coeus:perspective` or any Trigger-on phrase — always fires.

**Auto-fire — all three must hold:**
1. The user asks for angles, perspectives, or a wider view — not a verdict.
2. There is a bounded subject: a business, product, plan, policy or decision.
3. No neighbouring skill owns the ask (see When NOT To Trigger).

State `Mode: MANUAL` or `Mode: AUTO` in one line when firing.

## Phase 1 — FRAME (top tier, never delegated)

1. **Subject.** One sentence: what it is, who runs it, who pays for it. Pull
   facts from files or the conversation; mark anything assumed.
2. **Lens set.** Default is the ordered triad in `references/lenses.md`:
   **humanity → society → industry**, highest claim first. The user may supply
   another set by naming lenses or pointing at an article or framework.
3. **Source rule (hard).** A lens taken from a source is defined only by what
   was actually read in this session. If the source cannot be read, say so in
   the first line of the output, use only what is verified about the frame, and
   never reconstruct the author's argument from the title.
4. **Ask at most one question**, only when the subject is undeterminable.

## Phase 2 — GO WIDE (list before judging)

For each lens, list angles without filtering. Minimum five per lens; stop when
two consecutive candidates repeat earlier ones. Use the eight prompts in
`references/lenses.md` (beneficiary, mechanism, access, knowledge, time,
absence, debt, non-payer) so the list is wide rather than five versions of one
idea. With the default lens set: at the society lens list what the subject
**owes** before what society gains, and answer the **non-payer test** — one
named person who may never pay, and what they can do because the subject
succeeded. If the plan has no honest answer, record that as the finding.

Each angle is one row:

| ID | Lens | Angle (claim) | Mechanism | Who benefits | Evidence |
|---|---|---|---|---|---|
| H1 | humanity | … | how the subject causes it | named group | verified / assumption / unknown |

Rules: one claim per row; the mechanism must name what the subject does, not
what its sector does. The Evidence column uses only the three words shown; the
`Likely:` / `[UNVERIFIED]` markers from `_shared/uncertainty_rules.md` apply to
prose outside the table.
Independent lenses may be drafted by subagents (one per lens) when the Agent
tool is available; framing and review stay inline.

## Phase 3 — RED TEAM (every angle, no exceptions)

Run each row through the attack battery in `references/lenses.md`:
**attribution, counterfactual, scale, inversion, lens order, evidence.**
Record the strongest attack — not all six — and a verdict:

| Verdict | Meaning |
|---|---|
| **Holds** | Survives its strongest attack as stated |
| **Holds if** | Survives only under a named, checkable condition |
| **Falls** | The attack is stronger than the claim; do not use it |

A run in which nothing falls has not been red-teamed: repeat Phase 3 with the
attacker's brief reversed (argue the subject is harmful at that lens). Then
check **lens order**: any angle whose lower-lens benefit depends on a
higher-lens cost is flagged as a conflict, whatever its verdict.

## Phase 4 — WIDEN (what the frame cannot see)

1. **Missing lenses.** Test at least four from the widening list in
   `references/lenses.md` (the individual, the losers, the state, the planet,
   future users, the competitor, the insider). Keep those that add an angle the
   lens set missed — at least one new angle per kept lens — and red-team the
   new angles exactly as in Phase 3.
2. **Inversions.** For the three strongest surviving angles, state the world in
   which the opposite is true and what would have to happen to get there.
3. **Frame critique.** One paragraph on what the chosen lens set flatters and
   what it hides. A frame built by an optimist needs a pessimist's reading.

## Phase 5 — MAP (the deliverable: a picture first)

Write `perspective_map.json` to the schema in `references/visual_map.md`, then
build the page — never hand-write the HTML:

```bash
python3 skills/perspective/scripts/build_map.py Outputs/perspective_map.json
```

The page has four fixed regions, in this order:

1. **At a glance (10 seconds)** — the target figure: lenses as concentric
   bands, first-ranked lens at the centre, every angle one mark whose *shape*
   is its verdict; the three counts; the tally by lens.
2. **What carries weight (1 minute)** — at most three angles, the non-payer
   test, the lens-order conflicts drawn as labelled arrows, and who is worse off.
3. **The map** — every angle by lens: claim and verdict visible, attack and
   detail one tap away, fallen angles folded but named.
4. **Use it** — where each surviving angle may and may not be used, the three
   facts that would move a verdict, inversions, frame critique, source limit.

**The 10-minute rule.** Keep to the word caps in `visual_map.md`. The builder
prints the reading time and warns above 10 minutes: cut words, never shrink
type. The builder also refuses to build a map with no fallen angle or no named
loser.

Both files are created once and updated in place — no dated siblings. If no
file can be written, give the same four regions in the reply, tally first.
In the reply, state the counts, the angles that carry weight and the one
conflict that matters, then point to the page — do not repeat the map.

No recommendation on the underlying decision. Offer `llm-council` (or
`ep-council` for an upstream deal) for the decision, `minto` to structure a
document from the map, and `atlas` if the user wants the whole project mapped
— on request only.

---

## Hard Rules

- **Angles are not evidence.** A surviving angle is a claim worth testing, never
  a finding. The map says so on its first screen.
- **No ventriloquism.** Never attribute a view, quote or conclusion to a lens
  source beyond what was read. Direct quotes stay under 15 words, attributed.
- **Order is part of the frame.** With an ordered lens set, a benefit at a lower
  lens never outranks a cost at a higher one; flag it, do not net it off.
- **Losers are named.** Every map names at least one group made worse off, or
  states why none could be found.
- **The non-payer is named** on the default lens set — or the map says the plan
  has no answer. Never invent a beneficiary to fill the slot.
- **Fallen angles stay in the map**, marked Falls. Deleting them hides the work.
- **Shape carries the verdict, never colour alone**; the page is self-contained
  — no script, no network — and never edited by hand.
- **No decision.** Perspective never says proceed or stop.
- Uncertainty handling per `_shared/uncertainty_rules.md`.

## When NOT To Trigger

- The decision itself, a premortem, or adversarial deliberation on a plan →
  `llm-council`; an upstream E&P opportunity → `ep-council`.
- Structuring a memo, report or deck → `minto`.
- A prompt to engineer or compress → `morpheus` / `prompt-master` / `caveman`.
- A visual map of a whole project (files, history, guardrails) → `atlas`.
- Summarising an article with no subject to apply it to → answer directly.
