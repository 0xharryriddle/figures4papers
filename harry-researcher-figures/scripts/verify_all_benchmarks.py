#!/usr/bin/env python3
"""Formal geometric & visual verification runner for all 20 benchmarks and 3 templates."""

from __future__ import annotations

import sys
from pathlib import Path

from compile_and_preflight import compile_and_preflight


SUITE_ROOT = Path(__file__).resolve().parent.parent
BENCHMARKS_DIR = SUITE_ROOT / "benchmarks"
TEMPLATES_DIR = SUITE_ROOT / "templates"


BENCHMARK_SPECS = [
    ("01_transformer_kv_vllm", "diagram.tex", 7.0, "B: Horizontal Spine + Bus + FSM", "ML / LLM Serving"),
    ("02_raft_consensus", "diagram.tex", 3.8, "A: Vertical Banded Spine", "Distributed Systems"),
    ("03_tls13_handshake_record", "diagram.tex", 7.0, "B: Horizontal Spine + Bus + FSM", "Crypto & Network Sec."),
    ("04_lsm_tree_rocksdb", "diagram.tex", 3.8, "A: Vertical Banded Spine", "Storage / Databases"),
    ("05_flashattention_contrast", "diagram.tex", 7.0, "C: Split-Screen Contrast", "ML Systems / GPU IO"),
    ("06_signal_double_ratchet", "diagram.tex", 6.8, "D: Multi-Party Swimlane", "Applied Cryptography"),
    ("07_kubernetes_reconcile_hub", "diagram.tex", 7.0, "E: Radial Hub & Reconcile Loops", "Cloud Orchestration"),
    ("08_ebpf_xdp_layered_stack", "diagram.tex", 7.0, "F: Stratified Privilege Stack", "OS Kernel / Networking"),
    ("09_hybrid_rag_dual_track", "diagram.tex", 7.0, "G: Dual-Track Horizon", "IR / Grounded LLM"),
    ("10_cegar_hybrid_teaser", "diagram.tex", 7.0, "H: Geometric + Matplotlib (Track C)", "Formal Verification"),
    ("11_ooo_riscv_datapath", "diagram.tex", 7.0, "I: Hardware Datapath + Waterfall", "Computer Architecture"),
    ("12_confidential_tee_onion", "diagram.tex", 7.0, "J: Concentric Security Onion", "Confidential TEE"),
    ("13_consensus_tradeoff_matrix", "diagram.tex", 7.0, "K: 2D Design-Space Taxonomy", "Distributed Survey/SoK"),
    ("14_megatron_3d_parallelism", "diagram.tex", 7.0, "L: 3D Compute Mesh + 1F1B Gantt", "Distributed LLM Train"),
    ("15_alphafold3_illustrator_sans", "diagram.tex", 7.0, "Style 2: Illustrator Clean Sans", "Structural Biology"),
    ("16_tcp_bbr_monograph_ink", "diagram.tex", 7.0, "Style 3: Monograph Pure Ink", "Networking / Congestion"),
    ("17_diffusion_minimal_spotlight", "diagram.tex", 7.0, "Style 4: Minimal Gray + Spotlight", "Generative Diffusion"),
    ("18_kalman_control_schematic", "diagram.tex", 7.0, "Style 5: Control / VLSI Schematic", "Control & Estimation"),
    ("19_deepseek_v4_illustrator", "diagram.tex", 7.0, "Style 2: DeepSeek-V4 (CSA/HCA+mHC)", "Frontier LLM / MoE"),
    ("20_deepseek_v41_ced_illustrator", "diagram.tex", 7.0, "Style 2: DeepSeek-V4.1 (CED+CSA2)", "Frontier LLM / KV Opt."),
]


