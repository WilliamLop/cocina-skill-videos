#!/usr/bin/env python3
"""
Etalonaje cinematográfico adaptativo por estado (`personajes-cocina-3d`).

Aplica contraste/color sin tocar `originals_raw/` ni recodificar audio (`-c:a copy`),
escribiendo en `assets_flow/graded/`. Por defecto usa `--preset inteligente`:
`pale_pop` en planos de desastre/crudo (`S01..S(golden_from-1)`) y `golden_pop`
desde el plano de cocción dorada (`--golden-from`, default `8`).

Uso:
  python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P018_... --preset inteligente --stats
"""

import argparse
import os
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import VIDEO_EXTS, check_tool, collect_active_clips, resolve_flow_dir

PRESET_FILTERS = {
    "natural": {
        "label": "Natural Vivo",
        "vf": (
            "curves=all='0/0 0.18/0.14 0.50/0.49 0.85/0.87 1/1',"
            "eq=saturation=1.18:contrast=1.04,"
            "unsharp=5:5:0.35:5:5:0.0"
        ),
    },
    "pixar": {
        "label": "Pixar Match",
        "vf": (
            "curves=all='0/0 0.16/0.12 0.50/0.48 0.85/0.88 1/1',"
            "eq=saturation=1.28:contrast=1.06,"
            "unsharp=5:5:0.40:5:5:0.0"
        ),
    },
    "pale_pop": {
        "label": "Neutro Fresco (Estado A/B)",
        "vf": (
            "curves=all='0/0 0.18/0.14 0.50/0.49 0.85/0.87 1/1',"
            "colorbalance=rs=-0.01:gs=0.00:bs=0.02:rm=-0.01:gm=0.00:bm=0.01,"
            "eq=saturation=1.15:contrast=1.05,"
            "unsharp=5:5:0.35:5:5:0.0"
        ),
    },
    "golden_pop": {
        "label": "Dorado Comercial (Estado C Salado)",
        "vf": (
            "curves=all='0/0 0.16/0.12 0.50/0.48 0.85/0.88 1/1',"
            "colorbalance=rm=0.025:gm=0.01:bm=-0.03:rh=0.01:bh=-0.015,"
            "eq=saturation=1.26:contrast=1.06,"
            "unsharp=5:5:0.45:5:5:0.0"
        ),
    },
    "berry_pop": {
        "label": "Frutal / Postre Brillante (Estado C Dulce)",
        "vf": (
            "curves=all='0/0 0.16/0.13 0.50/0.49 0.85/0.90 1/1',"
            "colorbalance=rm=0.02:gm=-0.01:bm=0.005:rh=0.005:gh=0.00:bh=0.01,"
            "eq=saturation=1.24:contrast=1.06,"
            "unsharp=5:5:0.42:5:5:0.0"
        ),
    },
}


def resolve_preset(preset_arg, shot_num, golden_from):
    """Determina el perfil por plano según --preset y --golden-from."""
    if preset_arg == "inteligente":
        if shot_num is None:
            return "pixar"
        return "golden_pop" if shot_num >= golden_from else "pale_pop"
    if preset_arg == "inteligente_dulce":
        if shot_num is None:
            return "pixar"
        return "berry_pop" if shot_num >= golden_from else "pale_pop"
    return preset_arg


def measure_color_stats(ffmpeg_bin, file_path):
    """Mide YAVG, YLOW y SATAVG para auditar la curva de color aplicada."""
    cmd = [
        ffmpeg_bin, "-hide_banner", "-i", file_path,
        "-vf", "fps=1,signalstats,metadata=mode=print:file=-",
        "-f", "null", "/dev/null" if os.name != "nt" else "NUL",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True)
    yavg, ylow, satavg = [], [], []
    for line in res.stdout.splitlines():
        if "YAVG=" in line:
            yavg.append(float(line.split("YAVG=")[1]))
        elif "YLOW=" in line:
            ylow.append(float(line.split("YLOW=")[1]))
        elif "SATAVG=" in line:
            satavg.append(float(line.split("SATAVG=")[1]))
    if not satavg:
        return None
    return {
        "yavg": sum(yavg) / len(yavg),
        "ylow": sum(ylow) / len(ylow),
        "sat": sum(satavg) / len(satavg),
    }


