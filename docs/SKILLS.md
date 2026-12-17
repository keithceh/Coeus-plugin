# Coeus Skill Catalog

> One page, every skill, in plain language. What each one is, when it fires, and what you get back. Organized by family. Frontmatter in each `skills/<name>/SKILL.md` is canonical for triggers; this page is canonical for *understanding*.

**22 skills · 6 families · Tier model:** Tier 1 = standalone nano-skill · Tier 2 = cluster/combo · Tier 3 = meta.

---

## Decision family

The reasoning engines. Everything here exists to stop a bad commitment before it happens.

### llm-council — the general-purpose adversarial council
`/coeus:llm-council` · v1.2 · Tier 1

Seven simulated frontier-model voices (ChatGPT, Grok, Claude, Perplexity, DeepSeek, Le Chat, Gemini) debate your decision through four phase-gated rounds: Socratic clarification, a roadmap you must explicitly approve, tri-team red-teaming (3/2/2 factions, re-randomized every round), and a 6-month failure premortem. Delivers `Final_Plan.md` + `Premortem_Report.md`, with an opt-in consolidated Word document. Use when the stakes outgrow a single-pass answer.

### ep-council — the E&P deal killer
`/coeus:ep-council` · v1.12 · Tier 1

The domain-specific sibling: nine supermajors (BP through Occidental), each ground-truthed against primary-source research, stress-test any upstream opportunity — block, well, farm-in, FID, JV, divestment. A Strategy Gate locks your strategy before red-teaming begins; a 14-trap screen (T0–T13) catches the institutional failure modes that killed real deals — peak-price entry, acquisition leverage, duration drift, megaproject overrun. Nine named votes close every session.

### the-architect — the full pipeline
`/coeus:the-architect` · v1.1 · Tier 2 · deps: prompt-master, caveman, llm-council

When your brief is as messy as your decision is big. Chains prompt engineering → compression → full council in one run. Route A (default) runs the pipeline; Route C (`--explore`) lets the council define the problem first; Route D (`--diagnostic`) answers review/evaluate/yes-no questions single-pass with no council overhead. Deep dive: [The Architect →](The-Architect.md)

### morpheus — engineer, compress, execute
`/coeus:morpheus` · v1.2 · Tier 2 · deps: prompt-master, caveman

"Morph this." Crafts a precision prompt for the target model, compresses it per upstream caveman rules, and — in default AUTO mode — executes it immediately in the same response. Say "review first" to inspect the prompt before it fires. Compresses prompts only, never deliverables. Deep dive: [Morpheus Pipeline →](Morpheus-Pipeline.md)

### prompt-master — precision prompt engineering *(vendored)*
`/coeus:prompt-master` · tracks [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) · Tier 1

Model-aware prompt crafting for Claude, ChatGPT, o-series, Gemini, image and video AI. Synced weekly from upstream; Coeus never patches its internals. Covered in: [Morpheus Pipeline →](Morpheus-Pipeline.md)

### caveman — token compression *(vendored)*
`/coeus:caveman` · tracks [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman) · Tier 1

Ultra-compressed response mode — measured ~65% output-token cut with full technical accuracy. Six intensity levels from lite to classical-Chinese wenyan-ultra. Auto-clarity drops compression for security warnings and destructive-action confirmations. Synced weekly from upstream. Covered in: [Morpheus Pipeline →](Morpheus-Pipeline.md)

### tldr — the 10-second decision block
`/coeus:tldr` · v1.0 · Tier 1

The anti-summary. The work above the line stays at full depth — that is how the model gets the answer right — but every reply ends with a horizontal rule and a bottom line readable alone in 10 seconds: a full-word heading, one visual or table (never a paragraph), what you now have, up to three changeable judgment calls, every failure, and one decision (`Your call / My pick / Or`, or a single `Next:`). Stacks with caveman: caveman owns the voice above the line, tldr the block below it. Re-implemented from Ruben Hassid's published "tldr:" prompt (How to AI, 2026-11-27). Deep dive: [tldr →](TLDR.md)

### perspective — go wide, then attack every angle
`/coeus:perspective` · v1.2 · Tier 1

