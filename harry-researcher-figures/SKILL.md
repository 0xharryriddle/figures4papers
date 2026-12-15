---
name: harry-researcher-figures
description: >-
  Generates publication-grade, human-crafted system architecture diagrams,
  end-to-end protocol/pipeline flows, and hybrid paper teaser figures in LaTeX
  TikZ/PGF (with optional Matplotlib vector embeds) directly from paper
  specifications. Enforces an anti-AI-slop visual grammar built on domain-native
  component micro-visualizations, semantic color discipline, strict shape
  grammar, negative-space grouping, and automated print-scale + grayscale
  preflight verification. Use for Figure 1 / Figure 2 system overviews,
  cryptographic protocols, distributed systems, ML/LLM serving pipelines,
  storage engines, and hybrid method figures. For pure quantitative charts
  (bars, trends, heatmaps, radar), use scientific-figure-making.
---

# Harry Researcher Figures — Anti-Slop System Architecture & E2E Flow Skill

This skill enables agents to translate paper descriptions, algorithms, protocols, and system architectures into **publication-grade vector figures** (PDF + SVG + high-DPI PNG) that read like senior-researcher TikZ/Illustrator artwork rather than AI-slop box-and-arrow charts.

> **Core Law ("Show the Object, Don't Box the Noun"):** Never reduce a rich system module to a generic rounded rectangle filled with prose. Represent at least **60–70%** of architectural components using **domain-native visual primitives** (micro-diagrams of the actual mathematical object, data structure, hardware/protocol anatomy, or state geometry).

---

## When to Load This Skill

- **Figure 1 / Figure 2 system architectures** and **end-to-end data/control flows** for CS, ML, Systems, Security, Cryptography, Networking, Databases, and Computational Biology papers.
- **Protocol flows with explicit threat/failure rejections** and **synchronized FSM lifecycle tracks**.
- **Hybrid teaser figures** combining a TikZ architectural schematic with embedded quantitative vector PDF panels generated via Matplotlib (`scientific-figure-making`).

## When NOT to Load This Skill

- Standalone quantitative plots (grouped bars, learning curves, heatmaps, radar charts) → use `../scientific-figure-making/SKILL.md`.
- Interactive web dashboards or exploratory data analysis notebooks.

---

## Mandatory 5-Stage Paper-to-Figure Pipeline

Execute all five stages in order. Do **not** jump straight to writing TikZ coordinates.

### Stage 1 — Paper Extraction → Structured Architecture IR
Before writing any `.tex` code, list (in notes or a brief spec block):
1. **Trust / Execution Domains** (2–3 max, e.g., `on-chain` vs. `off-chain`, `client` vs. `leader` vs. `quorum`, `in-memory` vs. `disk`).
2. **Primary Spine Stages** (5–7 ordered stages forming ONE unambiguous reading axis).
3. **Typed Artifacts Crossing Boundaries** (exact LaTeX symbols from the paper: $w$, $\pi_1$, $U_b$, `KV pages`, `AppendEntries`).
4. **Adversarial / Failure / Backpressure Spurs** (explicit crimson `✕` rejections at the exact enforcement point).
5. **Cross-Cutting Bus or Parallel Track** (optional top global bus like `QROM transcript` / `Block Table`, or bottom synchronized `FSM` state strip).

### Stage 2 — Anti-Box Substitution Gate
Map every module from Stage 1 to a concrete visual primitive from [references/primitive-catalog.md](references/primitive-catalog.md).
- **Hard rule:** Plain text boxes may account for **at most 30%** of components.
- **Hard rule:** Zero prose sentences inside the figure. Labels must be compact nouns (1–3 words) or exact math/protocol expressions ($p = 2^{61}-1$, $K \le 2^{20}$, `0x0303`, `L0 ≥ 20`).

### Stage 3 — Layout Archetype & Print-Scale Budget
Do **not** default every paper to a linear flowchart! Select the structural topology from [references/layout-archetypes.md](references/layout-archetypes.md) that fits the paper's true architecture:
- **Archetype A (`Vertical Banded Spine`)**: Single-column portrait (`3.5–3.8 in`) linear pipeline with dual left trust/stage rails.
- **Archetype B (`Horizontal Spine + Bus + FSM`)**: Two-column landscape (`7.0 in`) linear pipeline with top global bus and synchronized FSM.
- **Archetype C (`Split-Screen Contrast`)**: Mirrored Before-vs-After / Bottleneck-vs-Breakthrough comparison with central delta bridge.
- **Archetype D (`Multi-Party Swimlane Sequence`)**: Vertical actor lifelines × downward time × embedded local math/crypto proofs + round brackets.
- **Archetype E (`Radial Hub-and-Spoke Control Loop`)**: Central state hub + concentric API ring + radiating Observe→Diff→Actuate controllers.
- **Archetype F (`Stratified Privilege Stack`)**: Horizontal OS/HW abstraction layers pierced by vertical control, zero-copy data, and memory shafts.
- **Archetype G (`Dual-Track Horizon`)**: Opposing offline build/train track vs. online serve/retrieve track around a shared artifact/index horizon.
- **Archetype H (`Multi-Panel Geometric + Empirical Hybrid`)**: Asymmetric teaser grid (`a`, `b`, `c`) combining 2D geometric TikZ state spaces with real embedded Matplotlib vector PDFs.
- **Archetype I (`Hardware Datapath + Cycle Waterfall`)**: Vertical pipeline latches, arching CDB/flush bypass buses, circular ROB ring + 2D cycle-by-cycle timing grid.
- **Archetype J (`Concentric Security Onion`)**: Nested defense-in-depth rings stopping radial attack vectors at exact trust layers + outward remote attestation.
- **Archetype K (`2D Visual Design-Space Taxonomy`)**: Coordinate plane with impossibility/Pareto regions, protocol topology glyphs + decision-tree sidecar.
- **Archetype L (`3D Compute Mesh + 1F1B Gantt`)**: Multi-dimensional distributed parallelism topology (TP/PP/DP) paired with micro-batch pipeline scheduling.

