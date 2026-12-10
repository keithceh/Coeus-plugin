# Phos — the atlas colour palette

**Phos** (Greek φῶς, "light") · version 1.0.0 · generated 2026-11-30.
Portable copies: `phos-palette.css` (three-state theme custom properties) and
`phos-palette.json` (machine-readable). This file is canonical; if they
disagree, this file wins and the others are regenerated from it.

> **Status of adoption.** Integrated as of atlas v1.4.0: `template.html` and the
> ToC contract both carry these tokens, with the System→Light→Dark toggle.
> Portable copies ship beside this spec (`phos-palette.css`, `phos-palette.json`).

## Philosophy

Five hues at one chroma per mode, split across two lightness tiers, so that
**every** pair of groups — not just neighbours — stays distinguishable under
protan and deutan simulation. Colour names a group and nothing else: status
rides on border dash, change rides on one magenta signal no group may wear.
Everything else sits on a single slate axis (OKLCH h ≈ 257) so the chrome
recedes and the groups carry the light.

## How it was built

Every value is **defined** in OKLCH and its hex derived (out-of-gamut
definitions are rejected, never clipped). The OKLCH column below is the hex
**measured back**, so it may differ from the definition in the third decimal.

| | Light mode | Dark mode |
|---|---|---|
| Chroma (all five hues) | C 0.14 | C 0.15 |
| High tier — azure, amber, jade | L 0.63 | L 0.70 |
| Low tier — crimson, violet | L 0.44 | L 0.53 |
| Neutral slate | L 0.54, C 0.012 | L 0.61, C 0.012 |
| Hue angles | 251 · 19 · 66 · 302 · 160 | same (±0.5) |

**Why two tiers and not one flat band.** Protanopia and deuteranopia collapse
the red–green axis, so under simulation five equal-lightness hues can only
separate along blue–yellow — five colours do not fit on one axis at ΔE ≥ 8. A
second lightness tier adds the axis that CVD leaves intact. The two tiers are
19 L-points apart (light) / 17 (dark), and hues are distributed across them so
that each wheel-neighbour pair is also split by tier.

**Why the hues are not exactly 72° apart.** A search constrained to even
spacing (every gap ≥ 60°) could not get the all-pairs CVD worst case above
ΔE ≈ 1–4 in both modes: an evenly spaced set inevitably puts two hues on the
same dichromat confusion line at the same lightness. The adopted angles
(gaps 47° · 94° · 91° · 51° · 77°) are the even-as-possible arrangement that
clears every gate; the two tight gaps (crimson↔amber, azure↔violet) are
exactly the pairs split by tier, so they differ in lightness by ≥ 0.17.

Search method (reproducible): random-restart hill-climbing over L/C/h per slot
maximising min(all-pairs CVD ΔE / 8, all-pairs normal ΔE / 15) in both modes
with 3:1 contrast and band constraints, then a rounded-grid polish (L to 0.01,
C to 0.005, h to 1°), then enumeration of all 120 slot orders for the best
worst-adjacent pair. Ordering, accent and contrast audits all used the
validator's own conversion and CVD functions.

## Tokens

Token names are the atlas template's `:root` names so the block drops in;
three are new (`--faint`, `--acc-ink`, `--g0`) and two template tokens
are retired (see Integration notes).

### Categorical — five slots + neutral

| Token | Role | Light hex | Light OKLCH | Dark hex | Dark OKLCH |
|---|---|---|---|---|---|
| `--g1` | Categorical slot 1 - azure (high tier) | `#3f8dda` | oklch(0.631 0.139 250.8) | `#4ea2f8` | oklch(0.699 0.151 251.3) |
| `--g2` | Categorical slot 2 - crimson (low tier) | `#902632` | oklch(0.440 0.141 19.0) | `#b23e48` | oklch(0.530 0.150 18.9) |
| `--g3` | Categorical slot 3 - amber (high tier) | `#c17501` | oklch(0.630 0.140 66.1) | `#dc8818` | oklch(0.699 0.150 65.8) |
| `--g4` | Categorical slot 4 - violet (low tier) | `#623a91` | oklch(0.440 0.139 302.2) | `#7d52b3` | oklch(0.531 0.150 302.0) |
| `--g5` | Categorical slot 5 - jade (high tier) | `#0da26b` | oklch(0.630 0.140 160.0) | `#23ba7d` | oklch(0.700 0.150 159.9) |
| `--g0` | Neutral slot - slate (hue:null, ungrouped, past slot 5) | `#6a6f76` | oklch(0.540 0.013 256.7) | `#7f848b` | oklch(0.611 0.012 256.7) |

