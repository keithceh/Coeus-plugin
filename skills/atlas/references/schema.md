# `atlas.json` — schema

> The structured intermediate for `skills/atlas/`. Written to `Outputs/atlas.json`,
> then injected into `references/template.html` at `/*__ATLAS_DATA__*/` to produce
> `Outputs/atlas.html`, and projected twice more — to markdown as
> `Outputs/atlas_moc.md` (§ Master of Content) and to a navigable page as
> `Outputs/atlas_toc.html` (§ Table of Contents). This file is the contract
> between Phase 1 (survey) and every renderer — they read nothing else. All
> four outputs are created once and updated in place forever; a versioned or
> timestamped sibling is a defect.

Encoding UTF-8, no BOM. Unknown top-level keys are ignored by the template;
missing optional keys degrade gracefully (the region renders with a marked gap,
never a crash).

---

## Top level

| Key | Type | Required | Purpose |
|---|---|---|---|
| `meta` | object | yes | Identity and provenance |
| `frame` | object | yes | Region ① |
| `now` | object | yes | Region ② |
| `map` | object | yes | Region ③ |
| `story` | object | yes | Region ④ |
| `layout` | object | yes | Frozen ordering; neutral-group marking |

---

## `meta`

| Key | Type | Required | Notes |
|---|---|---|---|
| `project` | string | yes | Display name, header strip |
| `generated` | string | yes | ISO-8601 date or datetime of this build |
| `atlas_version` | string | yes | Schema/generator version, `"1.5.0"` for this release |
| `sources[]` | array of object | yes | Every mined source. `{kind, path, note?}` where `kind` ∈ `handover \| artefacts_index \| telemetry \| git \| readme \| changelog \| docs \| filesystem \| interview \| user` |
| `moc` | string | no | Filename of the Master of Content beside `atlas.html`, normally `"atlas_moc.md"`. Its presence is what makes the atlas render a companion-index link in its header strip; omit it and the page renders exactly as it did before 1.2.0 |
| `toc` | string | no | Filename of the visual table of contents beside `atlas.html`, normally `"atlas_toc.html"`. Its presence is what makes the atlas render a **Contents** link in its header strip; omit it and the page renders exactly as it did before 1.3.0 |
| `palette` | string | no | Informational: the palette generation this atlas was rendered with, `"phos@1"` since 1.4.0. The template ignores it — colours are the template's, never the data's — it exists so a reader of the JSON knows which spec the outputs were styled against |

`sources[]` is the traceability spine: nothing may appear in `frame`, `map`, or
`story` that does not trace to a source entry or an `interview`/`user` answer.
Keep each `path` short — the header strip prints every one of them verbatim, so
a handful of long descriptive paths turns the metaline into a paragraph. Put the
detail in `note`, which is not rendered there.

## `frame` — region ①

| Key | Type | Required | Notes |
|---|---|---|---|
| `intent` | string | yes | 1–2 sentences. Also used in the header strip (R14) |
| `scope_in[]` | array of string | yes | What this project covers |
| `scope_out[]` | array of string | yes | Explicit non-goals. An empty array is a finding, not a default |
| `guardrails[]` | array of object | yes | `{id, rule, origin_beat}` — `id` unique, `rule` ≤ 140 chars, `origin_beat` is a `story.beats[].id` or `null` when the origin is genuinely unknown |
| `references[]` | array of object | no | `{label, link?}` — external standards, specs, people, prior work |

Every guardrail badge in the STORY region links back to the guardrail here, and
each guardrail links forward to `origin_beat` (R1 contiguity, R4 causality).

## `now` — region ②

| Key | Type | Required | Notes |
|---|---|---|---|
| `last_touched` | string | yes | ISO-8601 date of the last real work, not of this build |
| `position` | string | yes | Where work stopped, in one or two sentences (R13) |
| `open_threads[]` | array | yes | Unresolved questions and half-finished work. Each entry is a plain string (an **open** thread, as before 1.4.0) or, optionally, `{text, status: "open"|"resolved"}` — the object form exists so a resolved thread can stay on the record and render hollow on the Panorama |
| `next[]` | array of string | yes | Concrete next actions |
| `recall_prompt` | string | no | Optional collapsed "before you look, what do you think the current state is?" prompt. Extrapolation — see `design_rules.md` uncertainty flag 7 |