def grade_file(ffmpeg_bin, src_path, dst_path, vf, is_video):
    """Renderiza gradación conservando audio original (`-c:a copy`)."""
    tmp_path = f"{dst_path}.tmp{os.path.splitext(dst_path)[1]}"
    if is_video:
        cmd = [
            ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_path, "-vf", vf,
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "copy", "-movflags", "+faststart", tmp_path,
        ]
    else:
        cmd = [ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error", "-i", src_path, "-vf", vf, tmp_path]
    subprocess.run(cmd, check=True)
    os.replace(tmp_path, dst_path)


def main():
    parser = argparse.ArgumentParser(description="Etalonaje adaptativo por estados para personajes-cocina-3d.")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--project", "-p", help="Directorio del proyecto (ej. projects/P018_...)")
    group.add_argument("--dir", "-d", help="Directorio assets_flow/")

    parser.add_argument(
        "--preset",
        choices=["inteligente", "inteligente_dulce", "pixar", "natural", "pale_pop", "golden_pop", "berry_pop"],
        default="inteligente",
        help="Perfil de color (default: inteligente; usar inteligente_dulce para postres/frutas)",
    )
    parser.add_argument(
        "--golden-from", type=int, default=8,
        help="Plano SXX desde el que inicia Estado C (golden_pop o berry_pop; default: 8 -> S08)",
    )
    parser.add_argument("--in-place", action="store_true", help="Reemplaza en assets_flow/ respaldando primero.")
    parser.add_argument("--all-versions", action="store_true", help="Incluye versiones viejas (V1/V2).")
    parser.add_argument("--force", action="store_true", help="Regenera aunque ya exista en graded/.")
    parser.add_argument("--dry-run", action="store_true", help="Muestra plan sin modificar archivos.")
    parser.add_argument("--stats", action="store_true", help="Muestra estadísticas Sat/Sombras antes y después.")
    args = parser.parse_args()

    ffmpeg_bin = check_tool("ffmpeg")
    flow_dir = resolve_flow_dir(args.project, args.dir)
    clips = collect_active_clips(flow_dir, all_versions=args.all_versions)
    if not clips:
        print(f"⚠️  No se encontraron clips/imágenes en {flow_dir}")
        sys.exit(0)

    out_dir = flow_dir if args.in_place else os.path.join(flow_dir, "graded")
    backup_dir = os.path.join(flow_dir, "originals_ungraded")

    c_label = "berry_pop" if args.preset == "inteligente_dulce" else "golden_pop"
    print("\n" + "=" * 84)
    print(f"🎨 COLOR GRADING (personajes-cocina-3d) | Preset: {args.preset} ({c_label} desde S{args.golden_from:02d})")
    print(f"   Fuente:  {flow_dir}")
    print(f"   Destino: {out_dir}")
    print("=" * 84)

    if not args.dry_run:
        os.makedirs(out_dir, exist_ok=True)
        if args.in_place:
            os.makedirs(backup_dir, exist_ok=True)

    for shot_num, fname, ext in clips:
        sub_preset = resolve_preset(args.preset, shot_num, args.golden_from)
        spec = PRESET_FILTERS[sub_preset]
        curr_path = os.path.join(flow_dir, fname)

        if args.in_place:
            backup_path = os.path.join(backup_dir, fname)
            if not args.dry_run and not os.path.exists(backup_path):
                shutil.copy2(curr_path, backup_path)
            src_path = backup_path if os.path.exists(backup_path) else curr_path
            dst_path = curr_path
        else:
            src_path = curr_path
            dst_path = os.path.join(out_dir, fname)

        shot_lbl = f"S{shot_num:02d}" if shot_num is not None else "---"
        if args.dry_run:
            print(f"  {shot_lbl} | {fname:<28s} -> {sub_preset:<10s} ({spec['label']})")
            continue

        if not args.in_place and os.path.exists(dst_path) and not args.force:
            print(f"  {shot_lbl} | {fname:<28s} -> ya existe en graded/ (usa --force para regenerar)")
            continue

        is_video = ext in VIDEO_EXTS
        grade_file(ffmpeg_bin, src_path, dst_path, spec["vf"], is_video)

        extra = ""
        if args.stats and is_video:
            before = measure_color_stats(ffmpeg_bin, src_path)
            after = measure_color_stats(ffmpeg_bin, dst_path)
            if before and after:
                extra = f" | Sat {before['sat']:.1f}→{after['sat']:.1f} · Sombras {before['ylow']:.1f}→{after['ylow']:.1f}"
        print(f"  ✅ {shot_lbl} | {fname:<28s} -> {sub_preset:<10s}{extra}")

    print("\n✨ Listo. Ejecuta `analyze_episode.py` o `assemble.py` para calibrar y montar.\n")


if __name__ == "__main__":
    main()