Group tints (enclosure fill) are the slot colour at alpha **0.13** (light) /
**0.18** (dark): `--g1f` … `--g5f`, `--g0f`. Primary ink on every tint
measures ≥ 13.8:1 light / ≥ 11.7:1 dark.

### Signal accent

| Token | Role | Light hex | Light OKLCH | Dark hex | Dark OKLCH |
|---|---|---|---|---|---|
| `--acc` | Signal accent - delta badges (new/changed), hit/focus rings, active-view rule. Non-text. | `#d64fb1` | oklch(0.639 0.200 340.1) | `#feb8e6` | oklch(0.861 0.099 339.9) |
| `--acc-ink` | Signal ink - links and any text that must wear the accent hue | `#aa2b8a` | oklch(0.520 0.190 340.1) | `#feb8e6` | oklch(0.861 0.099 339.9) |

### Surfaces and inks

| Token | Role | Light hex | Light OKLCH | Dark hex | Dark OKLCH |
|---|---|---|---|---|---|
| `--bg` | Page / chart surface (the validator surface) | `#ffffff` | oklch(1.000 0.000 none) | `#0d1014` | oklch(0.172 0.010 255.7) |
| `--card` | Raised surface - header, regions, overlays | `#f4f6f8` | oklch(0.972 0.003 247.9) | `#13171e` | oklch(0.204 0.015 261.6) |
| `--code` | Inset surface - badges, chips, neutral fill | `#eef0f4` | oklch(0.955 0.006 264.5) | `#080a0d` | oklch(0.144 0.007 256.9) |
| `--bd` | Hairline border | `#d6dbe3` | oklch(0.890 0.012 259.8) | `#252c35` | oklch(0.290 0.019 254.8) |
| `--fg` | Primary ink - titles, labels, values | `#161b22` | oklch(0.220 0.016 256.8) | `#e5e8ec` | oklch(0.930 0.006 255.5) |
| `--mut` | Secondary ink - descriptions, axis/meta text | `#5d646e` | oklch(0.501 0.018 257.2) | `#a0a5ac` | oklch(0.720 0.012 256.7) |
| `--faint` | Muted ink - non-essential hints only (>=3:1, never body text) | `#81878f` | oklch(0.621 0.014 255.5) | `#767b82` | oklch(0.581 0.012 256.7) |

`--bg` is the validator surface. `--dim`, `--shadow` and `--scrim` keep the
template's values (they are not colours a reader decodes).

## Assignment rules

1. **By position, never by data.** A group's slot is its 1-based position in
   `layout.group_order` — the FROZEN position, counting every group, null
   included: first position → `--g1` azure, then crimson, amber, violet, jade.
   A `hue: null` group consumes its position and wears neutral, leaving its
   slot unworn, so nulling or removing an earlier group never repaints a later
   one (colour follows the group; R12). *(Erratum 2026-Nov-30: an earlier
   wording said "position among non-null groups" — superseded by this rule and
   by the integration note below, which always said frozen.)* Numeric
   `layout.hues` values are ignored.
