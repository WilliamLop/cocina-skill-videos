#!/usr/bin/env python3
"""
Extractor de fotogramas para continuidad L17 (último cuadro) o auditoría de portadas (--at).

Uso:
  python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py S08.mp4
  python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py render_final.mp4 --at 00:38.6 --out portada_S10.jpg
"""

import argparse
import os
import subprocess
import sys


def extract_frame(video_path, at_ts=None, output_path=None):
    """Extrae el último fotograma o el instante indicado en `--at`."""
    if not os.path.exists(video_path):
        print(f"❌ Error: El archivo no existe: {video_path}", file=sys.stderr)
        sys.exit(1)

    if not output_path:
        base, _ = os.path.splitext(video_path)
        if at_ts is not None:
            safe_ts = str(at_ts).replace(":", "_").replace(".", "_")
            output_path = f"{base}_frame_{safe_ts}.jpg"
        else:
            output_path = f"{base}_final_frame.png"

    if at_ts is not None:
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", str(at_ts), "-i", video_path,
            "-frames:v", "1", "-q:v", "2", output_path,
        ]
    else:
        cmd = [
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-sseof", "-0.1", "-i", video_path,
            "-frames:v", "1", "-q:v", "2", output_path,
        ]

    subprocess.run(cmd, check=True)
    print(f"✅ Fotograma extraído: {output_path}")
    return output_path


def main():
    parser = argparse.ArgumentParser(description="Extrae último frame (L17) o instante exacto (--at) de un video.")
    parser.add_argument("video", help="Ruta al archivo .mp4")
    parser.add_argument("--at", help="Marca de tiempo exacta (ej. 00:38.6 o 1.0). Si se omite, extrae el último frame.")
    parser.add_argument("--out", "-o", help="Ruta opcional de salida (.png o .jpg)")
    args = parser.parse_args()
    extract_frame(args.video, at_ts=args.at, output_path=args.out)


if __name__ == "__main__":
    main()
