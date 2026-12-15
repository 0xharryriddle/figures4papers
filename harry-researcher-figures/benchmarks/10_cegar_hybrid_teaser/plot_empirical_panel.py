#!/usr/bin/env python3
"""Generate the real Matplotlib empirical scaling plot (Panel c) for Benchmark 10 (CEGAR).

Demonstrates Track C (Hybrid Composite): Matplotlib vector PDF matched 1:1 to
harry-researcher-figures/primitives/hr_tokens.tex palette & serif typography.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


OUT_PDF = Path(__file__).resolve().parent / "panel_c_scaling.pdf"

# Exact hr_tokens.tex semantic palette
HR_BLUE = "#1D4E89"
HR_TEAL = "#116A5B"
HR_TEAL_FILL = "#D7EFE9"
HR_AMBER = "#B45309"
HR_RED = "#B91C1C"
HR_SLATE = "#334155"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman", "serif"],
    "font.size": 8.0,
    "axes.linewidth": 0.75,
    "axes.edgecolor": HR_SLATE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.major.width": 0.65,
    "ytick.major.width": 0.65,
    "legend.frameon": False,
    "pdf.fonttype": 42,
})

depth = np.array([10, 20, 40, 80, 120, 160, 200])

# Synthetic but physically realistic verification scaling (median runtime in seconds)
t_bmc = np.array([0.18, 0.65, 3.8, 28.0, 95.0, 120.0, 120.0])  # exponential -> timeout at 120s
t_naive = np.array([0.22, 0.55, 1.9, 8.2, 22.0, 48.0, 86.0])
t_cegar = np.array([0.14, 0.24, 0.42, 0.78, 1.25, 1.85, 2.55])
t_cegar_lo = t_cegar * 0.76
t_cegar_hi = t_cegar * 1.28

fig, ax = plt.subplots(figsize=(3.15, 2.55))

# Timeout ceiling line
ax.axhline(120.0, color=HR_RED, linestyle="--", linewidth=0.75, alpha=0.85)
ax.text(12, 138.0, "timeout (120 s)", color=HR_RED, fontsize=6.8, va="bottom")

ax.plot(depth, t_bmc, color=HR_RED, marker="s", markersize=3.2, linewidth=1.3, label="Bounded MC")
ax.plot(depth, t_naive, color=HR_AMBER, linestyle="--", marker="^", markersize=3.2, linewidth=1.2, label="Naive Abs.")
ax.fill_between(depth, t_cegar_lo, t_cegar_hi, color=HR_TEAL_FILL, alpha=0.85)
ax.plot(depth, t_cegar, color=HR_TEAL, marker="o", markersize=3.6, linewidth=1.6, label="CEGAR + Interp.")

ax.set_yscale("log")
ax.set_ylim(0.08, 320)
ax.set_xlim(5, 210)
ax.set_xlabel("System depth $k$ (transitions)", fontsize=7.8, color=HR_SLATE)
ax.set_ylabel("Solve time (s, log)", fontsize=7.8, color=HR_SLATE)
ax.tick_params(labelsize=7.0, colors=HR_SLATE)
ax.grid(axis="y", color="#E2E8F0", linewidth=0.45, linestyle=":")
ax.legend(loc="lower right", fontsize=6.6, handlelength=1.8, labelspacing=0.3)

fig.tight_layout(pad=0.35)
fig.savefig(OUT_PDF, format="pdf", bbox_inches="tight", transparent=True)
plt.close(fig)
print(f"Wrote {OUT_PDF}")
