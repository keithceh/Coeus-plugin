# Atlas Design Rules — ranked, evidence-graded

> Doctrine file for `skills/atlas/`. Fifteen rules, ranked by evidence strength.
> The SKILL.md protocol and `template.html` both implement this file; when they
> disagree, this file is authoritative and the other two are the defect.
> Research pass: 2026-Sep-01.

---

## Verification caveat (read before citing anything here)

Full-text retrieval of scholarly domains was blocked by session egress policy.
**Every citation and number below was verified against search-result metadata and
abstract snippets retrieved in that session, not against full text.** Markers:

| Marker | Meaning |
|---|---|
| `[V]` | Citation **and** finding both appeared in retrieved results |
| `[V-cite]` | Citation confirmed; finding from an abstract snippet only |
| `[U]` | Unverified lead — do not rely on it |

Where sources disagree on effect size, **plan with the lower figure** (Mayer
handbook medians run d = 0.86–1.10; independent meta-analyses run g = 0.32–0.74).
Never cite a number from this file as full-text-verified.

---

## Tier 1 — strong (multiple meta-analyses / large replicated effects)

**R1 — Spatial contiguity.** Every label, date, and status sits *inside or
touching* the element it describes. No legends, no footnote keys, no
colour-swatch table. The best-evidenced lever in the whole file.
Ginns 2006, *Learning & Instruction* 16(6): d = 0.85 [0.68, 1.02], 50 studies,
larger for complex material `[V]`. Mayer & Fiorella, *Cambridge Handbook* ch.12:
22/22 tests, median d = 1.10 `[V]`. Noetel et al. 2022, *Review of Educational
Research* 92(3): meta-meta, 29 reviews / 1,189 studies `[V]`. 2025 *RER*
meta-analysis: contiguity g = 0.74 `[V, authors U]`.

**R2 — Coherence.** Delete anything that does not serve the reader's purpose: no
decoration, no unactioned metrics, no boilerplate sections kept "for
completeness". Mayer & Fiorella: 23/23 tests, median d = 0.86 `[V]`; seductive
details g = −0.37 to −0.41 — added interest material is *actively harmful* `[V]`.

**R3 — Labeled node-link structure, verbs on edges.** A graph of labeled
relations beats linear prose; a bare arrow carries no proposition. Nesbit &
Adesope 2006, *RER* 76(3): ≈ 0.4 SD, 55 studies, N = 5,818 `[V]`. Schroeder et
al. 2018, *Educational Psychology Review* 30(2): g = 0.58 overall — constructing
g = 0.72 > studying g = 0.43, 142 effects, N = 11,814 `[V]`. Novak & Gowin 1984
labeled-proposition tradition `[V-cite]`. **Caveat:** populations are
educational; transfer to professional onboarding is plausible but unmeasured.

**R4 — History as causal narrative, not a dated event list.** Each beat carries
what → why → outcome. Bower & Clark 1969, *Psychonomic Science* 14: delayed
recall median 93% (narrative) vs 13% (control) at equal study time `[V]`. Mar et
al. 2021, *Psychonomic Bulletin & Review* 28: >75 samples, >33,000 participants,
robust and unmoderated `[V; pooled effect size unverified]`. **Caveat:** those
studies compared prose narratives against essays; compression into diagram-scale
beat labels is untested. The causal-connectivity mechanism plausibly transfers —
that is an inference, not a citation.

**R5 — Exactly four top-level regions; hard cap 7. Chunk by the reader's mental
model** (purpose / lifecycle / ownership), never alphabetically or by file path.
Cowan 2001, *Behavioral and Brain Sciences* 24(1): capacity ≈ 4 chunks, range
3–5 `[V]`. Miller 1956, *Psychological Review* 63(2): 7 ± 2 ceiling `[V]`. Chase
& Simon 1973, *Cognitive Psychology* 4: chunking collapses when structure is
unrecognisable (the random-board result) — a grouping the reader does not
recognise buys nothing `[V]`.

