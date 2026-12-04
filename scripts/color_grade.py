#!/usr/bin/env python3
"""
Herramienta de Etalonaje / Color Grading Cinematográfico (cocina-audiovisual-flow).

Aplica filtros de color calibrados en ffmpeg sin alterar ni los crudos de Google Flow
(`originals_raw/`) ni la nivelación de audio previa (`-c:a copy`), escribiendo los
planos gradados en `assets_flow/graded/` (o en sitio con `--in-place`).

Presets disponibles:
  - natural     : S-curve suave + saturación 1.18 + micro-nitidez (fiel, contraste vivo).
  - pixar       : S-curve marcada + saturación 1.28 (match directo con referencias).
  - pale_pop    : Negros profundos + balance neutro-fresco (mantiene tonos crudos/pálidos).
  - golden_pop  : Negros profundos + calidez dorada en medios y rojo vivo (fritura/salsas).
  - inteligente : Combina `pale_pop` en S01..S(N-1) y `golden_pop` desde `--golden-from`.

Uso:
  python3 scripts/color_grade.py --project projects/P016_papas_fritas_crujientes
  python3 scripts/color_grade.py --project projects/P016_papas_fritas_crujientes --preset pixar
"""

import argparse
import os
import re
import shutil
import subprocess
import sys


VIDEO_EXTS = {".mp4", ".mov", ".webm"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
SHOT_PATTERN = re.compile(r"^s(\d+)(?:v(\d+))?(?:[_.-]|$)", re.IGNORECASE)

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
        "label": "Neutro Fresco (Crudo/Pálido)",
        "vf": (
            "curves=all='0/0 0.18/0.14 0.50/0.49 0.85/0.87 1/1',"
            "colorbalance=rs=-0.01:gs=0.00:bs=0.02:rm=-0.01:gm=0.00:bm=0.01,"
            "eq=saturation=1.15:contrast=1.05,"
            "unsharp=5:5:0.35:5:5:0.0"
        ),
    },
    "golden_pop": {
        "label": "Dorado Comercial (Cocción/Payoff)",
        "vf": (
            "curves=all='0/0 0.16/0.12 0.50/0.48 0.85/0.88 1/1',"
            "colorbalance=rm=0.025:gm=0.01:bm=-0.03:rh=0.01:bh=-0.015,"
            "eq=saturation=1.26:contrast=1.06,"
            "unsharp=5:5:0.45:5:5:0.0"
        ),
    },
}


def check_ffmpeg():
    """Verifica que ffmpeg esté disponible en PATH."""
    path = shutil.which("ffmpeg")
    if not path:
        print("❌ Error: 'ffmpeg' no está instalado o no está en PATH.", file=sys.stderr)
        sys.exit(1)
    return path


def parse_shot_info(filename):
    """Extrae (shot_num, version) desde nombres tipo S01V3.mp4 o S08_hash.mp4."""
    stem = os.path.splitext(filename)[0]
    match = SHOT_PATTERN.match(stem)
    if not match:
        return None, 0
    shot_num = int(match.group(1))
    version = int(match.group(2)) if match.group(2) else 1
    return shot_num, version


def collect_active_clips(flow_dir, all_versions=False):
    """Lista archivos multimedia en flow_dir eligiendo la última versión por plano."""
    candidates = []
    for fname in sorted(os.listdir(flow_dir)):
        full = os.path.join(flow_dir, fname)
        if not os.path.isfile(full):
            continue
        ext = os.path.splitext(fname)[1].lower()
        if ext not in VIDEO_EXTS and ext not in IMAGE_EXTS:
            continue
        shot_num, version = parse_shot_info(fname)
        candidates.append((shot_num, version, fname, ext))

    if all_versions:
        return [(s, fname, ext) for s, _, fname, ext in candidates]

    best_by_shot = {}
    passthrough = []
    for shot_num, version, fname, ext in candidates:
        if shot_num is None:
            passthrough.append((None, fname, ext))
            continue
        prev = best_by_shot.get((shot_num, ext in VIDEO_EXTS))
        if prev is None or (version, fname) > (prev[0], prev[1]):
            best_by_shot[(shot_num, ext in VIDEO_EXTS)] = (version, fname, ext)

    selected = [(s, data[1], data[2]) for (s, _), data in sorted(best_by_shot.items())]
    selected.extend(passthrough)
    return selected