`now` is rewritten in full on every refresh. It is the only region that does not
inherit from the prior file.

## `map` — region ③

```
map.groups[]  { id, label }
map.nodes[]   { id, label, kind, status, group, desc, link?, delta? }
map.edges[]   { from, to, verb, delta? }
```

| Field | Domain |
|---|---|
| `nodes[].kind` | `artifact` · `input` · `output` · `external` · `person` · `reference` |
| `nodes[].status` | `active` · `superseded` · `draft` · `unknown` |
| `nodes[].desc` | ≤ 120 characters. Rendered inside the node's card, never in a legend. **Only the first ~33 characters fit the card**; the remainder is reachable on hover — front-load the meaning into the opening words |
| `nodes[].link` | Optional path or URL. Project-reference links only |
| `edges[].verb` | **Required, non-empty.** e.g. `constrains`, `feeds`, `supersedes`, `forked-from`, `produces`, `validates` |
| `*.delta` | `new` · `changed` — set on refresh only |

Rules the survey must satisfy before writing this object:

- `edges[].from` / `edges[].to` must both resolve to a `nodes[].id`.
- `nodes[].group` must resolve to a `groups[].id`.
- Groups follow the reader's mental model — purpose, lifecycle, or ownership —
  never alphabetical or file-path order (R5).
- `kind` is the redundant, non-colour channel: the template gives each kind its
  own corner radius and no two kinds share one — `output` square, `external`
  barely rounded, `artifact` lightly rounded, `input` rounded, `reference`
  rounder, `person` stadium. `status` is the second non-colour channel, carried
  by the border dash (`superseded`, `draft`, and `unknown` each dash
  differently; `active` is solid).
- An unestablished node keeps `status: "unknown"` and a `label` that ends in
  `?`; it is never omitted and never guessed (Phase-1 truthfulness rule).

## `story` — region ④

```
story.beats[] { id, date?, what, why, outcome, type, guardrails[], parent?,
                branch?, delta?, status?, replaces? }
```

| Field | Domain |
|---|---|
| `type` | `decision` · `fork` · `failure` · `milestone` |
| `what` | What was done — the action |
| `why` | Why it was done, or what forced it |
| `outcome` | What resulted, including the failure if it failed |
| `guardrails[]` | `frame.guardrails[].id` values that originated at this beat |
| `parent` | Optional `beats[].id` this beat continues from — draws the causal chain |
| `branch` | Optional branch label; two beats sharing a `parent` with different `branch` values render as a fork |
| `date` | Optional. A beat without a date is still a beat; a beat without `why` is a defect |
| `status` | Optional, 1.4.0+, decision-type beats only: `accepted` · `rejected` · `deferred`. Renders on the Panorama ring as fill — shape, never colour. **Absent means NOT RECORDED**, and the Panorama draws unrecorded and `accepted` identically (solid): only `rejected` (hollow) and `deferred` (half) change the mark, so a reader can never tell silence from acceptance by looking |
| `replaces` | Optional, 1.4.0+: a `beats[].id` this beat supersedes. The Panorama draws a thin ink arrow between the two ring positions — the plan changed along the way |

Newest beat first in render order. `what → why → outcome` is mandatory: a beat
reduced to a dated one-liner fails R4 and the Phase-3 checklist.

## `layout` — frozen ordering

| Key | Type | Notes |
|---|---|---|
| `node_order[]` | array of node ids | Render order within the map. Inherited verbatim on refresh; new ids appended at the end of their group's run |
| `group_order[]` | array of group ids | Column/band order in the map. Inherited verbatim on refresh |
| `hues` | object `{group_id: hue}` | One entry per group. Only `null` vs non-null is read — see below. **At most 5 non-null entries** (hard cap 7) |

**Numeric `hues` values are deprecated and ignored (since 1.1.0).** The template
owns a fixed, CVD-validated five-slot categorical palette and assigns it by
`group_order` **position**, with separately-stepped light and dark values — so a
hue can no longer be chosen badly, duplicated, or left to a fallback cycle. An
integer left in the file is advisory only; it changes nothing. What the field
still decides is `null`:

