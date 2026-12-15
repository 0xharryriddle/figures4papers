# Anti-Slop Design Theory for Paper Architecture & E2E Flow Figures

This document formalizes the visual grammar extracted from top-venue systems, security, cryptography, ML, and computational-biology papers so AI agents reproduce human-authored quality deterministically.

---

## 1. The Ten Anti-Slop Laws

1. **Domain-Native Micro-Visualizations Over Text Boxes ("Show the Object")**
   Every abstract module should reveal its internal structure at a glance: a hash state is a 5×5 grid; a ring is a cycle of nodes; a skip-list is a multi-level pointer tower; PagedAttention is a non-contiguous block table; a threshold signature is a $k$-of-$n$ silhouette quorum. Plain text boxes should never exceed **30%** of components.
2. **Vector-Native Math Typography**
   Never raster-generate diagrams with diffusion models. Compile native LaTeX/TikZ vectors so $\mathbb{F}_p$, $\mathcal{R}_{\mathrm{bridge}}$, $\|u\|_2 \le B_2$, subscripts, and arrowheads match the paper's exact body typography.
3. **Semantic Color Restraint on Pure White (`#FFFFFF`)**
   Color encodes **architectural layer or security role**, never decoration. No gradients, no neon cyan/magenta SaaS cards, no drop shadows.
4. **Cross-Stage Color Echo (Silent Provenance)**
   Whenever outputs from earlier stages are packed into a later composite struct/packet/batch (e.g., $U_b = [S_b \mid h_s \mid \pi_1 \mid f_r \mid \pi_2 \mid \sigma]$ or a KV cache page belonging to Sequence A vs. B), reuse the **exact tint of the originating stage** inside the composite cell.
5. **Strict Shape Grammar (Geometry = Ontological Type)**
   - **Partitioned strip** → serialized wire packet, header, struct, byte/token/limb vector
   - **Hexagon** → succinct proof, cryptographic digest, accumulator, or compressed commitment
   - **Folded-corner page** → trust anchor, smart contract, checkpoint, policy/certificate verifier
   - **Small circle with operator** → algebraic gate, combiner, or multiplexer (`+`, `×`, `⊕`, `H`)
   - **Pill / capsule** → discrete Finite State Machine (FSM) state
   - **Cylinder / slotted buffer** → bounded FIFO queue, WAL, or durable storage log
   - **Solid arrow** → primary forward payload/data flow
   - **Dashed arrow** → control plane, verification, challenge/transcript feed, feedback loop, or rejection spur
6. **Negative-Space Grouping (Zero Container Bloat)**
   Eliminate 3-level nested rounded boxes. Group stages using pure white space, faint hairline dividers (`hrBorder`), and edge-mounted rails (left vertical stage tabs or bottom numbered timeline).
7. **Single Dominant Spine + Asymmetric Whitespace Packing**
   Maintain one clear eye-tracking spine (top-to-bottom or left-to-right). Tuck side-car technical depth (e.g., FRI tree, sumcheck curve, NTT butterfly, Bloom filter probe) into natural triangular/lateral negative space around the spine.
8. **Zero-Prose Density & First-Class Threat/Failure Modeling**
   Zero full sentences inside figures. Pair compact labels (1–3 words) with real protocol/paper constants ($p=2^{61}-1$, `150–300 ms`, `top-p`, `L0 ≥ 20`) and show **explicit crimson rejection edges (`✕`)** wherever invariants or bounds are enforced.
9. **Strict Pure-White Paper Discipline (Zero Canva / Slide-Deck / Dashboard Tropes)**
   Never wrap paper figures in tinted beige/putty/dark-navy page backgrounds, rounded pastel zone cards, dark charcoal pill badges, circular numbered pin dots, magazine masthead banners, or giant dashboard KPI sidebars. Real human-crafted paper figures float cleanly on `#FFFFFF` white paper — vary the visual style via genuine academic traditions ([visual-styles.md](visual-styles.md)): `ieee-tikz-serif`, `ml-illustrator-sans`, `monograph-pure-ink`, `minimal-gray-spotlight`, or `control-vlsi-schematic`.
