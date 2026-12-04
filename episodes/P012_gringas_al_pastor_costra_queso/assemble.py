#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P012_gringas_al_pastor_costra_queso
Estrategia: Recetas Populares de Alta Retención por País — MÉXICO 🇲🇽
Matriz 2x2: FORMATO 1 (Full 9:16 POV ASMR) + ESTILO B (Híbrido: Jump-Cuts Percusivos + Video .mp4)
Duración: 30.00 segundos exactos (Short Normal sincronizado quirúrgicamente)

Uso:
  python3 assemble.py [--no-bgm]
"""

import os
import shutil
import sys

# ==============================================================================
# 1. CONFIGURACIÓN DEL PROYECTO Y MATRIZ 2x2
# ==============================================================================
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_FLOW_DIR = os.path.join(PROJECT_DIR, "assets_flow")
PROJECT_SFX_DIR = os.path.join(PROJECT_DIR, "assets", "sfx")

FORMAT_MODE = "formato_1"
PRODUCTION_STYLE = "estilo_b"

PROJECT_NAME = "Gringas al Pastor Supremas con Costra de Queso, Piña Caramelizada y Salsa Verde"
TOTAL_DURATION = 30.00
DEFAULT_MEDIA_START = 0.35  # Recorte de inercia inicial para Veo 3.1

FULL_FOLEY_VOL = "0.55"

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (30.00 SEGUNDOS)
# Tupla de 9 elementos:
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    # Bloque 1: Double Hook Sensorial en Movimiento Inmediato (0.00s - 3.00s) — Cero Fotos Congeladas al Inicio
    ("S02", "full", "video", 0.000, 3.000, 0.35, "S02 · Cheese Pull Elástico 20cm y Dip en Salsa Verde", "Hook Movimiento", None),

    # Bloque 2: Prep Percusiva en Tabla (3.00s - 4.70s)
    ("S03", "full", "image", 3.000, 3.350, None, "S03 · Lomo de Cerdo Marinado en Adobo Rojo Entero", "Cerdo Entero", "knife_chop_wood.wav"),
    ("S04", "full", "image", 3.350, 3.700, None, "S04 · Tiras Finas de Cerdo al Pastor Cortadas", "Tiras Cerdo", "knife_slice.wav"),
    ("S05", "full", "image", 3.700, 4.050, None, "S05 · Rodaja Circular de Piña Fresca Miel", "Piña Entera", "knife_chop_wood.wav"),
    ("S06", "full", "image", 4.050, 4.380, None, "S06 · Piña Cortada en Triángulos Finos", "Piña Triángulos", "knife_slice.wav"),
    ("S07", "full", "image", 4.380, 4.700, None, "S07 · Cebolla Blanca Brunoise y Cilantro Fresco Picado", "Cebolla y Cilantro", "knife_chop_wood.wav"),

    # Bloque 3: Salteado y Fuego Vivo en Comal (4.70s - 10.70s)
    ("S08", "full", "video", 4.700, 7.700, 0.35, "S08 · Comal: Salteado Enérgico de Cerdo al Pastor", "Sizzle Pastor", None),
    ("S09", "full", "video", 7.700, 10.700, 0.35, "S09 · Comal: Triángulos de Piña Caramelizándose", "Caramelo Piña", None),

    # Bloque 4: La Legendaria Costra de Queso y Montaje (10.70s - 17.20s)
    ("S10", "full", "video", 10.700, 13.700, 0.35, "S10 · Comal: Formación de la Costra Dorada de Queso", "Costra Queso", None),
    ("S11", "full", "video", 13.700, 17.200, 0.35, "S11 · Montaje: Carne, Piña, Tortilla y Doblado de Gringa", "Doblado Gringa", None),

    # Bloque 5: Salseo y Cítrico ASMR en Movimiento Continuo (17.20s - 23.20s) — Sin pausas estáticas
    ("S13", "full", "video", 17.200, 20.200, 0.90, "S13 · Drizzle Cremoso en Movimiento de Salsa Verde", "Salsa Verde", None),
    ("S14", "full", "video", 20.200, 23.200, 0.35, "S14 · Exprimiendo Media Lima Fresca con Rocío Brillante", "Rocío Lima", None),

    # Bloque 6: Clímax, Corte y Mordisco Completo Sincronizado (23.20s - 30.00s)
    ("S15", "full", "video", 23.200, 26.200, 0.25, "S15 · Corte Biselado con Crujido Revelando Interior", "Corte Crunch", None),
    ("S16", "full", "video", 26.200, 30.000, 0.10, "S16 · Dip en Molcajete y Mordisco Épico Completo con Cheese Pull", "Mordisco Final", None),
]


# ==============================================================================
# 3. FUNCIONES DE DETECCIÓN Y PROVISIÓN DE SFX
# ==============================================================================
def normalize_shot_tuple(row):
    if len(row) == 7:
        code, mode, start_t, end_t, media_start, label, cue = row
        return code, mode, "video", start_t, end_t, media_start, label, cue, "knife_chop_wood.wav"
    elif len(row) == 9:
        return row
    else:
        raise ValueError(f"Formato de tupla inválido en SHOTS: {row}")


def ensure_sfx_file(sfx_name):
    if not sfx_name:
        sfx_name = "knife_chop_wood.wav"
    local_sfx = os.path.join(PROJECT_SFX_DIR, sfx_name)
    if os.path.exists(local_sfx):
        return f"assets/sfx/{sfx_name}"

    candidates = [
        os.path.join(PROJECT_DIR, "..", "P011_salchipapa_salvaje_colombiana", "assets", "sfx", sfx_name),
        os.path.join(PROJECT_DIR, "..", "..", ".agent", "skills", "cocina-audiovisual-flow", "assets", "sfx", sfx_name),
    ]
    for cand in candidates:
        if os.path.exists(cand):
            os.makedirs(PROJECT_SFX_DIR, exist_ok=True)
            shutil.copy2(cand, local_sfx)
            return f"assets/sfx/{sfx_name}"
    return None


def find_asset(code, preferred_kind="video"):
    if not os.path.exists(ASSETS_FLOW_DIR):
        return None, None
    files = sorted(os.listdir(ASSETS_FLOW_DIR))
    code_lower = code.lower()
    video_exts = (".mp4", ".mov", ".webm")
    image_exts = (".png", ".jpg", ".jpeg", ".webp")

    order = (
        [(video_exts, "video"), (image_exts, "image")]
        if preferred_kind == "video"
        else [(image_exts, "image"), (video_exts, "video")]
    )
    for exts, kind in order:
        for fname in files:
            nl = fname.lower()
            if (nl.startswith(code_lower + ".") or nl.startswith(code_lower + "_") or nl.startswith(code_lower + "-")) and os.path.splitext(nl)[1] in exts:
                return f"assets_flow/{fname}", kind
    return None, None


def prepare_master_bgm(raw_bgm_path):
    """
    Procesa la pista musical para garantizar un final suave y armónico:
    1. Recorte exacto a TOTAL_DURATION (30.00s).
    2. Fade-in de 0.3s.
    3. Fade-out broadcast (curva half-sine de 3.5s entre 26.5s y 30.0s) que desvanece
       la música hasta el silencio total (-inf dB) al segundo 30.00, evitando cortes en seco.
    4. Muesca de EQ a 2600 Hz (-3.5 dB, Q 1.2) para el foley.
    """
    import subprocess
    out_bgm = os.path.join(PROJECT_DIR, "assets", "bgm_master_30s.mp3")
    os.makedirs(os.path.dirname(out_bgm), exist_ok=True)
    full_raw = os.path.join(PROJECT_DIR, raw_bgm_path)

    fade_start = 28.60
    fade_dur = round(TOTAL_DURATION - fade_start, 2)
    cmd = [
        "ffmpeg", "-y", "-i", full_raw,
        "-t", str(TOTAL_DURATION),
        "-af", f"equalizer=f=2600:width_type=q:w=1.2:g=-3.5,afade=t=in:st=0:d=0.3,afade=t=out:st={fade_start}:d={fade_dur}:curve=hsin",
        "-c:a", "libmp3lame", "-b:a", "192k",
        out_bgm
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return "assets/bgm_master_30s.mp3"


def build_html(include_bgm=True):
    clip_blocks = []
    audio_blocks = []
    found_videos = 0
    found_images = 0

    for idx, raw_row in enumerate(SHOTS, start=1):
        code, mode, pref_kind, start_t, end_t, media_start, label, cue, sfx_file = normalize_shot_tuple(raw_row)
        dur = round(end_t - start_t, 3)
        asset_path, kind = find_asset(code, pref_kind)
        shot_id = f"shot-{code.lower()}"
        track_idx = idx
        z_idx = idx

        geo = f"position:absolute;left:0;top:0px;width:1080px;height:1920px;object-fit:cover;z-index:{z_idx}"
        ph_geo = "position:absolute;left:0;top:0px;width:1080px;height:1920px"

        # Silenciar clips esencialmente silenciosos para erradicar ruido digital de IA
        # y permitir que el fade-out de la música termine en silencio total sin cortes
        is_silent_shot = code in ("S13", "S16")
        foley_vol = "0.00" if is_silent_shot else FULL_FOLEY_VOL
        has_audio = "false" if is_silent_shot else "true"

        m_start = media_start if media_start is not None else DEFAULT_MEDIA_START

        if asset_path and kind == "video":
            found_videos += 1
            clip_blocks.append(
                f'      <video id="{shot_id}" class="clip" src="{asset_path}" data-start="{start_t}" data-duration="{dur}" data-media-start="{m_start}" data-track-index="{track_idx}" playsinline data-has-audio="{has_audio}" data-volume="{foley_vol}" style="{geo}"></video>'
            )
        elif asset_path and kind == "image":
            found_images += 1
            clip_blocks.append(
                f'      <img id="{shot_id}" class="clip" src="{asset_path}" alt="{code}" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{geo}" />'
            )
            sfx_rel = ensure_sfx_file(sfx_file)
            if sfx_rel:
                sfx_limit = {
                    "knife_chop_wood.wav": 0.30,
                    "bench_scraper.wav": 0.32,
                    "knife_slice.wav": 0.35,
                    "spice_sprinkle.wav": 0.40,
                }.get(sfx_file, 0.30)
                sfx_dur = round(min(sfx_limit, max(0.15, dur - 0.02)), 2)
                audio_blocks.append(
                    f'      <audio id="sfx-{code.lower()}" class="clip" src="{sfx_rel}" data-start="{start_t}" data-duration="{sfx_dur}" data-track-index="{50 + idx}" data-volume="{foley_vol}"></audio>'
                )
        else:
            label_clean = f"{code} ({pref_kind.upper()}) · ({start_t:.2f}s–{end_t:.2f}s) | {label}"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{ph_geo};background:#1c1917;color:#f59e0b;font-family:sans-serif;font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:50px;z-index:{z_idx}">{label_clean}</div>'
            )

    chosen_bgm = None
    if include_bgm:
        bgm_candidates = [
            "assets_flow/musica video.mp3",
            "assets_flow/musica-video.mp3",
            "assets_flow/MUSICA VIDEO.mp3",
            "assets_flow/MUSICA-VIDEO.mp3",
            "assets/music-video.mp3",
        ]
        for b in bgm_candidates:
            if os.path.exists(os.path.join(PROJECT_DIR, b)):
                chosen_bgm = b
                break

        if chosen_bgm:
            processed_bgm = prepare_master_bgm(chosen_bgm)
            audio_blocks.append(
                f'      <audio id="bgm-main" class="clip" src="{processed_bgm}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.30"></audio>'
            )

    all_clips = "\n".join(clip_blocks)
    all_audios = "\n".join(audio_blocks)

    html = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{PROJECT_NAME} ({TOTAL_DURATION}s)</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #090807; font-family: Inter, ui-sans-serif, system-ui, sans-serif; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #090807; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL_DURATION}" data-width="1080" data-height="1920">
{all_clips}
{all_audios}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
      tl.seek(0);
    </script>
  </body>
</html>
"""
    out_file = os.path.join(PROJECT_DIR, "index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"=== Ensamblaje completado para: {PROJECT_NAME} ===")
    print(f"Matriz 2x2: {FORMAT_MODE} + {PRODUCTION_STYLE} | Duración total: {TOTAL_DURATION}s")
    print(f"Assets detectados: {found_videos} videos (.mp4), {found_images} imágenes (.png/.jpg) de {len(SHOTS)} planos")
    print(f"BGM integrado: {'SÍ' if chosen_bgm else 'NO'}")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    use_bgm = "--no-bgm" not in sys.argv
    build_html(include_bgm=use_bgm)
