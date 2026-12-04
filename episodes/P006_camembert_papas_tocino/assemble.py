#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P006_camembert_papas_tocino
Matriz 2x2: FORMATO 1 (Full 9:16 POV ASMR) + ESTILO B (Híbrido: Jump-Cuts 0.35s + Video .mp4)
Duración: 18.50 segundos (15 planos sincronizados con los beats de la música)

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

# Selector de Formato: 'formato_1' (Full 9:16 POV ASMR)
FORMAT_MODE = "formato_1"
# Selector de Estilo: 'estilo_b' (Híbrido: Imágenes Consecutivas + Video)
PRODUCTION_STYLE = "estilo_b"

PROJECT_NAME = "Corona de Papines al Romero y Tocino con Camembert Fundente al Horno"
TOTAL_DURATION = 18.50
DEFAULT_MEDIA_START = 0.35  # Recorte de inercia inicial para Veo 3.1

# Volúmenes canónicos Formato 1 POV ASMR
FULL_FOLEY_VOL = "1.00"

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS AL RITMO MUSICAL (18.50 SEGUNDOS)
# Tupla de 9 elementos:
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    # Bloque 1: Doble Hook Sensorial (Video Veo 3.1)
    ("S01", "full", "video", 0.000, 1.040, 0.35, "S01 · Hero Reveal de la Fuente con Camembert", "Hook 1 (Beat 1.04)", None),
    ("S02", "full", "video", 1.040, 2.870, 0.30, "S02 · Acción Táctil: Dip Elástico en Queso", "Hook 2 (Beat 2.87)", None),

    # Bloque 2: Preparación Percusiva en Tabla (7 Jump-Cuts sincronizados a los beats)
    ("S03", "full", "image", 2.870, 3.140, None, "S03 · Camembert Entero con Cuchillo en Tabla", "Corte 1 (Beat 3.14)", "knife_slice.wav"),
    ("S04", "full", "image", 3.140, 3.480, None, "S04 · Rombos Tallados en la Corteza del Queso", "Corte 2", "knife_chop_wood.wav"),
    ("S05", "full", "image", 3.480, 3.820, None, "S05 · Papines Cocidos y Láminas de Tocino", "Ingredientes", "knife_chop_wood.wav"),
    ("S06", "full", "image", 3.820, 4.180, None, "S06 · Papines Enrollados con Tiras de Tocino", "Armado (Drop 4.18)", "knife_chop_wood.wav"),
    ("S07", "full", "image", 4.180, 4.520, None, "S07 · Prensado de Ajo en Mantequilla Fundida", "Aliño 1", "bench_scraper.wav"),
    ("S08", "full", "image", 4.520, 4.860, None, "S08 · Tomillo Fresco y Sal en la Mantequilla", "Aliño 2", "spice_sprinkle.wav"),
    ("S09", "full", "image", 4.860, 5.210, None, "S09 · Montaje de la Corona en Molde Rústico", "Montaje (Beat 5.21)", "knife_chop_wood.wav"),

    # Bloque 3: Barnizado, Horno y Fusión Térmica (Video Veo 3.1)
    ("S10", "full", "video", 5.210, 7.060, 0.30, "S10 · Barnizado con Mantequilla de Ajo y Hierbas", "Pincelado (Beat 7.06)", None),
    ("S11", "full", "video", 7.060, 8.600, 0.30, "S11 · Entrada de la Bandeja al Horno Caliente", "Horno Entra", None),
    ("S12", "full", "video", 8.600, 10.430, 0.35, "S12 · Fusión de Queso y Tocino Chisporroteando", "Horno Sizzle (Beat 10.43)", None),
    ("S13", "full", "video", 10.430, 12.200, 0.30, "S13 · Extracción de la Bandeja Humeante a la Mesa", "Mesa Thud", None),

    # Bloque 4: Payoff Supremo (Nuevo S14 de usuario + S15 Clímax)
    ("S14", "full", "video", 12.200, 14.600, 0.05, "S14 · Inmersión Profunda en Queso Fundido", "Dip Maestro (Beat 14.62)", None),
    ("S15", "full", "video", 14.600, 18.500, 0.08, "S15 · Bocado Humeante con Hilos de Queso hacia Cámara", "Payoff Clímax", None),
]


# ==============================================================================
# 3. FUNCIONES DE DETECCIÓN Y PROVISIÓN DE SFX
# ==============================================================================
def normalize_shot_tuple(row):
    """Permite usar tuplas de 7 elementos o de 9 elementos indistintamente."""
    if len(row) == 7:
        code, mode, start_t, end_t, media_start, label, cue = row
        return code, mode, "video", start_t, end_t, media_start, label, cue, "knife_chop_wood.wav"
    elif len(row) == 9:
        return row
    else:
        raise ValueError(f"Formato de tupla inválido en SHOTS: {row}")


