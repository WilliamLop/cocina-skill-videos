#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P011_salchipapa_salvaje_colombiana
Estrategia: Recetas Populares de Alta Retención por País — COLOMBIA 🇨🇴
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

# Selector de Formato: 'formato_1' (Full 9:16 POV ASMR)
FORMAT_MODE = "formato_1"
# Selector de Estilo: 'estilo_b' (Híbrido: Imágenes Consecutivas + Video)
PRODUCTION_STYLE = "estilo_b"

PROJECT_NAME = "Salchipapa Salvaje Colombiana con Queso Gratinado y Salsa Tártara"
TOTAL_DURATION = 30.00
DEFAULT_MEDIA_START = 0.35  # Recorte de inercia inicial para Veo 3.1

# Volúmenes canónicos Formato 1 POV ASMR
FULL_FOLEY_VOL = "1.00"

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (30.00 SEGUNDOS)
# Tupla de 9 elementos:
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    # Bloque 1: Hook Sensorial en Movimiento Inmediato (0.00s - 3.00s) — Cero Fotos Congeladas al Inicio
    ("S02", "full", "video", 0.000, 3.000, 0.35, "S02 · Acción Táctil: Cheese Pull Gigante con Tenedor", "Hook Inicial en Movimiento", None),

    # Bloque 2: Preparación y Fritura de Papas Rústicas (3.00s - 6.80s)
    ("S03", "full", "image", 3.000, 3.320, None, "S03 · Papa Pastusa Entera en Tabla de Nogal", "Papa Inicia", "knife_slice.wav"),
    ("S04", "full", "image", 3.320, 3.640, None, "S04 · Corte Transversal Revelando Textura Fresca", "Corte Mitad", "knife_slice.wav"),
    ("S05", "full", "image", 3.640, 3.960, None, "S05 · Bastones Gruesos Apilados en Tabla", "Bastones Listos", "knife_chop_wood.wav"),
    ("S06", "full", "video", 3.960, 6.800, 0.35, "S06 · Fritura Dorada y Crujiente en Aceite Hirviendo", "Fritura Papas", None),

    # Bloque 3: Salchichas, Tocineta y Maíz Callejero (6.80s - 12.80s)
    ("S07", "full", "image", 6.800, 7.120, None, "S07 · Salchichas Ahumadas Enteras en Tabla", "Salchichas Enteras", "knife_slice.wav"),
    ("S08", "full", "image", 7.120, 7.440, None, "S08 · Rodajas Diagonales con Extremos en Cruz", "Picado Salchichas", "knife_chop_wood.wav"),
    ("S09", "full", "video", 7.440, 10.200, 0.35, "S09 · Sartén: Salteado Chisporroteante de Tocineta y Salchichas", "Sartén Sizzle", None),
    ("S10", "full", "video", 10.200, 12.800, 0.30, "S10 · Adición de Maíz Dulce Salteando con Humo", "Maíz Salteado", None),

    # Bloque 4: Montaje Monumental en Cuenco (12.80s - 16.00s)
    ("S11", "full", "image", 12.800, 13.150, None, "S11 · Base de Papas Fritas Crujientes en Cuenco", "Base Papas", "bench_scraper.wav"),
    ("S12", "full", "video", 13.150, 16.000, 0.35, "S12 · Cascada de Salchichas, Tocineta y Maíz sobre Papas", "Volcado Carnes", None),

    # Bloque 5: Gratinado y Salsas Colombianas (16.00s - 25.50s)
    ("S13", "full", "video", 16.000, 19.200, 0.35, "S13 · Queso Rallado + Cascada Fundida", "Queso Fundido", None),
    ("S14", "full", "video", 19.200, 22.200, 0.35, "S14 · Vertido Espeso en Zig-zag de Salsa Tártara con Cilantro", "Salsa Tártara", None),
    ("S15", "full", "image", 22.200, 22.600, None, "S15 · Lluvia Crujiente de Ripio de Papa Fosforito", "Ripio Crunch", "spice_sprinkle.wav"),
    ("S16", "full", "video", 22.600, 25.500, 0.35, "S16 · Cilantro Fresco Picado y Toque de Salsa de Piña/Rosada", "Toque Final", None),

    # Bloque 6: Clímax y Payoff Sensorial Definitivo (25.50s - 30.00s)
    ("S17", "full", "video", 25.500, 30.000, 0.20, "S17 · Bocado Maestro: Cheese Pull de 20cm con Humo y Crunch", "Payoff Supremo", None),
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

        # Silenciar clips que no tienen foley culinario real (S14, S17) para evitar zumbidos de IA
        is_silent_shot = code in ("S14", "S17")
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
            "assets_flow/musica video.mp3",
            "assets_flow/MUSICA-VIDEO.mp3",
            "assets_flow/MUSICA VIDEO.mp3",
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
                f'      <audio id="bgm-main" class="clip" src="{chosen_bgm}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.30" data-fade-in="0.30" data-fade-out="1.50" data-fx-chain="{bgm_fx_chain}"></audio>'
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
