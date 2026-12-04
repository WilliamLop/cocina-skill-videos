#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P013_milanesa_napolitana_monumental
Estrategia: Recetas Populares de Alta Retención por País — ARGENTINA 🇦🇷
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

PROJECT_NAME = "Milanesa Napolitana Monumental XXL al Queso Fundente con Papas a Caballo"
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
    ("S01", "full", "video", 0.000, 3.000, 0.35, "S01 · Double Hook Sensorial: Corte Crujiente, Cheese Pull y Yema Líquida", "Hook Movimiento", None),

    # Bloque 2: Prep Percusiva en Tabla (Jump-Cuts Estilo B) (3.00s - 4.40s)
    ("S02", "full", "image", 3.000, 3.350, None, "S02 · Bife de Carne Crudo Entero en Tabla", "Bife Crudo", "knife_chop_wood.wav"),
    ("S03", "full", "image", 3.350, 3.700, None, "S03 · Martillado con Mazo Ablandador XXL", "Mazo Aplanado", "knife_chop_wood.wav"),
    ("S04", "full", "image", 3.700, 4.050, None, "S04 · Baño de Huevo con Provenzal Fresca", "Huevo Provenzal", "knife_slice.wav"),
    ("S05", "full", "image", 4.050, 4.400, None, "S05 · Apanado Crocante en Pan Rallado y Panko", "Pan Rallado", "bench_scraper.wav"),

    # Bloque 3: Fritura Crujiente en Aceite Caliente (4.40s - 10.80s)
    ("S06", "full", "video", 4.400, 7.600, 0.35, "S06 · Sartén: Entrada de la Milanesa XXL al Aceite Caliente", "Fritura Entrada", None),
    ("S07", "full", "video", 7.600, 10.800, 0.35, "S07 · Sartén: Vuelta con Pinzas y Dorado Ámbar Crocante", "Vuelta Dorada", None),

    # Bloque 4: La Transformación Napolitana y Sopleteado (10.80s - 20.30s)
    ("S08", "full", "video", 10.800, 13.900, 0.35, "S08 · Fuente: Cucharón de Salsa Pomodoro en Espiral", "Salsa Pomodoro", None),
    ("S09", "full", "video", 13.900, 17.100, 0.35, "S09 · Fuente: Jamón Cocido y Manto de Mozzarella Rallada", "Jamón y Queso", None),
    ("S10", "full", "video", 17.100, 20.300, 0.35, "S10 · Soplete de Cocina Gratinando Mozzarella a Fuego Vivo", "Soplete Gratinado", None),

    # Bloque 5: Guarnición Papas a Caballo & Huevo Frito (20.30s - 26.90s)
    ("S11", "full", "video", 20.300, 23.600, 0.30, "S11 · Cascada de Papas Fritas Bastón Crocantes al Costado", "Papas Bastón", None),
    ("S12", "full", "video", 23.600, 26.900, 0.25, "S12 · Huevo Frito a Caballo con Yema Líquida Reventando", "Yema Reventando", None),

    # Bloque 6: Payoff Clímax y Bocado Monumental (26.90s - 30.00s)
    # Calibración: media_start=0.80 omite la repetición del tenedor en la yema e inicia directo en el corte y cheese-pull de 25cm
    ("S13", "full", "video", 26.900, 30.000, 0.80, "S13 · Payoff Clímax: Corte y Bocado Monumental con Cheese Pull de 25cm", "Bocado Clímax", None),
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
        os.path.join(PROJECT_DIR, "..", "P012_gringas_al_pastor_costra_queso", "assets", "sfx", sfx_name),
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

    fade_start = 28.50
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