**R6 — Minimise edge crossings above every other layout aesthetic.** If the map
becomes a hairball, **regroup — do not route**. Purchase 1997, *Graph Drawing
'97*, LNCS 1353: crossings dominate comprehension; bends and symmetry matter
less; minimum-angle and orthogonality were not significant `[V]`. Contested at
very large scale: GD 2014, "Are crossings important for drawing large graphs?"
`[V title/venue; findings U]`.

**R7 — Proximity and enclosure do the grouping; whitespace is semantic.**
Wagemans et al. 2012, *Psychological Bulletin* century review `[V-cite]`.
Proximity saturates grouping — adding connectedness on top of it buys nothing;
similarity alone is slow and weak `[V, exact study U]`. Connectedness, common
region, and proximity all aid visual working memory `[V-cite]`. Palmer & Rock,
uniform connectedness `[title V; venue/year U]`.

## Tier 2 — moderate

**R8 — Signal at most three things** (current focus, hard constraint, active
branch), and make the signalling collapsible for repeat readers. Richter,
Scheiter & Eitel 2016, *Educational Research Review* 17: r = 0.17 [.11, .22], 27
studies, N = 2,464; prior knowledge moderates — newcomers benefit most `[V]`.
Expertise-reversal meta-analysis 2025, *Learning & Instruction*: 176 effects, 60
studies, N = 5,924, robust and asymmetric `[V; authors U]`; Kalyuga 2007 `[V-cite]`.

**R9 — Segment into bounded, titled sections.** Segmenting d = 0.70 (handbook) /
g ≈ 0.32–0.36 (independent meta-analyses) `[V]` — **plan with the lower figure.**

**R10 — At most 5 categorical hues (hard cap 7); never colour-only encoding.**
Every colour-coded distinction carries a redundant shape or border, so the atlas
survives monochrome printing and colour-vision deficiency. Healey 1996, *IEEE
Visualization '96*: only 5–7 colours are found rapidly and accurately, 38
observers `[V; a '95-vs-'96 source discrepancy is unresolved]`. Treisman & Gelade
1980, *Cognitive Psychology* 12: feature search parallel, conjunction search
serial `[V]`. Christ 1975, *Human Factors* 17: 42 studies — colour helps *or
hurts* depending on condition `[V]`. The "~12 categorical colours" figure often
attributed to Ware is folklore `[U]`.

**R11 — Only colour-code distinctions that exist outside the artifact.** Status
(active / superseded / draft / unknown) qualifies — it is recorded in the
artefacts index. An invented colour taxonomy does not. Skulmowski 2021/22,
*Education and Information Technologies*: guidance reversal — colour cues present
at learning but absent at test produced the **worst** retention and transfer `[V]`.

**R12 — Freeze the layout.** Regions never move between versions; node order and
group assignment are inherited from the prior `atlas.json`; new nodes append
inside their group and the atlas grows in place. Larkin & Simon 1987, *Cognitive
Science* 11: locational indexing — diagrams make implicit information explicit and
cheapen search `[V]`. Robertson et al. 1998, Data Mountain, *UIST '98* `[V]`.
Scarr et al. 2012, CommandMaps, *CHI '12*: a stable spatial layout is
significantly faster for **experienced** users, no benefit to novices, and is
preferred `[V]`.

**R13 — One fixed re-entry region** (where work stopped, what is open, what is
next), always in the same place. Altmann & Trafton 2002, *Cognitive Science* 26:
memory-for-goals — suspended goals are retrieved through priming cues `[V]`.
Parnin & Rugaber 2011, *Software Quality Journal*: 10,000 sessions across 86
programmers — only 10% resume in under a minute, 93% navigate elsewhere first,
and developers improvise their own notes `[V]`.

## Tier 3 — weak, small, or convention (abandon these first under conflict)

