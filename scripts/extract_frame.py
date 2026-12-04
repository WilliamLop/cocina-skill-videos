#!/usr/bin/env python3
"""
Extractor de Fotograma Final para Continuidad L17 (Step-Anchor Chaining).
Uso:
  python3 scripts/extract_frame.py <ruta_al_video.mp4>
  o simplemente:
  python3 scripts/extract_frame.py ~/Downloads/S09.mp4

Extrae el último fotograma exacto en alta resolución (.png) para adjuntar
directamente en el botón [+] de Google Flow (Veo 3.1).
"""

import os
import subprocess
import sys


def extract_last_frame(video_path, output_path=None):
    if not os.path.exists(video_path):
        print(f"Error: El archivo no existe: {video_path}")
        sys.exit(1)

    if not output_path:
        base, _ = os.path.splitext(video_path)
        output_path = f"{base}_final_frame.png"

    # Comando ffmpeg para sacar el último fotograma limpio
    cmd = [
        "ffmpeg",
        "-y",
        "-sseof",
        "-0.1",
        "-i",
        video_path,
        "-frames:v",
        "1",
        "-q:v",
        "2",
        output_path,
    ]

    try:
        subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=True)
        print(f"Fotograma final extraído con éxito:")
        print(f"   -> {output_path}")
        print("Ya puedes arrastrar esta imagen al botón [+] de Google Flow.")
    except Exception as e:
        print(f"Error al extraer fotograma con ffmpeg: {e}")
        sys.exit(1)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python3 scripts/extract_frame.py <video.mp4>")
        sys.exit(1)
    extract_last_frame(sys.argv[1])