`hue: null` marks a group **neutral** — it renders grey and consumes no palette
slot. It is the escape hatch when the reader's natural grouping runs to six: use
it for a layer that genuinely is not one of the peer categories (a meta or
routing layer, an "unsorted" band), never to squeeze a sixth real category past
the cap. A group **missing** from `hues` is treated as non-neutral and takes the
next slot; give every group an explicit entry, `null` included, so "neutral"
reads as a deliberate choice rather than an omission. Past the fifth non-neutral
group the template goes neutral rather than invent a sixth hue, which the Phase-3
checklist reads as a grouping defect to fix in the *data*.

The template performs a deterministic layout honouring `group_order` (the
left-to-right order of the Overview boxes, and both axes of the Grid matrix) and
`node_order` (member order inside every panel and List section) — no
force-directed physics, so the same JSON always renders the same picture (R12).

### What the Map region does with this object (1.1.0)

Three views over the one model, switched by a segmented control in the region
header and all fed by `map` + `layout`:

- **Overview** (default) — one enclosure per group in `group_order`, sized by
  member count, showing the count, an internal-edge count, and two or three
  member names. Between groups, **one aggregated edge per ordered group pair**
  that has any underlying edges, labelled with the dominant verb and its count
  plus any minority verb (`routes-to ×8 + shares-rules-with`), stroke width
  scaled mildly by edge count. Intra-group edges are the box's "N internal
  edges" line, not a self-loop.
- **List** — the relation tree: group sections, node rows carrying kind chip,
  status, description and `delta`, and relation chips. Every edge appears at
  least once. Zero SVG, and the print form.
- **Grid** — an N×N group matrix, N = group count, rows `from` / columns `to`,
  cell = edge count plus dominant verb, diagonal = the intra-group counts.
  **Empty cells stay visible** as faint outlines: the directions that carry no
  relation are part of the reading.

Drill-in is a **member panel** (group click) and then an **ego view** (node
click): the node centred, parents left, children right, every edge verb-labelled.
There is no full node-link graph and no in-place group expansion — see
`design_rules.md` §Bake-off addendum for why.

---

## § Master of Content — `Outputs/atlas_moc.md`

An **output contract**, not an input: every line is derived from `atlas.json`
and nothing new is collected to produce it. It is the linkable directory for a
reader who wants to navigate to artefacts rather than look at a picture, and it
is plain markdown so it renders in a repo browser, a wiki, or a terminal.

Regenerated **in full** on every refresh. Because it is derived, overwriting is
always safe — never merge into it, never keep an older copy beside it.

Sections, in this order:

**1 · Header.** `# <meta.project> — Master of Content`, then the generated date,
`frame.intent` on one line, the one-line mechanism claim inherited from the
retired ToC explainer (1.4.0) — *one JSON is the only place anything is
recorded; the files beside it are projections of it, regenerated together* —
and the cross-links back to the visual atlas:

```
[Open the atlas](atlas.html) · [Overview](atlas.html#view=overview) ·
[List](atlas.html#view=list) · [Grid](atlas.html#view=grid) ·
[Story](atlas.html#story)
```

When `meta.toc` is set, a second line follows: `Visual contents: [atlas_toc.html](atlas_toc.html)`.

The template's Map views are hash-addressable as `#view=overview|list|grid`
(the bare element ids `#v-overview|#v-list|#v-grid` also work); landing on one
selects that view and scrolls the Map region into sight. The four region
anchors `#frame`, `#now`, `#map`, `#story` are plain element ids and behave as
ordinary anchors. Paths are **relative** — the MoC sits in the same directory
as `atlas.html`.

**2 · Artefacts by group.** One `###` section per group in
`layout.group_order`, members in `layout.node_order`, as a table:

| column | source |
|---|---|
| Artefact | `nodes[].label`, as `[label](link)` when `nodes[].link` is set, plain text otherwise |
| Kind | `nodes[].kind` |
| Status | `nodes[].status`, with `delta` appended when present |
| What it is | `nodes[].desc` |