**R14 — Short orienting statement; do not over-invest.** One or two sentences in
the header strip, then stop. Luiten, Ames & Ackerson 1980, *AERJ* 17(2): advance
organizers d = 0.21 learning / 0.26 retention — real but small; several
high-effect studies contradicted Ausubel's proposed mechanism `[V]`. Ernst &
Robillard 2023, *Empirical Software Engineering* 28(5) (arXiv:2305.17286): 65
newcomers answering architecture questions, essays vs structured documents — **no
significant format effect** `[V]`.

**R15 — Always-visible-and-expandable beats hidden-by-default.** Detail is
summarised in place and expands on click; content that matters is never fully
hidden. Disclosure loses to contiguity and coherence whenever they conflict.
Always provide search and jump-to-node. Shneiderman 1996 mantra is a taxonomy,
not an experiment `[V]` — its *relate* and *history* terms serve this artifact
most directly. Cockburn, Karlson & Bederson 2008, *ACM Computing Surveys* 41(1)
`[V]`. Hornbæk & Frøkjær: overview+detail produced better essays but slower work
`[V finding; exact citation U]`. van Ham & Perer 2009, *IEEE TVCG* 15(6):
overviews are often impractical — search first `[V]`. Progressive-disclosure
evidence is thin: Carroll & Carrithers 1984 training wheels was limited, and
Carroll & Rosson 1997 is reported as finding no general empirical support
`[V-cite via secondary]`.

---

## Mandatory uncertainty flags

These stay attached to the doctrine. Removing one is a doctrine change, not an
edit.

1. **Dual-coding mechanism is contested.** Higdon, Neath, Surprenant & Ensor
   2025, *QJEP* 78(1): picture superiority was eliminated when compared against
   visually **distinctive** words; the aphantasia finding points the same way
   `[V]`. The picture-superiority *effect* still stands. Justify text-plus-image
   through **search cost** (Larkin & Simon) and **distinctiveness**, never
   through two-channel theory.
2. **Method of loci does not transfer to diagram semantics.** The loci evidence
   (Twomey & Kroneisen 2021, *QJEP*, g = 0.65, 13 RCTs; Ondřej et al. 2025,
   *BJP*, d = 0.88) is for **ordered lists** `[V for the loci effects]`; no
   primary evidence of transfer to diagram meaning was found `[transfer claim
   unsupported]`. R12 is justified by spatial constancy and locational indexing —
   never call the atlas a memory palace.
3. **C4 model is convention, not a validated finding.** Targeted search returned
   no human-comprehension evaluation of it.
4. **"Big picture first" is a small effect** (d ≈ 0.21–0.26), and the one direct
   domain test was null (Ernst & Robillard 2023). State this honestly: the atlas
   is a bet on **mechanisms** — contiguity, labeled relations, spatial constancy
   — not on diagram format per se.
5. **Chartjunk vs memorability tension.** Bateman et al., *CHI 2010*: embellished
   charts were recalled better after 2–3 weeks and described no less accurately
   `[V]`. Borkin et al. 2013, *IEEE TVCG* 19(12), and 2015 "Beyond Memorability":
   titles and text carry the message, and redundancy helps `[V]`. Reconciliation
   (inference, not published): **coherence governs content** — cut what does not
   serve; **memorability work governs rendering** — distinctive treatment of the
   content you kept is fine.
6. **No learning-styles variants.** Do not build "visual learner" / "text
   learner" versions. Pashler, McDaniel, Rohrer & Bjork 2008, *PSPI* 9(3): the
   meshing hypothesis lacks evidence `[V]`.
7. **No spaced-repetition or quizzing machinery.** The spacing literature
   (Cepeda et al. 2006, *Psychological Bulletin*: 839 assessments — optimal
   interval scales with retention interval) concerns **fixed corpora**; project
   content changes under the reader. The legitimate narrow transfer: stable parts
   in fixed positions are reinforced on every re-visit, and volatile parts are
   quarantined in a marked region (NOW). The optional collapsed
   recall-before-reveal prompt in NOW rests on Rowland 2014 (recall > recognition)
   `[V-cite; pooled effect size unverified]` and **must be labeled an
   extrapolation** wherever it is offered.

