# Perspective — Lenses, Prompts and Attacks

Reference for `skills/perspective/SKILL.md`. Change the lens definitions only
with a source that was read; change prompts and attacks freely as use teaches.

---

## 1. Default lens set — humanity, society, industry

**Source (read).** Reid Hoffman, "Humanity, society, industry", LinkedIn article,
25 November 2026 — read in full from text supplied by the repository owner on
10 December 2026 (LinkedIn does not allow automated retrieval). The same
ordering appears in the transcript of the a16z Podcast episode "Reid Hoffman on
AI, Consciousness, and the Future of Humanity" (20 October 2025). The article
is summarised here in Coeus's words, not reproduced; read the original for the
argument itself. His endorsement of this skill is not implied.

**What the article says, in brief.** Start with the impact on humanity, then
society, then industry. Humanity is first because the point of building
anything is that people live better lives. Society is next, framed as what a
company *owes* the society that made it possible — the people who educated its
staff, the shared institutions that let strangers trust a contract. Inside
those commitments, build a business as valuable as you can. The frame is not
for every day: most days are spent with customers, and the frame is for looking
up now and then to ask where the effort is heading. His own label for each
level is two or three words: better lives; shared responsibilities; useful,
valuable businesses.

| Order | Lens | From the article | The questions it asks |
|---|---|---|---|
| 1 | **Humanity** — better lives | If this works as well as its builders hope, whose life gets better, and how? | Can someone do something that used to be out of reach? Do they have more room to use their own judgment? More time for the people they care for? |
| 2 | **Society** — shared responsibilities | What do we owe the society that made this possible? | Which public goods does the subject rest on — education, institutions, trust, published knowledge — and what does it put back or put at risk? |
| 3 | **Industry** — useful, valuable businesses | Within those commitments, is it a useful and valuable business? | Does a customer get something worth paying for, and does the business last? |

**Three things the article adds that a generic three-level frame would miss.**

1. **Society is a duty lens, not a benefit lens.** List what the subject owes
   and whether it pays, before listing what society gains. An angle that only
   claims a benefit to society, and names no obligation, is incomplete.
2. **A modest answer counts.** In his words, "A modest answer is fine." A small,
   real improvement to someone's day is a valid humanity angle. The scale
   attack is for inflated claims, not for modest ones honestly stated.
3. **The non-payer test.** Name one person who may never pay the business
   anything, and say what they will be able to do because it succeeded. Every
   map built on this lens set answers it (Phase 2) — or states plainly that the
   plan has no answer yet, which is itself a finding.

**Coeus additions (ours, not the article's).** The order rule below, the six
prompts, the attack battery and the widening list are Coeus's own method for
applying the frame. Do not attribute them to the author.

**Order rule.** The triad is ranked. A benefit at a lower lens does not excuse a
cost or an unpaid duty at a higher one. Most commercial subjects are strongest
at *industry* and thinnest at *humanity*; a map that shows the reverse should
be distrusted and re-attacked.

## 2. Custom lens sets

Any ordered or unordered set works: a named framework, the sections of an
article, a stakeholder list. For each lens record: name, definition, source,
and whether the definition was **read** or **inferred**. Inferred definitions
are marked as such in the output.

## 3. Eight prompts for going wide (Phase 2)

Use each prompt against each lens. Not every cell produces an angle.

| Prompt | Ask |
|---|---|
| **Beneficiary** | Who is better off, by name or type? Who never appears in the subject's own marketing? |
| **Mechanism** | Which feature or practice of the subject does the work — not the sector, the subject? |
| **Access** | Who can now do this who could not before — by price, skill, location or language? |
| **Knowledge** | What becomes recorded, comparable, teachable or auditable that was not? |
| **Time** | What changes in one year, five, twenty? What only appears at scale? |
| **Absence** | If the subject vanished tomorrow, who would notice, and how soon? |
| **Debt** | What public good does the subject rest on, and what does it put back? (society lens) |
| **Non-payer** | Who may never pay a cent, and what can they do because this succeeded? |

## 4. Attack battery (Phase 3)

Apply all six; record the strongest.

| Attack | Question | Typical kill |
|---|---|---|
| **Attribution** | Is this the subject's effect, or the sector's, or a customer's? | A small tool claiming its users' outcomes |
| **Counterfactual** | Would it happen anyway, with a substitute or a spreadsheet? | Benefits that exist without the subject |
| **Scale** | Is the claim bigger than the subject? (A modest claim honestly sized passes.) | Humanity-level claims from a niche product |
| **Inversion** | Who is worse off? Can the same feature do harm? | Access for one group is exclusion for another |
| **Lens order** | Does a lower-lens gain depend on a higher-lens cost? | Industry efficiency paid for by public opacity |
| **Evidence** | What would prove it, and does that proof exist? | Claims resting on no count, no customer, no record |

**Self-serving test.** Before finalising a verdict, ask whether a sceptical
outsider would read the angle as marketing. If yes, the verdict is at best
*Holds if*, with the condition being independent evidence.

## 5. Widening list (Phase 4)

Lenses a three-level frame tends to miss. Test at least four.

| Lens | Why a humanity–society–industry frame misses it |
|---|---|
| **The individual** | "Humanity" averages people; one user's working day is not the species |
| **The losers** | Every level is framed as benefit; displaced people and firms sit in none |
| **The state** | Regulator, resource owner and tax collector are one actor with interests of its own, not just "society" |
| **The planet** | Physical and climate consequences have no level in the triad |
| **Future users** | People not yet in the market inherit today's standards and lock-in |
| **The competitor** | What rivals and substitutes gain or lose shapes whether any benefit lasts |
| **The insider** | The owner's and operator's own motives — income, legacy, exit — bias every angle |

## 6. Output conventions

- IDs: lens initial + number (`H1`, `S3`, `I2`). Added lenses use two letters
  so they never collide with the triad: `IN` individual, `LO` losers, `ST`
  state, `PL` planet, `FU` future users, `CO` competitor, `IS` insider.
- Verdict words are exactly **Holds**, **Holds if**, **Falls**.
- Evidence words are exactly **verified**, **assumption**, **unknown**.
- Never net benefits against harms into a single score; the map is the result.
- In `perspective_map.json` the same words are written lower-case with an
  underscore (`holds`, `holds_if`, `falls`); see `visual_map.md` §4.
