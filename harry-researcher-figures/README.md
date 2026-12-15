# `harry-researcher-figures`

A complete, agent-ready **Human-Crafted Scientific & Systems Figure Atlas** for academic papers — strictly **pure `#FFFFFF` white paper** (zero Canva pastel zone cards, zero dark-mode AI decks, zero dashboard KPI sidebars), spanning **5 authentic human-researcher paper styles**, **12 structural archetypes (A–L)**, **6 publication-safe palettes**, **55+ domain-native TikZ micro-visualizations**, and **formal geometric PDF verification** (`pdftotext -bbox-layout` exact 2D overlap & margin-clipping proofs).

---

## 5 Authentic Human-Researcher Paper Styles (`primitives/hr_styles.tex`)

| # | Style ID | Real Published Paper Lineage | Typography & Stroke Grammar | Formally Verified Showcase |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **`ieee-tikz-serif`** | *IEEE S&P, CCS, USENIX, OSDI, SIGMOD* | Times (`tgtermes`), thin colored hairlines, soft cell tints, edge stage rails | Benchmarks `01`–`14` |
| **2** | **`ml-illustrator-sans`** | *Nature MI, NeurIPS, ICML* (matching `assets/ImmunoStruct` & `RNAGenScape`) | Helvetica sans + CM math, crisp **black `0.85pt` outlines**, organic olive/sky/butter/lilac fills, **wide outlined block-arrows** | `15_alphafold3_illustrator_sans`, `19_deepseek_v4_illustrator`, `20_deepseek_v41_ced_illustrator` |
| **3** | **`monograph-pure-ink`** | *STOC, FOCS, POPL, TAOCP, Edward Tufte* | Palatino (`mathpazo`) + italics & small-caps, **95% pure black ink + hatching + 1 vermilion accent**, dimension ticks | `16_tcp_bbr_monograph_ink` |
| **4** | **`minimal-gray-spotlight`** | *SOSP, ICLR, Stanford/CMU* (Ipe / OmniGraffle / Keynote) | Clean sans, **80% restrained grayscale** + **1 single royal-blue spotlight** on the core mechanism | `17_diffusion_minimal_spotlight` |
| **5** | **`control-vlsi-schematic`** | *IEEE TAC, ISSCC, ISCA, Signal Processing* | Pure black EE/Control schematic ink: quadrant `+`/`−` summing junctions, $z^{-1}$ clock latches, bus slashes `/ n` | `18_kalman_control_schematic` |

---

## Showcase Gallery — Pure-White Human-Researcher Styles (Styles 2–5)

### Style 2 (`ml-illustrator-sans`) — AlphaFold 3, DeepSeek-V4 & DeepSeek-V4.1-Flash (Nature MI / Illustrator DNA)
<img src="benchmarks/15_alphafold3_illustrator_sans/output/diagram.png" width="900" alt="AlphaFold 3 Illustrator Sans Style">
<img src="benchmarks/19_deepseek_v4_illustrator/output/diagram.png" width="900" alt="DeepSeek-V4 Hybrid Attention & mHC">
<img src="benchmarks/20_deepseek_v41_ced_illustrator/output/diagram.png" width="900" alt="DeepSeek-V4.1-Flash CED, CSA2 & Engram">

### Style 3 (`monograph-pure-ink`) — TCP BBR Kleinrock Point & BDP (Monograph Pure Ink)
<img src="benchmarks/16_tcp_bbr_monograph_ink/output/diagram.png" width="900" alt="TCP BBR Monograph Pure Ink Style">

### Style 4 (`minimal-gray-spotlight`) — Latent Diffusion (80% Grayscale + Royal-Blue Spotlight)
<img src="benchmarks/17_diffusion_minimal_spotlight/output/diagram.png" width="900" alt="Latent Diffusion Minimal Grayscale Spotlight">

### Style 5 (`control-vlsi-schematic`) — Discrete-Time Kalman Filter (IEEE Control / Signal Schematic)
<img src="benchmarks/18_kalman_control_schematic/output/diagram.png" width="900" alt="Kalman Filter Control Schematic">

---

## Style 1 (`ieee-tikz-serif`) — 12 Structural Archetypes (A–L) Across 6 Academic Palettes

| Archetype | Distinct Structural Topology | Palette | Verified Benchmark |
| :---: | :--- | :--- | :--- |
| **A** | Vertical Banded Spine (Portrait) | `academic-classic` | `02_raft_consensus`, `04_lsm_tree_rocksdb` |
| **B** | Horizontal Spine + Top Bus + FSM | `academic-classic` | `01_transformer_kv_vllm`, `03_tls13_handshake_record` |
| **C** | Split-Screen Contrast (Before vs. After) | `academic-classic` | `05_flashattention_contrast` |
| **D** | Multi-Party Swimlane Protocol | `academic-classic` | `06_signal_double_ratchet` |
| **E** | Radial Hub-and-Spoke Control Loop | `academic-classic` | `07_kubernetes_reconcile_hub` |
| **F** | Stratified Privilege Stack + Vertical Planes | `academic-classic` | `08_ebpf_xdp_layered_stack` |
| **G** | Dual-Track Horizon (Offline vs. Online + Text-Line Chunks) | `academic-classic` | `09_hybrid_rag_dual_track` |
| **H** | Multi-Panel Geometric + Matplotlib Hybrid (Track C) | `okabe-ito-pub` | `10_cegar_hybrid_teaser` |
| **I** | Hardware Datapath + Bypass Buses + Cycle Waterfall | `eth-zurich-swiss` | `11_ooo_riscv_datapath` |
| **J** | Concentric Defense-in-Depth Security Onion | `nature-editorial` | `12_confidential_tee_onion` |
| **K** | 2D Visual Design-Space Taxonomy Atlas | `nordic-slate` | `13_consensus_tradeoff_matrix` |
| **L** | 3D Distributed Compute Mesh + 1F1B Gantt | `warm-monograph` | `14_megatron_3d_parallelism` |

---

## Verification Command

```bash
python3 harry-researcher-figures/scripts/verify_all_benchmarks.py
```