---

## Provenance of borrowed patterns

The atlas is not novel in its parts. What each pattern was taken from, and what
was deliberately left behind:

| Pattern | Borrowed from | Note |
|---|---|---|
| Typed JSON intermediate → validation gate → one portable HTML file | **archify** (tt-a1i/archify) | Same extract-then-render split the house `dug_binary` pipeline already uses |
| "Truthful interaction" — refuse to invent topology; curated grouping instead of force-directed physics | **archify** | Becomes the Phase-1 hard rule and the deterministic layered layout in `template.html` |
| Delta / before-after receipts on refresh | **archify** (Architecture Delta) | Becomes `delta: new\|changed` markers |
| `finalize`-style real-browser delivery gate with a pass/fail receipt | **archify** (tt-a1i/archify, Apache-2.0; read at commit `e49d268`, 2026-Dec-12) | Becomes `scripts/browser_check.mjs` (1.5.0). Pattern only: the code is Coeus's own, written against this template's DOM. Not borrowed: archify's update check on every run, its proactive page offers, its 26 MB Node toolchain |
| Expandable card detail levels; superseded/stale status; provenance chips | **thoughtdag** (chenxiachan/thoughtdag) | Semantic-zoom tiers adapted to R15 (summarised-and-expandable, never hidden). Its manual-workbench model and React Flow dependency were not borrowed |
| Deterministic facts first, semantic summary second; incremental refresh touching only what changed; layer colour-coding | **Understand-Anything** (Egonex-AI) | Colour-coding held to R10's ≤5 hues. Its 7-agent pipeline and dashboard build were not borrowed |
| Stable spatial hierarchy as the organizing metaphor; session transcripts as a minable source for Story | **mempalace** (MemPalace/mempalace) | Justified via spatial constancy (R12), **not** memory-palace claims. Its benchmark and popularity claims are credibly challenged in a public audit — do not cite them; the design idea stands on its own |
| Radial episodic/semantic session graph — turn ring, tool-call interior, decision/question semantic exterior, status-change arrows, interpretation-not-ground-truth disclaimer | **Panos Kostakos, "Agent observability" LinkedIn post** (owner-supplied PDF, 2026-11; originally rendered via Relate) | Adapted — not endorsed — as the 1.4.0 **Panorama** (ToC hero): beats take the ring, artefact families the interior, guardrail diamonds and thread squares the exterior, `replaces` arrows and the honesty disclaimer carried over. Deliberately **not** borrowed: the always-on edge mesh — our own 2026-Sep bake-off showed an always-on mesh occludes itself at hub scale, so relations draw on hover/focus only |

Convergent conclusion from all four: each built its own renderer rather than
leaning on a diagram library, and none ships a static-markdown deliverable. A
single self-contained interactive HTML file is the only format that satisfies
offline/NAS operation, zero install, any-project generality, interactivity, and
Coeus's house rules at once.

---

## Review Checklist (Phase 3 runs this inline)

Content and encoding:

- [ ] Every edge in `map.edges` carries a `verb`. No bare arrows.
- [ ] **≤ 5 entries in `group_order` BEFORE any group that needs colour** —
      neutral groups count toward position, because Phos slots are keyed to
      FROZEN positions (a neutral consumes its slot; nulling or removing an
      earlier group never repaints a later one). A legitimately-coloured group
      pushed past position 5 renders grey, which this wording makes catchable:
      reorder or regroup, never cycle. A sixth *category* is still a grouping
      defect (`"hue": null` is for a genuinely non-peer layer). Every
      colour-coded distinction also carries a shape or border difference (R10).

Map views (all three render from the one model):

- [ ] **Overview** draws no more boxes than there are groups, and every box
      states its member count and its internal-edge count.