2. **`"hue": null` → neutral.** So do `__ungrouped__` and any group past the
   fifth. A sixth hue is never generated and slots are **never cycled** — a
   shared colour would mean two groups at once. Past five is a grouping defect
   (R10's review checklist), not a palette problem.
3. **Colour follows the group, not its rank.** Because `group_order` is
   frozen (R12), a group keeps its slot across versions. A filter, a collapsed
   group or a removed member must never repaint the survivors.
4. **Text never wears a group colour.** Labels, counts and values stay in
   `--fg` / `--mut`; the coloured stroke or swatch beside them carries
   identity.
5. **Never colour alone (R10).** Kind keeps its corner radius, status keeps its
   dash; the atlas still reads in monochrome and in print.

Slot order `azure > crimson > amber > violet > jade` was chosen from the 120
enumerated orders: worst adjacent CVD ΔE 18.9, normal 20.7 across both modes,
opening on blue for continuity with the 1.1.x template's slot 1. (The single
best order, crimson > azure > amber > violet > jade, reaches 24.6 / 27.9; both
are far above the gate, and because the set also passes **all-pairs**,
adjacency is not load-bearing — any two groups may sit side by side on the map.)

## Status treatments

Status is **encoded by border dash** — that is the channel, unchanged from the
template's `statusDash()` and `.sdash` underline. Opacity and ink are
companions that make the dash easier to read at a glance; they are never the
signal on their own, and they are **never colour**: a superseded azure group is
still azure.

| Status | stroke-dasharray | `.sdash` underline | Mark opacity | Fill | Label ink | Worst mark contrast on `--bg` (light / dark) |
|---|---|---|---|---|---|---|
| active | `none` | solid | 1 | group tint | `--fg` | 3.28:1 / 3.34:1 |
| superseded | `7 4` | double | 0.45 | group tint | `--mut` | 1.67:1 / 1.55:1 |
| draft | `2 3` | dotted | 1 | none (outline only) | `--fg` | 3.28:1 / 3.34:1 |
| unknown | `9 3 2 3` | dashed | 0.65 | group tint | `--mut`, italic | 2.14:1 / 2.04:1 |

- Opacity applies to the **mark** (stroke + fill) only, never to the label:
  the label stays at full ink contrast (`--fg` ≥ 15:1, `--mut` ≥ 5.2:1 light,
  ≥ 7.2:1 dark on every surface).
- Superseded and unknown marks fall below 3:1 **on purpose** — they are meant
  to recede. The relief is the status word printed in the node (`.sdash`) plus
  the dash; nothing is decodable from the faded stroke alone.
- CSS tokens: `--st-<status>-dash`, `--st-<status>-op`, `--st-<status>-ink`.

## Delta (changed / new) rule

- One signal: `--acc`, magenta (h 340). Delta badges keep their **double
  3px border** (the non-colour channel) and wear `--acc` on that border; badge
  text stays `--fg` on `--code`.
- `--acc` is reserved: no group ever takes it, and it also marks the
  transient hit / focus ring and the active-view rule — "look here" in every
  case. It is **non-text**; a link or any text in the accent hue uses
  `--acc-ink` (6.1:1 light, 12.0:1 dark).
- Separation from every categorical slot (ΔE, OKLab ×100):

| Mode | Pair | Normal ΔE | CVD ΔE (min protan/deutan) |
|---|---|---|---|
| light | --acc vs --g1 | 24.2 | 9.2 |
| light | --acc vs --g2 | 23.6 | 22.1 |
| light | --acc vs --g3 | 23.6 | 18.4 |
| light | --acc vs --g4 | 23.5 | 14.7 |
| light | --acc vs --g5 | 34 | 9.2 |
| light | --acc vs --g0 | 22.2 | 9.5 |
| dark | --acc vs --g1 | 24.1 | 12.9 |
| dark | --acc vs --g2 | 34.5 | 33.3 |
| dark | --acc vs --g3 | 23.7 | 22.6 |
| dark | --acc vs --g4 | 34.3 | 32.6 |
| dark | --acc vs --g5 | 29.7 | 14.7 |
| dark | --acc vs --g0 | 26.8 | 21.9 |

  Dark `--acc` is deliberately pale (L 0.86): it is the only way to sit ≥ 12.9
  CVD-ΔE from all five dark slots. It is 12.1 ΔE from `--fg`, which never
  matters — the ring surrounds `--fg` text and is distinguished by its double
  border, not its hue.