Enforce the **6.5 pt print legibility floor** at target venue width, **natural arrow convergence (`\hrJunc` + `rounded corners=3pt`)**, and **exact zero word-bbox overlap** (checked automatically via `pdftotext -bbox-layout` inside `scripts/compile_and_preflight.py`).

### Stage 4 — Modular Vector Synthesis
Compose the standalone `.tex` file by importing `hr_tokens.tex` (optionally switching among 6 academic palettes via `\hrUsePalette{nature-editorial|okabe-ito-pub|nordic-slate|eth-zurich-swiss|warm-monograph|academic-classic}`) and the shared primitives in `primitives/`:
- `hr_tokens.tex` + `hr_palettes.tex` — Fonts (`tgtermes` / Times math), 6 publication palettes + extended accents, stroke hierarchy, native `\ding{51}`/`\ding{55}` glyphs.
- `hr_systems.tex` — Isometric chains, byte/struct strips, queues, ordered gate sieves, skip-lists, key-range bars, SSTable pyramids, TLS shields, antennas, FSM pills.
- `hr_crypto_math.tex` — Merkle/MPT trees, arithmetic circuits, mini function plots, FRI halving bars, number lines, NTT butterflies, cyclic rings, matrices, SIS/LWE norm balls, sponge stacks, HKDF ladders.
- `hr_ml_ai.tex` — Token/sequence strips, causal attention grids, RoPE phase circles, KV physical page blocks, trapezoid encoders/decoders, MLP nets, softmax/top-$p$ curve.
- `hr_security.tex` — Folded-corner gateway/contract checklists, adversarial actors, crimson rejection spurs, high-contrast $k$-of-$n$ quorum silhouettes, binding chain links, Bloom bit-arrays.
- `hr_topologies.tex` — Non-linear structural helpers: contrast headers, swimlane lifelines & round brackets, privilege strata bands, radial reconcile loops, multi-layer HNSW proximity graphs, CFG verifier DAGs, rank/comparison micro-bars.
- `hr_microviz.tex` — High-fidelity anti-box micro-visualizations: real text-line sliding-window chunks (`\hrTextChunks`), Zipfian TF-IDF sparklines (`\hrTfidfSpark`), quotient automata (`\hrMiniAutomaton`), CNF clause matrices (`\hrCnfGrid`), circular ROB rings (`\hrRobRing`), hardware latches (`\hrPipeLatch`), protocol topology glyphs (`\hrGlyphStar`/`Mesh`/`ForkChain`/`DagMesh`), weight-shard matrices (`\hrShardedMatrix`), and orthogonal bus junctions (`\hrJunc`).
- `hr_styles.tex` — 5 authentic pure-white human-researcher styles: `ieee-tikz-serif`, `ml-illustrator-sans` (`\ilBlockArrowH`/`V`, `\ilTrapezoid`), `monograph-pure-ink` (`\moDimH`, `\moLeader`), `minimal-gray-spotlight` (`\mgIsoTensor`, `\mgCone`), and `control-vlsi-schematic` (`\cvSum`, `\cvDelay`, `\cvBusTick`, `\cvMux`).

### Stage 5 — Closed-Loop Compile, Preflight & Visual Critique
Run the automated preflight script located at `scripts/compile_and_preflight.py` inside this skill's directory (it automatically sets `TEXINPUTS` to this skill's `primitives/` folder, so it works from any workspace):
```bash
python3 <skill-dir>/scripts/compile_and_preflight.py path/to/diagram.tex --target-width-in 7.0
```
Then **inspect both the color PNG and the grayscale PNG directly** against [references/critique-checklist.md](references/critique-checklist.md):
- Zero text collisions, arrow crossings over labels, or clipped margins.
- Clear active-vs-inactive contrast in **grayscale** (especially quorums, highlighted fields, active Merkle paths).
- Exact symbol consistency across every stage, top bus, and FSM column.
- Effective print font size $\ge 6.5\text{ pt}$ at target column width.
- Iterate until all preflight gates and visual checks pass.

---

## Reference Index

| File | Load When |
| :--- | :--- |
| [references/visual-styles.md](references/visual-styles.md) | Choosing among **5 authentic pure-white human-researcher paper styles** (`ieee-tikz-serif`, `ml-illustrator-sans`, `monograph-pure-ink`, `minimal-gray-spotlight`, `control-vlsi-schematic`) |
| [references/anti-slop-design-theory.md](references/anti-slop-design-theory.md) | Checking the 10 anti-slop laws (including Law #9 banning Canva/KPI tropes & Law #10 enforcing closed signal-flow and visual-first mechanisms over rectangles), semantic palette, shape grammar, and stroke hierarchy |
| [references/primitive-catalog.md](references/primitive-catalog.md) | Mapping abstract paper concepts to concrete `\pic` / macro micro-visualizations |
| [references/layout-archetypes.md](references/layout-archetypes.md) | Choosing portrait vs. landscape vs. hybrid layout geometry and print widths |
| [references/critique-checklist.md](references/critique-checklist.md) | Auditing rendered PNGs (color + grayscale) before declaring a figure complete |
| [references/quantitative-bridge.md](references/quantitative-bridge.md) | Embedding Matplotlib vector PDFs from `scientific-figure-making` into TikZ composites |