- [ ] Every aggregated Overview edge carries a verb label; one edge per ordered
      group pair, never one per underlying edge.
- [ ] **List** contains every edge in `map.edges` at least once, and no node row
      is left relation-blank.
- [ ] **Grid** renders its empty cells visibly; the diagonal equals the
      intra-group counts and the cells sum to the edge total.
- [ ] The **ego view** labels every edge it draws, on both sides.
- [ ] Drill-in works under **real pointer input** — a genuine mouse click on a
      group box opens the member panel, and on a member row opens the ego view.
      *Never verify this with `dispatchEvent(click)` alone: synthetic clicks
      bypass pointer capture, so they pass while a human's click does nothing —
      the v1.2.0 pan-capture bug (pointer captured on pointerdown retargets the
      click to the wrapper; capture must wait for real drag movement).*
- [ ] **Browser gate PASS** — `scripts/browser_check.mjs` exits 0 on this
      `Outputs/` (1.5.0). The gate is the mechanical form of the Map, drill-in,
      Panorama and self-containment items here; it does not replace reading the
      page. Exit 2 (UNAVAILABLE) is reported as "not run", never as a pass.
- [ ] No full node-link graph and no in-place group expansion. *Rationale: an
      expansion that contains a hub's targets reproduces exactly the full-graph
      occlusion it was meant to escape — established empirically on this repo's
      own data, 2026-Sep-02.*

Panorama (ToC hero — contract in schema.md § Panorama):

- [ ] The ring is chronological — oldest beat at the top, clockwise, evenly
      spaced — and every beat mark is clickable (`#beat-<id>`).
- [ ] Drawn relation edges never take the pointer (`#pn-edges` has
      `pointer-events:none`): a real hover leaves the node itself under the
      cursor, so the hover does not flicker and the click still lands. *Caught
      by the 1.5.0 browser gate on its first run.*
- [ ] Every mark on the figure is a plain `<a>`: beats, artefact nodes (to
      `nodes[].link`, else `#ego=<id>`), guardrail diamonds, thread squares —
      the whole figure navigates with scripting off.
- [ ] `map.edges` draw **on hover/focus only**, verb-labelled; nothing draws a
      standing relation mesh.
- [ ] Guardrail-diamond connectors to their origin beats are the **only**
      always-on edges; a null-origin guardrail parks unanchored, without a
      fabricated connector.
- [ ] The stats-strip counts equal the JSON's counts, and each count links to
      its region or view.
- [ ] The episodic/semantic caption is present, carries the key for every
      encoding that cannot sit on a mark (decision fills, replaces arc vs
      guardrail connector, delta dots, resolved squares, status dash/fade,
      kind radii — tight prose, no legend table), styles its disclaimer in
      `--mut`, and ends with it: *the semantic layer — and the beat summaries,
      types and statuses — are the model's interpretation of mined sources,
      not ground truth*.
- [ ] Everything wears Phos by frozen `group_order` position; failure/fork/
      status/kind/status-dash all survive monochrome (shape, dash, fill —
      never colour-only).
- [ ] *Harmonisation ruling (recorded 2026-11-30):* the Panorama is for
      **navigate + glance**; the atlas Map is for **interrogate relations**.
      Neither page grows the other's job, and the Panorama is a region of the
      ToC page — the hero — not a fifth atlas region (R5).
- [ ] The retired four-box explainer does not return; its mechanism sentence
      lives in the MoC header.
- [ ] `delta` markers appear only on a refresh, never on a first build.
- [ ] Colour encodes only externally-real distinctions — status, group — never an
      invented taxonomy (R11).
- [ ] No legend, no footnote key, no swatch table; every label sits on its
      element (R1).
- [ ] Nothing decorative, no unactioned metric, no boilerplate section (R2).
- [ ] Every guardrail has an `origin_beat` that resolves to a real beat id, and
      the badge links to it (R4, R1).
