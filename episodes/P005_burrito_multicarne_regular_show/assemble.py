#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow).
Proyecto: P005_burrito_multicarne_regular_show
Formato: FORMATO 2 — Recreación de Caricaturas en Split-Screen
         (Un Show Más / Regular Show: Burrito Multicarne de los Jim Bros)

Geometría:
  - Ventana Cartoon Superior: 1080 x 612 px (0.00s a 22.50s)
  - Franja Divisoria: 1080 x 32 px en y = 612 px (0.00s a 22.50s)
  - Ventana Cocina Inferior: 1080 x 1276 px en y = 644 px (0.00s a 22.50s)
  - Transición SPLIT_END a Pantalla Completa: 22.50s a 29.20s (1080x1920 Fullscreen)
  - Pista de Audio Principal: assets/cartoon_audio.mp3 continua de 0.00s a 29.20s

Uso:
  python3 assemble.py
"""

import os
import sys

# ==============================================================================
# 1. CONFIGURACIÓN DEL PROYECTO
# ==============================================================================
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_FLOW_DIR = os.path.join(PROJECT_DIR, "assets_flow")

FORMAT_MODE = "formato_2"

PROJECT_NAME = "¡Recreé el Burrito Multicarne de Un Show Más!"
TOTAL_DURATION = 29.20
DEFAULT_MEDIA_START = 0.35  # Recorte de inercia para arranque ágil de Veo 3.1

# ==============================================================================
# 2. CONFIGURACIÓN DE FORMATO 2 (SPLIT-SCREEN CONTINUO HASTA EL FINAL)
# ==============================================================================
CARTOON_REL = "assets/cartoon_top.mp4"
CARTOON_AUDIO_REL = "assets/cartoon_audio.mp3"
CARTOON_DURATION = 29.200  # Split-screen completo durante todo el video
SPLIT_END = 29.200         # Sin transición a pantalla completa, split continuo

TOP_HEIGHT = 612          # Altura de la ventana animada (px)
DIVIDER_TOP = 612         # Posición Y del divisor (px)
DIVIDER_HEIGHT = 32       # Altura del divisor (px)
BOTTOM_TOP = 644          # Posición Y de la cocina (px)
BOTTOM_HEIGHT = 1276      # Altura de la ventana inferior (px)

# ==============================================================================
# 3. MAPA DE PLANOS (SHOTS) — 18 PLANOS SINCRONIZADOS AL MILISEGUNDO EXACTO
# Formato de tupla: (shot_code, mode, start_t, end_t, media_start, label, cue)
# ==============================================================================
SHOTS = [
    # (code, mode, start, end, media_start, label, cue)
    ("S01", "split",  0.000,  1.800, 0.35, "S01 · Hero Reveal del Burrito Multicarne", "Guitarra Rockera Inicial"),
    ("S02", "split",  1.800,  3.800, 0.30, "S02 · Crujido de Costra Tostada (CRUNCH)", "Remate del Jingle"),
    ("S03", "split",  3.800,  6.000, 0.35, "S03 · Mantequilla en Sartén de Hierro", "Coro: ¡Los Jim, los Burritos!"),
    ("S10", "split",  6.000,  8.800, 0.30, "S10 · Despliegue de Tortilla de Trigo Gigante", "Jimbo: ¡Somos los Jim Bros!"),
    ("S11", "split",  8.800, 11.400, 0.30, "S11 · Cama de Frijoles y Lluvia de Quesos", "Jimbo: Presentando el burrito multicarne..."),
    ("S04", "split", 11.400, 12.000, 0.35, "S04 · Arrachera de Res al Fuego Vivo", "¡¡¡RES!!! (11.4s)"),
    ("S05", "split", 12.000, 12.600, 0.30, "S05 · Tiras Gruesas de Tocino Ahumado", "¡¡¡TOCINO!!! (12.0s)"),
    ("S06", "split", 12.600, 13.200, 0.30, "S06 · Rodajas de Chorizo Parrillero Rojo", "¡¡¡CUERVO!!! (12.6s)"),
    ("S07", "split", 13.200, 13.800, 0.30, "S07 · Chicharrón Crujiente de Cerdo", "¡¡¡LAGARTO!!! (13.2s)"),
    ("S08", "split", 13.800, 14.600, 0.35, "S08 · Salteado Enérgico con Pinzas", "¡¡¡BISONTE!!! (13.8s)"),
    ("S09", "split", 14.600, 15.600, 0.35, "S09 · Pollo Marinado al Wok (Sabor Clave)", "¡¡¡CHACAL / SILLÓN / POLLO!!! (14.6s)"),
    ("S12", "split", 15.600, 17.200, 0.35, "S12 · Montaña Colosal de las 5 Carnes", "¡¡¡CRUSTÁCEO / RATA TOPO / Y CUALQUIER OTRA!!! (15.6s)"),
    ("S13", "split", 17.200, 19.400, 0.30, "S13 · Aguacate Cremoso y Cascada de Salsa", "Musculoso: ¡Aquí los tengo! (17.2s)"),
    ("S14", "split", 19.400, 21.300, 0.35, "S14 · Enrollado Firme del Burrito Gigante", "Mordecai y Rigby: ¡El mejor burrito de la vida! (19.4s)"),
    ("S15", "split", 21.300, 22.800, 0.35, "S15 · Sellado de Costra Dorada en Plancha", "¡El Primer Mordisco de Mordecai y Rigby! (21.3s)"),
    ("S16", "split", 22.800, 25.000, 0.35, "S16 · Corte Diagonal con Cheese Pull", "Devorando Salvaje (NOM NOM NOM) (22.8s)"),
    ("S17", "split", 25.000, 26.650, 0.35, "S17 · Macro Paneo por las 5 Carnes y Vapor", "Tragando y saboreando (25.0s)"),
    ("S18", "split", 26.650, 29.200, 0.35, "S18 · Hero Payoff hacia Cámara: ¡Sabe a Pollo!", 'Rigby: "Sabe a pollo." (26.65s)'),
]

# ==============================================================================
# 4. CONFIGURACIÓN DE AUDIO FOLEY SELECTIVO (Elimina zumbidos de fondo)
# ==============================================================================
ACTIVE_FOLEY_SHOTS = {"S02", "S03", "S04", "S05", "S06", "S07", "S08", "S09", "S15", "S16"}

# ==============================================================================
# 5. FUNCIONES DE APOYO
# ==============================================================================
def find_asset(code):
    """Busca en assets_flow/ archivos que comiencen por el código (ej. S01.mp4)."""
    if not os.path.exists(ASSETS_FLOW_DIR):
        return None, None
    files = sorted(os.listdir(ASSETS_FLOW_DIR))
    code_lower = code.lower()
    video_exts = (".mp4", ".mov", ".webm")
    image_exts = (".png", ".jpg", ".jpeg", ".webp")

    for fname in files:
        nl = fname.lower()
        if (nl.startswith(code_lower + ".") or nl.startswith(code_lower + "_")) and os.path.splitext(nl)[1] in video_exts:
            return f"assets_flow/{fname}", "video"
    for fname in files:
        nl = fname.lower()
        if (nl.startswith(code_lower + ".") or nl.startswith(code_lower + "_")) and os.path.splitext(nl)[1] in image_exts:
            return f"assets_flow/{fname}", "image"
    return None, None


def build_html():
    clip_blocks = []
    audio_blocks = []
    found_videos = 0
    found_images = 0

    # --------------------------------------------------------------------------
    # FORMATO 2: Split-Screen Tracks
    # --------------------------------------------------------------------------
    if FORMAT_MODE == "formato_2":
        # Track 0: Cartoon Superior (video mudo para evitar duplicidad sonora)
        clip_blocks.append(
            f'      <video id="cartoon-top" class="clip" src="{CARTOON_REL}" data-start="0" data-duration="{CARTOON_DURATION}" data-media-start="0" data-track-index="0" playsinline data-has-audio="false" style="position:absolute;left:0;top:0px;width:1080px;height:{TOP_HEIGHT}px;object-fit:cover;z-index:20"></video>'
        )
        # Track 1: Barra Divisoria Elegante
        clip_blocks.append(
            f'      <div id="split-divider" class="clip" data-start="0" data-duration="{SPLIT_END}" data-track-index="1" style="position:absolute;left:0;top:{DIVIDER_TOP}px;width:1080px;height:{DIVIDER_HEIGHT}px;background:#090807;border-top:2px solid rgba(245,158,11,0.28);border-bottom:2px solid rgba(245,158,11,0.28);z-index:19"></div>'
        )
        # Track 99: Audio Maestro Continuo de la Caricatura (0.00s a 29.20s)
        audio_blocks.append(
            f'      <audio id="cartoon-audio-master" class="clip" src="{CARTOON_AUDIO_REL}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.95"></audio>'
        )

    # --------------------------------------------------------------------------
    # Planos de Cocina Flow (S01 ... S18)
    # --------------------------------------------------------------------------
    for idx, (code, mode, start_t, end_t, media_start, label, cue) in enumerate(SHOTS, start=1):
        dur = round(end_t - start_t, 3)
        asset_path, kind = find_asset(code)
        shot_id = f"shot-{code.lower()}"
        track_idx = idx + 1  # Track 0 = cartoon, Track 1 = divider
        z_idx = idx

        # Geometría Split-Screen continua y volumen foley calibrado
        has_audio = "true" if code in ACTIVE_FOLEY_SHOTS else "false"
        geo = f"position:absolute;left:0;top:{BOTTOM_TOP}px;width:1080px;height:{BOTTOM_HEIGHT}px;object-fit:cover;z-index:{z_idx}"
        ph_geo = f"position:absolute;left:0;top:{BOTTOM_TOP}px;width:1080px;height:{BOTTOM_HEIGHT}px"
        
        if code == "S16":
            foley_vol = "0.85"  # Crunch potente para el corte del burrito
        elif has_audio == "true":
            foley_vol = "0.25"  # Mezcla sutil táctil bajo los diálogos
        else:
            foley_vol = "0.00"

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
        else:
            label_clean = f"{code} · ({start_t:.2f}s–{end_t:.2f}s) | {label}"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{ph_geo};background:#1c1917;color:#f59e0b;font-family:sans-serif;font-size:28px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:40px;z-index:{z_idx}">{label_clean}</div>'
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
    print(f"Formato: {FORMAT_MODE} | Duración total: {TOTAL_DURATION}s")
    print(f"Cartoon superior: {CARTOON_REL} ({CARTOON_DURATION}s)")
    print(f"Transición Fullscreen en: {SPLIT_END}s")
    print(f"Assets detectados: {found_videos}/{len(SHOTS)} videos (.mp4), {found_images} imágenes")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    build_html()