def ensure_sfx_file(sfx_name):
    """Busca el archivo SFX en el proyecto o lo copia automáticamente desde la Skill."""
    if not sfx_name:
        sfx_name = "knife_chop_wood.wav"
    local_sfx = os.path.join(PROJECT_SFX_DIR, sfx_name)
    if os.path.exists(local_sfx):
        return f"assets/sfx/{sfx_name}"

    candidates = [
        os.path.join(PROJECT_DIR, "..", "..", ".agent", "skills", "cocina-audiovisual-flow", "assets", "sfx", sfx_name),
        os.path.expanduser(f"~/.gemini/config/skills/cocina-audiovisual-flow/assets/sfx/{sfx_name}"),
    ]
    for cand in candidates:
        if os.path.exists(cand):
            os.makedirs(PROJECT_SFX_DIR, exist_ok=True)
            shutil.copy2(cand, local_sfx)
            return f"assets/sfx/{sfx_name}"
    return None


def find_asset(code, preferred_kind="video"):
    """Prioriza .mp4 si preferred_kind=='video', y .png/.jpg si preferred_kind=='image'."""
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
            if (nl.startswith(code_lower + ".") or nl.startswith(code_lower + "_")) and os.path.splitext(nl)[1] in exts:
                return f"assets_flow/{fname}", kind
    return None, None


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
        foley_vol = FULL_FOLEY_VOL

        m_start = media_start if media_start is not None else DEFAULT_MEDIA_START

        if asset_path and kind == "video":
            found_videos += 1
            clip_blocks.append(
                f'      <video id="{shot_id}" class="clip" src="{asset_path}" data-start="{start_t}" data-duration="{dur}" data-media-start="{m_start}" data-track-index="{track_idx}" playsinline data-has-audio="true" data-volume="{foley_vol}" style="{geo}"></video>'
            )
        elif asset_path and kind == "image":
            found_images += 1
            clip_blocks.append(
                f'      <img id="{shot_id}" class="clip" src="{asset_path}" alt="{code}" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{geo}" />'
            )
            # En Estilo B (Jump-Cuts de imagen), inyectar automáticamente el SFX percusivo
            sfx_rel = ensure_sfx_file(sfx_file)
            if sfx_rel:
                sfx_dur = round(max(0.15, dur - 0.02), 2)
                audio_blocks.append(
                    f'      <audio id="sfx-{code.lower()}" class="clip" src="{sfx_rel}" data-start="{start_t}" data-duration="{sfx_dur}" data-track-index="{50 + idx}" data-volume="{foley_vol}"></audio>'
                )
        else:
            label_clean = f"{code} ({pref_kind.upper()}) · ({start_t:.2f}s–{end_t:.2f}s) | {label}"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{ph_geo};background:#1c1917;color:#f59e0b;font-family:sans-serif;font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:50px;z-index:{z_idx}">{label_clean}</div>'
            )

    # Cama Musical Sincronizada con Muesca de EQ Canónica (2600 Hz, -3.5 dB, Q 1.2)
    if include_bgm:
        bgm_candidates = [
            "assets/music-video.mp3",
            "assets_flow/musica-video.mp3",
        ]
        chosen_bgm = None
        for b in bgm_candidates:
            if os.path.exists(os.path.join(PROJECT_DIR, b)):
                chosen_bgm = b
                break

        if chosen_bgm:
            # Muesca paramétrica canónica para abrir espacio espectral al Foley y crujidos
            bgm_fx_chain = (
                "{&quot;version&quot;:1,&quot;nodes&quot;:["
                "{&quot;type&quot;:&quot;peaking&quot;,&quot;id&quot;:&quot;n1&quot;,&quot;label&quot;:&quot;Foley Transient Pocket&quot;,&quot;params&quot;:{&quot;frequency&quot;:2600,&quot;gain&quot;:-3.5,&quot;q&quot;:1.2}}"
                "]}"
            )
            # Volumen de cama musical suave y envolvente (0.30) para balance perfecto con Foley a 1.00 (-10 dB)
            audio_blocks.append(
                f'      <audio id="bgm-main" class="clip" src="{chosen_bgm}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.30" data-fx-chain="{bgm_fx_chain}"></audio>'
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
    print(f"BGM integrado: {'SÍ (assets/music-video.mp3)' if chosen_bgm else 'NO'}")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    use_bgm = "--no-bgm" not in sys.argv
    build_html(include_bgm=use_bgm)