## Validation — the hard gate

Run from the repo root against the dataviz skill's
`scripts/validate_palette.js` (Machado–Oliveira–Fernandes 2009 at severity
1.0; ΔE = Euclidean OKLab ×100; gates: CVD ≥ 8 target / ≥ 6 floor, normal
vision ≥ 15 hard, contrast ≥ 3:1 or relief).

| Run | Mode | Pairs | Surface | Verdict | Worst CVD ΔE | Worst normal ΔE |
|---|---|---|---|---|---|---|
| T1 | light | adjacent | `--bg` | **ALL CHECKS PASS** | 20.5 (amber↔crimson) | 22.1 |
| T2 | dark | adjacent | `--bg` | **ALL CHECKS PASS** | 18.9 (amber↔crimson) | 20.7 |
| T3 | light | all | `--bg` | **ALL CHECKS PASS** | 9.4 (jade↔amber) | 17.4 (violet↔crimson) |
| T4 | dark | all | `--bg` | **ALL CHECKS PASS** | 10.0 (jade↔amber) | 18.7 (violet↔crimson) |
| T5 | light | all, +neutral | `--bg` | FAILED — chroma floor on the neutral only | 9.4 | 15.6 (slate↔azure) |
| T6 | dark | all, +neutral | `--bg` | FAILED — chroma floor on the neutral only | 10.0 | 16.3 (slate↔violet) |
| T7 | light | all | `--card` | **ALL CHECKS PASS** | 9.4 | 17.4 |
| T8 | dark | all | `--card` | **ALL CHECKS PASS** | 10.0 | 18.7 |

**Floors accepted, and why.**

- **T5/T6 chroma floor.** The validator's chroma check exists to stop a
  *categorical* hue from reading as grey. The neutral slot's job is to read as
  grey — "no group identity" — so it fails that check by definition, and
  raising its chroma past 0.10 would turn it into a sixth hue, which R10
  forbids. Every check that protects the *other* groups from it passes:
  slate is ≥ 15.6 normal-ΔE and ≥ 9.4 CVD-ΔE from every hue in both modes.
- **All-pairs CVD worst case is jade↔amber at 9.4 / 10.0** — above the 8
  target, but the thinnest margin in the set. It is the pair the two-tier
  structure cannot split (both high tier) and is separated by hue alone along
  the blue–yellow axis that dichromats keep.
- **Tritan is reported, not gated**: worst all-pairs tritan ΔE is 3.6 light /
  3.9 dark (jade↔amber). Tritanopia is far rarer than protan/deutan; the
  atlas's direct group labels (R1) and shape/dash redundancy (R10) carry those
  readers.
- **Contrast:** every hue clears 3:1 on `--bg` and `--card` in both modes
  (lowest: light jade 3.03:1 on `--card`). No relief needed for the
  categorical set; the relief rule applies only to faded status marks (above).

Replaces the 1.1.x template palette, which passed adjacent-only: under
`--pairs all` it FAILs in light (normal ΔE 12.9, pink↔orange) and in dark
(CVD ΔE 1.6, pink↔green; normal ΔE 10.6, ochre↔orange).

### Contrast audit (WCAG 2 ratio; APCA in the JSON)