def main() -> int:
    rows = []
    all_passed = True

    for folder, fname, target_w, archetype, domain in BENCHMARK_SPECS:
        tex = BENCHMARKS_DIR / folder / fname
        if not tex.exists():
            print(f"[SKIP] Missing {tex}")
            all_passed = False
            continue
        print(f"[VERIFY] {folder} ({archetype}, target={target_w} in)...")
        res = compile_and_preflight(tex, tex.parent / "output", target_width_in=target_w, dpi=300)
        passed = res.get("gates_passed", False)
        all_passed = all_passed and passed
        rows.append((folder, domain, archetype, target_w, res))

    template_results = []
    for tname, tw in [("vertical_banded_spine.tex", 3.8), ("horizontal_spine_fsm.tex", 7.0), ("hybrid_teaser_composite.tex", 7.0)]:
        tpath = TEMPLATES_DIR / tname
        if tpath.exists():
            print(f"[TEMPLATE] {tname}...")
            tres = compile_and_preflight(tpath, TEMPLATES_DIR / "output", target_width_in=tw, dpi=200)
            template_results.append((tname, tres))
            all_passed = all_passed and tres.get("compile_ok", False)

    lines = [
        "# Formal Geometric & Visual Verification Report — `harry-researcher-figures`",
        "",
        "Automated LaTeX compile, SVG vector export, 300 DPI color & grayscale rendering, **exact PDF word-bbox overlap & margin-clipping verification** (`pdftotext -bbox-layout`), print-scale legibility, and anti-slop telemetry across **20 canonical benchmarks spanning 5 authentic pure-white human-researcher styles and 12 structural archetypes (A–L)**.",
        "",
        "## 1. Full 20-Benchmark Verification Results",
        "",
        "| Benchmark | Style | Archetype / Role | Native (cm) | Est. Font | Overlaps | Clips | SVG | Status |",
        "| :--- | :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |",
    ]
    for folder, domain, archetype, tw, res in rows:
        g = res.get("geometry", {})
        s = res.get("source_audit", {})
        p = res.get("print_legibility", {})
        tg = res.get("text_geometry_audit", {})
        sz = f"{g.get('width_cm')} × {g.get('height_cm')}" if g.get("width_cm") else "ERR"
        fpt = f"{p.get('estimated_body_print_pt')} pt" if p.get("estimated_body_print_pt") else "—"
        ov = tg.get("overlap_count", "?")
        cl = tg.get("margin_clip_count", "?")
        svg_s = "PASS" if res.get("svg_ok") else "FAIL"
        st = "**PASS**" if res.get("gates_passed") else "**FAIL**"
        lines.append(
            f"| `{folder}` | `{s.get('style', 'ieee-technical')}` | {archetype} | {sz} | {fpt} | {ov} | {cl} | {svg_s} | {st} |"
        )

    lines.extend([
        "",
        "## 2. 10-Gate Formal Audit Matrix",
        "",
        "| Benchmark | Compile | 1 Pg | No Overfull | 0 Overlaps | 0 Clips | No Shadows | No Prose | Rich Prim. | Legible | Color+Gray |",
        "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |",
    ])
    for folder, _, _, _, res in rows:
        gt = res.get("gates", {})
        def yn(k: str) -> str:
            return "PASS" if gt.get(k) else "FAIL"
        lines.append(
            f"| `{folder}` | {yn('compile_clean')} | {yn('single_page')} | {yn('no_overfull_hbox')} "
            f"| {yn('zero_text_overlaps')} | {yn('zero_margin_clips')} | {yn('no_drop_shadows')} "
            f"| {yn('no_long_prose_boxes')} | {yn('rich_domain_primitives')} | {yn('body_print_legible')} "
            f"| {yn('color_and_gray_rendered')} |"
        )

    lines.extend([
        "",
        "## 3. Standalone Template Compile Verification",
        "",
        "| Template | Compile | SVG | Native Size (cm) |",
        "| :--- | :---: | :---: | :---: |",
    ])
    for tname, tres in template_results:
        g = tres.get("geometry", {})
        sz = f"{g.get('width_cm')} × {g.get('height_cm')}" if g.get("width_cm") else "ERR"
        lines.append(f"| `{tname}` | {'PASS' if tres.get('compile_ok') else 'FAIL'} | {'PASS' if tres.get('svg_ok') else 'FAIL'} | {sz} |")

    report_path = SUITE_ROOT / "VERIFICATION_REPORT.md"
    report_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nWrote verification report to {report_path}")
    print(f"OVERALL SUITE STATUS: {'PASS' if all_passed else 'FAIL'}")
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
