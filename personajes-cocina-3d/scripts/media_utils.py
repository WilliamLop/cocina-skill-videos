#!/usr/bin/env python3
"""
Utilidades compartidas de descubrimiento, inspección (ffprobe) y resolución de planos
para la skill `personajes-cocina-3d`.
"""

import os
import re
import shutil
import subprocess
import sys

VIDEO_EXTS = {".mp4", ".mov", ".webm"}
IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
SHOT_PATTERN = re.compile(r"^s(\d+)(?:vid)?(?:v(\d+))?(?:[_.-]|$)", re.IGNORECASE)


def check_tool(tool_name):
    """Verifica que una herramienta CLI obligatoria exista en PATH."""
    path = shutil.which(tool_name)
    if not path:
        print(
            f"❌ Error: La herramienta obligatoria '{tool_name}' no está instalada o no está en PATH.",
            file=sys.stderr,
        )
        sys.exit(1)
    return path


def resolve_flow_dir(project=None, direct_dir=None):
    """Resuelve y valida la ruta a assets_flow/ desde --project o --dir."""
    flow_dir = os.path.join(project, "assets_flow") if project else direct_dir
    if not flow_dir or not os.path.exists(flow_dir):
        print(f"❌ Error: La carpeta de assets '{flow_dir}' no existe.", file=sys.stderr)
        sys.exit(1)
    return flow_dir


def parse_shot_info(filename):
    """Extrae (shot_num, version) desde nombres como S01V3.mp4 o s08_3f0cb4a6_1080p.mp4."""
    stem = os.path.splitext(filename)[0]
    match = SHOT_PATTERN.match(stem)
    if not match:
        return None, 0
    shot_num = int(match.group(1))
    version = int(match.group(2)) if match.group(2) else 1
    return shot_num, version


def collect_active_clips(flow_dir, all_versions=False, video_only=False):
    """Lista los archivos multimedia activos eligiendo la mayor versión por plano."""
    candidates = []
    for fname in sorted(os.listdir(flow_dir)):
        full = os.path.join(flow_dir, fname)
        if not os.path.isfile(full):
            continue
        ext = os.path.splitext(fname)[1].lower()
        if video_only and ext not in VIDEO_EXTS:
            continue
        if not video_only and ext not in VIDEO_EXTS and ext not in IMAGE_EXTS:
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
        key = (shot_num, ext in VIDEO_EXTS)
        prev = best_by_shot.get(key)
        if prev is None or (version, fname) > (prev[0], prev[1]):
            best_by_shot[key] = (version, fname, ext)

    selected = [(s, data[1], data[2]) for (s, _), data in sorted(best_by_shot.items())]
    selected.extend(passthrough)
    return selected


def _match_in_dir(search_dir, rel_prefix, code_lower, pattern):
    """Devuelve el asset de mayor versión coincidente con `code_lower` en `search_dir`."""
    if not os.path.exists(search_dir):
        return None, None
    files = os.listdir(search_dir)
    for exts, kind in ((VIDEO_EXTS, "video"), (IMAGE_EXTS, "image")):
        matches = []
        for fname in files:
            nl = fname.lower()
            stem, ext = os.path.splitext(nl)
            if ext not in exts:
                continue
            m = pattern.match(stem)
            if m:
                ver = int(m.group(1)) if m.group(1) else 1
                matches.append((ver, fname))
        if matches:
            matches.sort(key=lambda item: (item[0], item[1]), reverse=True)
            return f"{rel_prefix}/{matches[0][1]}", kind
    return None, None


def _resolve_base_shot_code(code_lower):
    """Extrae el código base `sXX` desde sub-cortes como `s04a` o `s04_1`."""
    m = re.match(r"^(s\d+)(?:[a-z]|_\d+)$", code_lower)
    return m.group(1) if m else None


def find_asset(project_dir, code, use_color_grade=True):
    """Busca SXX*.mp4 (o sub-cortes S04a -> S04), priorizando assets_flow/graded/."""
    code_lower = code.lower()
    candidates = [code_lower]
    base_code = _resolve_base_shot_code(code_lower)
    if base_code and base_code not in candidates:
        candidates.append(base_code)

    flow_dir = os.path.join(project_dir, "assets_flow")
    graded_dir = os.path.join(flow_dir, "graded")
    for cand in candidates:
        pattern = re.compile(rf"^{re.escape(cand)}(?:vid)?(?:v(\d+))?(?:[_.-]|$)")
        if use_color_grade:
            graded_hit = _match_in_dir(graded_dir, "assets_flow/graded", cand, pattern)
            if graded_hit[0]:
                return graded_hit
        raw_hit = _match_in_dir(flow_dir, "assets_flow", cand, pattern)
        if raw_hit[0]:
            return raw_hit
    return None, None


def probe_clip(ffprobe_bin, file_path):
    """Extrae metadatos de video y audio (resolución, fps, duración, sample_rate, canales)."""
    v_cmd = [
        ffprobe_bin, "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=width,height,r_frame_rate",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path,
    ]
    a_cmd = [
        ffprobe_bin, "-v", "error", "-select_streams", "a:0",
        "-show_entries", "stream=sample_rate,channels",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path,
    ]
    try:
        v_out = subprocess.check_output(v_cmd, stderr=subprocess.STDOUT, text=True).strip().splitlines()
        w = int(v_out[0]) if len(v_out) > 0 and v_out[0].isdigit() else 0
        h = int(v_out[1]) if len(v_out) > 1 and v_out[1].isdigit() else 0
        fps_str = v_out[2] if len(v_out) > 2 else "0/0"
        dur = float(v_out[3]) if len(v_out) > 3 else 0.0
        if "/" in fps_str:
            num, den = fps_str.split("/")
            fps = float(num) / float(den) if float(den) != 0 else 0.0
        else:
            fps = float(fps_str)

        a_out = subprocess.check_output(a_cmd, stderr=subprocess.STDOUT, text=True).strip().splitlines()
        sr = int(a_out[0]) if len(a_out) > 0 and a_out[0].isdigit() else 0
        ch = int(a_out[1]) if len(a_out) > 1 and a_out[1].isdigit() else 0
        return {
            "width": w,
            "height": h,
            "fps": round(fps, 2),
            "duration": round(dur, 3),
            "sample_rate": sr,
            "channels": ch,
        }
    except Exception as exc:
        return {"width": 0, "height": 0, "fps": 0.0, "duration": 0.0, "sample_rate": 0, "channels": 0, "error": str(exc)}
