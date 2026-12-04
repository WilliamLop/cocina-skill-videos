#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames — Formato 3 (Personaje Hablante + Prueba de Fuego).
Proyecto: P016_papas_fritas_crujientes
Duración objetivo: 44.00 segundos (1080x1920, cero música por defecto, Dips a negro entre estaciones).

Uso:
  python3 assemble.py             # Sin BGM (recomendado: voz seca + Foley limpio como las referencias)
  python3 assemble.py --with-bgm  # Opcional: si deseas probar una cama musical muy sutil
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

PROJECT_NAME = "Papas Fritas que NUNCA se Aguadan (La Prueba de Fuego)"
TOTAL_DURATION = 49.00
DEFAULT_MEDIA_START = 0.20
USE_COLOR_GRADE = True  # Prioriza assets_flow/graded/ cuando existe color_grade.py

# Volumen maestro de clips (1.00 cuando ya pasaron por two-pass loudnorm a -14.5 LUFS)
VOICE_FOLEY_VOL = "1.00"

# Subtítulos dinámicos 1 palabra a la vez (sincronizados contra audio real S01..S12)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (49.00 SEGUNDOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - dip_in: True aplica dip-to-black de 0.14s en la transición hacia este plano
#   - origin: punto focal CSS "X% Y%" sobre el rostro/acción para zooms limpios
#   - cam_moves: lista de (offset_s, dur_s, scale, x_px, y_px) para punch-ins/push-ins
# ==============================================================================
SHOTS = [
    ("S01", 0.000, 4.830, 0.12, False, "35% 52%", [], "S01 · HOOK EXPLOSIVO: Grito + zoom-in natural + curva en U (S01V3)"),
    ("S02", 4.830, 8.830, 0.62, True, "70% 45%", [(0.05, 1.4, 1.05, 0, 0), (2.15, 0.08, 1.14, 0, 0)], "S02 · Corte parejo de bastones + punch-in al rostro"),
    ("S03", 8.830, 13.490, 0.12, True, "70% 42%", [(0.05, 1.5, 1.06, 0, 0), (1.92, 0.08, 1.14, 0, 0)], "S03 · Baño helado + vinagre + punch-in al remedio"),
    ("S04", 13.490, 16.850, 0.48, False, "30% 46%", [(0.08, 1.2, 1.06, 0, 0), (1.35, 0.08, 1.15, 0, 0)], "S04 · Secado estricto + punch-in en campeón"),
    ("S05", 16.850, 21.470, 0.24, True, "36% 48%", [(2.8, 1.5, 1.07, 0, 0)], "S05 · Secreto #1: 140°C + push-in a temperatura"),
    ("S06", 21.470, 25.210, 0.24, False, "58% 52%", [(0.1, 3.4, 1.05, 0, 0)], "S06 · Macro POV inmersivo: agua saliendo"),
    ("S07", 25.210, 28.800, 0.32, True, "72% 46%", [(1.72, 0.08, 1.12, 0, 0)], "S07 · Regla Rejilla vs. Servilleta + punch-in"),
    ("S08", 28.800, 33.100, 0.08, False, "34% 58%", [(0.58, 0.2, 1.08, 0, 0), (2.42, 0.12, 1.14, 0, 0)], "S08 · Secreto #2: 190°C + surge al aceite"),
    ("S09", 33.100, 36.490, 0.52, False, "50% 44%", [(0.05, 3.1, 1.08, 0, 0)], "S09 · Salado en bowl + push-in dorado"),
    ("S10", 36.490, 41.230, 0.08, True, "44% 48%", [(1.18, 0.25, 1.08, 0, 0), (2.6, 0.1, 1.14, 0, 0)], "S10 · PRUEBA DE FUEGO: raspado ASMR + viga rígida"),
    ("S11", 41.230, 45.210, 0.64, False, "50% 44%", [], "S11 · Falso Final + push-in natural pregunta de guerra"),
    ("S12", 45.210, 49.000, 0.12, False, "50% 55%", [(1.16, 0.12, 1.12, 0, 0), (2.4, 1.2, 1.16, 0, 28)], "S12 · TWIST FINAL: chorro cátsup + colapso loop a S01"),
]