def resolve_preset(preset_arg, shot_num, golden_from):
    """Resuelve el sub-preset exacto según modo global o estado por plano."""
    if preset_arg != "inteligente":
        return preset_arg
    if shot_num is None:
        return "pixar"
    return "golden_pop" if shot_num >= golden_from else "pale_pop"


def measure_color_stats(ffmpeg_bin, file_path):
    """Mide luminancia y saturación promedio (YAVG, YLOW, SATAVG) para reporte."""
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
    """Aplica filtro de color preservando audio original sin recodificar (-c:a copy)."""
    tmp_path = f"{dst_path}.tmp{os.path.splitext(dst_path)[1]}"
    if is_video:
        cmd = [
            ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_path,
            "-vf", vf,
            "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-pix_fmt", "yuv420p",
            "-c:a", "copy",
            "-movflags", "+faststart",
            tmp_path,
        ]
    else:
        cmd = [
            ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error",
            "-i", src_path,
            "-vf", vf,
            tmp_path,
        ]
    subprocess.run(cmd, check=True)
    os.replace(tmp_path, dst_path)


def main():
    parser = argparse.ArgumentParser(
        description="Aplica etalonaje cinematográfico calibrado a clips de cocina-audiovisual-flow."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--project", "-p", help="Directorio del proyecto (ej. projects/P016_papas_fritas_crujientes)")
    group.add_argument("--dir", "-d", help="Directorio assets_flow/")

    parser.add_argument(
        "--preset",
        choices=["inteligente", "pixar", "natural", "pale_pop", "golden_pop"],
        default="inteligente",
        help="Perfil de color a aplicar (default: inteligente)",
    )
    parser.add_argument(
        "--golden-from",
        type=int,
        default=8,
        help="Número de plano SXX desde el cual activar dorado cálido en modo inteligente (default: 8 -> S08)",
    )
    parser.add_argument(
        "--in-place",
        action="store_true",
        help="Reemplaza archivos en assets_flow/ respaldando primero en assets_flow/originals_ungraded/.",
    )
    parser.add_argument("--all-versions", action="store_true", help="Procesa también versiones viejas (V1/V2).")
    parser.add_argument("--force", action="store_true", help="Reprocesa aunque ya exista en graded/.")
    parser.add_argument("--dry-run", action="store_true", help="Solo muestra plan sin escribir archivos.")
    parser.add_argument("--stats", action="store_true", help="Mide Sat/Luma antes y después de cada plano.")
    args = parser.parse_args()

    ffmpeg_bin = check_ffmpeg()
    flow_dir = os.path.join(args.project, "assets_flow") if args.project else args.dir
    if not os.path.exists(flow_dir):
        print(f"❌ Error: No existe '{flow_dir}'.", file=sys.stderr)
        sys.exit(1)

    clips = collect_active_clips(flow_dir, all_versions=args.all_versions)
    if not clips:
        print(f"⚠️  No se encontraron clips/imágenes en {flow_dir}")
        sys.exit(0)

    out_dir = flow_dir if args.in_place else os.path.join(flow_dir, "graded")
    backup_dir = os.path.join(flow_dir, "originals_ungraded")

    print("\n" + "=" * 84)
    print(f"🎨 COLOR GRADING AUTOMÁTICO | Preset: {args.preset} (dorado desde S{args.golden_from:02d})")
    print(f"   Fuente:  {flow_dir}")
    print(f"   Destino: {out_dir}" + (" [respaldando en originals_ungraded/]" if args.in_place else ""))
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
            print(f"  {shot_lbl} | {fname:<26s} -> {sub_preset:<10s} ({spec['label']})")
            continue

        if not args.in_place and os.path.exists(dst_path) and not args.force:
            print(f"  {shot_lbl} | {fname:<26s} -> ya existe en graded/ (usa --force para regenerar)")
            continue

        is_video = ext in VIDEO_EXTS
        grade_file(ffmpeg_bin, src_path, dst_path, spec["vf"], is_video)

        extra = ""
        if args.stats and is_video:
            before = measure_color_stats(ffmpeg_bin, src_path)
            after = measure_color_stats(ffmpeg_bin, dst_path)
            if before and after:
                extra = (
                    f" | Sat {before['sat']:.1f}→{after['sat']:.1f}"
                    f" · Sombras {before['ylow']:.1f}→{after['ylow']:.1f}"
                )
        print(f"  ✅ {shot_lbl} | {fname:<26s} -> {sub_preset:<10s}{extra}")

    print("\n✨ Listo. Ejecuta `python3 assemble.py` para ensamblar con los clips gradados.\n")


if __name__ == "__main__":
    main()