| Mode | Pair | Ratio | Min | Result |
|---|---|---|---|---|
| light | --fg on --bg | 17.3:1 | 7:1 | pass |
| light | --mut on --bg | 5.98:1 | 4.5:1 | pass |
| light | --faint on --bg | 3.62:1 | 3:1 | pass |
| light | --acc-ink on --bg | 6.14:1 | 4.5:1 | pass |
| light | --mut on --card | 5.52:1 | 4.5:1 | pass |
| light | --faint on --card | 3.34:1 | 3:1 | pass |
| light | --acc-ink on --card | 5.67:1 | 4.5:1 | pass |
| light | --mut on --code | 5.24:1 | 4.5:1 | pass |
| light | --faint on --code | 3.18:1 | 3:1 | pass |
| light | --acc-ink on --code | 5.38:1 | 4.5:1 | pass |
| light | --g1 mark on --bg | 3.48:1 | 3:1 | pass |
| light | --g1 mark on --card | 3.21:1 | 3:1 | pass |
| light | --g2 mark on --bg | 8.37:1 | 3:1 | pass |
| light | --g2 mark on --card | 7.73:1 | 3:1 | pass |
| light | --g3 mark on --bg | 3.61:1 | 3:1 | pass |
| light | --g3 mark on --card | 3.33:1 | 3:1 | pass |
| light | --g4 mark on --bg | 8.29:1 | 3:1 | pass |
| light | --g4 mark on --card | 7.65:1 | 3:1 | pass |
| light | --g5 mark on --bg | 3.28:1 | 3:1 | pass |
| light | --g5 mark on --card | 3.03:1 | 3:1 | pass |
| light | --g0 mark on --bg | 5.06:1 | 3:1 | pass |
| light | --g0 mark on --card | 4.67:1 | 3:1 | pass |
| light | --acc mark on --bg | 3.74:1 | 3:1 | pass |
| light | --acc mark on --card | 3.45:1 | 3:1 | pass |
| dark | --fg on --bg | 15.51:1 | 7:1 | pass |
| dark | --mut on --bg | 7.69:1 | 4.5:1 | pass |
| dark | --faint on --bg | 4.47:1 | 3:1 | pass |
| dark | --acc-ink on --bg | 12:1 | 4.5:1 | pass |
| dark | --mut on --card | 7.25:1 | 4.5:1 | pass |
| dark | --faint on --card | 4.21:1 | 3:1 | pass |
| dark | --acc-ink on --card | 11.3:1 | 4.5:1 | pass |
| dark | --mut on --code | 8:1 | 4.5:1 | pass |
| dark | --faint on --code | 4.65:1 | 3:1 | pass |
| dark | --acc-ink on --code | 12.47:1 | 4.5:1 | pass |
| dark | --g1 mark on --bg | 7.13:1 | 3:1 | pass |
| dark | --g1 mark on --card | 6.71:1 | 3:1 | pass |
| dark | --g2 mark on --bg | 3.34:1 | 3:1 | pass |
| dark | --g2 mark on --card | 3.14:1 | 3:1 | pass |
| dark | --g3 mark on --bg | 6.88:1 | 3:1 | pass |
| dark | --g3 mark on --card | 6.48:1 | 3:1 | pass |
| dark | --g4 mark on --bg | 3.39:1 | 3:1 | pass |
| dark | --g4 mark on --card | 3.19:1 | 3:1 | pass |
| dark | --g5 mark on --bg | 7.62:1 | 3:1 | pass |
| dark | --g5 mark on --card | 7.18:1 | 3:1 | pass |
| dark | --g0 mark on --bg | 5.06:1 | 3:1 | pass |
| dark | --g0 mark on --card | 4.77:1 | 3:1 | pass |
| dark | --acc mark on --bg | 12:1 | 3:1 | pass |
| dark | --acc mark on --card | 11.3:1 | 3:1 | pass |

### Full validator transcripts

