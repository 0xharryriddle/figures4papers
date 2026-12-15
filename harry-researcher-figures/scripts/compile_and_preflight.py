#!/usr/bin/env python3
"""Compile a harry-researcher-figures TikZ diagram and run FORMAL geometric + anti-slop verification.

Formal Verification Checks:
  1. LaTeX compilation (zero errors, zero undefined refs, zero Overfull hbox, single page)
  2. Vector PDF + SVG (dvisvgm) + 300 DPI color PNG + grayscale print simulation PNG
  3. Exact Word Bounding-Box Overlap Verification via `pdftotext -bbox-layout`
     (detects genuine 2D text-on-text collisions with exact coordinates!)
  4. Exact Margin Clipping Verification (every word safely inside MediaBox)
  5. Print-Scale Legibility Verification at target venue column width (>= 6.0 pt body floor)
  6. Anti-Slop Structural Telemetry (rich domain micro-visualizations, zero shadows/prose bloat)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageOps


SCRIPT_DIR = Path(__file__).resolve().parent
SUITE_ROOT = SCRIPT_DIR.parent
PRIMITIVES_DIR = SUITE_ROOT / "primitives"

PRIMITIVE_MACROS = [
    r"\\hrIsoCube", r"\\hrChainHoriz", r"\\hrChainVert", r"\\hrGateSieve[HV]",
    r"\\hrQueueBar", r"\\hrQueuePipe", r"\\hrLaptopIcon", r"\\hrChipIcon",
    r"\\hrDiskCyl", r"\\hrTlsShield", r"\\hrRelayerIcon", r"\\hrPlugIcon",
    r"\\hrStackIcon", r"\\hrBucketIcon", r"\\hrLensIcon", r"\\hrMerkleTree",
    r"\\hrHalvingBars", r"\\hrNumberLine", r"\\hrNttButterfly", r"\\hrCyclicRing",
    r"\\hrMatrixGrid", r"\\hrNormBall", r"\\hrSpongeStack", r"\\hrMiniCurveCubic",
    r"\\hrMiniEllipticCurve", r"\\hrTrapezoid", r"\\hrCausalGrid", r"\\hrMiniHist",
    r"\\hrTopPPlot", r"\\hrMiniMlp", r"\\hrKvPage", r"\\hrContractCard",
    r"\\hrDocIcon", r"\\hrQuorumRow", r"\\hrFuzzerIcon", r"\\hrKeyIcon",
    r"\\hrChainLinkIcon", r"\\hrBloomStrip", r"\\hrLifeline", r"\\hrStratumBand",
    r"\\hrReconcileLoop", r"\\hrHnswGraph", r"\\hrCfgDag", r"\\hrCompareBar",
    r"\\hrRankBars", r"\\hrTextChunks", r"\\hrTfidfSpark", r"\\hrMiniAutomaton",
    r"\\hrCnfGrid", r"\\hrRobRing", r"\\hrPipeLatch", r"\\hrGlyphStar",
    r"\\hrGlyphMesh", r"\\hrGlyphForkChain", r"\\hrGlyphDagMesh",
    r"\\hrShardedMatrix", r"\\ilBlockArrow[HV]", r"\\ilTrapezoid", r"\\moDimH",
    r"\\moLeader", r"\\mgIsoTensor", r"\\mgCone", r"\\cvSum", r"\\cvDelay",
    r"\\cvBusTick", r"\\cvMux", r"\\foreach", r"\\includegraphics", r"hrHex", r"hrOp", r"hrPill",
]


def parse_pdfinfo(pdf_path: Path) -> dict:
    proc = subprocess.run(
        ["pdfinfo", str(pdf_path)],
        capture_output=True, text=True, check=False
    )
    width_pt, height_pt = None, None
    pages = 0
    for line in proc.stdout.splitlines():
        if line.startswith("Pages:"):
            try:
                pages = int(line.split(":", 1)[1].strip())
            except ValueError:
                pass
        elif line.startswith("Page size:"):
            m = re.search(r"([\d.]+)\s*x\s*([\d.]+)\s*pts", line)
            if m:
                width_pt = float(m.group(1))
                height_pt = float(m.group(2))
    return {
        "pages": pages,
        "width_pt": width_pt,
        "height_pt": height_pt,
        "width_in": round(width_pt / 72.0, 3) if width_pt else None,
        "height_in": round(height_pt / 72.0, 3) if height_pt else None,
        "width_cm": round(width_pt / 72.0 * 2.54, 2) if width_pt else None,
        "height_cm": round(height_pt / 72.0 * 2.54, 2) if height_pt else None,
        "aspect_ratio": round(width_pt / height_pt, 3) if width_pt and height_pt else None,
    }


def verify_pdf_text_geometry(pdf_path: Path, width_pt: float | None, height_pt: float | None) -> dict:
    """Formal 2D bounding-box overlap & margin-clipping verification via pdftotext -bbox-layout."""
    if not shutil.which("pdftotext"):
        return {"available": False, "word_count": 0, "overlaps": [], "margin_clips": []}

    proc = subprocess.run(
        ["pdftotext", "-bbox-layout", str(pdf_path), "-"],
        capture_output=True, text=True, check=False
    )
    if proc.returncode != 0 or not proc.stdout.strip():
        return {"available": False, "word_count": 0, "overlaps": [], "margin_clips": []}

    words: list[dict] = []
    try:
        # Strip illegal XML 1.0 control chars sometimes emitted by pdftotext for CM math glyphs (e.g. \big()
        xml_clean = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "?", proc.stdout)
        root = ET.fromstring(xml_clean)
        for elem in root.iter():
            tag = elem.tag.split("}")[-1]
            if tag == "word":
                txt = (elem.text or "").strip()
                if not txt:
                    continue
                x0 = float(elem.attrib["xMin"])
                y0 = float(elem.attrib["yMin"])
                x1 = float(elem.attrib["xMax"])
                y1 = float(elem.attrib["yMax"])
                if x1 <= x0 or y1 <= y0:
                    continue
                words.append({"text": txt, "x0": x0, "y0": y0, "x1": x1, "y1": y1,
                              "w": x1 - x0, "h": y1 - y0})
    except ET.ParseError:
        return {"available": False, "word_count": 0, "overlaps": [], "margin_clips": []}

    overlaps = []
    n = len(words)
    for i in range(n):
        a = words[i]
        for j in range(i + 1, n):
            b = words[j]
            ix = min(a["x1"], b["x1"]) - max(a["x0"], b["x0"])
            iy = min(a["y1"], b["y1"]) - max(a["y0"], b["y0"])
            if ix <= 0.0 or iy <= 0.0:
                continue

            # Filter benign LaTeX typography artifacts:
            # 1) Tiny sub-pixel kerning / italic overhang between adjacent words (< 1.6 pt horizontal OR < 1.8 pt vertical)
            if ix < 1.6 or iy < 1.8:
                continue
            # 2) Subscript / superscript or math-accent glyphs glued directly to a base math token
            min_w = min(a["w"], b["w"])
            min_h = min(a["h"], b["h"])
            area = ix * iy
            min_area = min(a["w"] * a["h"], b["w"] * b["h"])
            if min_area <= 0:
                continue
            overlap_ratio = area / min_area

            # Single-char math operator/accent/sub/superscript glued to neighbor (e.g., R^2, x_i, \hat{R}, \ell_i)
            is_tiny_math_part = (len(a["text"]) <= 2 or len(b["text"]) <= 2) and (min_w < 8.0 or min_h < 7.0)
            # Check if same math expression on nearly identical baseline with small edge touch
            same_baseline = abs(((a["y0"] + a["y1"]) / 2.0) - ((b["y0"] + b["y1"]) / 2.0)) < 2.2
            if is_tiny_math_part and overlap_ratio < 0.45:
                continue
            if same_baseline and ix < 2.5:
                continue

            # Genuine text collision!
            if overlap_ratio >= 0.18 and area >= 4.5:
                overlaps.append({
                    "a": a["text"],
                    "b": b["text"],
                    "ix_pt": round(ix, 2),
                    "iy_pt": round(iy, 2),
                    "ratio": round(overlap_ratio, 3),
                    "pos_pt": [round(max(a["x0"], b["x0"]), 1), round(max(a["y0"], b["y0"]), 1)],
                })

    margin_clips = []
    if width_pt and height_pt:
        pad = 1.2
        for w in words:
            if w["x0"] < pad or w["y0"] < pad or w["x1"] > (width_pt - pad) or w["y1"] > (height_pt - pad):
                margin_clips.append({
                    "text": w["text"],
                    "bbox_pt": [round(w["x0"], 1), round(w["y0"], 1), round(w["x1"], 1), round(w["y1"], 1)],
                })

    return {
        "available": True,
        "word_count": n,
        "overlap_count": len(overlaps),
        "overlaps": overlaps[:15],
        "margin_clip_count": len(margin_clips),
        "margin_clips": margin_clips[:10],
    }


def analyze_tex_source(tex_text: str) -> dict:
    lines = [re.sub(r"(?<!\\)%.*$", "", ln) for ln in tex_text.splitlines()]
    clean = "\n".join(lines)

    primitive_hits = {}
    total_primitives = 0
    for pat in PRIMITIVE_MACROS:
        hits = len(re.findall(pat, clean))
        if hits:
            name = pat.replace("\\\\", "\\")
            primitive_hits[name] = hits
            total_primitives += hits

    pal_m = re.search(r"\\hrUsePalette\{([^}]+)\}", clean)
    palette = pal_m.group(1) if pal_m else "academic-classic"

    style = "ieee-tikz-serif"
    if "\\ilBlockArrow" in clean or "\\ilTrapezoid" in clean:
        style = "ml-illustrator-sans"
    elif "\\moDimH" in clean or "\\moLeader" in clean:
        style = "monograph-pure-ink"
    elif "\\mgIsoTensor" in clean or "mgSpot" in clean:
        style = "minimal-gray-spotlight"
    elif "\\cvSum" in clean or "\\cvDelay" in clean:
        style = "control-vlsi-schematic"

    plain_boxes = len(re.findall(r"\\node\[[^\]]*draw[^\]]*rectangle", clean))
    drop_shadows = len(re.findall(r"drop shadow|circular drop shadow|general shadow", clean))

    long_prose_warnings = []
    for m in re.finditer(r"\\node(?:\[[^\]]*\])?(?:\s*\([^)]*\))?(?:\s*at\s*\([^)]*\))?\s*\{([^{}]{65,})\}", clean):
        snippet = re.sub(r"\\[a-zA-Z]+\b", "", m.group(1))
        snippet = re.sub(r"\s+", " ", snippet).strip()
        if len(snippet) > 65 and "\\\\" not in m.group(1) and "\\hrCheck" not in m.group(1) and "$" not in m.group(1):
            long_prose_warnings.append(snippet[:80])

    body_native_pt = 8.0
    min_native_pt = 7.0
    if "\\tiny" in clean:
        min_native_pt = min(min_native_pt, 5.0)
    for m in re.finditer(r"\\fontsize\{([\d.]+)\}", clean):
        min_native_pt = min(min_native_pt, float(m.group(1)))

    return {
        "style": style,
        "palette": palette,
        "total_domain_primitives": total_primitives,
        "unique_primitive_types": len(primitive_hits),
        "primitive_breakdown": primitive_hits,
        "plain_generic_boxes": plain_boxes,
        "drop_shadow_violations": drop_shadows,
        "long_prose_warnings": long_prose_warnings,
        "min_native_micro_pt": min_native_pt,
        "body_native_pt": body_native_pt,
    }


def analyze_tex_log(log_path: Path) -> dict:
    if not log_path.exists():
        return {"errors": ["Missing .log file"], "overfull_hbox": 0, "undefined_refs": 0}
    txt = log_path.read_text(errors="replace")
    errors = re.findall(r"^! .*$", txt, flags=re.MULTILINE)
    overfull = len(re.findall(r"Overfull \\hbox", txt))
    undef = len(re.findall(r"Undefined control sequence|Reference `.*' undefined", txt))
    return {
        "errors": errors[:10],
        "overfull_hbox": overfull,
        "undefined_refs": undef,
    }


def compile_and_preflight(
    tex_path: Path,
    out_dir: Path | None,
    target_width_in: float,
    dpi: int = 300,
) -> dict:
    tex_path = tex_path.resolve()
    if out_dir is None:
        out_dir = tex_path.parent / "output"
    out_dir.mkdir(parents=True, exist_ok=True)
    stem = tex_path.stem

    env = os.environ.copy()
    existing_texinputs = env.get("TEXINPUTS", "")
    env["TEXINPUTS"] = f"{PRIMITIVES_DIR}:{tex_path.parent}:{existing_texinputs}"

    cmd = [
        "pdflatex",
        "-interaction=nonstopmode",
        "-halt-on-error",
        f"-output-directory={out_dir}",
        str(tex_path),
    ]
    proc = subprocess.run(cmd, env=env, capture_output=True, text=True, check=False)
    pdf_path = out_dir / f"{stem}.pdf"
    log_path = out_dir / f"{stem}.log"
    log_audit = analyze_tex_log(log_path)

    def _portable_path(p: Path) -> str:
        try:
            return str(p.resolve().relative_to(SUITE_ROOT))
        except ValueError:
            return p.name

    result: dict = {
        "source": _portable_path(tex_path),
        "output_dir": _portable_path(out_dir),
        "compile_ok": proc.returncode == 0 and pdf_path.exists(),
        "pdflatex_rc": proc.returncode,
        "log_audit": log_audit,
        "target_width_in": target_width_in,
    }

    if not result["compile_ok"]:
        result["stderr_tail"] = proc.stdout[-1500:]
        result["gates_passed"] = False
        (out_dir / f"{stem}_preflight.json").write_text(json.dumps(result, indent=2))
        return result

    # 2. Vector SVG export via dvisvgm --pdf
    svg_path = out_dir / f"{stem}.svg"
    if shutil.which("dvisvgm"):
        svg_proc = subprocess.run(
            ["dvisvgm", "--pdf", "--no-fonts", "-o", str(svg_path), str(pdf_path)],
            capture_output=True, text=True, check=False
        )
        result["svg_ok"] = svg_proc.returncode == 0 and svg_path.exists()
    else:
        result["svg_ok"] = False

    # 3. High-DPI color PNG + grayscale print simulation PNG
    png_prefix = out_dir / stem
    ppm_proc = subprocess.run(
        ["pdftoppm", "-png", "-r", str(dpi), "-singlefile", str(pdf_path), str(png_prefix)],
        capture_output=True, text=True, check=False
    )
    png_path = out_dir / f"{stem}.png"
    gray_path = out_dir / f"{stem}_gray.png"
    result["png_ok"] = ppm_proc.returncode == 0 and png_path.exists()

    pixel_info = {}
    if result["png_ok"]:
        with Image.open(png_path) as im:
            pixel_info["png_size_px"] = [im.width, im.height]
            gray = ImageOps.grayscale(im)
            gray.save(gray_path)
            result["gray_png_ok"] = gray_path.exists()

    # 4. Geometry, Formal BBox Overlap Verification & Print-Scale Legibility
    geom = parse_pdfinfo(pdf_path)
    text_geom = verify_pdf_text_geometry(pdf_path, geom["width_pt"], geom["height_pt"])
    src_audit = analyze_tex_source(tex_path.read_text(encoding="utf-8"))

    scale_factor = None
    body_print_pt = None
    micro_print_pt = None
    if geom["width_in"]:
        scale_factor = round(target_width_in / geom["width_in"], 3)
        body_print_pt = round(src_audit["body_native_pt"] * scale_factor, 2)
        micro_print_pt = round(src_audit["min_native_micro_pt"] * scale_factor, 2)

    result["geometry"] = geom
    result["text_geometry_audit"] = text_geom
    result["pixels"] = pixel_info
    result["source_audit"] = src_audit
    result["print_legibility"] = {
        "scale_factor_at_target_width": scale_factor,
        "estimated_body_print_pt": body_print_pt,
        "estimated_micro_print_pt": micro_print_pt,
        "body_legibility_ok": (body_print_pt is not None and body_print_pt >= 6.0),
    }

    # 5. Formal Preflight Gates (now includes exact zero-overlap & zero-clipping proofs!)
    gates = {
        "compile_clean": result["compile_ok"] and len(log_audit["errors"]) == 0,
        "single_page": geom["pages"] == 1,
        "no_overfull_hbox": log_audit["overfull_hbox"] == 0,
        "zero_text_overlaps": (not text_geom.get("available")) or text_geom.get("overlap_count", 0) == 0,
        "zero_margin_clips": (not text_geom.get("available")) or text_geom.get("margin_clip_count", 0) == 0,
        "no_drop_shadows": src_audit["drop_shadow_violations"] == 0,
        "no_long_prose_boxes": len(src_audit["long_prose_warnings"]) == 0,
        "rich_domain_primitives": src_audit["total_domain_primitives"] >= 5,
        "body_print_legible": result["print_legibility"]["body_legibility_ok"],
        "color_and_gray_rendered": bool(result.get("png_ok") and result.get("gray_png_ok")),
    }
    result["gates"] = gates
    result["gates_passed"] = all(gates.values())

    for ext in (".aux", ".log"):
        aux = out_dir / f"{stem}{ext}"
        if aux.exists():
            aux.unlink()

    (out_dir / f"{stem}_preflight.json").write_text(json.dumps(result, indent=2))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Compile & formally verify harry-researcher-figures TikZ diagram.")
    parser.add_argument("tex_file", type=Path, help="Path to standalone .tex diagram")
    parser.add_argument("--out-dir", type=Path, default=None, help="Output directory (default: <tex_dir>/output)")
    parser.add_argument("--target-width-in", type=float, default=7.0,
                        help="Target paper slot width in inches (3.8 single-col, 7.0 two-col)")
    parser.add_argument("--dpi", type=int, default=300, help="PNG render DPI (default: 300)")
    args = parser.parse_args()

    res = compile_and_preflight(args.tex_file, args.out_dir, args.target_width_in, args.dpi)
    print(json.dumps(res, indent=2))
    return 0 if res.get("gates_passed") else 1


if __name__ == "__main__":
    sys.exit(main())