- [ ] Story beats read what → why → outcome. A bare dated list fails (R4).
- [ ] Forks render as branches, not as separate lists.
- [ ] Groups follow the reader's mental model, not alphabetical or path order (R5).
- [ ] At most three signalled items (R8).

*Ship-and-watch (recorded 2026-11-30, v1.5 candidates — decisions, not
drift):* guardrail slugs on the diamonds, thread text tooltips grown into
visible stubs, and family labels re-anchored at wedge mid-angle are candidate
refinements. The council's cut candidate is the ToC **by-kind strip** — if
v1.5 drops it, the family cards stay as the no-JS fallback for reaching every
node. Wanted as smoke fixtures before v1.5: a narrow-viewport (≤390px) run, a
six-group JSON with one `hue:null`, a dangling `replaces` id, and a >30-beat
ring.

Structure and stability:

- [ ] Four regions present, canonical order FRAME · NOW · MAP · STORY (R5, R12).
- [ ] On refresh: `layout.node_order` and `layout.group_order` inherited
      verbatim; new nodes appended within their group; `delta` set on everything
      that moved (R12).
- [ ] `now` rewritten in full this run (R13).
- [ ] Header intent is one or two sentences (R14).
- [ ] Detail summarised and expandable; nothing that matters is hidden by
      default; search present and working at ≥ 2 characters (R15).

Truthfulness and containment:

- [ ] Every node, edge, and beat traces to an entry in `meta.sources[]` or an
      explicit user answer.
- [ ] Unknowns render as marked `?` placeholders with `status: unknown` — none
      guessed, none silently dropped.
- [ ] `grep -n "http" Outputs/atlas.html` returns hits only inside the embedded
      JSON data, comments, or the SVG namespace constant the shell needs for
      `createElementNS` (`.../2000/svg`) — never a fetched resource.
- [ ] Zero `<script src`, zero `<link href`. The only `url(` values are
      same-document fragments (`url(#arrow)`), never a network target.
- [ ] `<noscript>` notice and `window.onerror` banner present after injection.
- [ ] The file opens and renders with the network disconnected.
- [ ] It actually renders: the `window.onerror` banner is not showing, node and
      edge counts match `atlas.json`, and search responds at 2 characters. Both
      checks above pass on a file that throws on load — this one does not.

Outputs (created once, updated in place):

- [ ] `Outputs/` holds exactly four atlas files — `atlas.json`, `atlas.html`,
      `atlas_moc.md`, `atlas_toc.html` — and **no versioned, timestamped,
      numbered or backup sibling** of any of them (`atlas_v2.html`,
      `atlas_2026-09-04.json`, `atlas_moc (1).md` …). A second copy is a defect,
      not a safety net.
- [ ] `Outputs/atlas_moc.md` and `Outputs/atlas_toc.html` both exist and were
      regenerated this run.
- [ ] Every node in `map.nodes` appears **exactly once** in the MoC's by-group
      cut and **exactly once** in the ToC's by-family cut — none dropped, none
      listed twice — and every node is also reachable from the ToC's by-kind cut.
- [ ] Their links resolve relative to `Outputs/`: `atlas.html` and its
      `#view=…` / `#story` fragments, plus every `nodes[].link` they reproduce
      under the `../` link-base rule. A node with no `link` is marked as having
      no file rather than given a dead one.
- [ ] The ToC reads **completely with scripting off** — every artefact, count
      and link is in the static HTML; the script only filters. Check by reading
      the source, not by running it.
- [ ] The ToC carries the three-state theme tokens and a print stylesheet, and
      encodes family / kind / status with stripe, shape and dash as well as
      colour — it must survive monochrome like the map does.
- [ ] If the run was a refresh, it said so before writing.

---

## Bake-off addendum (2026-Sep-02)