```text
### T1 light, adjacent, --bg
$ node validate_palette.js "#3f8dda,#902632,#c17501,#623a91,#0da26b" --mode light --surface "#ffffff" --pairs adjacent

Palette (light, surface #ffffff, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.43–0.78
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst adjacent #c17501↔#902632 ΔE 20.5 (deutan) · tritan 19.5
  [PASS] Normal-vision floor    worst adjacent #c17501↔#902632 ΔE 22.1 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)

### T2 dark, adjacent, --bg
$ node validate_palette.js "#4ea2f8,#b23e48,#dc8818,#7d52b3,#23ba7d" --mode dark --surface "#0d1014" --pairs adjacent

Palette (dark, surface #0d1014, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.48–0.7
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst adjacent #dc8818↔#b23e48 ΔE 18.9 (deutan) · tritan 17.5
  [PASS] Normal-vision floor    worst adjacent #dc8818↔#b23e48 ΔE 20.7 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)

### T3 light, all-pairs, --bg
$ node validate_palette.js "#3f8dda,#902632,#c17501,#623a91,#0da26b" --mode light --surface "#ffffff" --pairs all

Palette (light, surface #ffffff, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.43–0.78
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst all-pairs #0da26b↔#c17501 ΔE 9.4 (deutan) · tritan 3.6
  [PASS] Normal-vision floor    worst all-pairs #623a91↔#902632 ΔE 17.4 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)

### T4 dark, all-pairs, --bg
$ node validate_palette.js "#4ea2f8,#b23e48,#dc8818,#7d52b3,#23ba7d" --mode dark --surface "#0d1014" --pairs all

Palette (dark, surface #0d1014, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.48–0.7
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst all-pairs #23ba7d↔#dc8818 ΔE 10.0 (deutan) · tritan 3.9
  [PASS] Normal-vision floor    worst all-pairs #7d52b3↔#b23e48 ΔE 18.7 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)

### T5 light, all-pairs, 5 slots + neutral, --bg
$ node validate_palette.js "#3f8dda,#902632,#c17501,#623a91,#0da26b,#6a6f76" --mode light --surface "#ffffff" --pairs all

Palette (light, surface #ffffff, categorical): 6 slots
  [PASS] Lightness band         all 6 inside L 0.43–0.78
  [FAIL] Chroma floor           below floor (reads gray): [["#6a6f76",0.013]]
  [PASS] CVD separation         worst all-pairs #0da26b↔#c17501 ΔE 9.4 (deutan) · tritan 3.6
  [PASS] Normal-vision floor    worst all-pairs #6a6f76↔#3f8dda ΔE 15.6 (normal)
  [PASS] Contrast vs surface    all 6 >= 3:1

  → FAILED — fix the marked checks  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 1)

### T6 dark, all-pairs, 5 slots + neutral, --bg
$ node validate_palette.js "#4ea2f8,#b23e48,#dc8818,#7d52b3,#23ba7d,#7f848b" --mode dark --surface "#0d1014" --pairs all

Palette (dark, surface #0d1014, categorical): 6 slots
  [PASS] Lightness band         all 6 inside L 0.48–0.7
  [FAIL] Chroma floor           below floor (reads gray): [["#7f848b",0.012]]
  [PASS] CVD separation         worst all-pairs #23ba7d↔#dc8818 ΔE 10.0 (deutan) · tritan 3.9
  [PASS] Normal-vision floor    worst all-pairs #7f848b↔#7d52b3 ΔE 16.3 (normal)
  [PASS] Contrast vs surface    all 6 >= 3:1

  → FAILED — fix the marked checks  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 1)

### T7 light, all-pairs, --card
$ node validate_palette.js "#3f8dda,#902632,#c17501,#623a91,#0da26b" --mode light --surface "#f4f6f8" --pairs all

Palette (light, surface #f4f6f8, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.43–0.78
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst all-pairs #0da26b↔#c17501 ΔE 9.4 (deutan) · tritan 3.6
  [PASS] Normal-vision floor    worst all-pairs #623a91↔#902632 ΔE 17.4 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)

### T8 dark, all-pairs, --card
$ node validate_palette.js "#4ea2f8,#b23e48,#dc8818,#7d52b3,#23ba7d" --mode dark --surface "#13171e" --pairs all

Palette (dark, surface #13171e, categorical): 5 slots
  [PASS] Lightness band         all 5 inside L 0.48–0.7
  [PASS] Chroma floor           all 5 >= 0.1
  [PASS] CVD separation         worst all-pairs #23ba7d↔#dc8818 ΔE 10.0 (deutan) · tritan 3.9
  [PASS] Normal-vision floor    worst all-pairs #7d52b3↔#b23e48 ΔE 18.7 (normal)
  [PASS] Contrast vs surface    all 5 >= 3:1

  → ALL CHECKS PASS  (CVD in the 6–8 floor band is legal ONLY with secondary encoding: direct labels, gaps, or texture)
  scope: categorical palettes only. For a lone status/text color check text contrast with this script's apca() or contrast(); for a sequential ramp, lightness monotonicity.

(exit 0)
```

