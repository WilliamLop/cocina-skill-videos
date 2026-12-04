#!/usr/bin/env python3
"""
Auditoría, respaldo inmutable y normalización two-pass `loudnorm` (-14.5 LUFS)
para clips de Google Flow en `personajes-cocina-3d`.

Mantiene video intacto (`-c:v copy`), protege silencios digitales (< -30 dBFS)
y codifica audio a 48 kHz AAC (usando `aac_at` en macOS).

Uso:
  python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P018_...
  python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P018_... --dry-run
  python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P018_.../renders/P018_final.mp4
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import check_tool, collect_active_clips, probe_clip, resolve_flow_dir


def detect_max_volume(ffmpeg_bin, file_path):
    """Mide max_volume (dBFS) con ffmpeg volumedetect."""
    cmd = [
        ffmpeg_bin, "-hide_banner", "-nostats", "-i", file_path,
        "-af", "volumedetect", "-vn", "-sn", "-dn",
        "-f", "null", "/dev/null" if os.name != "nt" else "NUL",
    ]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    match = re.search(r"max_volume:\s*(-?[\d\.]+)\s*dB", res.stderr)
    return float(match.group(1)) if match else None


def measure_loudnorm(ffmpeg_bin, file_path, target_i, target_tp, target_lra):
    """Ejecuta Pass 1 de loudnorm y extrae el JSON medido."""
    cmd = [
        ffmpeg_bin, "-hide_banner", "-nostats", "-i", file_path,
        "-af", f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:print_format=json",
        "-vn", "-sn", "-dn", "-f", "null", "/dev/null" if os.name != "nt" else "NUL",
    ]
    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", res.stderr, re.DOTALL)
    if not matches:
        return None
    try:
        return json.loads(matches[-1])
    except json.JSONDecodeError:
        return None


def apply_two_pass_loudnorm(ffmpeg_bin, src_path, dst_path, stats, target_i, target_tp, target_lra):
    """Aplica Pass 2 linear two-pass loudnorm conservando el stream de video."""
    aac_codec = "aac_at" if sys.platform == "darwin" else "aac"
    af_filter = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:linear=true:"
        f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
        f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
        f"offset={stats['target_offset']}"
    )
    tmp_out = os.path.join(os.path.dirname(dst_path), f"_tmp_{os.path.basename(dst_path)}")
    cmd = [
        ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error",
        "-i", src_path,
        "-af", af_filter,
        "-c:v", "copy",
        "-c:a", aac_codec, "-b:a", "192k", "-ar", "48000",
        "-movflags", "+faststart",
        tmp_out,
    ]
    subprocess.run(cmd, check=True)
    os.replace(tmp_out, dst_path)


def audit_single_file(ffmpeg_bin, ffprobe_bin, file_path, target_i, target_tp, target_lra):
    """Inspecciona el audio e imagen de un archivo único (ej. render master final)."""
    if not os.path.exists(file_path):
        print(f"❌ Archivo no encontrado: {file_path}", file=sys.stderr)
        sys.exit(1)
    meta = probe_clip(ffprobe_bin, file_path)
    peak = detect_max_volume(ffmpeg_bin, file_path)
    stats = measure_loudnorm(ffmpeg_bin, file_path, target_i, target_tp, target_lra)
    print("\n" + "=" * 78)
    print(f"🎧 AUDITORÍA DE MASTER: {file_path}")
    print(f"   Video: {meta['width']}x{meta['height']} @ {meta['fps']}fps | Duración: {meta['duration']}s")
    print(f"   Audio: {meta['sample_rate']} Hz | {meta['channels']} ch | Pico volumedetect: {peak if peak is not None else 'N/A'} dB")
    if stats:
        print(
            f"   Loudnorm: input_i={stats['input_i']} LUFS | input_tp={stats['input_tp']} dBTP | "
            f"input_lra={stats['input_lra']} LU"
        )
    print("=" * 78 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="Respalda crudos y nivela clips con loudnorm two-pass (-14.5 LUFS) para personajes-cocina-3d."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--project", "-p", help="Ruta del proyecto (ej. projects/P018_...)")
    group.add_argument("--dir", "-d", help="Ruta directa a assets_flow/")
    group.add_argument("--audit-file", help="Solo audita resolución, pico y LUFS de un .mp4 (ej. render final).")

    parser.add_argument("--target-lufs", type=float, default=-14.5, help="Objetivo integrado en LUFS (default: -14.5)")
    parser.add_argument("--target-tp", type=float, default=-1.0, help="True peak máximo en dBTP (default: -1.0)")
    parser.add_argument("--target-lra", type=float, default=11.0, help="Loudness range objetivo en LU (default: 11.0)")
    parser.add_argument("--all-versions", action="store_true", help="Procesa también versiones viejas (V1/V2).")
    parser.add_argument("--dry-run", action="store_true", help="Mide sin crear respaldos ni sobrescribir clips.")
    args = parser.parse_args()

    ffmpeg_bin = check_tool("ffmpeg")
    ffprobe_bin = check_tool("ffprobe")

    if args.audit_file:
        audit_single_file(ffmpeg_bin, ffprobe_bin, args.audit_file, args.target_lufs, args.target_tp, args.target_lra)
        return

    flow_dir = resolve_flow_dir(args.project, args.dir)
    clips = collect_active_clips(flow_dir, all_versions=args.all_versions, video_only=True)
    if not clips:
        print(f"⚠️  No se encontraron clips de video en {flow_dir}")
        sys.exit(0)

    backup_dir = os.path.join(flow_dir, "originals_raw")
    print("\n" + "=" * 92)
    print(f"🔊 PREPARACIÓN DE AUDIO TWO-PASS LOUDNORM (personajes-cocina-3d)")
    print(f"   Carpeta activa: {flow_dir}")
    print(f"   Objetivo: {args.target_lufs:.1f} LUFS | TP <= {args.target_tp:.1f} dBTP | Dry-Run: {args.dry_run}")
    print("=" * 92 + "\n")

    if not args.dry_run:
        os.makedirs(backup_dir, exist_ok=True)

    rows = []
    for shot_num, fname, _ in clips:
        curr_path = os.path.join(flow_dir, fname)
        backup_path = os.path.join(backup_dir, fname)
        meta = probe_clip(ffprobe_bin, curr_path)

        if not args.dry_run:
            if not os.path.exists(backup_path):
                shutil.copy2(curr_path, backup_path)
            src_path = backup_path
        else:
            src_path = curr_path

        orig_peak = detect_max_volume(ffmpeg_bin, src_path)
        if orig_peak is None:
            rows.append((fname, f"{meta['width']}x{meta['height']}@{meta['fps']}", f"{meta['duration']:.2f}s", "SIN AUDIO", "N/A", "⚠️ Sin pista"))
            continue

        if orig_peak < -30.0:
            rows.append((fname, f"{meta['width']}x{meta['height']}@{meta['fps']}", f"{meta['duration']:.2f}s", f"{orig_peak:.1f} dB", "N/A", "🔇 Silencio preservado"))
            continue

        stats = measure_loudnorm(ffmpeg_bin, src_path, args.target_lufs, args.target_tp, args.target_lra)
        if not stats:
            rows.append((fname, f"{meta['width']}x{meta['height']}@{meta['fps']}", f"{meta['duration']:.2f}s", f"{orig_peak:.1f} dB", "Error", "❌ Error loudnorm"))
            continue

        orig_i = float(stats["input_i"])
        if args.dry_run:
            rows.append((fname, f"{meta['width']}x{meta['height']}@{meta['fps']}", f"{meta['duration']:.2f}s", f"{orig_i:.2f} LUFS", f"{args.target_lufs:.1f} LUFS (obj)", "🔍 Listo"))
            continue

        apply_two_pass_loudnorm(ffmpeg_bin, src_path, curr_path, stats, args.target_lufs, args.target_tp, args.target_lra)
        after = measure_loudnorm(ffmpeg_bin, curr_path, args.target_lufs, args.target_tp, args.target_lra)
        after_str = f"{float(after['input_i']):.2f} LUFS / {float(after['input_tp']):.2f} dBTP" if after else "OK"
        rows.append((fname, f"{meta['width']}x{meta['height']}@{meta['fps']}", f"{meta['duration']:.2f}s", f"{orig_i:.2f} LUFS", after_str, "✅ Normalizado"))

    header = f"{'Clip':<28} | {'Formato':<17} | {'Dur':<6} | {'Orig':<11} | {'Final':<23} | {'Estado'}"
    print(header)
    print("-" * len(header))
    for r in rows:
        print(f"{r[0]:<28} | {r[1]:<17} | {r[2]:<6} | {r[3]:<11} | {r[4]:<23} | {r[5]}")
    print("-" * len(header) + "\n")


if __name__ == "__main__":
    main()