The step before a decision. Lists every angle on a business, product, plan or policy through an ordered set of lenses — by default humanity, then society, then industry — red-teams each angle on its own terms (attribution, counterfactual, scale, inversion, lens order, evidence), then tests the lenses the frame leaves out and names who loses. You get one self-contained visual page built to atlas design rules — a target figure where every angle is a mark whose shape is its verdict, the three angles that carry weight, lens conflicts as labelled arrows, then the full map — readable at a glance and in full within 10 minutes. It never says proceed or stop — the councils do that. Deep dive: [Perspective →](Perspective.md)

### value — the value staircase
`/coeus:value` · v1.0 · Tier 1

"If we add these things, in this order, is it worth it — and where should we stop?" Prices a business as a staircase: each added service, feature or segment is one stair, shown as what it adds to net present value in weak, middle and strong markets, with and without the owner's time charged. You get one visual page — the answer, a waterfall, the staircase by market, three weighted strategies with a gate, a DCF, stated confidence and add-on revenue ideas — plus a formula-driven workbook, both built from one JSON file. Every number carries its basis; the skill never says whether to proceed. Deep dive: [Value →](Value.md)

### plugin-creator — the autobot transformer
`/coeus:plugin-creator` · v1.0 · Tier 1

Turns an idea, a prompt, a workflow note, or a folder of skills into a spec-compliant, installable Claude plugin: canonical 4-key manifest, SKILL.md auto-registration, UTF-8/LF hygiene, and a conformance check that can fail. Encodes every hard-won lesson from Coeus's own conformance history. Deep dive: [Plugin-Creator →](Plugin-Creator.md)

### seer — the router's examiner
`/coeus:seer` · v1.0 · Tier 1 · subject under test: coeus-router

Spec-driven routing evaluation: synthesizes labeled scenarios from skill frontmatter alone, holds the intended route as a hidden oracle, replays the router blind, grades with a cascading rubric, and proposes golden-set rows. Deterministic checks run before judgment; single-model self-eval is disclosed in every report. Deep dive: [Seer →](Seer.md)

---

## Writing family

### minto — answer-first document structuring
`/coeus:minto` · v1.0 · Tier 2 · deps: llm-council (gated review)

Verified Barbara Minto doctrine — pyramid structure, SCQ introduction, MECE groupings, inductive key line — applied to memos, reports, proposals, gate submissions, and deck storylines. Fires only on explicit intent to *structure* a document, never on generic writing or editing. Learns from repeated corrections via a self-evolution file. Deep dive: [Minto →](Minto.md)

---

## Tools family

The DOCX-and-project workhorses, born from real long-running report projects.

### ooxml-repair — when Word won't open the file
`/coeus:ooxml-repair` · v1.0 · Tier 1

Diagnoses and repairs "Word found unreadable content": ZIP integrity, XML well-formedness, paraId validity, orphaned bookmarks and comment references (the most common root cause), duplicate style IDs, numbering chains, rels targets. Includes the safe ZIP-rebuild recipe.

### ooxml-fields — when the numbers are wrong
`/coeus:ooxml-fields` · v1.0 · Tier 1

SEQ fields, REF fields, caption numbering — fixed programmatically via direct XML. Catches hardcoded caption numbers masquerading as fields and verifies Caption-style usage. Repair opens the file; fields fixes what's inside it.

### docx-inventory — what's actually in the document
`/coeus:docx-inventory` · v1.0 · Tier 1

Extracts a complete figure and table inventory from a DOCX into a two-sheet xlsx — paragraph index, cached SEQ number, caption text, style, issues flagged per row. The audit before the fix.

### project-lifecycle — multi-session memory
`/coeus:project-lifecycle` · v1.4 · Tier 2

Kickoff, resume, handover, audit, close — the discipline that lets a project survive session boundaries. Three core files (handover, artefacts index, telemetry log) created once at kickoff and updated in place forever; resume renames the handover to `<task>_handover_note.md` and re-links references.

### atlas — the project, at a glance
`/coeus:atlas` · v1.5 · Tier 1 · deps: project-lifecycle (reads), llm-council (gated review)

