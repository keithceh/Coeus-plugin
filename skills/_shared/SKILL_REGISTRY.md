# Coeus Skill Registry

> Canonical registry of all skills shipped in `coeus.plugin`. Required by
> `docs/SKILL_ARCHITECTURE.md` (FM-03 mitigation — orphan-skill prevention).
>
> **Protocol:** Any new skill added under `skills/` MUST be registered here in
> the same commit. Any skill removed MUST be moved to the deprecated section,
> never silently deleted.

---

## Active Skills

| Skill | Family | Tier | Tokens (approx.) | Trigger (primary) | Delegates To |
|---|---|---|---|---|---|
| `llm-council` | decision | 1 | ~1,834 | `/coeus:llm-council` | — |
| `ep-council` | decision | 1 | ~2,007 | `/coeus:ep-council` | — |
| `prompt-master` | decision | 1 | ~5,408 ⚠ | `/coeus:prompt-master` | — (vendored, exempt from cap) |
| `caveman` | decision | 1 | ~892 | `/coeus:caveman` | — (vendored) |
| `tldr` | decision | 1 | ~820 | `/coeus:tldr` | — (response-format mode: full-depth work, then a horizontal rule and a 10-second standalone decision block — heading, one visual or table, up to 3 changeable calls, every failure, `Your call / My pick / Or` or one `Next`. Stacks with caveman: caveman owns the voice above the line, tldr the block below it. Re-implemented from Ruben Hassid's published "tldr:" prompt, How to AI, 2026-11-27) |
| `perspective` | decision | 1 | ~1,900 | `/coeus:perspective` | — (v1.2.0 — default lens set grounded in the Hoffman article as read: society is a duty lens, modest answers count, every map answers the non-payer test; goes wide before a decision: lists every angle on a subject through an ordered lens set — default humanity → society → industry — attacks each angle with a six-part battery, then tests missing lenses and names the losers; deliverable is ONE visual perspective map: `perspective_map.json` built into a self-contained no-script HTML page by `scripts/build_map.py` — target figure with verdict carried by shape, four fixed regions, 10-minute reading budget, builder refuses a map with no fallen angle or no named loser; follows atlas `design_rules.md` and the keymaker quality bar, reads no atlas files; never a recommendation; lens definitions in `references/lenses.md`, page and schema in `references/visual_map.md`; hands the decision to llm-council / ep-council and document structure to minto, on request only) |
| `value` | decision | 1 | ~1,530 | `/coeus:value` | — (v1.0.0 — the value staircase: prices a business step by step — each added service, feature or segment one stair — as NPV in weak / middle / strong markets, cash view and owner-paid view; waterfall, staircase, DCF, three weighted strategies (stop at the gate / build everything / gated build), stated confidence, add-on revenue kept out of the NPV; `value_model.json` built by `scripts/build_value.py` into a self-contained no-script HTML page and a formula-driven workbook (openpyxl optional); builder refuses a step with no basis; method and schema in `references/value_model.md`; numbers with sources, never a decision — hands non-financial angles to perspective, the decision to llm-council / ep-council, the write-up to minto, on request only) |
| `morpheus` | decision | 2 | ~2,097 | `/coeus:morpheus` | prompt-master, caveman (v1.2.0 — AUTO mode default: engineer, compress, execute in one pass; REVIEW mode opt-in via "review first"/--review at invocation) |
| `the-architect` | decision | 2 | ~2,334 | `/coeus:the-architect` | prompt-master, caveman, llm-council (v1.1 adds ROUTE D diagnostic mode) |
| `plugin-creator` | decision | 1 | ~2,151 | `/coeus:plugin-creator` | — |
| `ooxml-repair` | tools | 1 | ~2,019 | `/coeus:ooxml-repair` | — |
| `ooxml-fields` | tools | 1 | ~1,548 | `/coeus:ooxml-fields` | — |
| `docx-inventory` | tools | 1 | ~1,168 | `/coeus:docx-inventory` | — |
| `project-lifecycle` | tools | 2 | ~1,853 | `/coeus:project-lifecycle` | the-architect (cluster: kickoff + cadence + resume + handover + audit + close + telemetry-log + artefacts-index, v1.4.0 — three core files created once at kickoff, updated in place; resume step 7 renames the handover to <task>_handover_note.md and updates all references; detail in _shared/lifecycle_{frequency,artefacts,handover,close,audit,resume}.md) |
| `atlas` | tools | 1 | ~2,909 | `/coeus:atlas` | project-lifecycle (reads the three lifecycle files when present — handover §1–§9, `Outputs/artefacts_index.md`, `Outputs/_telemetry/log.md`; never writes them), llm-council (gated Phase-3 review, on explicit request only). v1.5.0 — Phase-3 browser gate `scripts/browser_check.mjs` (headless Chromium, 15 checks, real pointer input, zero-network enforcement; exit 0 PASS / 1 FAIL / 2 UNAVAILABLE, never a pass); v1.4.0 — four evergreen outputs, created once and updated in place forever (create invoked on an existing atlas auto-degrades to refresh; versioned/timestamped siblings are a defect): `Outputs/atlas.json` (schema in `references/schema.md`); one self-contained `Outputs/atlas.html` rendered from `references/template.html` at the `/*__ATLAS_DATA__*/` injection point (Frame / Now / Map / Story; Map views Overview, List, Grid with member-panel → ego-view drill-in; `#ego=<id>` route; System / Light / Dark theme toggle; Phos 1.0.0 palette assigned by frozen `group_order` position); `Outputs/atlas_moc.md` — Master of Content markdown directory of every artefact (contract in schema.md § Master of Content); and `Outputs/atlas_toc.html` — the visual Contents hub whose hero is the Panorama: deterministic radial graph of chronology ring (story beats, clickable), artefacts inside by family, guardrail diamonds outside tied to origin beats, open-thread squares in a NOW sector, relations on hover/selection only, linked stats strip, episodic/semantic caption (contract in schema.md § Panorama and § Table of Contents). Evidence-graded doctrine in `references/design_rules.md`; colour spec and validator transcripts in `references/palette.md`; learnings outside the repo at `~/.coeus/atlas/learnings.md` |
| `evergreen-artefacts` | tools | 1 | ~450 | `/coeus:evergreen-artefacts` | — (agent-neutral evergreen publishing to a Synology NAS: `publish-artefact.ps1` + `HANDOVER.md` contract any LLM or human follows. Each artefact gets a stable evergreen link redirecting to the latest immutable `vN/`; every version carries `publish.json` — publisher, timestamp, per-file SHA-256 for attribution + tamper evidence; `-RevertTo N` republishes old content as a new version with `revertOf` recorded, nothing ever deleted. All file types: HTML/MD render in-browser, Office/PDF evergreen link downloads latest. Two-zone trust model: Synology Drive team folder for collaborative editing (DSM accounts, Drive versioning, Log Center audit), Web Station static serve over Tailscale for published versions — nothing internet-facing) |
| `keymaker` | tools | 2 | ~1,248 | `/coeus:keymaker` | project-lifecycle + atlas (cluster: one coordinated end-to-end pass over every project deliverable — the **keyring** ledger, one row per deliverable with owner skill, green/amber/red/unknown state, gap and planned action). Both dependencies are launched via the Skill tool under their own SKILL.md rules and never reimplemented; `evergreen-artefacts` publishing is offered gated, on request only. Phase 0 trigger gate (two or more deliverable classes, or an explicit end-to-end sweep) → Phase 1 PLAN at top tier, keyring built from the atlas source-priority survey, `plan-only` stops here → Phase 2 EXECUTE with delegated tiers (orchestration and cross-deliverable coherence inline at top tier; independent deliverable builds to an **Opus** subagent; mechanical refreshes, doc regeneration and inventory sweeps to a **Sonnet** subagent) → Phase 3 visual-quality pass over every visualisation artefact against `references/quality_bar.md`, idempotent, treating only artefacts that fail and never breaking an artefact's own hard rules (self-containment outranks styling; `skip-visual-pass` skips it) → Phase 4 REVIEW at top tier, loop-until-green with a hard 3-cycle cap and remaining reds reported honestly → Phase 5 REPORT plus handover §8 telemetry. Never invents state: every keyring row traces to a file read or a user answer; create-once-update-in-place inherited everywhere |
| `dug_binary` | seismic | 1 | ~2,643 | `/coeus:dug_binary` | — (5-script pipeline in `scripts/`: 01_build_inventory.py → 02_extract_parameters.py → 03_resolve_uuids.py → 04_export_docx.py → 05_lineage_explorer.py. Read-only SQLite parse of DUG Insight project.dugprj; user-selected artefacts: xlsx inventory, per-volume DOCX full/no-pid, self-contained HTML lineage explorer. Input .dugprj path must be user-supplied — no defaults. Renamed from `dug_projdb` in v3.14.0) |
| `obsidian-vault` | vault | 1 | ~1,043 | `/coeus:obsidian-vault` | — (direct file operations on a plain-text Obsidian vault via native tools or `mcp__filesystem__*`: read/search/create/edit/tag/move/delete notes. NAS/UNC/mapped-drive vault paths first-class — no network-drive rejection. Confirmation-gated for destructive ops per `references/CONFIRMATION-RULES.md`. Defers OFM syntax to obsidian-markdown/obsidian-bases/json-canvas and live-app control to obsidian-cli) |
| `minto` | writing | 2 | ~1,900 | `/coeus:minto` | llm-council (Phase 3 council review, gated to high-stakes deliverables; grounded doctrine in `references/doctrine.md`, user-adapted playbooks in `references/playbooks.md`, self-evolution protocol in `references/evolution.md` with learnings data outside the repo at `~/.coeus/minto/learnings.md`) |
| `seer` | decision | 1 | ~1,322 | `/coeus:seer` | coeus-router (subject under test — seer reads the registry, the router SKILL.md, and the routing golden set into context at run time; Agent Seer protocol, arXiv 2608.26133: scenarios synthesized from skill frontmatter alone, oracle held out, cascading decomposed rubric in `references/rubric.md`, confirmed failures proposed as golden-set rows) |
| `coeus-router` | meta | 3 | ~900 | `/coeus:router` | (routes only — the Coeus guru / skill selector: picks the right Tier 1/2 skill across decision / tools / seismic / vault / writing families and launches it via the Skill tool in the same response; v1.4.0 adds the Step-0 gate (BYPASS / NO ROUTE / PROCEED), sequential cross-family routing, three-tier confidence fallback, and the routing golden set in references/) |

**Families.** Coeus skills group into five intent families plus a meta layer:

- **decision** — multi-model deliberation, prompt engineering, plugin authoring. Always invoked deliberately by the user.
- **tools** — DOCX mechanics, project lifecycle, project visualisation, and the coordinated end-to-end deliverables pass (a.k.a. "Office Tools" in the website navigation). Invoked when the user has a concrete file, a session-management task, wants a project explained at a glance (`atlas`), or wants every deliverable in a project driven and swept in one pass (`keymaker`).
- **seismic** — upstream O&G subsurface project artefacts (a.k.a. "Seismic Tools" in the website navigation). Invoked when the user has a DUG Insight project, well-log set, or other geophysical artefact to audit / extract.
- **vault** — direct Obsidian-vault file operations (read/search/create/edit/tag/move/delete notes). Invoked when the user has a plain-text Obsidian vault path or note-level task.
- **writing** — structuring expository business communication (Minto Pyramid Principle: answer-first, SCQ, MECE). Invoked when the user wants a memo, report, proposal, or deck storyline structured or rebuilt — not for generic writing/editing.
- **meta** — routing only. No domain logic.

The router uses `family` as its first split point (see `skills/coeus-router/SKILL.md` Tie-Breaker 0). New skills MUST declare a family in this table at registration time.

Token counts are author estimates from `wc -w` × 1.33; verify with a tokenizer before
relying on the number for budget decisions. The 3,000-token cap from
`docs/SKILL_ARCHITECTURE.md` applies to every entry in this table.

**Exception:** `prompt-master` is vendored from `nidhinjs/prompt-master@main`
and refreshed by the weekly sync workflow. Its size is outside Coeus's
control. Splitting it would conflict with the upstream-sync contract. If
Claude's positional bias starts degrading prompt-master output, fork the
upstream and submit a split-PR there rather than patching it locally.

## Shared Convention Files

| File | Used By |
|---|---|
| `skills/_shared/uncertainty_rules.md` | All skills producing analysis |
| `skills/_shared/output_formats.md` | All skills producing artifacts |
| `skills/_shared/SKILL_REGISTRY.md` | (this file) |

## Deprecated Skills

*(None.)*

When a cluster supersedes a standalone skill, move the standalone's directory to
`Templates/deprecated-skills/<skill-name>/` and add a row here with the
deprecation date and replacement.
