#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P015_nashville_hot_fried_chicken_sandwich
Estrategia: Recetas Populares de Alta Retención por País — ESTADOS UNIDOS 🇺🇸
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

PROJECT_NAME = "Nashville Hot Fried Chicken Sandwich XXL con Mantequilla Picante y Coleslaw"
TOTAL_DURATION = 30.00
DEFAULT_MEDIA_START = 0.35  # Recorte de inercia inicial para Veo 3.1

FULL_FOLEY_VOL = "0.55"

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (30.00 SEGUNDOS)
# Tupla de 9 elementos:
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    # Bloque 1: Double Hook Sensorial en Movimiento Inmediato (0.00s - 3.00s) — Cero Fotos Congeladas
    ("S01", "full", "video", 0.000, 3.000, 0.35, "S01 · Double Hook Nashville Hot Dip: Pollo Frito Colosal sumergiéndose en Aceite Rojo", "Hot Dip", None),

    # Bloque 2: Prep Percusiva en Tabla (Jump-Cuts Estilo B) (3.00s - 4.40s)
    ("S02", "full", "image", 3.000, 3.350, None, "S02 · Filete de Pechuga de Pollo Fresca en Tabla", "Pollo Entero", "knife_chop_wood.wav"),
    ("S03", "full", "image", 3.350, 3.700, None, "S03 · Pollo Marinado en Buttermilk con Especias", "Marinado Buttermilk", "knife_slice.wav"),
    ("S04", "full", "image", 3.700, 4.050, None, "S04 · Pollo Dragado en Harina con Costra Rugosa Shaggy", "Harina Rugosa", "spice_sprinkle.wav"),
    ("S05", "full", "image", 4.050, 4.400, None, "S05 · Repollo Morado, Verde y Zanahoria para Coleslaw", "Corte Coleslaw", "bench_scraper.wav"),

    # Bloque 3: Fritura Crujiente y Fuego (4.40s - 10.80s)
    ("S06", "full", "video", 4.400, 7.600, 0.35, "S06 · Aceite Hirviendo a 175°C: Entrada del Pollo y Burbujeo Violento", "Fritura Inicio", None),
    ("S07", "full", "video", 7.600, 10.800, 0.35, "S07 · Fritura Profunda: Volteo de la Costra Hiper-Crocante", "Volteo Dorado", None),

    # Bloque 4: Glaseado Picante y Baño Rojo Rubí (10.80s - 17.10s) — Calibrado para eliminar congelamiento en 13.8s
    ("S08", "full", "video", 10.800, 13.700, 0.05, "S08 · Hot Glaze: Vertido de Aceite Hirviendo sobre Cayena y Especias", "Mezcla Glaze", None),
    ("S09", "full", "video", 13.700, 17.100, 0.25, "S09 · Baño Completo del Pollo en Salsa Picante Roja Brillante", "Bano Rojo", None),

    # Bloque 5: Tostado de Pan y Montaje Monumental (17.10s - 23.80s)
    ("S10", "full", "video", 17.100, 20.400, 0.25, "S10 · Brioche Tostado con Mantequilla + Cama de Coleslaw y Pepinillos", "Pan y Slaw", None),
    ("S11", "full", "video", 20.400, 23.800, 0.20, "S11 · Montaje Monumental: Caída del Pollo Rojo y Salsa Comeback", "Montaje Final", None),

    # Bloque 6: Corte Estruendoso y Payoff Clímax (23.80s - 30.00s) — Calibrado para corte limpio y salida fluida de la salsa con drop cremoso
    ("S12", "full", "video", 23.800, 26.700, 0.05, "S12 · Corte con Cuchillo de Chef: Crujido Estruendoso a la Mitad", "Corte Crunch", None),
    ("S13", "full", "video", 26.700, 30.000, 0.50, "S13 · Payoff Clímax: Apertura Transversal y Salida Fluida de la Salsa", "Payoff Dip", None),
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
        os.path.join(PROJECT_DIR, "..", "P014_lomo_saltado_chifero_wok_hei", "assets", "sfx", sfx_name),
        os.path.join(PROJECT_DIR, "..", "P013_milanesa_napolitana_monumental", "assets", "sfx", sfx_name),
        os.path.join(PROJECT_DIR, "..", "P012_gringas_al_pastor_costra_queso", "assets", "sfx", sfx_name),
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
    Procesa la pista musical para garantizar presencia continua y sincronizada:
    1. Recorte exacto a TOTAL_DURATION (30.00s) desde el inicio (0.0s).
    2. Micro fade-in de 0.2s.
    3. Micro fade-out anti-click en los últimos 200ms (29.80s a 30.00s) para que la música suene viva hasta el final.
    4. Muesca de EQ a 2600 Hz (-3.5 dB, Q 1.2) para el foley.
    """
    import subprocess
    out_bgm = os.path.join(PROJECT_DIR, "assets", "bgm_master_30s.mp3")
    os.makedirs(os.path.dirname(out_bgm), exist_ok=True)
    full_raw = os.path.join(PROJECT_DIR, raw_bgm_path)

    fade_start = 29.80
    fade_dur = round(TOTAL_DURATION - fade_start, 2)
    cmd = [
        "ffmpeg", "-y",
        "-t", str(TOTAL_DURATION),
        "-i", full_raw,
        "-af", f"equalizer=f=2600:width_type=q:w=1.2:g=-3.5,afade=t=in:st=0:d=0.2,afade=t=out:st={fade_start}:d={fade_dur}:curve=hsin",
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

        is_silent_shot = code in ("S13",)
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
            "assets/bgm_master_30s.mp3",
        ]
        for b in bgm_candidates:
            if os.path.exists(os.path.join(PROJECT_DIR, b)):
                chosen_bgm = b
                break

        if chosen_bgm:
            if chosen_bgm == "assets/bgm_master_30s.mp3":
                processed_bgm = "assets/bgm_master_30s.mp3"
            else:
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
