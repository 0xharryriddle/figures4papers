# Domain-Native Visual Primitive Catalog

Use this catalog during **Stage 2 (Anti-Box Substitution Gate)** to replace abstract module nouns with domain-native TikZ micro-visualizations from `primitives/`.

---

## 1. Systems, Networking & Storage (`primitives/hr_systems.tex`)

| Paper Concept | Replace Generic Box With... | Primitive / Macro |
| :--- | :--- | :--- |
| Blockchain / ledger / commit chain | Linked isometric 3D cubes (with shaded finalized/new block) | `\hrIsoCube`, `\hrChainHoriz`, `\hrChainVert` |
| Header / packet / wire bundle / struct | Partitioned horizontal byte-field strip with semantic cell fills | `\hrStructStrip` |
| Ordered validation / admission pipeline | Vertical/horizontal slotted sieve cells + semantic icon + crimson reject spur | `\hrGateSieve`, `\hrPlugIcon`, `\hrStackIcon`, `\hrBucketIcon`, `\hrLensIcon` |
| Bounded FIFO queue / ring buffer | Slotted buffer or cylindrical pipe with filled occupancy slices | `\hrQueueBar`, `\hrQueuePipe` |
| Replicated log / WAL segment | Indexed horizontal log cells with term color-coding & pointer markers | `\hrLogStrip` |
| SkipList / MemTable | Multi-level linked node tower with forward skip arrows | `\hrSkipList` |
| Overlapping key ranges (L0 SSTables) | Horizontal interval bars on a shared key-space ruler | `\hrRangeBars` |
| Leveled LSM pyramid (`L0..L3`) | Exponentially widening sorted run strips with compaction fan-in | `\hrLsmLevel` |
| Client / host / server / CPU | Minimalist laptop, rack server, or chip glyph | `\hrLaptopIcon`, `\hrChipIcon`, `\hrDiskCyl` |
| Network transport / relayer / TLS | Padlock-inside-shield (`TLS`) or radio tower (`relayer`) | `\hrTlsShield`, `\hrRelayerIcon` |
| Protocol lifecycle / request state | Rounded FSM pill (neutral, green final, crimson rejected) | `\hrFsmNode`, `\hrFsmFail` |

---

## 2. Cryptography & Mathematics (`primitives/hr_crypto_math.tex`)

| Paper Concept | Replace Generic Box With... | Primitive / Macro |
| :--- | :--- | :--- |
| Merkle tree / MPT / Cert chain | Explicit binary/trie tree with bold highlighted authentication path | `\hrMerkleTree` |
| Arithmetic circuit / GKR / Boolean DAG | Narrowing layered circular operator gates (`+`, `×`, `⊕`) | `\hrGateNode` |
| Univariate polynomial / curve / elliptic curve | Compact 2D inset axes plot (`sumcheck` cubic, EC curve, PDF) | `\hrMiniCurvePlot` |
| FRI folding / multi-round reduction | Geometrically halving horizontal bar stack (`1, 1/2, 1/4, 1/8`) | `\hrHalvingBars` |
| Centered residue / timeout window / threshold | Real number line with ticks, active dot/interval, and bound markers | `\hrNumberLine` |
| NTT / FFT / butterfly transform | Authentic Cooley-Tukey butterfly crisscross wiring | `\hrNttButterfly` |
| Cyclotomic ring $R_q$ / rotary phase | Cyclic ring of nodes (`R_q` or `RoPE` phase wheel) | `\hrCyclicRing` |
| State matrix / Keccak / commitment $A$ / attention | Structured 2D shaded cell matrix (`5×5`, sparse `A`, causal triangle) | `\hrCellMatrix` |
| Module-SIS / Module-LWE / norm bound | Dotted circle enclosing scattered short lattice/noise points | `\hrNormBall` |
| Hash sponge / SHAKE256 / QROM transcript | Stacked horizontal black/white permutation bars | `\hrSpongeStack` |
| Proof / digest / accumulator object | Crisp hexagonal badge (`π_1`, `π_2`, `acc_i`) | `hrHex` node style |
| HKDF / key schedule cascade | Stepped Extract/Expand vertical-horizontal derivation ladder | `hrOpCircle` + labeled key strips |

---

## 3. ML, LLM & Computational Biology (`primitives/hr_ml_ai.tex`)

| Paper Concept | Replace Generic Box With... | Primitive / Macro |
| :--- | :--- | :--- |
| Tokenized prompt / DNA / peptide sequence | Monospace partitioned token/residue strip (`[128000\|791\|...]`, `SILVAGKDV`) | `\hrStructStrip` (monospace) |
| Encoder / Decoder / Projection MLP | Tapered trapezoid (`Encoder` narrowing, `Decoder` expanding) | `\hrTrapezoid` |
| Causal Self-Attention / Cross-Attention | Lower-triangular shaded attention heat-grid + `Q,K,V` strips | `\hrCausalGrid` |
| PagedAttention / Virtual-to-Physical KV cache | Logical sequence table mapped via color-coded arrows to scattered physical RAM page blocks | `\hrKvPageGrid` |
| Neural network / MLP / MoE experts | Layered node-edge bipartite mesh or routed expert gates | `\hrMiniMlp` |
| Softmax / Top-$p$ / Temperature sampling | Miniature probability bar/curve distribution with dashed cutoff threshold | `\hrMiniHist` |
| Frozen vs. trainable weights | Snowflake (`frozen`) vs. flame (`trainable`) micro-badge | `\hrFrozenBadge`, `\hrTrainBadge` |

---

## 4. Security, Verification & Threats (`primitives/hr_security.tex`)

| Paper Concept | Replace Generic Box With... | Primitive / Macro |
| :--- | :--- | :--- |
| Gateway / Verifier / Contract / Policy | Folded-corner document card with green `✓` invariant checklist | `\hrContractCard` |
| Threshold committee / quorum (`k`-of-`n`) | Row of `n` human/node silhouettes: `k` filled+bold, `n-k` dashed+light (grayscale-safe!) | `\hrQuorumRow` |
| Fuzzer / Byzantine attacker | Crimson bug/beetle or adversary burst glyph | `\hrFuzzerIcon` |
| Blocked attack / rejected invariant | Dashed crimson arrow terminating in `✕` + 1–2 word attack/error label | `\hrRejectSpur` |
| Cryptographic binding / hash chain | Mini boxes linked by interlocking chain-link glyph | `\hrChainLinkIcon` |
| Bloom filter / membership test | Binary bit-array strip with `k` hash probe arrows (`1/0` cells) | `\hrBloomStrip` |
| Legacy / secret key | Minimal vector key glyph (`secp256k1`, `sk`) | `\hrKeyIcon` |
