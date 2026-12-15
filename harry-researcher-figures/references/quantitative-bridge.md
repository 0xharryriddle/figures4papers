# Bridging Quantitative Matplotlib Plots with TikZ Architecture Diagrams (Track C)

`figures4papers` supports two complementary publication tracks:
- **Track A (`../scientific-figure-making/`)**: Pure quantitative charts in Matplotlib (grouped bars, learning curves, heatmaps, radar plots).
- **Track B (`harry-researcher-figures/`)**: System architecture and end-to-end flow diagrams in LaTeX TikZ/PGF.
- **Track C (Hybrid Composites)**: Combining both in a single reproducible figure — e.g., an architectural teaser (Panel **a**) beside real benchmark/ablation curves (Panels **b**, **c**).

## Palette Synchronization

To keep hybrid figures visually seamless, match Matplotlib colors to `hr_tokens.tex`:

```python
HR_PALETTE = {
    "blue": "#1D4E89",        # hrBlue (Primary compute / Proposed method)
    "blue_fill": "#DCE8F7",   # hrBlueFill
    "teal": "#116A5B",        # hrTeal (Secondary engine / Variant)
    "teal_fill": "#D7EFE9",   # hrTealFill
    "amber": "#B45309",       # hrAmber (Boundary / Baseline 2)
    "amber_fill": "#FDEBD0",  # hrAmberFill
    "red": "#B91C1C",         # hrRed (Rejection / Adversarial / Ceiling)
    "green": "#15803D",       # hrGreen (Verified / Gain)
    "slate": "#334155",       # hrSlate (Neutral / Structural)
}
```

## Export & Embedding Rules
1. Export Matplotlib sub-panels as **vector PDF** (`bbox_inches="tight"`, `transparent=True`, matching serif font `"DejaVu Serif"` / `"Times New Roman"` or `usetex=True` when pairing with TikZ `tgtermes`).
2. Keep Matplotlib `figsize` proportional to its slot inside `templates/hybrid_teaser_composite.tex` so tick fonts match TikZ `7–8 pt` labels without excessive rescaling.
3. Place the exported PDF inside a TikZ `\node[inner sep=0pt] (panelB) {\includegraphics[width=6.2cm]{panel_b.pdf}};` and draw panel badges (`\textbf{a}`, `\textbf{b}`) and cross-panel callout arrows directly in TikZ.