Mines a project — lifecycle files, git repo, document folder, or a six-question interview — into four evergreen outputs, created once and updated in place forever: a self-contained offline HTML atlas (Frame / Now / Map / Story; the Map opens as a group-level Overview with drill-in to per-node ego views, plus List and Grid toggles), a markdown Master-of-Content for link-based navigation, and a visual Contents hub (`atlas_toc.html`). From v1.4 the Contents hub opens on a Panorama — a deterministic radial graph: the story as a chronology ring, artefacts inside clustered by family, guardrail diamonds outside tied to their origin beats, open threads in a NOW sector, every node clickable, relations drawn only on hover or selection. Colour comes from the Phos 1.0.0 palette, validated colour-blind-safe for every pair of groups in both modes. Causal history with forks and guardrail badges; never invents topology; unknowns render as marked placeholders. From v1.5 every build must pass a bundled real-browser gate (headless Chromium, real mouse clicks, zero network, a pass/fail receipt) before it counts as checked. Deep dive: [Atlas →](Atlas.md)

### evergreen-artefacts — evergreen publishing
`/coeus:evergreen-artefacts` · v1.0 · Tier 1

Agent-neutral publishing to a Synology NAS: every artefact gets a stable evergreen link that redirects to the latest immutable `vN/`; every version carries a `publish.json` audit record with per-file SHA-256. Reverting republishes old content as a *new* version — nothing is ever deleted. Deep dive: [Evergreen Artefacts →](Evergreen-Artefacts.md)

### keymaker — every door in one pass
`/coeus:keymaker` · v1.0 · Tier 2 · deps: project-lifecycle, atlas, evergreen-artefacts (gated)

Chains `project-lifecycle` and `atlas` into a single coordinated pass over every project deliverable, tracked in a Keyring ledger (green/amber/red/unknown, every row traced to a read file or a user answer). Launches its dependencies via the Skill tool, never reimplements them. Plans and reviews at top tier with delegated Opus/Sonnet execution, then sweeps every visualisation artefact against the house quality bar (`references/quality_bar.md`) idempotently — self-containment outranks styling. Loops until every row is green, capped at three cycles with remaining reds reported honestly. Never fires for a single deliverable. Deep dive: [Keymaker →](Keymaker.md)

---

## Seismic family

### dug_binary — the DUG project X-ray
`/coeus:dug_binary` · v2.0 · Tier 1

Reverse-engineers a DUG Insight `project.dugprj` (undocumented SQLite, schema empirically mapped) into user-selected artefacts: a multi-sheet xlsx inventory of horizons, polygons, volumes and per-volume process history with resolved UUIDs; per-volume DOCX reports; a self-contained HTML volume-lineage explorer. Read-only, vendor-neutral, no DUG runtime required. Input path must be user-supplied — no defaults, ever.

---

## Vault family

### obsidian-vault — vault operations with guardrails
`/coeus:obsidian-vault` · v1.2 · Tier 1

Direct file operations on a plain-text Obsidian vault — read, search, create, edit, tag, move, delete — with verified obsidian-mcp parity: soft delete to `.trash/`, vault-wide link updating on move, hierarchical tag search. NAS/UNC/mapped-drive paths are first-class. Eight prompt-injection and path-containment guardrails; destructive operations are confirmation-gated. Deep dive: [Obsidian Vault →](Obsidian-Vault.md)

---

## Meta

### coeus-router — the skill selector
`/coeus:router` · v1.9 · Tier 3 · routes to all of the above

Reads your intent, gates it (BYPASS / NO ROUTE / PROCEED), picks the family, picks the skill, and *launches it* in the same response. Sequential cross-family requests route the first task and name the handoff. Three-tier confidence fallback — it clarifies once or says "no route" rather than guess. Behaviour pinned by a 38-case golden set; examined by seer.

---

## Family map

```
decision   llm-council · ep-council · the-architect · morpheus
           prompt-master · caveman · tldr · plugin-creator · seer
writing    minto
tools      ooxml-repair · ooxml-fields · docx-inventory
           project-lifecycle · atlas · evergreen-artefacts · keymaker
seismic    dug_binary
vault      obsidian-vault
meta       coeus-router
```

*Canonical registry: [`skills/_shared/SKILL_REGISTRY.md`](../skills/_shared/SKILL_REGISTRY.md). Architecture: [`SKILL_ARCHITECTURE.md`](SKILL_ARCHITECTURE.md).*