10. **Closed Signal-Flow Topology & Visual-First Mechanisms (Zero Dead-Ends, Zero Spec Sidebars, Zero Lazy Rectangles)**
    - **Closed computational graph:** Every operator (`+`, `⊙`, router, quantizer, lookup) must have explicit incoming AND outgoing edges matching the paper's true equation. Zero dead-end nodes, zero floating orphan panels disconnected from the main flow, and zero arrows ending in blank whitespace.
    - **Draw the mechanism, never box its name:** If a module has recognizable visual geometry, **draw it** instead of typing its label into a rectangle — e.g., an attention mask is a lower-triangular/banded matrix, a router is a softmax probability bar-chart with top-$K$ threshold, an activation clamp is a clipped curve, FP4 is a `[S|EE|M]` bit-strip, a hash lookup shoots arrows straight into the exact hit rows, and a decoder output is a peaked probability distribution curve $p(y_t)$.
    - **Respect parallel vs. interleaved semantics:** Never sum two mutually exclusive/interleaved layer types (e.g., CSA vs. HCA) into a single `+` node if they alternate across depth.
    - **Zero marketing spec-sheet sidebars:** An architecture figure illustrates one forward/training pass — never bolt a multi-row parameter/benchmark spec card onto the right margin.

---

## 2. Canonical Semantic Palette (`hr_tokens.tex`)

All hues are desaturated academic tones tested for both screen clarity and grayscale luminance separation.

| Role | Token Prefix | Stroke Hex | Soft Fill Hex | Semantic Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Neutral / Infra** | `hrSlate` | `#334155` | `#F1F5F9` | Headers, wire frames, clients, queues, generic structural scaffolding |
| **Layer 1 / Primary Compute** | `hrBlue` | `#1D4E89` | `#DCE8F7` | Primary algebraic/ML/protocol compute layer (GKR, Prefill/Attention, Leader log, ClientHello) |
| **Layer 2 / Core Engine** | `hrTeal` | `#116A5B` | `#D7EFE9` | Secondary algebraic/memory/storage/lattice layer (Lattice fold, Paged KV, ML-KEM, Compaction) |
| **Boundary / Control / Binding** | `hrAmber` | `#B45309` | `#FDEBD0` | Typed wire bundles, QROM/transcript buses, PQ signatures, HKDF key schedule, quorum metadata |
| **Threats / Rejections / Errors** | `hrRed` | `#B91C1C` | `#FDE2E2` | Exclusively adversarial inputs, HTTP/protocol rejections, failed FSM states, ceiling thresholds |
| **Verified / Finality / Success** | `hrGreen` | `#15803D` | `#DCFCE7` | Exclusively verified invariant checkmarks (`✓`), committed/executed finality, destination state |
| **Secondary Accent (Optional)** | `hrViolet` | `#6D28D9` | `#EDE9FE` | Reserved strictly when a 4th independent compute/storage tier exists (e.g., speculative draft or L3 cold tier) |

### Grayscale Print-Safety Rules
- **Active vs. inactive elements** (e.g., `3-of-5` quorum signers, active Merkle path, selected struct field) must differ in **BOTH fill density AND stroke weight/dashing** — never by hue brightness alone.
- Active quorum members: `fill=hrAmberFill, draw=hrAmber, line width=0.85pt`. Inactive members: `fill=white, draw=hrGrayLight, densely dashed, line width=0.5pt`.

---

## 3. Stroke Weight & Typography Hierarchy

| Element Class | Line Width | Font / Size (at 1:1 native TeX scale) |
| :--- | :--- | :--- |
| Primary dataflow arrows | `0.85pt` (`Stealth[length=4pt, width=3pt]`) | — |
| Secondary / dashed control / rejection arrows | `0.65pt` (`densely dashed`) | — |
| Component primary outlines | `0.65pt–0.75pt` | — |
| Micro-grid internal hairlines | `0.35pt–0.45pt` | — |
| Stage partition dividers | `0.45pt` (`hrDivider` `#CBD5E1`) | — |
| Trust-domain header / outer rail | `0.6pt` | `\small\bfseries` (9 pt native) |
| Stage tab / bottom numbered title | `0.6pt` | `\footnotesize\bfseries` (8 pt native) |
| Component titles & primary math | — | `\scriptsize` (7 pt native) |
| Micro-cell annotations (hex bytes, indices) | — | `\tiny`–`\fontsize{6}{7}\selectfont` (must scale to $\ge 6.5\text{ pt}$ at target paper width!) |

> **Print Scaling Rule:** Because papers scale a TikZ PDF down to fit a column (`3.33 in` single-column or `7.0 in` two-column), **always design the TikZ canvas near its true physical target width** (e.g., `9–11 cm` wide for portrait, `17.5–21 cm` wide for landscape) so `7–9 pt` native fonts stay $\ge 6.5\text{ pt}$ after final inclusion!
