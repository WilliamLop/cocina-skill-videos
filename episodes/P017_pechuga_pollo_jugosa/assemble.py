#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames — Formato 3 (Personaje Hablante + Prueba de Fuego).
Proyecto: P017_pechuga_pollo_jugosa
Duración objetivo: 51.00 segundos (1080x1920, cero música por defecto, Dips a negro entre estaciones).

Uso:
  python3 assemble.py             # Sin BGM (recomendado: voz seca + Foley limpio)
  python3 assemble.py --with-bgm  # Opcional: cama musical muy atenuada
  python3 assemble.py --raw       # Opcional: omite assets_flow/graded/ y usa clips sin etalonar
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

PROJECT_NAME = "Pechuga de Pollo que NUNCA se Seca (Adiós Suela de Zapato)"
TOTAL_DURATION = 51.00
DEFAULT_MEDIA_START = 0.20
USE_COLOR_GRADE = True  # Prioriza assets_flow/graded/ cuando existe color_grade.py

# Volumen maestro de clips (1.00 tras pasar por process_clips.py / loudnorm -14.5 LUFS)
VOICE_FOLEY_VOL = "1.00"

# Subtítulos dinámicos 1 palabra a la vez (calibrados contra audio real S01..S12)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (51.00 SEGUNDOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - dip_in: True aplica dip-to-black de 0.14s en la transición hacia este plano
#   - origin: punto focal CSS "X% Y%" sobre el rostro/acción para zooms limpios
#   - cam_moves: lista de (offset_s, dur_s, scale, x_px, y_px) para punch-ins/push-ins
# ==============================================================================
SHOTS = [
    ("S01", 0.000, 4.850, 0.10, False, "48% 42%", [], "S01 · HOOK EXPLOSIVO: Suela de zapato + grito + zoom-out"),
    ("S02", 4.850, 9.010, 0.30, True, "72% 42%", [(0.10, 1.4, 1.04, 0, 0), (1.68, 0.08, 1.10, 0, 0)], "S02 · Emparejar grosor con mazo + punch-in"),
    ("S03", 9.010, 12.570, 0.47, True, "72% 42%", [(0.10, 1.5, 1.05, 0, 0), (2.30, 0.08, 1.11, 0, 0)], "S03 · Salmuera express agua fría + sal"),
    ("S04", 12.570, 16.550, 0.54, False, "42% 45%", [(2.45, 0.08, 1.06, 0, 0)], "S04 · Secado estricto + punch-in sarcástico"),
    ("S05", 16.550, 20.650, 0.80, False, "68% 45%", [(0.10, 1.6, 1.05, 0, 0), (2.20, 0.08, 1.11, 0, 0)], "S05 · Sazonado real paprika, ajo y pimienta"),
    ("S06", 20.650, 25.060, 0.31, True, "76% 42%", [(2.35, 1.3, 1.07, 0, 0)], "S06 · Sartén caliente: ¡No me muevas!"),
    ("S07", 25.060, 28.840, 0.54, False, "62% 50%", [(0.10, 3.2, 1.05, 0, 0)], "S07 · Macro POV: costra Maillard sellando jugos"),
    ("S08", 28.840, 33.300, 0.30, True, "32% 58%", [(0.50, 0.2, 1.05, 0, 0), (2.96, 0.12, 1.11, 0, 0)], "S08 · Estado C dorado: mantequilla, ajo y tomillo"),
    ("S09", 33.300, 37.990, 0.15, True, "72% 55%", [(1.88, 0.08, 1.11, 0, 0)], "S09 · Regla del reposo de 5 minutos"),
    ("S10", 37.990, 42.310, 0.26, True, "56% 48%", [(1.21, 0.25, 1.06, 0, 0), (2.52, 0.10, 1.11, 0, 0)], "S10 · PRUEBA DE FUEGO: río de jugo + 3/4 rostro"),
    ("S11", 42.310, 46.560, 0.63, False, "64% 44%", [], "S11 · Falso Final + push-in natural: ¿el pollo se lava o no?"),
    ("S12", 46.560, 51.000, 0.08, False, "64% 48%", [(0.85, 0.10, 1.09, 0, 0), (2.82, 0.80, 1.13, 0, 18)], "S12 · TWIST FINAL: espátula aplastando -> loop a S01"),
]

