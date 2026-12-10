# Perspective — The Visual Map

Reference for Phase 5 of `skills/perspective/SKILL.md`. The deliverable is one
self-contained HTML page built from one JSON file by
[`../scripts/build_map.py`](../scripts/build_map.py). A picture first, the words
second: a reader should get the shape of the answer in 10 seconds, the angles
that matter in a minute, and the whole map in 10 minutes or less.

---

## 1. Two files, created once, updated in place

| File | Role |
|---|---|
| `perspective_map.json` | The single source of truth. Hand-written by the skill run. |
| `perspective_map.html` | Derived. Never edited by hand — rebuild it. |

Both live in the project's `Outputs/` folder when there is one, otherwise beside
the subject's files. No versioned or dated siblings: a re-run overwrites both.

```bash
python3 skills/perspective/scripts/build_map.py Outputs/perspective_map.json
```

The builder uses the Python standard library only. The page it writes has inline
CSS and inline SVG, **no script, no network, no font or image fetch**, a light
and a dark theme from the reader's system setting, and prints cleanly.

## 2. The page — four fixed regions

The regions never move (atlas rule R12). Each has a reading budget.

| # | Region | Budget | What it shows |
|---|---|---|---|
| 1 | **At a glance** | 10 seconds | The target figure, three counts, the tally |
| 2 | **What carries weight** | 1 minute | Up to three angle cards, the non-payer test, lens-order conflicts as labelled arrows, who is worse off |
| 3 | **The map** | the rest | Every angle by lens: claim and verdict visible, the attack and detail one tap away; fallen angles folded per lens |
| 4 | **Use it** | 1 minute | Audiences × usable angles, three facts that would change the map, inversions, frame critique, source limit |

**The target figure.** Core lenses are concentric bands with the first-ranked
lens at the centre — the hardest ring to hit. Added lenses form a dashed outer
ring, one sector each. Every angle is one mark in its band, labelled with its
ID and linked to its card.

| Encoding | Carries | Never |
|---|---|---|
| **Shape** | Verdict: disc = Holds, ring = Holds if, cross = Falls | colour alone |
| **Position** | Lens (band or sector) | — |
| **Small wedge under a mark** | The angle is a cost or risk, not a benefit | — |
| **Accent halo** | One of the (at most three) angles that carry weight | more than three |
| **Hue** | Lens family only, redundant with position | verdict |

The page reads in monochrome: print it grey and nothing is lost.

## 3. The 10-minute rule

The builder counts the words visible without opening anything and prints the
reading time at 200 words a minute. Over 10 minutes it prints a warning: shorten
the text, do not shrink the type. What keeps a map inside the budget:

- **Word caps (enforce when writing the JSON):** angle ≤ 18 words, attack ≤ 26,
  condition ≤ 20, mechanism ≤ 22, beneficiary ≤ 10, weight `why` ≤ 30,
  conflict label ≤ 24, frame critique ≤ 90.
- A conditional angle shows its **condition**; the attack behind it is folded.
- Fallen angles are folded per lens behind one line that names them.
- At most two conflicts are open; the rest fold.
- No paragraph of prose anywhere above region 4.

## 4. Schema — `perspective_map.json`

```json
{
  "title": "Subject: perspective map",
  "subject": "One sentence: what it is, who runs it, who pays.",
  "question": "The question the map answers.",
  "byline": "Author | Organisation | Date | Draft",
  "source_limit": "What was and was not read of the lens source.",
  "status_note": "Standing caveats.",
  "lenses": [
    {"id": "H", "name": "Humanity", "order": 1, "core": true,
     "question": "Does a person end up able to do, know or decide something new?"},
    {"id": "LO", "name": "Losers", "order": 4, "core": false, "question": "Who is worse off?"}
  ],
  "angles": [
    {"id": "H1", "lens": "H", "angle": "The claim.", "mechanism": "What the subject does.",
     "beneficiary": "Named group", "evidence": "verified",
     "attack": "The strongest attack.", "verdict": "holds_if",
     "condition": "a named, checkable condition", "kind": "benefit"}
  ],
  "weight": [{"id": "H1", "why": "Why it carries weight."}],
  "non_payer": {"who": "One named kind of person who may never pay",
                "can_now": "What they can do because the subject succeeded, or 'No answer yet' and why",
                "angle": "H1", "answered": true},
  "conflicts": [{"gain": "I1", "cost": "S1", "label": "What is paid for, and by whom."}],
  "losers": [{"who": "A group", "how": "How they lose."}],
  "inversions": [{"id": "H1", "opposite": "The world where it is false.", "path": "How we get there."}],
  "frame_critique": "What the lens set flatters and hides.",
  "change": ["Fact one.", "Fact two.", "Fact three."],
  "use": [{"audience": "Investors", "use": ["I3"], "avoid": ["H4"], "note": "Why."}]
}
```

| Field | Allowed values |
|---|---|
| `verdict` | `holds` · `holds_if` · `falls` |
| `evidence` | `verified` · `assumption` · `unknown` · `mixed` |
| `kind` | `benefit` · `cost` |
| `core` | `true` for the ordered lens set (at most five), `false` for added lenses |

**The builder refuses to build** when: an ID is duplicated or unknown; a
`holds_if` angle has no condition; no angle falls (the red team has not
bitten); or no loser is named. These are the skill's hard rules, enforced.

`non_payer` is expected with the default lens set; the builder prints a warning
when it is missing. `answered: false` shows the box as an open gap — use it
rather than inventing a beneficiary.

Optional `"palette": {"g1": "#…", "acc": "#…"}` overrides colour tokens for a
house style. It overrides both themes, so check the dark theme before using it.

## 5. Design sources

The page follows Coeus's own evidence-graded rules first, and borrows a way of
working from four open-source design skills. They are referenced, not bundled;
no file of theirs is copied, and their authors' endorsement is not implied.

| Source | What Perspective takes from it |
|---|---|
| [`atlas`](../../atlas/SKILL.md) · [`design_rules.md`](../../atlas/references/design_rules.md) | Four fixed regions (R5, R12), labels on the marks (R1), verbs on arrows (R3), at most three signals (R8), never colour-only (R10), one re-entry region (R13); the Phos palette; create once, update in place |
| [`keymaker` quality bar](../../keymaker/references/quality_bar.md) | The checklist a finished page is held to |
| [nicobailon/visual-explainer](https://github.com/nicobailon/visual-explainer) | One self-contained HTML page instead of a wall of tables; visual by default |
| [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design) | A diagram is an editorial explanation: inline SVG, no shadows, no stock flowchart look |
| [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Committed design choices and a review pass against generic output |
| [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Read the brief first; set density deliberately rather than by default |

When one of these skills is installed in the session, load it for any bespoke
figure added beyond the builder's page and let it govern polish — but never at
the cost of self-containment, the encoding table in §2, or the 10-minute rule.