**These are our own empirical results on this repository's atlas data (26 nodes,
37 edges, 5 groups), not literature.** They are single-dataset findings from one
six-way comparison, so treat them as this project's evidence, not as a general
law. They are why 1.1.0 looks the way it does.

**The comparison.** Six renderings of the identical JSON were built and read
side by side: the 1.0.0 full node-link graph; a two-level group view; an
indented relation tree; a group-level heatmap; a clustered node-node matrix; and
a degree-by-verb bar chart. Findings:

- **The full graph does not survive a hub.** One node held 16 of the 37 edges.
  At that concentration its edge bundle crosses three of the five group columns
  and roughly a third of the verb labels land on top of node bodies. The graph
  was readable only by pinning — which makes it a query tool, not a map. This is
  R6 ("if it becomes a hairball, regroup, do not route") measured rather than
  asserted.
- **In-place expansion inherits the same failure.** Expanding one group in place
  keeps the other groups still, but the expanded group's members pull in every
  edge that touches them; where those include a hub's targets, the occlusion
  returns inside the enclosure. Hence 1.1.0 drills into a *panel*, not into the
  canvas.
- **Negative space carries information.** The group matrix showed that only 11
  of 25 possible directed group-pairs carry any relation at all. The 14 empty
  cells were the most commented-on part of the whole comparison and are
  invisible in every node-link form, which can only draw what exists. Hence the
  Grid view, and hence its empty cells are drawn rather than omitted.
- **The declared families are a human judgement, not link structure.**
  Hierarchical clustering of the 26×26 adjacency (cosine, average linkage, cut
  at k=5) failed to recover the five declared groups: **purity 54%, adjusted
  Rand 0.05**, with 20 of 26 nodes collapsing into one cluster because
  link-similarity is dominated by "connected to the hub". Useful as an
  occasional audit; a warning against ever *deriving* the grouping. R5 (groups
  follow the reader's mental model) survives this test — the reader's model is
  doing work the topology cannot.
- **The original hue derivation failed accessibility validation.** The 1.0.0
  scheme derived each group's colour as `hsl(hue, 45%, 44%)` from an integer in
  `layout.hues`. Run through a CVD validator (protanopia/deuteranopia, Machado
  2009 at severity 1.0, ΔE in OKLab×100), the four hues this project had chosen
  measured **worst-pair ΔE 5.2 against a ≥8 target**, with two of them also
  under the chroma floor — they read as grey, not as identity. Snapping to the
  nearest passing steps while holding the hue families still failed (red vs
  orange, ΔE 7.1 normal-vision against a ≥15 floor). No four-hue set held up in
  both light and dark. That is what motivated moving colour out of the data
  entirely: 1.1.0 ships a fixed validated five-slot palette assigned by
  `group_order` position, so an atlas cannot pick an unreadable colour because
  the choice no longer exists. Shape and border-dash redundancy (R10) is
  unchanged and still carries the load in monochrome.

*Uncertainty:* one dataset, one project, one reader. The occlusion and
negative-space findings are visible enough that we would expect them to
generalise to any hub-shaped project; the clustering result is a property of
*this* topology and should be re-run, not assumed, on another.

---

## Evolution

Learnings live **outside the repo** at `~/.coeus/atlas/learnings.md`. Append one
line per lesson, patterns only — never project content, never a node label from a
user's project.

Line format:

```
YYYY-MM-DD | TAG | one-line lesson
```

Tags: `PREF` (a user preference about rendering or grouping) · `SHAPE-<a|b|c|d>`
(a survey-path lesson for that project shape) · `TRIGGER-FP` (fired when it
should not have) · `TRIGGER-MISS` (should have fired and did not) · `RULE`
(a design-rule application the user overrode).

When one lesson repeats **≥ 3 times**, propose folding it into `SKILL.md` or this
file as a normal version-bump commit — a proposal to the user, never a silent
edit. Doctrine (R1–R15 and the uncertainty flags) changes only on new primary
evidence; user preferences adapt rendering defaults, never the doctrine.