# Subtítulos word-by-word (siempre minúsculas sin signos, capa superior sobre dips).
CAPTIONS = [
    # S01 (0.000s–4.850s | media_start=0.10 -> shift -0.100)
    (0.120, 0.780, "aaah"),
    (1.030, 1.550, "agua"),
    (1.800, 2.200, "parezco"),
    (2.280, 2.650, "suela"),
    (2.700, 2.810, "de"),
    (2.870, 3.320, "zapato"),
    (3.550, 3.680, "por"),
    (3.720, 3.930, "qué"),
    (3.930, 4.140, "me"),
    (4.190, 4.480, "matas"),
    (4.530, 4.840, "así"),
    # S02 (4.850s–9.010s | media_start=0.30 -> shift +4.550)
    (4.990, 5.330, "quieres"),
    (5.340, 5.730, "jugo"),
    (6.060, 6.490, "primero"),
    (6.530, 7.030, "emparéjame"),
    (7.500, 7.610, "o"),
    (7.610, 7.790, "mi"),
    (7.830, 8.070, "punta"),
    (8.080, 8.510, "muere"),
    (8.620, 8.920, "seca"),
    # S03 (9.010s–12.570s | media_start=0.47 -> shift +8.540)
    (9.150, 9.380, "quince"),
    (9.390, 9.860, "minutos"),
    (9.870, 10.010, "en"),
    (10.010, 10.260, "agua"),
    (10.290, 10.510, "fría"),
    (10.520, 10.690, "con"),
    (10.720, 10.940, "sal"),
    (11.310, 11.420, "y"),
    (11.430, 11.760, "guardo"),
    (11.800, 12.080, "jugo"),
    (12.090, 12.480, "adentro"),
    # S04 (12.570s–16.550s | media_start=0.54 -> shift +12.030)
    (12.690, 13.110, "sécame"),
    (13.120, 13.610, "bien"),
    (13.970, 14.170, "si"),
    (14.180, 14.410, "entro"),
    (14.410, 14.770, "mojada"),
    (15.020, 15.200, "me"),
    (15.220, 15.590, "hiervo"),
    (15.610, 15.830, "gris"),
    (15.930, 16.110, "sin"),
    (16.150, 16.480, "sabor"),
    # S05 (16.550s–20.650s | media_start=0.80 -> shift +15.750)
    (16.700, 16.960, "sal"),
    (17.030, 17.550, "pimienta"),
    (17.640, 17.950, "ajo"),
    (18.000, 18.100, "y"),
    (18.160, 18.430, "paprika"),
    (18.750, 19.030, "nada"),
    (19.040, 19.240, "de"),
    (19.330, 19.560, "pollo"),
    (19.630, 20.100, "triste"),
    (20.190, 20.270, "de"),
    (20.320, 20.570, "hospital"),
    # S06 (20.650s–25.060s | media_start=0.31 -> shift +20.340)
    (20.790, 21.220, "quieto"),
    (21.640, 21.820, "no"),
    (21.820, 21.960, "me"),
    (21.960, 22.330, "muevas"),
    (22.990, 23.360, "cuando"),
    (23.440, 23.620, "me"),
    (23.660, 23.890, "suelte"),
    (23.890, 24.170, "sola"),
    (24.430, 24.580, "ya"),
    (24.630, 24.990, "sellé"),
    # S07 (25.060s–28.840s | media_start=0.54 -> shift +24.520)
    (25.240, 25.420, "ves"),
    (25.440, 25.710, "esa"),
    (25.760, 26.200, "costra"),
    (26.600, 26.860, "ahí"),
    (26.910, 27.260, "quedan"),
    (27.300, 27.720, "atrapados"),
    (27.910, 28.220, "todos"),
    (28.240, 28.420, "mis"),
    (28.460, 28.770, "jugos"),
    # S08 (28.840s–33.300s | media_start=0.30 -> shift +28.540)
    (28.980, 29.340, "ahora"),
    (29.410, 29.610, "sí"),
    (29.740, 30.460, "mantequilla"),
    (30.550, 30.940, "ajo"),
    (30.990, 31.090, "y"),
    (31.090, 31.480, "tomillo"),
    (31.800, 32.250, "báñame"),
    (32.280, 32.400, "que"),
    (32.410, 32.540, "ya"),
    (32.540, 32.690, "voy"),
    (32.710, 33.230, "saliendo"),
    # S09 (33.300s–37.990s | media_start=0.15 -> shift +33.150)
    (33.430, 33.650, "frena"),
    (33.710, 34.070, "ese"),
    (34.100, 34.730, "cuchillo"),
    (35.170, 35.740, "cinco"),
    (35.770, 36.130, "minutos"),
    (36.200, 36.370, "de"),
    (36.410, 36.710, "reposo"),
    (36.770, 36.830, "o"),
    (36.830, 37.100, "pierdo"),
    (37.200, 37.380, "todo"),
    (37.390, 37.530, "el"),
    (37.610, 37.900, "jugo"),
    # S10 (37.990s–42.310s | media_start=0.26 -> shift +37.730)
    (39.190, 39.570, "viste"),
    (39.610, 39.740, "ese"),
    (39.750, 40.060, "río"),
    (40.510, 40.670, "ni"),
    (40.670, 40.810, "el"),
    (40.830, 41.250, "desierto"),
    (41.300, 41.540, "me"),
    (41.540, 41.830, "vuelve"),
    (41.880, 41.990, "a"),
    (42.010, 42.230, "secar"),
    # S11 (42.310s–46.560s | media_start=0.63 -> shift +41.680)
    (42.440, 42.730, "ahora"),
    (42.740, 42.960, "dime"),
    (42.990, 43.130, "sin"),
    (43.150, 43.440, "pelear"),
    (43.870, 44.010, "el"),
    (44.070, 44.340, "pollo"),
    (44.360, 44.520, "se"),
    (44.520, 44.920, "lava"),
    (44.960, 45.160, "antes"),
    (45.190, 45.310, "de"),
    (45.340, 45.790, "cocinarlo"),
    (46.040, 46.210, "sí"),
    (46.210, 46.300, "o"),
    (46.300, 46.470, "no"),
    # S12 (46.560s–51.000s | media_start=0.08 -> shift +46.480)
    (46.630, 47.400, "no"),
    (47.450, 47.580, "no"),
    (47.580, 47.740, "me"),
    (47.810, 48.270, "aplastes"),
    (48.340, 48.450, "que"),
    (48.460, 48.590, "me"),
    (48.620, 48.760, "sec"),
    (49.380, 50.990, "aaaaaagh"),
]


