# Post-Render Critique & Formal Verification Checklist

Run `scripts/compile_and_preflight.py` first, then inspect **both** `<name>.png` (color) and `<name>_gray.png` (grayscale print simulation) against every gate below.

---

## Gate 1 — Compilation & Geometry (Automated)
- [ ] Zero LaTeX errors or undefined control sequences.
- [ ] Zero `Overfull \hbox` or clipped elements at PDF boundaries.
- [ ] Aspect ratio fits target archetype (`1:1.5–1:2.2` for vertical portrait; `2.1:1–2.8:1` for horizontal landscape).
- [ ] Estimated effective font size at target venue width satisfies $f_{\mathrm{print}} \ge 6.5\text{ pt}$ for standard labels (`7–8 pt` native).

## Gate 2 — Anti-Slop Visual Audit
- [ ] **Micro-visualization ratio**: $\ge 60\%$ of modules are domain-native visual primitives (circuits, matrices, trees, byte strips, queues, norm balls, curves, quorums) rather than plain text boxes.
- [ ] **Zero prose sentences**: Every label is 1–3 words or a compact math/protocol expression.
- [ ] **Zero container bloat**: No nested box-in-box borders, no drop shadows, no decorative gradients, pure white canvas.
- [ ] **Semantic color discipline**: Each architectural tier uses one cohesive hue; crimson is reserved exclusively for threats/rejections/ceilings; fresh green exclusively for verified invariants/finality.
- [ ] **Cross-stage color echo**: Composite bundles/structs echo the color of the originating stage for their constituent fields.

## Gate 3 — Grayscale & Accessibility Audit (`_gray.png`)
- [ ] Active vs. inactive states (`k`-of-`n` quorums, highlighted struct fields, Merkle path vs. sibling nodes) remain unmistakable in grayscale via fill/stroke/dash contrast.
- [ ] Rejection spurs (`✕`, dashed crimson) remain distinguishable from primary forward flow (solid dark arrows) in grayscale via dashing + `✕` markers.

## Gate 4 — Technical & Semantic Alignment Audit
- [ ] **Symbol consistency**: Every symbol (`h_m`, `f_r`, `K`, `term`, `KV`) is defined identically across stages, global buses, and labels.
- [ ] **FSM alignment** (if present): Every failure pill sits directly beneath the exact stage where that check/rejection occurs; no ambiguous state names (e.g., distinguish off-chain `Pre-verified` from on-chain `Executed`).
- [ ] **Arrow & label hygiene**: Zero arrows passing through text; minimum `2–3 pt` visual breathing room between wire elbows and nearby labels/nodes.
- [ ] **Domain authenticity**: Concrete examples (hex bytes, token IDs, RFC constants, equation bounds) are mathematically and protocol-accurate.

## Gate 5 — Signal-Flow Closure & Mechanism-Over-Box Audit (Mandatory Visual Check)
- [ ] **Zero dead-end or orphan nodes**: Every operator (`+`, `⊙`, router, funnel, inset zoom) has explicit incoming AND outgoing wires; every callout/inset connects directly via a dashed zoom cone or leader to its exact anchor on the main graph.
- [ ] **Exact arrow targeting**: Every arrow lands directly on its semantic target (e.g., hash arrows land on the exact highlighted table rows; KV projection feeds directly into attention read wires; autoregressive outputs loop back to decoder input).
- [ ] **Zero lazy rectangles for visualizable mechanics**: No text-filled rectangles standing in for mechanisms with real geometry (attention masks, softmax routing bars, SwiGLU clamp curves, FP4 bit-layouts, MLP fans, distribution curves, parallel multi-lane skip ribbons).
- [ ] **Zero spec-sheet / KPI sidebars**: No multi-row parameter tables or marketing comparison boxes bolted onto an architecture schematic.
- [ ] **True topological semantics**: Interleaved layer types are shown as distinct alternating blocks (never falsely merged into one parallel sum); trapezoid taper direction matches actual flow direction (never a left-right taper inside a top-down router).
