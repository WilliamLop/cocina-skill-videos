#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P007_triple_smash_carnivore_burger
Matriz 2x2: FORMATO 1 (Full 9:16 POV ASMR) + ESTILO B (Híbrido: Jump-Cuts Percusivos + Video .mp4)
Duración: 18.50 segundos (17 planos sincronizados quirúrgicamente al beat musical)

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

PROJECT_NAME = "Triple Smash Carnivore Burger con Salsa Relish Especial"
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
    ("S01", "full", "video", 0.000, 1.040, 0.35, "S01 · Hero Reveal de la Triple Smash Burger", "Hook 1 (Beat 1.04)", None),
    ("S02", "full", "video", 1.040, 2.870, 0.35, "S02 · Acción Táctil: Squish Press Inicial", "Hook 2 (Beat 2.87)", None),

    # Bloque 2: Preparación Percusiva de la Carne (3 Jump-Cuts)
    ("S03", "full", "image", 2.870, 3.250, None, "S03 · Paquete de Carne Molida Fresca en Tabla", "Carne Inicia", "knife_chop_wood.wav"),
    ("S04", "full", "image", 3.250, 3.700, None, "S04 · Sazonado de Sal y Pimienta en Cuenco", "Sazón", "spice_sprinkle.wav"),
    ("S05", "full", "image", 3.700, 4.180, None, "S05 · Bolas de Carne Formadas en Tabla", "Bolas Carne", "bench_scraper.wav"),

    # Bloque 3: Fuego, Smash y Costra Caramelizada (Video Veo 3.1) - Entra en DROP 4.18s
    ("S06", "full", "video", 4.180, 6.200, 0.35, "S06 · Aplastado Smash en Sartén al Fuego", "Smash Press (Drop 4.18)", None),
    ("S07", "full", "video", 6.200, 8.000, 0.30, "S07 · Vuelta de Espátula con Costra y Queso Cheddar", "Flip & Melt", None),

    # Bloque 4: Preparación de la Salsa Relish Especial (3 Jump-Cuts + 1 Video)
    ("S08", "full", "image", 8.000, 8.350, None, "S08 · Pepinillos Kosher en Tabla de Nogal", "Pepinillos", "knife_slice.wav"),
    ("S09", "full", "image", 8.350, 8.700, None, "S09 · Picado Brunoise Fino a Cuchillo", "Picado Rápido", "knife_chop_wood.wav"),
    ("S10", "full", "image", 8.700, 9.150, None, "S10 · Pepinillo y Cebolla Rallada en Cuenco", "Salsa Base", "bench_scraper.wav"),
    ("S11", "full", "video", 9.150, 10.470, 0.30, "S11 · Batido Cremoso de Salsa Relish Especial", "Batido Salsa", None),

    # Bloque 5: Ensamblaje Percusivo Rápido de la Torre Carnívora (4 Jump-Cuts sincronizados a los beats)
    ("S12", "full", "image", 10.470, 10.740, None, "S12 · Base: Patty 1 con Queso + Salsa Untada", "Patty 1 (Beat 10.47)", "knife_slice.wav"),
    ("S13", "full", "image", 10.740, 10.990, None, "S13 · Capa de Rodaja de Tomate Fresco", "Tomate (Beat 10.74)", "knife_chop_wood.wav"),
    ("S14", "full", "image", 10.990, 11.260, None, "S14 · Capa Media: Patty 2 con Queso + Salsa", "Patty 2 (Beat 10.99)", "knife_chop_wood.wav"),
    ("S15", "full", "image", 11.260, 11.520, None, "S15 · Corona: Tomate + Patty 3 con Queso Fundido", "Patty 3 Top (Beat 11.26)", "knife_chop_wood.wav"),

    # Bloque 6: Payoff Supremo y Mordida Clímax (Video Veo 3.1) - Entra en DROP 11.52s
    ("S16", "full", "video", 11.520, 14.640, 0.65, "S16 · Compresión Jugosa a Dos Manos (The Squish)", "Squish Máximo (Drop 11.52)", None),
    ("S17", "full", "video", 14.640, 18.500, 0.12, "S17 · Payoff Supremo: Cheese Pull y Vapor a Cámara", "Payoff Clímax (Hit 14.64)", None),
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

    # Cama Musical Sincronizada con Muesca de EQ Canónica (2600 Hz, -3.5 dB, Q 1.2)
    chosen_bgm = None
    if include_bgm:
        bgm_candidates = [
            "assets/music-video.mp3",
            "assets_flow/musica-video.mp3",
        ]
        for b in bgm_candidates:
            if os.path.exists(os.path.join(PROJECT_DIR, b)):
                chosen_bgm = b
                break

        if chosen_bgm:
            bgm_fx_chain = (
                "{&quot;version&quot;:1,&quot;nodes&quot;:["
                "{&quot;type&quot;:&quot;peaking&quot;,&quot;id&quot;:&quot;n1&quot;,&quot;label&quot;:&quot;Foley Transient Pocket&quot;,&quot;params&quot;:{&quot;frequency&quot;:2600,&quot;gain&quot;:-3.5,&quot;q&quot;:1.2}}"
                "]}"
            )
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
