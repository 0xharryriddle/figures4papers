# Formal Geometric & Visual Verification Report — `harry-researcher-figures`

Automated LaTeX compile, SVG vector export, 300 DPI color & grayscale rendering, **exact PDF word-bbox overlap & margin-clipping verification** (`pdftotext -bbox-layout`), print-scale legibility, and anti-slop telemetry across **20 canonical benchmarks spanning 5 authentic pure-white human-researcher styles and 12 structural archetypes (A–L)**.

## 1. Full 20-Benchmark Verification Results

| Benchmark | Style | Archetype / Role | Native (cm) | Est. Font | Overlaps | Clips | SVG | Status |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| `01_transformer_kv_vllm` | `ieee-tikz-serif` | B: Horizontal Spine + Bus + FSM | 21.71 × 9.99 | 6.55 pt | 0 | 0 | PASS | **PASS** |
| `02_raft_consensus` | `ieee-tikz-serif` | A: Vertical Banded Spine | 10.6 × 18.85 | 7.29 pt | 0 | 0 | PASS | **PASS** |
| `03_tls13_handshake_record` | `ieee-tikz-serif` | B: Horizontal Spine + Bus + FSM | 21.65 × 10.19 | 6.57 pt | 0 | 0 | PASS | **PASS** |
| `04_lsm_tree_rocksdb` | `ieee-tikz-serif` | A: Vertical Banded Spine | 10.8 × 19.05 | 7.14 pt | 0 | 0 | PASS | **PASS** |
| `05_flashattention_contrast` | `ieee-tikz-serif` | C: Split-Screen Contrast | 20.5 × 11.04 | 6.94 pt | 0 | 0 | PASS | **PASS** |
| `06_signal_double_ratchet` | `ieee-tikz-serif` | D: Multi-Party Swimlane | 18.96 × 13.26 | 7.29 pt | 0 | 0 | PASS | **PASS** |
| `07_kubernetes_reconcile_hub` | `ieee-tikz-serif` | E: Radial Hub & Reconcile Loops | 19.4 × 11.2 | 7.33 pt | 0 | 0 | PASS | **PASS** |
| `08_ebpf_xdp_layered_stack` | `ieee-tikz-serif` | F: Stratified Privilege Stack | 19.9 × 11.7 | 7.14 pt | 0 | 0 | PASS | **PASS** |
| `09_hybrid_rag_dual_track` | `ieee-tikz-serif` | G: Dual-Track Horizon | 20.25 × 11.71 | 7.02 pt | 0 | 0 | PASS | **PASS** |
| `10_cegar_hybrid_teaser` | `ieee-tikz-serif` | H: Geometric + Matplotlib (Track C) | 20.58 × 7.88 | 6.91 pt | 0 | 0 | PASS | **PASS** |
| `11_ooo_riscv_datapath` | `ieee-tikz-serif` | I: Hardware Datapath + Waterfall | 21.1 × 11.4 | 6.74 pt | 0 | 0 | PASS | **PASS** |
| `12_confidential_tee_onion` | `ieee-tikz-serif` | J: Concentric Security Onion | 19.89 × 10.76 | 7.15 pt | 0 | 0 | PASS | **PASS** |
| `13_consensus_tradeoff_matrix` | `ieee-tikz-serif` | K: 2D Design-Space Taxonomy | 20.08 × 11.12 | 7.08 pt | 0 | 0 | PASS | **PASS** |
| `14_megatron_3d_parallelism` | `ieee-tikz-serif` | L: 3D Compute Mesh + 1F1B Gantt | 20.36 × 11.61 | 6.98 pt | 0 | 0 | PASS | **PASS** |
| `15_alphafold3_illustrator_sans` | `ml-illustrator-sans` | Style 2: Illustrator Clean Sans | 20.02 × 8.15 | 7.1 pt | 0 | 0 | PASS | **PASS** |
| `16_tcp_bbr_monograph_ink` | `monograph-pure-ink` | Style 3: Monograph Pure Ink | 19.75 × 10.18 | 7.2 pt | 0 | 0 | PASS | **PASS** |
| `17_diffusion_minimal_spotlight` | `minimal-gray-spotlight` | Style 4: Minimal Gray + Spotlight | 19.12 × 8.08 | 7.44 pt | 0 | 0 | PASS | **PASS** |
| `18_kalman_control_schematic` | `control-vlsi-schematic` | Style 5: Control / VLSI Schematic | 20.45 × 9.24 | 6.96 pt | 0 | 0 | PASS | **PASS** |
| `19_deepseek_v4_illustrator` | `ml-illustrator-sans` | Style 2: DeepSeek-V4 (CSA/HCA+mHC) | 19.19 × 9.48 | 7.42 pt | 0 | 0 | PASS | **PASS** |
| `20_deepseek_v41_ced_illustrator` | `ml-illustrator-sans` | Style 2: DeepSeek-V4.1 (CED+CSA2) | 20.84 × 8.01 | 6.82 pt | 0 | 0 | PASS | **PASS** |

## 2. 10-Gate Formal Audit Matrix

| Benchmark | Compile | 1 Pg | No Overfull | 0 Overlaps | 0 Clips | No Shadows | No Prose | Rich Prim. | Legible | Color+Gray |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `01_transformer_kv_vllm` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `02_raft_consensus` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `03_tls13_handshake_record` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `04_lsm_tree_rocksdb` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `05_flashattention_contrast` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `06_signal_double_ratchet` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `07_kubernetes_reconcile_hub` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `08_ebpf_xdp_layered_stack` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `09_hybrid_rag_dual_track` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `10_cegar_hybrid_teaser` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `11_ooo_riscv_datapath` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `12_confidential_tee_onion` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `13_consensus_tradeoff_matrix` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `14_megatron_3d_parallelism` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `15_alphafold3_illustrator_sans` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `16_tcp_bbr_monograph_ink` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `17_diffusion_minimal_spotlight` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `18_kalman_control_schematic` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `19_deepseek_v4_illustrator` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |
| `20_deepseek_v41_ced_illustrator` | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS | PASS |

## 3. Standalone Template Compile Verification

| Template | Compile | SVG | Native Size (cm) |
| :--- | :---: | :---: | :---: |
| `vertical_banded_spine.tex` | PASS | PASS | 10.1 × 12.25 |
| `horizontal_spine_fsm.tex` | PASS | PASS | 21.7 × 8.47 |
| `hybrid_teaser_composite.tex` | PASS | PASS | 13.55 × 3.78 |
