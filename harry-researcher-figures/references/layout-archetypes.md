# Layout Archetypes & Print-Scale Engineering (8 Distinct Visual Forms)

Do **not** default every paper to a linear flowchart! Choose the structural topology in **Stage 3** that mirrors the paper's true conceptual geometry.

| # | Archetype | Spatial Topology | Best Suited For | Verified Benchmark |
| :-: | :--- | :--- | :--- | :--- |
| **A** | **Vertical Banded Spine** | Top-to-bottom linear flow + dual left trust/stage rails | Single-column (`3.5–3.8 in`) consensus, storage, or proof pipelines | `02_raft_consensus`, `04_lsm_tree_rocksdb` |
| **B** | **Horizontal Spine + Bus + FSM** | Left-to-right flow + top global bus + bottom synchronized FSM | Two-column (`7.0 in`) serving engines & cryptographic pipelines | `01_transformer_kv_vllm`, `03_tls13_handshake_record` |
| **C** | **Split-Screen Contrast (Before vs. After)** | Mirrored Left (bottleneck/baseline) vs. Right (ours/breakthrough) + central delta spine | Figure 1 motivation/teaser showing *why* standard methods fail vs. our fix | `05_flashattention_contrast` |
| **D** | **Multi-Party Swimlane Sequence** | Vertical actor lifelines × downward time × embedded local math/crypto + RTT brackets | Cryptographic protocols, BFT consensus, multi-agent / client-server security | `06_signal_double_ratchet` |
| **E** | **Radial Hub-and-Spoke Control Loop** | Central state hub + concentric API/auth ring + radiating Observe→Diff→Actuate loops | Cloud orchestrators, event-driven control planes, multi-agent coordinators | `07_kubernetes_reconcile_hub` |
| **F** | **Stratified Privilege Stack + Vertical Planes** | Horizontal OS/HW abstraction layers pierced by vertical control/data/memory shafts | OS kernels, compilers, hardware/GPU stacks, eBPF, virtualization, TEEs | `08_ebpf_xdp_layered_stack` |
| **G** | **Dual-Track Horizon (Offline vs. Online)** | Two opposing/asymmetric pipelines separated by a central shared artifact/index horizon | Training vs. inference, RAG indexing vs. serving, offline synthesis vs. runtime | `09_hybrid_rag_dual_track` |
| **H** | **Multi-Panel Geometric + Empirical Hybrid (Track C)** | Asymmetric magazine grid (`a`, `b`, `c`) combining 2D geometric state-space TikZ with real embedded Matplotlib vector PDFs | Nature/NeurIPS/POPL/CAV Figure 1 teasers combining formal theory + benchmarks | `10_cegar_hybrid_teaser` |
| **I** | **Hardware Datapath + Bypass Buses + Cycle Waterfall** | Clocked stages with vertical pipeline latches, arching CDB/flush buses, circular ROB ring + 2D cycle-by-cycle timing grid | CPUs, GPUs, NPUs, systolic arrays, FPGA accelerators, microarchitecture | `11_ooo_riscv_datapath` |
| **J** | **Concentric Defense-in-Depth Security Onion** | Nested privilege/trust rings pierced by radial attacks stopped on exact rings + outward remote attestation & TLS provisioning | TEEs (TDX/SEV-SNP/SGX), sandboxes, microkernels, zero-trust perimeters | `12_confidential_tee_onion` |
| **K** | **2D Visual Design-Space Taxonomy / Survey Matrix** | 2D coordinate plane with formal impossibility/Pareto regions, embedded protocol topology glyphs + PACELC decision sidecar | Survey / SoK papers, trade-off atlases, comparative field overviews | `13_consensus_tradeoff_matrix` |
| **L** | **3D Distributed Compute Mesh + 1F1B Gantt Schedule** | Weight-shard & inter-node cluster topology (TP/PP/DP) paired with an interleaved micro-batch execution schedule & bubble waste | Distributed ML training, MapReduce/Spark DAGs, HPC scheduling | `14_megatron_3d_parallelism` |

---

## Academic Color Palettes (`primitives/hr_palettes.tex`)

Switch palettes with a single line after `\input{hr_tokens.tex}`: `\hrUsePalette{<name>}`:
- `academic-classic` (Default — IEEE S&P / CCS / USENIX)
- `nature-editorial` (Nature / Nature MI / Science / Cell)
- `okabe-ito-pub` (Colorblind-universal Okabe-Ito tuned for white paper)
- `nordic-slate` (NeurIPS / ICML / ICLR minimalist)
- `eth-zurich-swiss` (Systems / Hardware / Architecture)
- `warm-monograph` (Theory / Formal Methods / Distributed Training)

---

## Sizing & Print-Scale Legibility Formula

When a diagram with native width $W_{\mathrm{native}}$ (in inches) is placed into a paper slot of width $W_{\mathrm{target}}$ (in inches), every native font size $f_{\mathrm{native}}$ scales to:

$$f_{\mathrm{print}} = f_{\mathrm{native}} \times \frac{W_{\mathrm{target}}}{W_{\mathrm{native}}}$$

- **Single-column portrait (`3.5–3.8 in`):** Design at `10.0–11.0 cm` wide (`scale ≈ 0.90–0.96`).
- **Two-column landscape (`6.8–7.2 in`):** Design at `20.0–22.0 cm` wide (`scale ≈ 0.81–0.88`), aspect ratio `1.8:1` to `2.5:1`.
- **Square / Radial / Multi-panel (`5.5–7.0 in`):** Design at `18.0–21.0 cm` wide × `11.0–13.5 cm` tall (`scale ≈ 0.85–0.95`).
- **Target floor:** $f_{\mathrm{print}} \ge 6.5\text{ pt}$ for body/math labels (`\footnotesize` = 8 pt native in `hr_tokens.tex`).
- `scripts/compile_and_preflight.py` verifies `scale_factor` and `estimated_body_print_pt` automatically from the compiled PDF's MediaBox.

