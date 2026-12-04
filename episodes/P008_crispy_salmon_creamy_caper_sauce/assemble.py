#!/usr/bin/env python3
"""
Ensamblador HyperFrames — P008: Crispy Skin Salmon with Creamy Caper Sauce
Matriz 2x2: Formato 1 (Full 9:16 POV ASMR) + Estilo A (100% Video .mp4)
Duración Total: 20.00s | 16 Planos de Video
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

FORMAT_MODE = "formato_1"      # Full 9:16 POV Editorial ASMR
PRODUCTION_STYLE = "estilo_a"  # 100% Video .mp4 continuo

PROJECT_NAME = "Crispy Skin Salmon with Creamy Caper Sauce"
TOTAL_DURATION = 20.00
DEFAULT_MEDIA_START = 0.35     # Recorte de inercia inicial de Veo 3.1

# ==============================================================================
# 2. MAPA DE PLANOS (16 SHOTS · ESTILO A · 100% VIDEO)
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    ("S01", "full", "video", 0.000, 1.250, 0.35, "S01 · Hero Reveal: Rascado de Piel Hiper Crujiente", "Hook 1 (SCRATCH)", None),
    ("S02", "full", "video", 1.250, 2.500, 0.30, "S02 · Separación de Lasca Jugosa con Tenedor", "Hook 2 (FLAKE & STEAM)", None),
    ("S03", "full", "video", 2.500, 3.750, 0.30, "S03 · Secado Cuidadoso con Papel Absorbente", "Prep 1 (PAT DRY)", None),
    ("S04", "full", "video", 3.750, 5.000, 0.30, "S04 · Micro-Incisiones Geométricas en Piel con Kiritsuke", "Prep 2 (SCORING)", None),
    ("S05", "full", "video", 5.000, 6.250, 0.30, "S05 · Lluvia de Sal Maldon y Pimienta Negra Molida", "Prep 3 (SEASONING)", None),
    ("S06", "full", "video", 6.250, 7.500, 0.35, "S06 · Hilo de Aceite en Sartén All-Clad Inox Humeante", "Fuego 1 (OIL COAT)", None),
    ("S07", "full", "video", 7.500, 8.750, 0.35, "S07 · Entrada Piel Abajo y Presión de Espátula Flexible", "Fuego 2 (SIZZLE PRESS)", None),
    ("S08", "full", "video", 8.750, 10.000, 0.35, "S08 · Volteado Revelando Piel Dorada Cristalina", "Fuego 3 (GOLDEN CRUST FLIP)", None),
    ("S09", "full", "video", 10.000, 11.250, 0.30, "S09 · Retiro con Pinzas de Titanio hacia Rejilla", "Fuego 4 (REST ON RACK)", None),
    ("S10", "full", "video", 11.250, 12.500, 0.35, "S10 · Cubo de Mantequilla Espumando con Ajo en la Misma Sartén", "Salsa 1 (FOAMING BUTTER)", None),
    ("S11", "full", "video", 12.500, 13.750, 0.35, "S11 · Alcaparras Chisporroteando y Desglasado con Vino Blanco", "Salsa 2 (DEGLAZE PSHHH)", None),
    ("S12", "full", "video", 13.750, 15.000, 0.35, "S12 · Vertido en Espiral de Nata Espesa y Emulsión Aterciopelada", "Salsa 3 (CREAM EMULSION)", None),
    ("S13", "full", "video", 15.000, 16.250, 0.30, "S13 · Ralladura Microplane de Limón y Lluvia de Eneldo Fresco", "Salsa 4 (ZEST & DILL)", None),
    ("S14", "full", "video", 16.250, 17.500, 0.35, "S14 · Cuchara Saucier Sirviendo Espejo de Salsa en Plato Cerámico", "Plate 1 (SAUCE POOL)", None),
    ("S15", "full", "video", 17.500, 18.750, 0.30, "S15 · Pinzas Posando el Salmón Piel Arriba sobre la Salsa", "Plate 2 (SALMON PLACEMENT)", None),
    ("S16", "full", "video", 18.750, 20.000, 0.35, "S16 · Payoff Final: Bocado Humeante y Cremoso hacia Cámara", "Payoff (STEAMING BITE)", None),
]

# ==============================================================================
# 3. DETECCIÓN DE ASSETS Y RENDERIZADO HTML
# ==============================================================================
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
            if (nl.startswith(code_lower + ".") or nl.startswith(code_lower + "_")) and os.path.splitext(nl)[1] in exts:
                return f"assets_flow/{fname}", kind
    return None, None


def build_html(include_bgm=False):
    clip_blocks = []
    audio_blocks = []
    found_videos = 0
    found_images = 0

    for idx, (code, mode, pref_kind, start_t, end_t, media_start, label, cue, sfx_file) in enumerate(SHOTS, start=1):
        dur = round(end_t - start_t, 3)
        asset_path, kind = find_asset(code, pref_kind)
        shot_id = f"shot-{code.lower()}"
        track_idx = idx
        z_idx = idx

        geo = f"position:absolute;left:0;top:0px;width:1080px;height:1920px;object-fit:cover;z-index:{z_idx}"
        ph_geo = "position:absolute;left:0;top:0px;width:1080px;height:1920px"
        foley_vol = "0.55"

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
        else:
            label_clean = f"{code} · {cue}<br><span style='font-size:28px;color:#a8a29e;font-weight:400'>{label} ({start_t:.2f}s–{end_t:.2f}s)</span>"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" data-layout-ignore="true" style="{ph_geo};background:#1c1917;color:#f59e0b;font-family:Inter,system-ui,sans-serif;font-size:32px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:60px;z-index:{z_idx};line-height:1.4">{label_clean}</div>'
            )

    if include_bgm:
        bgm_rel = "assets/music-video.mp3"
        if os.path.exists(os.path.join(PROJECT_DIR, bgm_rel)):
            bgm_fx_chain = (
                "{&quot;version&quot;:1,&quot;nodes&quot;:["
                "{&quot;type&quot;:&quot;peaking&quot;,&quot;id&quot;:&quot;n1&quot;,&quot;label&quot;:&quot;Foley Transient Pocket&quot;,&quot;params&quot;:{&quot;frequency&quot;:2600,&quot;gain&quot;:-3.5,&quot;q&quot;:1.2}}"
                "]}"
            )
            audio_blocks.append(
                f'      <audio id="bgm-main" class="clip" src="{bgm_rel}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.75" data-fx-chain="{bgm_fx_chain}"></audio>'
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
    print(f"Matriz 2x2: {FORMAT_MODE} + {PRODUCTION_STYLE} | Duración: {TOTAL_DURATION}s")
    print(f"Assets detectados: {found_videos} videos (.mp4), {found_images} imágenes de {len(SHOTS)} planos")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    use_bgm = "--no-bgm" not in sys.argv
    build_html(include_bgm=use_bgm)