## Memory and perception rationale

This section ties choices to evidence already cited in `design_rules.md`; it
adds no new study.

- **Five slots, not more** — R10. Healey 1996 found only 5–7 colours are
  identified rapidly and accurately (38 observers; a '95-vs-'96 discrepancy in
  the source is unresolved). Phos sits at the bottom of that range and makes
  the cap structural: there is no sixth hue to reach for.
- **One distinct hue per group, one reserved signal** — R10, Treisman &
  Gelade 1980: a target that differs on a single feature is found in parallel
  ("pops out"); a conjunction is searched serially. That is why a delta is one
  hue (`--acc`) no group may share, rather than e.g. "a brighter version of
  the group colour", which would make finding changes a conjunction search.
- **Colour helps or hurts** — R10, Christ 1975 (42 studies). So colour is
  never the only channel: kind = corner radius, status = dash, delta = double
  border. Phos changes hue values, not that redundancy.
- **Only code distinctions that exist outside the artifact** — R11,
  Skulmowski 2021/22 guidance reversal: colour cues present at learning but
  absent at test produced the worst retention and transfer. Group membership
  and status exist outside the atlas; Phos colours only the first and keeps
  status off the hue channel, so a reader who learned the map in colour and
  later sees it in print loses nothing that was carried by colour alone.
- **Perceptual uniformity** — OKLCH is used because OKLab was *designed* so
  that equal Euclidean distances approximate equal perceived colour
  differences; that is what makes "one chroma, two lightness tiers" a
  meaningful constraint and what makes the validator's ΔE thresholds
  comparable across hues. This is a property of the colour space, not evidence
  about memory: **Phos makes no claim to improve retention.** Its claim is
  narrower and measured — every pair of groups is distinguishable, in both
  modes, for normal and protan/deutan vision.

## Usage — do / don't

**Do**
- Reference roles (`var(--g3)`, `var(--acc)`), never raw hex.
- Assign slots by `group_order` position; send `hue:null`, ungrouped and
  past-five groups to `--g0`.
- Keep status on the dash and the printed status word; use `--st-*` opacity
  and ink only as companions, on the mark only.
- Use `--acc` for "changed / new" and transient focus only; `--acc-ink` for
  accent-hued text.
- Re-run all eight validator runs above after **any** value change, and paste
  the new transcripts here.

**Don't**
- Don't cycle slots or invent a sixth hue; don't derive a colour from data.
- Don't colour text with a group hue, or fill a whole node with `--acc`.
- Don't encode status with hue (no "superseded = grey" recolouring — that would
  collide with the neutral slot and make status a colour-only cue).
- Don't use `--faint` for anything a reader must read; it is for hints only.
- Don't flip the light palette for dark mode — dark is its own validated set.

## Integration notes (for the template swap)

- Retired: `--pin-parent` and `--pin-child` are defined in 1.1.x but never
  referenced; Phos does not carry them.
- `a{color:var(--acc)}` becomes `var(--acc-ink)`; `.badge.delta` gains
  `border-color:var(--acc)`; `.gsN` maps to `--g0` / `--g0f` instead of
  `--mut` / `--code`.
- The theme block must follow the three-state pattern in `phos-palette.css`
  (bare `:root` light; `@media (prefers-color-scheme: dark)` on
  `:root:not([data-theme="light"])`; `:root[data-theme="dark"]`) so the
  later toggle wins in both directions.
- Rule 3 needs one template change: slots are currently compacted over
  non-null groups, so nulling or removing an earlier group would shift every
  later group's colour. The integration should key slots to a frozen position
  (R12) instead.
- The print stylesheet's `:root` override was widened at integration to `:root,:root[data-theme="dark"]` so a dark-toggled page still prints light.
