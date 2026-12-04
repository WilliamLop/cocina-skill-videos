#!/usr/bin/env python3
"""
Calibración acústica (banda vocal 250–3500 Hz) y visual (hojas de contacto con
grilla 25% / 50% / 75%) para `personajes-cocina-3d`.

Reemplaza dependencias frágiles en macOS (como SFSpeechRecognizer headless que falla
por TCC) con medición espectral directa + grillas visuales sin `libfreetype`.

Uso:
  python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P017_pechuga_pollo_jugosa
  python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P018_... --out-dir /tmp/p018_cal
"""

import argparse
import json
import math
import os
import struct
import subprocess
import sys
import tempfile
import wave

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import check_tool, collect_active_clips, probe_clip, resolve_flow_dir


def _extract_mono_wav(ffmpeg_bin, video_path, wav_path, speech_band=False):
    """Extrae audio mono 16 kHz PCM (opcionalmente filtrado a banda vocal 250–3500 Hz)."""
    cmd = [ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error", "-i", video_path]
    if speech_band:
        cmd.extend(["-af", "highpass=f=250,lowpass=f=3500"])
    cmd.extend(["-ac", "1", "-ar", "16000", "-sample_fmt", "s16", wav_path])
    subprocess.run(cmd, check=True)


def _read_wav_frames(wav_path, frame_ms=20):
    """Calcula RMS (dBFS) y ZCR en ventanas consecutivas de `frame_ms`."""
    with wave.open(wav_path, "rb") as wf:
        sr = wf.getframerate()
        n_frames = wf.getnframes()
        raw = wf.readframes(n_frames)
    samples = struct.unpack(f"<{len(raw) // 2}h", raw)
    step = int(sr * frame_ms / 1000)
    frames = []
    for idx in range(0, max(1, len(samples) - step + 1), step):
        chunk = samples[idx : idx + step]
        if not chunk:
            continue
        sq = sum(s * s for s in chunk) / len(chunk)
        rms = math.sqrt(sq) / 32768.0
        db = 20.0 * math.log10(max(rms, 1e-6))
        zc = sum(
            1
            for a, b in zip(chunk[:-1], chunk[1:])
            if (a >= 0 > b) or (a < 0 <= b)
        ) / max(1, len(chunk) - 1)
        t_mid = (idx + step * 0.5) / sr
        frames.append((round(t_mid, 3), round(db, 2), round(zc, 3)))
    return frames


def analyze_clip_speech(ffmpeg_bin, video_path, wav_out_path=None):
    """Analiza energía vocal (250–3500 Hz) para proponer `media_start`, pausas y cierre."""
    with tempfile.TemporaryDirectory() as tmpdir:
        full_wav = wav_out_path or os.path.join(tmpdir, "full.wav")
        band_wav = os.path.join(tmpdir, "band.wav")
        _extract_mono_wav(ffmpeg_bin, video_path, full_wav, speech_band=False)
        _extract_mono_wav(ffmpeg_bin, video_path, band_wav, speech_band=True)
        full_frames = _read_wav_frames(full_wav, frame_ms=20)
        band_frames = _read_wav_frames(band_wav, frame_ms=20)

    if not band_frames:
        return {"speech_spans": [], "first_speech_s": 0.0, "last_speech_s": 0.0, "suggested_media_start": 0.0}

    sorted_db = sorted(db for _, db, _ in band_frames)
    noise_floor = sorted_db[max(0, int(len(sorted_db) * 0.15))]
    peak_db = sorted_db[-1]
    threshold = max(noise_floor + 10.0, peak_db - 22.0, -42.0)

    active = [db >= threshold for _, db, _ in band_frames]
    # Suaviza huecos breves de un frame (< 40 ms) dentro de palabras
    smoothed = active[:]
    for i in range(1, len(active) - 1):
        if active[i - 1] and active[i + 1]:
            smoothed[i] = True

    spans = []
    in_span = False
    start_t = 0.0
    for (t_mid, _, _), is_on in zip(band_frames, smoothed):
        if is_on and not in_span:
            in_span = True
            start_t = max(0.0, round(t_mid - 0.01, 2))
        elif not is_on and in_span:
            in_span = False
            end_t = round(t_mid - 0.01, 2)
            if end_t - start_t >= 0.06:
                spans.append([start_t, end_t])
    if in_span:
        end_t = round(band_frames[-1][0] + 0.01, 2)
        if end_t - start_t >= 0.06:
            spans.append([start_t, end_t])

    first_speech = spans[0][0] if spans else 0.0
    last_speech = spans[-1][1] if spans else 0.0
    suggested_media_start = max(0.0, round(first_speech - 0.14, 2))
    return {
        "noise_floor_db": round(noise_floor, 1),
        "peak_speech_db": round(peak_db, 1),
        "threshold_db": round(threshold, 1),
        "speech_spans": spans,
        "first_speech_s": first_speech,
        "last_speech_s": last_speech,
        "suggested_media_start": suggested_media_start,
        "frames_count": len(full_frames),
    }


def make_clip_row(ffmpeg_bin, video_path, duration, row_path):
    """Genera fila de 5 fotogramas con grilla 25% / 50% / 75% para calcular `origin`."""
    safe_dur = max(duration, 0.8)
    step = safe_dur / 5.0
    vf = (
        f"fps=1/{step:.4f},scale=270:480,"
        "drawgrid=w=iw/4:h=ih/4:t=2:c=cyan@0.55,"
        "tile=5x1:padding=4:color=black"
    )
    cmd = [
        ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error",
        "-i", video_path, "-vf", vf, "-frames:v", "1", "-q:v", "2", row_path,
    ]
    subprocess.run(cmd, check=True)


def build_contact_sheets(ffmpeg_bin, clip_entries, sheets_dir, group_size=6):
    """Agrupa las filas de clips de a 6 en hojas JPEG verticales legibles."""
    os.makedirs(sheets_dir, exist_ok=True)
    sheet_paths = []
    with tempfile.TemporaryDirectory() as tmpdir:
        row_paths = []
        for idx, (label, path, dur) in enumerate(clip_entries):
            row_path = os.path.join(tmpdir, f"row_{idx:02d}_{label}.jpg")
            make_clip_row(ffmpeg_bin, path, dur, row_path)
            row_paths.append((label, row_path))

        for start in range(0, len(row_paths), group_size):
            chunk = row_paths[start : start + group_size]
            first_lbl = chunk[0][0]
            last_lbl = chunk[-1][0]
            out_sheet = os.path.join(sheets_dir, f"sheet_{first_lbl}_{last_lbl}.jpg")
            if len(chunk) == 1:
                subprocess.run(["cp", chunk[0][1], out_sheet], check=True)
            else:
                cmd = [ffmpeg_bin, "-y", "-hide_banner", "-loglevel", "error"]
                for _, rpath in chunk:
                    cmd.extend(["-i", rpath])
                cmd.extend(["-filter_complex", f"vstack=inputs={len(chunk)}", "-q:v", "2", out_sheet])
                subprocess.run(cmd, check=True)
            sheet_paths.append(out_sheet)
    return sheet_paths


def main():
    parser = argparse.ArgumentParser(
        description="Analiza banda vocal (250–3500 Hz) y genera grillas 25/50/75% por clip."
    )
    parser.add_argument("--project", "-p", required=True, help="Directorio del proyecto (ej. projects/P017_pechuga_pollo_jugosa)")
    parser.add_argument("--out-dir", "-o", help="Directorio donde guardar WAVs, sheets y JSON (default: <project>/.calibration)")
    parser.add_argument("--raw", action="store_true", help="Analiza assets_flow/ sin priorizar assets_flow/graded/")
    parser.add_argument("--no-sheets", action="store_true", help="Omite la generación de hojas de contacto.")
    args = parser.parse_args()

    ffmpeg_bin = check_tool("ffmpeg")
    ffprobe_bin = check_tool("ffprobe")

    graded_dir = os.path.join(args.project, "assets_flow", "graded")
    use_graded = (not args.raw) and os.path.exists(graded_dir)
    flow_dir = graded_dir if use_graded else resolve_flow_dir(project=args.project)

    clips = collect_active_clips(flow_dir, video_only=True)
    if not clips:
        print(f"⚠️  No hay clips de video en {flow_dir}")
        sys.exit(0)

    out_dir = args.out_dir or os.path.join(args.project, ".calibration")
    wav_dir = os.path.join(out_dir, "wavs")
    sheets_dir = os.path.join(out_dir, "sheets")
    os.makedirs(wav_dir, exist_ok=True)

    summary = {"project": args.project, "source_dir": flow_dir, "clips": [], "sheets": []}
    sheet_inputs = []

    print("\n" + "=" * 96)
    print(f"🔬 CALIBRACIÓN ACÚSTICA Y VISUAL | Fuente: {flow_dir}")
    print("=" * 96)
    print(f"{'Plano':<6} | {'Archivo':<28} | {'Dur':<6} | {'1ª Voz':<7} | {'Ult Voz':<7} | {'media_start*':<12} | {'Ventanas vocales (s)'}")
    print("-" * 96)

    tail_warnings = []
    for shot_num, fname, _ in clips:
        lbl = f"S{shot_num:02d}" if shot_num is not None else fname[:6]
        fpath = os.path.join(flow_dir, fname)
        meta = probe_clip(ffprobe_bin, fpath)
        wav_path = os.path.join(wav_dir, f"{lbl}.wav")
        speech = analyze_clip_speech(ffmpeg_bin, fpath, wav_out_path=wav_path)
        tail_margin_s = round(max(0.0, meta["duration"] - speech["last_speech_s"]), 3)
        speech["tail_margin_s"] = tail_margin_s
        speech["needs_tail_pad"] = bool(speech["speech_spans"] and tail_margin_s < 0.08)
        if speech["needs_tail_pad"]:
            tail_warnings.append((lbl, fname, tail_margin_s))
        spans_str = ", ".join(f"{a:.2f}-{b:.2f}" for a, b in speech["speech_spans"][:4])
        if len(speech["speech_spans"]) > 4:
            spans_str += f" (+{len(speech['speech_spans']) - 4})"

        flag = " ⚠️TAIL" if speech["needs_tail_pad"] else ""
        print(
            f"{lbl:<6} | {fname:<28} | {meta['duration']:<6.2f} | "
            f"{speech['first_speech_s']:<7.2f} | {speech['last_speech_s']:<7.2f} | "
            f"{speech['suggested_media_start']:<12.2f} | {spans_str}{flag}"
        )
        summary["clips"].append({"label": lbl, "file": fname, "meta": meta, "speech": speech})
        sheet_inputs.append((lbl, fpath, meta["duration"]))

    if tail_warnings:
        print("\n⚠️  ALERTA DE COLA FINAL (< 80 ms antes del fade-out automático de HyperFrames):")
        for lbl, fname, margin in tail_warnings:
            print(f"   - {lbl} ({fname}): margen={margin*1000:.0f} ms -> añadir 150–180 ms de tpad+apad antes de renderizar (salvo loop abrupto intencional).")

    if not args.no_sheets and sheet_inputs:
        sheets = build_contact_sheets(ffmpeg_bin, sheet_inputs, sheets_dir)
        summary["sheets"] = sheets
        print("\n🖼️  Hojas de contacto (grilla 25% / 50% / 75%):")
        for sp in sheets:
            print(f"   - {sp}")

    json_path = os.path.join(out_dir, "analysis_summary.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    print(f"\n📄 Resumen guardado en: {json_path}\n")


if __name__ == "__main__":
    main()
