#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames — Formato 3 (Personajes Cocina 3D).
Proyecto: P019_chilaquiles_crujientes
Duración calibrada: 58.95 segundos (1080x1920, voz seca + Foley crujiente puro, cero BGM, cero cortes a negro al final).

Uso:
  python3 assemble.py             # Sin BGM (fórmula ganadora pechuga P017)
  python3 assemble.py --with-bgm  # Opcional con cama musical
  python3 assemble.py --raw       # Opcional sin etalonar
"""

import os
import re
import subprocess
import sys

# ==============================================================================
# 1. CONFIGURACIÓN DEL PROYECTO
# ==============================================================================
PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_FLOW_DIR = os.path.join(PROJECT_DIR, "assets_flow")
GRADED_FLOW_DIR = os.path.join(ASSETS_FLOW_DIR, "graded")

FORMAT_MODE = "formato_3_personaje"
PRODUCTION_STYLE = "estilo_a_modular"

PROJECT_NAME = "Chilaquiles que NUNCA se Aguadan (El Secreto de los Totopos Crujientes)"
TOTAL_DURATION = 58.95
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True

VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (58.95 SEGUNDOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - S11 recortado a 4.928s (58.95s total) para cortar en el grito exacto
#     y eliminar los 0.16s finales de pantalla negra.
#   - cam_moves en S11 ajustado a punch-ins frontales limpios sin desplazamiento Y.
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.843, 0.00, False, "50% 45%", [], "S01 · HOOK EXPLOSIVO: Totopo aguado papilla + grito"),
    ("S02",  4.843,  9.801, 0.00, True,  "68% 42%", [(0.10, 1.4, 1.04, 0, 0), (1.50, 0.08, 1.10, 0, 0)], "S02 · Error mortal: Tortilla caliente de comal"),
    ("S03",  9.801, 14.494, 0.00, False, "42% 45%", [(0.10, 1.5, 1.05, 0, 0), (2.10, 0.08, 1.11, 0, 0)], "S03 · Oreo de tortilla fría cortada en triángulos"),
    ("S04", 14.494, 19.452, 0.00, True,  "65% 45%", [(0.10, 1.6, 1.05, 0, 0), (2.30, 0.08, 1.11, 0, 0)], "S04 · Fritura ámbar a 180°C: rigidez total"),
    ("S05", 19.452, 24.352, 0.00, True,  "50% 50%", [(0.10, 3.0, 1.05, 0, 0)], "S05 · Food Porn VO: Tatemado + licuado sin agua"),
    ("S06", 24.352, 30.352, 0.00, False, "50% 45%", [(0.10, 1.6, 1.04, 0, 0), (2.00, 0.08, 1.09, 0, 0)], "S06 · Duelo con Don Tomatillo: sofrito con manteca"),
    ("S07", 30.352, 36.252, 0.00, False, "58% 48%", [(0.10, 2.5, 1.06, 0, 0)], "S07 · El baño de fuego de 20s (apagar fuego)"),
    ("S08", 36.252, 42.222, 0.00, True,  "50% 50%", [(0.10, 3.5, 1.04, 0, 0)], "S08 · Food Porn VO: Crema, cotija y cebolla morada"),
    ("S09", 42.222, 48.022, 0.00, True,  "55% 48%", [(0.10, 0.5, 1.06, 0, 0), (2.40, 0.10, 1.11, 0, 0)], "S09 · PRUEBA DE FUEGO ASMR: ¡CRACK! atronador"),
    ("S10", 48.022, 54.022, 0.00, False, "60% 44%", [(1.50, 0.10, 1.08, 0, 0)], "S10 · Falso Final + Debate: ¿verdes o rojos?"),
    ("S11", 54.022, 58.950, 0.00, False, "60% 48%", [(1.00, 0.40, 1.06, 0, 0), (2.80, 0.30, 1.11, 0, 0)], "S11 · TWIST FINAL: Ataque del huevo estrellado sin corte negro"),
]

# Subtítulos palabra por palabra calibrados con la pista de habla real (141 palabras)
CAPTIONS = [
    # S01 (0.000s - 4.843s)
    (0.060, 0.397, "aaah"),
    (0.426, 0.763, "me"),
    (0.792, 1.129, "estoy"),
    (1.158, 1.495, "deshaciendo"),
    (1.525, 1.862, "parezco"),
    (1.891, 2.228, "papilla"),
    (2.257, 2.594, "de"),
    (2.623, 2.960, "bebé"),
    (2.989, 3.326, "por"),
    (3.355, 3.692, "qué"),
    (3.722, 4.058, "me"),
    (4.088, 4.425, "ahogaste"),
    (4.454, 4.750, "así"),
    # S02 (4.843s - 9.801s)
    (5.223, 5.571, "quieres"),
    (5.602, 5.949, "chilaquiles"),
    (5.980, 6.328, "crujientes"),
    (6.358, 6.706, "el"),
    (6.737, 7.085, "error"),
    (7.115, 7.463, "mortal"),
    (7.494, 7.842, "es"),
    (7.872, 8.220, "usar"),
    (8.251, 8.599, "tortillas"),
    (8.629, 8.977, "calientes"),
    (9.008, 9.356, "del"),
    (9.386, 9.734, "comal"),
    # S03 (9.801s - 14.494s)
    (10.541, 10.817, "usa"),
    (10.841, 11.117, "tortillas"),
    (11.141, 11.417, "frías"),
    (11.441, 11.717, "de"),
    (11.741, 12.017, "ayer"),
    (12.041, 12.317, "cortadas"),
    (12.341, 12.617, "en"),
    (12.641, 12.917, "triángulos"),
    (12.941, 13.217, "y"),
    (13.241, 13.517, "déjalas"),
    (13.541, 13.817, "orear"),
    (13.841, 14.117, "media"),
    (14.141, 14.417, "hora"),
    # S04 (14.494s - 19.452s)
    (14.574, 14.947, "al"),
    (14.979, 15.352, "aceite"),
    (15.384, 15.757, "a"),
    (15.789, 16.162, "ciento"),
    (16.194, 16.567, "ochenta"),
    (16.599, 16.972, "grados"),
    (17.004, 17.377, "hasta"),
    (17.409, 17.782, "que"),
    (17.814, 18.187, "suenen"),
    (18.219, 18.592, "rígidos"),
    (18.624, 18.997, "como"),
    (19.029, 19.360, "escudo"),
    # S05 (19.452s - 24.352s)
    (19.540, 19.880, "tatemamos"),
    (19.914, 20.302, "tomatillo"),
    (20.336, 20.724, "serrano"),
    (20.757, 21.146, "ajo"),
    (21.179, 21.568, "y"),
    (21.601, 21.990, "cebolla"),
    (22.023, 22.411, "cero"),
    (22.445, 22.833, "agua"),
    (22.866, 23.255, "en"),
    (23.288, 23.677, "la"),
    (23.710, 24.099, "licuadora"),
    # S06 (24.352s - 30.352s)
    (24.392, 24.763, "ojo"),
    (24.795, 25.166, "la"),
    (25.198, 25.569, "salsa"),
    (25.601, 25.972, "se"),
    (26.004, 26.375, "sofríe"),
    (26.407, 26.778, "con"),
    (26.810, 27.181, "manteca"),
    (27.213, 27.584, "hasta"),
    (27.616, 27.987, "que"),
    (28.019, 28.390, "espese"),
    (28.422, 28.793, "salsa"),
    (28.825, 29.196, "aguada"),
    (29.228, 29.599, "es"),
    (29.631, 30.002, "crimen"),
    # S07 (30.352s - 36.252s)
    (30.532, 30.890, "apagas"),
    (30.921, 31.279, "el"),
    (31.310, 31.668, "fuego"),
    (31.699, 32.057, "y"),
    (32.088, 32.446, "solo"),
    (32.477, 32.835, "los"),
    (32.866, 33.224, "bañas"),
    (33.254, 33.613, "veinte"),
    (33.643, 34.002, "segundos"),
    (34.032, 34.391, "jamás"),
    (34.421, 34.780, "los"),
    (34.810, 35.169, "hiervas"),
    (35.199, 35.558, "como"),
    (35.588, 35.946, "sopa"),
    # S08 (36.252s - 42.222s)
    (36.340, 36.697, "hilo"),
    (36.732, 37.137, "de"),
    (37.172, 37.577, "crema"),
    (37.612, 38.017, "ácida"),
    (38.052, 38.457, "lluvia"),
    (38.492, 38.897, "de"),
    (38.932, 39.337, "queso"),
    (39.372, 39.777, "fresco"),
    (39.812, 40.217, "y"),
    (40.252, 40.657, "plumitas"),
    (40.692, 41.097, "de"),
    (41.132, 41.537, "cebolla"),
    (41.572, 41.977, "morada"),
    # S09 (42.222s - 48.022s) -> 0.0-0.9s silencio ASMR crunch puro, habla sincronizada
    (43.342, 43.722, "escuchaste"),
    (43.862, 44.052, "ese"),
    (44.082, 44.452, "crujido"),
    (44.562, 45.122, "bañado"),
    (45.202, 45.382, "en"),
    (45.422, 45.962, "salsa"),
    (46.152, 46.562, "hirviendo"),
    (46.622, 46.962, "pero"),
    (47.042, 47.262, "firme"),
    (47.282, 47.482, "como"),
    (47.502, 47.882, "roca"),
    # S10 (48.022s - 54.022s) -> sincronización exacta palabra por palabra con los 16 picos vocales
    (48.262, 48.642, "pregunta"),
    (48.702, 48.922, "seria"),
    (48.982, 49.172, "para"),
    (49.172, 49.372, "abrir"),
    (49.372, 49.582, "debate"),
    (49.662, 49.882, "hoy"),
    (50.262, 50.502, "chilaquiles"),
    (50.582, 50.782, "verdes"),
    (50.862, 51.022, "o"),
    (51.062, 51.182, "rojos"),
    (51.302, 51.442, "y"),
    (51.442, 51.682, "eres"),
    (52.182, 52.402, "de"),
    (52.442, 52.742, "totopo"),
    (52.962, 53.222, "crujiente"),
    (53.242, 53.422, "o"),
    (53.442, 53.882, "suave"),
    # S11 (54.022s - 58.950s) -> sincronización precisa con los 11 picos vocales, corte en el grito
    (54.142, 54.550, "momento"),
    (54.902, 55.202, "y"),
    (55.262, 55.442, "ese"),
    (55.722, 55.882, "huevo"),
    (55.942, 56.302, "estrellado"),
    (56.382, 56.742, "gigante"),
    (56.782, 57.042, "de"),
    (57.102, 57.542, "dónde"),
    (57.602, 57.782, "salió"),
    (57.802, 58.042, "no"),
    (58.042, 58.242, "me"),
    (58.242, 58.542, "aplastes"),
    (58.580, 58.920, "aaaaagh"),
]


def _match_in_dir(search_dir, rel_prefix, code, pattern):
    if not os.path.exists(search_dir):
        return None, None
    files = os.listdir(search_dir)
    for exts, kind in (((".mp4", ".mov", ".webm"), "video"), ((".png", ".jpg", ".jpeg", ".webp"), "image")):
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


def find_asset(code, use_color_grade=True):
    code_lower = code.lower()
    pattern = re.compile(rf"^{re.escape(code_lower)}(?:v(\d+))?(?:[_.-]|$)")
    if use_color_grade:
        graded_hit = _match_in_dir(GRADED_FLOW_DIR, "assets_flow/graded", code, pattern)
        if graded_hit[0]:
            return graded_hit
    return _match_in_dir(ASSETS_FLOW_DIR, "assets_flow", code, pattern)


def build_html(include_bgm=False, use_color_grade=USE_COLOR_GRADE):
    clip_blocks = []
    audio_blocks = []
    gsap_lines = []
    found_videos = 0
    found_images = 0

    for idx, (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label) in enumerate(SHOTS, start=1):
        dur = round(end_t - start_t, 3)
        asset_path, kind = find_asset(code, use_color_grade=use_color_grade)
        shot_id = f"shot-{code.lower()}"
        track_idx = idx
        z_idx = idx
        geo = f"position:absolute;left:0;top:0px;width:1080px;height:1920px;object-fit:cover;transform-origin:{origin};z-index:{z_idx}"

        if asset_path and kind == "video":
            found_videos += 1
            m_start = media_start if media_start is not None else DEFAULT_MEDIA_START
            clip_blocks.append(
                f'      <video id="{shot_id}" class="clip" src="{asset_path}" data-start="{start_t}" data-duration="{dur}" data-media-start="{m_start}" data-track-index="{track_idx}" playsinline data-has-audio="true" data-volume="{VOICE_FOLEY_VOL}" style="{geo}"></video>'
            )
        elif asset_path and kind == "image":
            found_images += 1
            clip_blocks.append(
                f'      <img id="{shot_id}" class="clip" src="{asset_path}" alt="{code}" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{geo}" />'
            )
        else:
            ph_text = f"{code} ({start_t:.2f}s–{end_t:.2f}s) | {label}"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="position:absolute;left:0;top:0px;width:1080px;height:1920px;background:#1c1917;color:#f59e0b;font-family:sans-serif;font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:60px;z-index:{z_idx}">{ph_text}</div>'
            )

        if dip_in and start_t > 0.10:
            t_in = round(start_t - 0.07, 3)
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 1, duration: 0.07, ease: "power1.in" }}, {t_in});')
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 0, duration: 0.07, ease: "power1.out" }}, {start_t});')

        if cam_moves:
            for offset_s, move_dur, target_scale, x_px, y_px in cam_moves:
                move_at = round(start_t + offset_s, 3)
                if move_at < end_t:
                    ease_fn = "power3.out" if move_dur <= 0.18 else "sine.inOut"
                    gsap_lines.append(
                        f'      tl.to("#{shot_id}", {{ scale: {target_scale}, x: {x_px}, y: {y_px}, duration: {move_dur}, ease: "{ease_fn}" }}, {move_at});'
                    )

    clip_blocks.append(
        '      <div id="dip-overlay" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000000;opacity:0;pointer-events:none;z-index:900"></div>'
    )

    if ENABLE_CAPTIONS and CAPTIONS:
        for c_idx, (c_start, c_end, word) in enumerate(CAPTIONS):
            w_dur = round(c_end - c_start, 3)
            if w_dur <= 0:
                continue
            clip_blocks.append(
                f'      <div id="cap-{c_idx}" class="clip caption-word" data-start="{c_start}" data-duration="{w_dur}" data-track-index="80">{word}</div>'
            )

    all_clips = "\n".join(clip_blocks)
    all_audios = "\n".join(audio_blocks)
    all_gsap = "\n".join(gsap_lines)

    html = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{PROJECT_NAME} ({TOTAL_DURATION}s)</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #090807; font-family: Montserrat, Inter, ui-sans-serif, system-ui, sans-serif; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #090807; }}
      .caption-word {{
        position: absolute;
        left: 0;
        top: 1470px;
        width: 1080px;
        text-align: center;
        color: #ffffff;
        font-size: 78px;
        font-weight: 900;
        line-height: 1.05;
        letter-spacing: -0.5px;
        -webkit-text-stroke: 12px #000000;
        paint-order: stroke fill;
        text-shadow: 0 8px 18px rgba(0,0,0,0.85);
        pointer-events: none;
        z-index: 950;
      }}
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
{all_gsap}
      tl.seek(0);
    </script>
  </body>
</html>
"""
    out_file = os.path.join(PROJECT_DIR, "index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)

    print(f"=== Ensamblaje completado: {PROJECT_NAME} ===")
    print(f"Duración: {TOTAL_DURATION}s | Clips detectados: {found_videos} video(s), {found_images} imagen(es) de {len(SHOTS)}")
    print(f"Subtítulos integrados: {'SÍ' if ENABLE_CAPTIONS else 'NO'}")
    print(f"Generado: {out_file}")


if __name__ == "__main__":
    use_bgm = "--with-bgm" in sys.argv
    use_grade = USE_COLOR_GRADE and ("--raw" not in sys.argv)
    build_html(include_bgm=use_bgm, use_color_grade=use_grade)
