# 5 Authentic Human-Researcher Paper Styles (`hr_styles.tex`)

> **Anti-AI-Look Rule:** Real published papers do **not** look like Canva infographics, dark-mode keynote decks, or SaaS dashboards. Every style in `harry-researcher-figures` stays strictly on **pure `#FFFFFF` paper white**, avoids decorative pastel container cards, avoids dark header pills, avoids circular pin badges, and avoids big KPI numbers.

| Style ID | Real Published Paper Lineage | Typography | Stroke & Fill Grammar | Verified Showcase |
| :--- | :--- | :--- | :--- | :--- |
| **`ieee-tikz-serif`** | *IEEE S&P, CCS, USENIX, OSDI, CRYPTO* (TikZ) | Times (`tgtermes`) + math | Thin colored outlines (`0.65pt`), pale cell tints, hairline stage rails | Benchmarks `01`–`14` |
| **`ml-illustrator-sans`** | *Nature MI, NeurIPS, ICML, ECCV* (Adobe Illustrator, matching `assets/ImmunoStruct_schematic.png` & `RNAGenScape_schematic.png`) | Helvetica sans + Computer Modern math | Crisp **black `0.85pt` outlines**, organic soft olive/sky/butter/lilac fills, **wide outlined block-arrows**, bold colored floating titles, zero background cards | `15_alphafold3_illustrator_sans`, `19_deepseek_v4_illustrator`, `20_deepseek_v41_ced_illustrator` |
| **`monograph-pure-ink`** | *STOC, FOCS, POPL, TAOCP, Edward Tufte* | Palatino (`mathpazo`) + small-caps & italics | **95% pure black ink + gray hatching + 1 single vermilion accent**, architectural dimension ticks, fine leader lines | `16_tcp_bbr_monograph_ink` |
| **`minimal-gray-spotlight`** | *SOSP, ICLR, Stanford/CMU Systems* (Ipe / OmniGraffle / Keynote) | Clean sans (`helvet`) | **80% restrained monochrome gray** (`white` / `#F3F4F6` / `#1F2937`) so **1 single royal-blue spotlight** highlights the core contribution | `17_diffusion_minimal_spotlight` |
| **`control-vlsi-schematic`** | *IEEE TAC, ISSCC, ISCA, Signal Processing* | Clean serif math (`tgtermes`) | Classic EE/Control pure black technical ink: **quadrant `+`/`−` summing junctions**, **$z^{-1}$ clock-triangle latches**, **bus slashes `/ n`**, shrinking covariance ellipses & signal waveforms | `18_kalman_control_schematic` |