# Subtítulos word-by-word (siempre minúsculas sin signos, capa superior sobre dips)
CAPTIONS = [
    # S01 (0.000s–4.830s)
    (0.130, 0.900, "aaah"),
    (0.990, 1.520, "para"),
    (1.710, 2.207, "parezco"),
    (2.207, 2.724, "calcetín"),
    (2.724, 3.200, "mojado"),
    (3.360, 3.506, "por"),
    (3.506, 3.748, "qué"),
    (3.748, 4.153, "siempre"),
    (4.153, 4.283, "me"),
    (4.283, 4.558, "dejas"),
    (4.558, 4.800, "así"),
    # S02 (4.830s–8.830s)
    (4.970, 5.388, "quieres"),
    (5.388, 5.590, "que"),
    (5.590, 5.900, "suene"),
    (5.900, 6.116, "como"),
    (6.116, 6.440, "vidrio"),
    (7.040, 7.505, "primero"),
    (7.505, 7.970, "córtame"),
    (7.970, 8.138, "del"),
    (8.138, 8.454, "mismo"),
    (8.454, 8.790, "grosor"),
    # S03 (8.830s–13.490s)
    (8.960, 9.215, "ah"),
    (9.215, 9.725, "está"),
    (9.725, 10.490, "helada"),
    (10.800, 11.268, "échale"),
    (11.268, 11.756, "vinagre"),
    (11.756, 11.871, "y"),
    (11.871, 12.318, "adiós"),
    (12.318, 12.806, "almidón"),
    (12.806, 13.430, "pegajoso"),
    # S04 (13.490s–16.850s)
    (13.690, 14.188, "sécame"),
    (14.188, 14.520, "bien"),
    (14.880, 14.992, "o"),
    (14.992, 15.121, "te"),
    (15.121, 15.396, "pones"),
    (15.396, 15.542, "los"),
    (15.542, 15.816, "tenis"),
    (15.816, 15.962, "sin"),
    (15.962, 16.366, "secarte"),
    (16.366, 16.770, "campeón"),
    # S05 (16.850s–21.470s)
    (17.000, 17.600, "quieto"),
    (17.820, 17.957, "el"),
    (17.957, 18.469, "aceite"),
    (18.469, 18.606, "no"),
    (18.606, 18.743, "va"),
    (18.743, 19.310, "hirviendo"),
    (19.710, 20.257, "primera"),
    (20.257, 20.630, "ronda"),
    (20.630, 20.782, "a"),
    (20.782, 21.450, "140"),
    # S06 (21.470s–25.210s)
    (21.690, 21.846, "ves"),
    (21.846, 22.121, "esas"),
    (22.121, 22.570, "burbujas"),
    (22.940, 23.059, "es"),
    (23.059, 23.179, "el"),
    (23.179, 23.506, "agua"),
    (23.506, 23.983, "saliendo"),
    (23.983, 24.222, "para"),
    (24.222, 24.342, "no"),
    (24.342, 24.700, "quedar"),
    (24.700, 25.090, "chiclosa"),
    # S07 (25.210s–28.800s)
    (25.300, 25.695, "quita"),
    (25.695, 25.952, "esa"),
    (25.952, 26.540, "servilleta"),
    (26.970, 27.126, "el"),
    (27.126, 27.460, "vapor"),
    (27.580, 27.842, "suda"),
    (27.842, 27.938, "y"),
    (27.938, 28.070, "me"),
    (28.070, 28.480, "ablanda"),
    (28.560, 28.800, "toda"),
    # S08 (28.800s–33.100s)
    (28.910, 29.229, "ahora"),
    (29.229, 29.340, "sí"),
    (29.420, 30.336, "190"),
    (30.336, 30.900, "grados"),
    (31.280, 31.592, "30"),
    (31.592, 32.053, "segundos"),
    (32.053, 32.157, "y"),
    (32.157, 32.459, "sello"),
    (32.459, 32.600, "mi"),
    (32.600, 32.920, "costra"),
    # S09 (33.100s–36.490s)
    (33.250, 33.530, "sal"),
    (33.590, 33.893, "apenas"),
    (33.893, 34.108, "salgo"),
    (34.108, 34.223, "del"),
    (34.223, 34.600, "aceite"),
    (35.010, 35.360, "mira"),
    (35.360, 35.687, "qué"),
    (35.687, 36.060, "color"),
    (36.120, 36.480, "papá"),
    # S10 (36.490s–41.230s)
    (37.700, 38.361, "escuchaste"),
    (38.361, 38.650, "eso"),
    (39.130, 39.312, "ni"),
    (39.312, 39.519, "con"),
    (39.519, 40.114, "martillo"),
    (40.114, 40.297, "me"),
    (40.297, 40.710, "doblas"),
    # S11 (41.230s–45.210s)
    (41.330, 41.711, "ahora"),
    (41.711, 41.844, "sí"),
    (41.844, 42.110, "dime"),
    (42.450, 42.610, "la"),
    (42.670, 43.000, "cátsup"),
    (43.100, 43.340, "va"),
    (43.390, 43.780, "encima"),
    (43.850, 44.060, "o"),
    (44.130, 44.320, "aparte"),
    (44.400, 45.050, "valiente"),
    # S12 (45.210s–49.000s)
    (46.400, 47.188, "encima"),
    (47.188, 47.450, "no"),
    (47.660, 47.813, "me"),
    (47.813, 48.274, "vuelvo"),
    (48.274, 48.407, "a"),
    (48.407, 49.000, "aguadar"),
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
    """Prepara cama musical opcional muy atenuada (-26 dB efectivos) con fade anti-click."""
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

        # Dip-to-Black rápido (0.14s total: 0.07s bajada antes del corte + 0.07s subida al entrar)
        if dip_in and start_t > 0.10:
            t_in = round(start_t - 0.07, 3)
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 1, duration: 0.07, ease: "power1.in" }}, {t_in});')
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 0, duration: 0.07, ease: "power1.out" }}, {start_t});')

        # Movimientos de cámara GSAP (punch-ins secos, push-ins progresivos y pull-backs)
        if cam_moves:
            for offset_s, move_dur, target_scale, x_px, y_px in cam_moves:
                move_at = round(start_t + offset_s, 3)
                if move_at < end_t:
                    ease_fn = "power3.out" if move_dur <= 0.18 else "sine.inOut"
                    gsap_lines.append(
                        f'      tl.to("#{shot_id}", {{ scale: {target_scale}, x: {x_px}, y: {y_px}, duration: {move_dur}, ease: "{ease_fn}" }}, {move_at});'
                    )

    # Overlay negro global para los Dips (debajo de los subtítulos, encima del video)
    clip_blocks.append(
        '      <div id="dip-overlay" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000000;opacity:0;pointer-events:none;z-index:900"></div>'
    )

    # Capa superior de subtítulos dinámicos 1 palabra a la vez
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