def _match_in_dir(search_dir, rel_prefix, code, pattern):
    """Busca el archivo de mayor versión para `code` dentro de `search_dir`."""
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
    """Busca SXX*.mp4 (priorizando graded/ y V2/V3 más recientes) o imagen fallback."""
    code_lower = code.lower()
    pattern = re.compile(rf"^{re.escape(code_lower)}(?:v(\d+))?(?:[_.-]|$)")
    if use_color_grade:
        graded_hit = _match_in_dir(GRADED_FLOW_DIR, "assets_flow/graded", code, pattern)
        if graded_hit[0]:
            return graded_hit
    return _match_in_dir(ASSETS_FLOW_DIR, "assets_flow", code, pattern)


def prepare_subtle_bgm(raw_bgm_path):
    """Prepara cama musical opcional muy atenuada con muesca EQ en 2600 Hz."""
    out_bgm = os.path.join(PROJECT_DIR, "assets", "bgm_subtle_master.mp3")
    os.makedirs(os.path.dirname(out_bgm), exist_ok=True)
    full_raw = os.path.join(PROJECT_DIR, raw_bgm_path)
    fade_start = round(TOTAL_DURATION - 0.25, 2)
    cmd = [
        "ffmpeg", "-y",
        "-t", str(TOTAL_DURATION),
        "-i", full_raw,
        "-af", f"equalizer=f=2600:width_type=q:w=1.2:g=-4.5,afade=t=in:st=0:d=0.2,afade=t=out:st={fade_start}:d=0.25:curve=hsin",
        "-c:a", "libmp3lame", "-b:a", "192k",
        out_bgm,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return "assets/bgm_subtle_master.mp3"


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

    chosen_bgm = None
    if include_bgm:
        for b in ("assets_flow/musica video.mp3", "assets_flow/musica-video.mp3", "assets/music-video.mp3"):
            if os.path.exists(os.path.join(PROJECT_DIR, b)):
                chosen_bgm = prepare_subtle_bgm(b)
                audio_blocks.append(
                    f'      <audio id="bgm-main" class="clip" src="{chosen_bgm}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.08"></audio>'
                )
                break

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
        font-size: 76px;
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
    print(f"Formato: {FORMAT_MODE} | Duración: {TOTAL_DURATION}s | Clips detectados: {found_videos} video(s), {found_images} imagen(es) de {len(SHOTS)}")
    print(f"BGM: {'SÍ (muy sutil)' if chosen_bgm else 'NO (voz + Foley puro)'} | Subtítulos integrados: {'SÍ' if ENABLE_CAPTIONS else 'Pendiente de calibrar timestamps'}")
    print(f"Generado: {out_file}")


if __name__ == "__main__":
    use_bgm = "--with-bgm" in sys.argv
    use_grade = USE_COLOR_GRADE and ("--raw" not in sys.argv)
    build_html(include_bgm=use_bgm, use_color_grade=use_grade)