**Link bases.** `nodes[].link` is written **relative to the project root** (that
is what the survey mines), but the MoC lives in `Outputs/`. A project-relative
link is therefore emitted with a `../` prefix so it resolves from where the file
actually sits; an absolute URL (`scheme://…`), a root-absolute path (`/…`) and a
bare fragment (`#…`) pass through untouched. Links back to the atlas itself
(`atlas.html`, `atlas.html#view=list`) take no prefix — that file is a sibling.
Get this wrong and every artefact link in the MoC 404s one directory down, which
is the most likely way this output breaks.

**Every node in `map.nodes` appears exactly once in this cut** — it is the
completeness guarantee the Phase-3 checklist tests. A group heading carries its
member count and its internal-edge count so the MoC and the Overview agree.

**3 · By kind.** The same nodes cut the other way — one `###` section per kind
that is present, in the order `input · output · artifact · external · reference
· person`, each a bulleted list of the same links. Two mental models, one set of
nodes: a reader who thinks "where are the inputs?" and a reader who thinks
"what is in the build family?" both land. Omit a kind with no members rather
than printing an empty heading.

**4 · Story.** `story.beats` newest first, one line each:
`- **<date>** — <what> (<type>)`, with `↳ branch: <branch>` on a fork beat and
the guardrail ids it originated appended. Links to `atlas.html#story`.

**5 · Guardrails.** `frame.guardrails` as `- **<id>** — <rule> *(origin: <origin_beat>)*`,
with `origin: not established` where `origin_beat` is `null`.

**6 · Sources mined.** `meta.sources` as `- <kind> — <path>` plus `note` when set.

Wherever a markdown projection reproduces a `now.open_threads` entry, the
object form lists as its `text` with a `(resolved)` prefix when
`status: "resolved"` — the same rule the atlas Now region applies; never a
dumped object.

**7 · Footer.** Verbatim intent, one line:

```
Regenerated in place by `/coeus:atlas refresh` — do not hand-edit.
Single copy, never versioned.
```

Nothing in the MoC may state anything the JSON does not: it is a projection, so
an unknown node is listed with its `?` label and `status: unknown` exactly as it
appears in the map, never quietly resolved.

---

## § Table of Contents (visual) — `Outputs/atlas_toc.html`

The **front door**: the file a cold reader opens first. Where `atlas.html`
shows how the project's parts relate and `atlas_moc.md` writes that down, this
page exists to *route* — one click from here to any artefact, any region of the
atlas, or any of its three Map views. Like the MoC it is derived entirely from
`atlas.json`, regenerated in full on every refresh, and never hand-edited.

Self-contained on the same terms as `atlas.html`: inline CSS and one small
inline script, **no CDN, no webfont, no network**. That rule outranks any
house styling advice — a page that needs to reach the network is a failed
atlas output, so typographic character comes from scale, weight and spacing on
a system stack, not from a downloaded face.

**Readable with scripting off.** Every artefact, link, heading and count is
written into the static HTML. The one script on the page adds a filter that
*hides* rows already present; with JS disabled the filter is not shown and
nothing else changes. Never generate content client-side here.

Sections, in this order:

**1 · Masthead.** Project name, `frame.intent` as the standfirst, the generated
date, `atlas_version`, and the artefact / family / relation counts. A quiet
evergreen note: regenerated in place, one copy, never versioned.

**2 · Panorama (the hero).** The whole project as one radial graph — the full
contract is **§ Panorama** below. It replaces the 1.3.0 four-box ecosystem
explainer; that figure's one-line mechanism claim ("one JSON, the other files
are projections of it") now lives in the Master of Content's header text.
`<figure>` + `<figcaption id>`; the SVG takes `role="group"` +
`aria-labelledby` naming that caption (§ Panorama, Accessibility).

**3 · Quick links.** Labelled chips, never bare URLs, in three rows: the whole
pages (`atlas.html`, the MoC, `atlas.json`); the four atlas regions (`#frame`,
`#now`, `#map`, `#story`); and the three Map views (`#view=overview`,
`#view=list`, `#view=grid`). Each chip names what the reader will find there.

**4 · Artefacts by family.** One card per group in `layout.group_order`, members
in `layout.node_order`. The card is striped and tinted with the group's palette
slot — assigned by **position**, `"hue": null` neutral, exactly as the map does
it, so the two files agree at a glance. Each artefact is a row carrying:

| part | rule |
|---|---|
| name | a link when `nodes[].link` is set, using the **same `../` link-base rule** the Master of Content documents; otherwise plain text plus a quiet `no file` mark — truthful, never a dead link |
| kind | a chip whose corner radius is the kind, the same injective shape channel the map uses |
| status | dash-styled underline (`unknown` dashed, `draft` dotted, `superseded` double) |
| `delta` | a badge, on refresh only |
| desc | on the row, front-loaded |
| path | the raw `nodes[].link` in a monospace face — the reader is looking for a file |

Colour is never the only channel: family is stripe + tint + heading, kind is
shape, status is dash. **Every node appears exactly once in this cut.**

**5 · By kind.** A slim second cut — Inputs / Outputs / External / References /
People — listing the same artefacts as in-page links to `#n-<node id>`, so every
node is reachable both by family and by kind. Omit a kind with no members.

**6 · Filter (optional, progressive).** A single input; at two characters or
more it hides non-matching rows and any family left empty. The page is complete
and readable without it.

Both themes via the **Phos** token blocks (`references/palette.md`) in the
three-state pattern (bare `:root` light palette, a `prefers-color-scheme` block
guarded with `:root:not([data-theme="light"])`, and a `:root[data-theme="dark"]`
block); a header **theme toggle** cycling System → Light → Dark that stamps
`data-theme` on `<html>` and persists `localStorage["atlas-theme"]` inside
try/catch — plus a tiny try/catch'd `<head>` script, on this page and on
`atlas.html`, that applies the stored stamp before first paint so a stored
theme never flashes; the page renders identically when storage is
unavailable; and a
print stylesheet (its token override also carries the `:root[data-theme="dark"]`
selector so a dark-toggled page still prints light) that drops the filter and
toggle and lets every card flow.

---

## § Panorama — the ToC hero

The whole project as **one radial graph**, replacing the 1.3.0 box explainer.
Adapted from a radial session-observability graph (see `design_rules.md`
§Provenance); what was deliberately *not* borrowed is the always-on edge mesh —
the 2026-Sep bake-off on this repo's own data showed it occludes itself at hub
scale.

Derived **entirely from fields that already exist**; the optional 1.4.0 fields
(`status`, `replaces`, thread objects) only enrich. A pre-1.4.0 `atlas.json`
renders a complete Panorama. All geometry is **deterministic** — bearings and
radii computed from `group_order`, `node_order` and stored beat order; never
force-directed, so the same JSON always draws the same picture (R12). The
normative reference implementation of this geometry and markup is
[`references/toc_reference.py`](toc_reference.py): this prose and that file
must agree, and divergence is a defect — fix whichever is wrong, together.

**The ring — chronology (episodic).** `story.beats`, oldest first, clockwise
from 12 o'clock, evenly spaced over the sweep. A ~28° notch stays open at 12:
the chronology runs up to the present, and the NOW sector sits in the gap where
it arrives. Marks are ink circles (solid); a `failure` beat is hollow with a
dashed stroke; a `branch` beat carries an outward fork tick; a decision beat's
optional `status` renders solid (accepted) / hollow (rejected) / half-filled
(deferred) — shape and weight, never colour. Sparse numbering (beat 1, then
every 5th) sits just inside the ring. An optional `replaces` draws a thin ink
arrow between the two ring positions. Beats are `<a>` → `atlas.html#beat-<id>`,
with date and *what* in the tooltip.

**Inside the ring — artefacts (episodic products).** `map.nodes` in family
wedges: one wedge per group in `group_order`, clockwise from 12, span
proportional to member count (small groups keep a minimum), tinted with the
family's Phos slot (`--gNf`; `hue:null` → `--g0f`). Members sit on one
concentric arc (≤ 4 members) or two alternating arcs, in `node_order`. Each
mark keeps the kind corner-radius ladder and the status dash, with the `--st-*`
opacity companions on the mark only; a `delta` shows as an `--acc` dot. Family
labels sit at the hub, inside the innermost arc, each with its slot swatch.

