# Perspective — Go Wide, Then Attack Every Angle

> The step before a decision: every angle on a subject through an ordered set of lenses, each angle red-teamed, the missing lenses and the losers named. You get one visual map you can take in at a glance and finish in 10 minutes — never a recommendation.

**Version:** v1.2.0 | **Family:** decision · Tier 1 | **Triggers:** `/coeus:perspective` · `"perspective this"` · `"three lenses"` · `"humanity society industry"` · `"list all the angles"` · `"broaden my perspective"` · `"widen the lens"`

---

## The Problem It Solves

People evaluating a business, product or plan usually look at it through the one lens they live in — for most commercial work, *industry*: revenue, cost, competition. Two things go wrong:

1. **The view is narrow.** Whole classes of argument — what it does for a person, for an institution, for the public — never get listed, so they are never used and never tested.
2. **The wide view, when it appears, is unattacked.** "This is good for society" arrives as a slogan in a pitch deck. Nobody asks whether it is the product's effect or the sector's, whether it would happen anyway, or who is worse off.

Perspective does both jobs in order: it lists widely, then it attacks everything it listed.

## What You Get — One Page, Picture First

![An example perspective map: the target figure, the counts, the tally and the three angles that carry weight](../assets/perspective-map.webp)

*An invented example (`skills/perspective/references/example_map.json`). Open `example_map.html` beside it to see the full page.*

| Read for | You see |
|---|---|
| **10 seconds** | The target figure — lenses as rings, the first-ranked lens at the centre, every angle one mark. A disc holds, a ring holds on a condition, a cross falls. Beside it: three counts and a tally by lens |
| **1 minute** | The three angles that carry weight, the person who never pays, each lens-order conflict as a labelled arrow, and who is worse off |
| **10 minutes or less** | Every angle by lens — claim and verdict showing, the attack and detail one tap away, fallen angles folded but named — then where each angle may be used and what would change the map |

The page is a single self-contained HTML file: inline CSS and SVG, no script, no network, light and dark themes, prints cleanly. It is built from `perspective_map.json` by `skills/perspective/scripts/build_map.py`, which also prints the reading time and refuses to build a map in which nothing falls or no loser is named. Both files are created once and updated in place.

## How a Run Works

| Phase | What happens | What you see |
|---|---|---|
| **1 · Frame** | Names the subject and the lens set. Default: humanity → society → industry, highest claim first. | One line on the subject, one on the lenses, and — if a lens source could not be read — a plain statement of that |
| **2 · Go wide** | At least five angles per lens, drawn out with six prompts: beneficiary, mechanism, access, knowledge, time, absence | A table: angle, mechanism, who benefits, evidence status |
| **3 · Red team** | Every angle meets six attacks: attribution, counterfactual, scale, inversion, lens order, evidence | The strongest attack and a verdict per angle |
| **4 · Widen** | Tests lenses the frame misses — the individual, the losers, the state, the planet, future users, the competitor, the insider — and inverts the strongest angles | Extra angles, lens conflicts, a paragraph on what the frame flatters |
| **5 · Map** | Writes `perspective_map.json` and builds the visual page from it | The four-region page above; in chat, only the counts, the angles with weight and the conflict that matters |

## The Verdicts

| Verdict | Meaning |
|---|---|
| **Holds** | Survives its strongest attack as stated |
| **Holds if** | Survives only under a named, checkable condition |
| **Falls** | The attack is stronger than the claim — do not use it |

Fallen angles stay in the map. A run in which nothing falls is repeated with the attacker arguing the subject does harm.

## The Default Lenses

| Order | Lens | The question it asks |
|---|---|---|
| 1 | **Humanity** — better lives | If this works as hoped, whose life gets better, and how? |
| 2 | **Society** — shared responsibilities | What do we owe the society that made this possible, and do we pay it? |
| 3 | **Industry** — useful, valuable businesses | Within those commitments, is it a business worth paying for that lasts? |

The set is **ordered**: a benefit at a lower lens never excuses a cost at a higher one. Perspective flags such conflicts instead of netting them off. You can replace the set with any other — a named framework, the sections of an article, a stakeholder list.

## Example

```
/coeus:perspective  How does our well-data digitisation service help — humanity, society, industry?
```

Returns, in order: a one-screen summary ("27 angles: 6 hold, 12 hold if, 9 fall"), the map by lens, the lens conflicts, the three facts that would change a verdict, and where each surviving angle can — and cannot — be used.

## How It Relates to Its Neighbours

| Skill | What it judges | What it returns |
|---|---|---|
| **perspective** | Many small claims about a subject | A map of angles with verdicts — no decision |
| **llm-council** | One plan or decision, as a whole | A verdict, a final plan and a premortem |
| **ep-council** | One upstream E&P opportunity | Nine named votes and a trap screen |
| **minto** | The structure of a document | An answer-first pyramid |
| **atlas** | A whole project — files, history, guardrails | A project map; perspective borrows its design rules, not its subject |

Typical sequence: perspective to see the field, a council to decide, minto to write it up. Each hand-off is offered, never automatic.

## Design Sources

Perspective follows the atlas skill's evidence-graded design rules — four fixed regions, labels on the marks, verbs on arrows, at most three signals, never colour alone — and the keymaker quality bar. It also borrows a way of working from four open-source design skills, referenced and not bundled: [visual-explainer](https://github.com/nicobailon/visual-explainer) (one self-contained page instead of a wall of tables), [diagram-design](https://github.com/cathrynlavery/diagram-design) (a diagram as an editorial explanation), [impeccable](https://github.com/pbakaus/impeccable) (committed design choices and a review pass) and [taste-skill](https://github.com/Leonxlnx/taste-skill) (read the brief, set density on purpose). No file of theirs is copied; their authors' endorsement is not implied. Detail: `skills/perspective/references/visual_map.md`.

## Hard Rules

- **Angles are not evidence.** A surviving angle is a claim worth testing, not a finding.
- **No ventriloquism.** Nothing is attributed to a lens source beyond what was read.
- **Losers are named.** Every map names at least one group made worse off, or says why none was found.
- **Shape carries the verdict**, never colour alone; the page is never edited by hand.
- **No decision.** Perspective never says proceed or stop.

## Provenance

The default lens set follows Reid Hoffman's article "Humanity, society, industry" (LinkedIn, 25 November 2026), read in full from text supplied by the repository owner; the same ordering appears in an a16z Podcast episode of 20 October 2025. In brief, and in our words: start with whether people's lives get better, then ask what the company owes the society that made it possible, and inside those commitments build a useful, valuable business. Three things from the article shape the skill:

- **Society is a duty lens.** Perspective lists what the subject owes — to the public goods it rests on — before what society gains.
- **A modest answer counts.** A small, real improvement to someone's day is a valid humanity angle; only inflated claims are cut down.
- **The non-payer test.** Every map names one person who may never pay the business anything and says what they can do because it succeeded — or says plainly that the plan has no answer yet.

The article is summarised, not reproduced; read the original for the argument. The order rule, the prompts, the attack battery and the widening list are Coeus's own method and should not be attributed to the author. His endorsement is not implied.

---

Go back to the [Main README](../README.md).