**Outside the ring — the semantic layer.** Guardrails are **diamonds** placed
at their `origin_beat`'s bearing, joined to the beat by a thin always-on
connector — the one always-on edge class on the figure, because rule-born-here
is the claim the Panorama exists to show. Two guardrails on one beat fan apart.
A guardrail with `origin_beat: null` parks beside the NOW notch with no
connector — an ambient rule, honestly unanchored. Open threads are **squares**
in the NOW sector (solid = open, hollow = resolved, per the thread object
form), each → `atlas.html#now`; guardrail diamonds → `atlas.html#guard-<id>`.

**Click targets (every mark is an `<a>`, so the whole figure works with
scripting off):**

| mark | target |
|---|---|
| beat circle | `atlas.html#beat-<id>` |
| artefact node | `nodes[].link` under the `../` base rule; **without a link**, `atlas.html#ego=<id>` (the atlas opens that node's ego view on load — a 1.4.0 hash route) |
| guardrail diamond | `atlas.html#guard-<id>` |
| open-thread square | `atlas.html#now` |
| stats-strip counts | beats → `#story`, artefacts → `#map`, relations → `#view=list`, guardrails → `#frame`, threads → `#now` |

**Relations draw on demand only.** `map.edges` are not drawn by default;
hovering or keyboard-focusing an artefact draws that node's edges with their
verb labels (focus pins them; Escape clears). The edge layer takes **no
pointer events** (`#pn-edges{pointer-events:none}`, since 1.5.0): a drawn edge
must never sit between the pointer and the node it belongs to. This is the recorded
**harmonisation ruling**: the Panorama's job is *navigate + glance*, the
atlas Map's job is *interrogate relations* — the division of labor that keeps
either page from re-growing the full-graph hairball.

**Stats strip.** Under the masthead: `N beats · N artefacts · N relations ·
N guardrails · N open threads`, every count a link (table above). Counts must
match the JSON — the Phase-3 checklist tests it.

**Caption.** One episodic/semantic passage that also carries the key for
every encoding that cannot sit on a mark (R1 still prefers labels at marks
where feasible): hollow/half decision fills, the dashed `replaces` arc —
which is visually distinct from the solid guardrail connectors by dash and
curvature — the magenta delta dots, hollow resolved squares, the status
dash/fade treatments and the corner-radius kind ladder. Tight prose, never a
legend table. It closes with the interpretation disclaimer, set in `--mut`
(never `--faint` — it must be read): *the semantic layer — and the beat
summaries, types and statuses — are the model's interpretation of mined
sources, not ground truth.* The disclaimer is not optional; it is the atlas
truthfulness rule applied to a picture.

**Accessibility.** The `<svg>` carries `role="group"` with `aria-labelledby`
pointing at the `<figcaption>` — not `role="img"`, which would flatten the
figure's real links away from assistive tech. Every `<a>` keeps its own
`<title>`.

**Narrow viewports.** Below 600px the figure pans sideways at a readable
minimum width rather than shrinking its labels. Known limitation, revisit
v1.5: on touch, tapping a node navigates — relations stay hover/focus-only,
so a touch-only reader reaches relations through the atlas Map views.

**Scale.** Sized for the readability budget (25–35 nodes, Phase 1): at ~27
artefacts / ~14 beats / ~6 guardrails everything is labelled and clickable.
The first thing to degrade past that is interior node labels in the largest
family; past ~45 nodes or ~30 beats, regroup or trim (R6) rather than shrink
the type.

---

## Worked example (abridged, valid)

```json
{
  "meta": {
    "project": "Kestrel Field Review",
    "generated": "2026-09-01",
    "atlas_version": "1.5.0",
    "moc": "atlas_moc.md",
    "toc": "atlas_toc.html",
    "sources": [
      {"kind": "handover", "path": "Outputs/Kestrel_LLM_Handover.md"},
      {"kind": "artefacts_index", "path": "Outputs/artefacts_index.md"},
      {"kind": "interview", "path": "session 2026-09-01", "note": "scope_out, guardrail G2"}
    ]
  },
  "frame": {
    "intent": "Decide whether the Kestrel discovery justifies a 2027 appraisal well. One recommendation, defensible to the partner.",
    "scope_in": ["Volumetrics rebuild", "Partner alignment", "Appraisal well case"],
    "scope_out": ["Facilities concept", "Anything downstream of FID"],
    "guardrails": [
      {"id": "G1", "rule": "No volumetrics without the reprocessed 2025 cube.", "origin_beat": "B2"},
      {"id": "G2", "rule": "Partner sees no number before internal sign-off.", "origin_beat": null}
    ],
    "references": [{"label": "PRMS 2018", "link": null}]
  },
  "now": {
    "last_touched": "2026-08-29",
    "position": "Volumetrics rebuilt on the reprocessed cube; the P50 moved down 18% and the partner has not been told.",
    "open_threads": ["Is the 18% drop depth-conversion or reprocessing?", "Partner briefing date"],
    "next": ["Run the depth-conversion sensitivity", "Draft the partner note"],
    "recall_prompt": "Before you look: where do you think the P50 landed?"
  },
  "map": {
    "groups": [
      {"id": "data", "label": "Inputs"},
      {"id": "work", "label": "Analysis"},
      {"id": "deliv", "label": "Deliverables"}
    ],
    "nodes": [
      {"id": "cube25", "label": "2025 reprocessed cube", "kind": "input", "status": "active", "group": "data", "desc": "PSDM reprocessing, delivered 2026-06."},
      {"id": "cube19", "label": "2019 cube", "kind": "input", "status": "superseded", "group": "data", "desc": "Original vintage. Superseded for volumetrics."},
      {"id": "vols", "label": "Volumetrics model", "kind": "artifact", "status": "active", "group": "work", "desc": "P10/P50/P90 on the 2025 cube.", "delta": "changed"},
      {"id": "depth", "label": "Depth conversion ?", "kind": "artifact", "status": "unknown", "group": "work", "desc": "Method not yet established from the sources."},
      {"id": "rec", "label": "Appraisal recommendation", "kind": "output", "status": "draft", "group": "deliv", "desc": "One-page recommendation to the partner."}
    ],
    "edges": [
      {"from": "cube25", "to": "vols", "verb": "feeds"},
      {"from": "cube19", "to": "cube25", "verb": "superseded-by"},
      {"from": "depth", "to": "vols", "verb": "constrains"},
      {"from": "vols", "to": "rec", "verb": "supports", "delta": "new"}
    ]
  },
  "story": {
    "beats": [
      {"id": "B3", "date": "2026-08-29", "what": "Rebuilt volumetrics on the 2025 cube.", "why": "G1 barred the old vintage.", "outcome": "P50 fell 18%; cause not yet separated from depth conversion.", "type": "failure", "guardrails": [], "parent": "B2", "delta": "new"},
      {"id": "B2", "date": "2026-07-04", "what": "Compared 2019 and 2025 cubes at the crest.", "why": "Partner questioned the original closure.", "outcome": "2019 vintage retired for volumetrics; guardrail G1 written.", "type": "decision", "guardrails": ["G1"], "parent": "B1"},
      {"id": "B1", "date": "2026-06-11", "what": "Opened the review on the delivered reprocessing.", "why": "Appraisal slot must be committed by Q1 2027.", "outcome": "Scope fixed to subsurface only.", "type": "milestone", "guardrails": []}
    ]
  },
  "layout": {
    "node_order": ["cube25", "cube19", "vols", "depth", "rec"],
    "group_order": ["data", "work", "deliv"],
    "hues": {"data": 0, "work": 0, "deliv": null}
  }
}
```

Note in the example: `depth` is a marked unknown rather than a guess; `G2` has a
`null` origin because no beat established it; `B3` is a `failure` beat that still
carries what/why/outcome; `delta` markers appear only on items that moved since
the prior build. In `layout.hues` the two `0` values are **not** a duplicated
hue and not a bug — numeric values are ignored since 1.1.0, so `data` and `work`
simply take palette slots 1 and 2 by their position in `group_order`; `deliv` is
marked `null` and renders neutral grey. Written today the numbers would be
omitted in favour of `null`-or-not, and both spellings render identically.

This example's map yields an Overview of three boxes and two aggregated edges
(`data → work` "feeds", `work → deliv` "supports"), with the other two edges
counted as "1 internal edge" on the `data` and `work` boxes; a Grid of 9 cells,
4 populated (including two on the diagonal) and 5 shown empty; and a List in
which all four edges appear at least once.
