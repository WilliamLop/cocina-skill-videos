#!/usr/bin/env python3
"""
Ensamblador HyperFrames — P009: Costillar BBQ Glaseado al Bourbon & Maple con Coleslaw de Manzana Verde
Matriz 2x2: Formato 1 (Full 9:16 POV ASMR) + Estilo B (Híbrido: Jump-Cuts Percusivos + Video .mp4)
Duración Total: 18.50s | 16 Planos (8 Jump-Cuts de Imagen con SFX + 8 Clips de Video .mp4)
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

FORMAT_MODE = "formato_1"      # Full 9:16 POV ASMR
PRODUCTION_STYLE = "estilo_b"  # Híbrido Jump-Cuts de Imágenes + Video .mp4

PROJECT_NAME = "Costillar BBQ Glaseado al Bourbon & Maple con Coleslaw de Manzana Verde"
TOTAL_DURATION = 18.50
DEFAULT_MEDIA_START = 0.35     # Recorte de inercia de Veo 3.1

# Volúmenes equilibrados (foley armonizado con música)
FOLEY_VOL = "0.60"
SFX_VOL = "0.75"
BGM_VOL = "0.70"

# ==============================================================================
# 2. MAPA DE PLANOS (16 SHOTS · ESTILO B)
# (code, mode, preferred_kind, start_t, end_t, media_start, label, cue, sfx_file)
# ==============================================================================
SHOTS = [
    # Bloque 1: Doble Hook Sensorial (Video .mp4)
    ("S01", "full", "video", 0.000, 1.400, 0.35, "S01 · Hero Reveal: Costillar Glaseado y Laqueado", "Hook 1 (GLAZE REVEAL)", None),
    ("S02", "full", "video", 1.400, 2.800, 0.30, "S02 · Hook Táctil: Tirón Limpio del Hueso (Bone Pull)", "Hook 2 (BONE PULL)", None),

    # Bloque 2: Preparación Percusiva del Rub de Especias (3 Jump-Cuts)
    ("S03", "full", "image", 2.800, 3.200, None, "S03 · Retiro de Membrana Trasera en Tabla de Nogal", "Prep 1 (MEMBRANE REMOVAL)", "knife_slice.wav"),
    ("S04", "full", "image", 3.200, 3.600, None, "S04 · Lluvia Densa de Rub Artesanal Ahumado", "Prep 2 (SPICE RUB RAIN)", "spice_sprinkle.wav"),
    ("S05", "full", "image", 3.600, 4.000, None, "S05 · Masaje Firme de Especias sobre la Carne", "Prep 3 (RUB MASSAGE)", "knife_chop_wood.wav"),

    # Bloque 3: Horneado & Glaseado Vivo al Bourbon (2 Videos .mp4)
    ("S06", "full", "video", 4.000, 6.000, 0.35, "S06 · Costillar Asado Humeante y Reducción al Bourbon", "Fuego 1 (ROAST & BOURBON BUBBLE)", None),
    ("S07", "full", "video", 6.000, 8.000, 0.35, "S07 · Brocha Aplicando Glaseado Espeso Caramelizante", "Fuego 2 (STICKY BASTE)", None),

    # Bloque 4: Coleslaw Crujiente de Manzana Verde (3 Jump-Cuts + 1 Video)
    ("S08", "full", "image", 8.000, 8.400, None, "S08 · Manzana Verde Granny Smith y Col Morada Enteras", "Slaw 1 (WHOLE INGREDIENTS)", "knife_chop_wood.wav"),
    ("S09", "full", "image", 8.400, 8.800, None, "S09 · Corte en Juliana Ultrafina Milimétrica", "Slaw 2 (JULIENNE SLICE)", "knife_slice.wav"),
    ("S10", "full", "image", 8.800, 9.200, None, "S10 · Bench Scraper Recogiendo Vegetales hacia Cuenco", "Slaw 3 (BENCH SCRAPE)", "bench_scraper.wav"),
    ("S11", "full", "video", 9.200, 10.400, 0.30, "S11 · Vertido de Aderezo Cremoso de Mostaza Dijon y Mezcla", "Slaw 4 (CREAMY DRESSING MIX)", None),

    # Bloque 5: Corte y Emplatado de Precisión (2 Jump-Cuts + 2 Videos)
    ("S12", "full", "image", 10.400, 10.800, None, "S12 · Costillar Glaseado Listo para Corte en Tabla", "Corte 1 (WHOLE RACK POISED)", "knife_chop_wood.wav"),
    ("S13", "full", "image", 10.800, 11.200, None, "S13 · Costillas Individuales Cortadas Revelando Smoke Ring", "Corte 2 (SMOKE RING SLICE)", "knife_slice.wav"),
    ("S14", "full", "video", 11.200, 12.800, 0.35, "S14 · Pinzas Montando Costillas sobre Cama de Coleslaw", "Plate 1 (PLATING ON SLAW)", None),
    ("S15", "full", "video", 12.800, 15.500, 0.35, "S15 · Hilo de Miel de Maple en Zigzag Dorado Brillante", "Plate 2 (MAPLE DRIZZLE)", None),

    # Bloque 6: Payoff Clímax (Video .mp4)
    ("S16", "full", "video", 15.500, 18.500, 0.35, "S16 · Payoff Clímax: Carne Deshebrándose con Vapor Intenso", "Payoff (TENDER PULL & STEAM)", None),
]


SFX_EXACT_DURATIONS = {
    "bench_scraper.wav": 0.32,
    "knife_chop_wood.wav": 0.30,
    "knife_slice.wav": 0.35,
    "spice_sprinkle.wav": 0.38,
    "oil_pour_foam.wav": 0.85,
    "pan_sizzle.wav": 2.50,
    "simmer_stir.wav": 3.50,
    "cream_pour_swirl.wav": 1.45,
}

# ==============================================================================
# 3. FUNCIONES DE DETECCIÓN Y PROVISIÓN DE SFX
# ==============================================================================
def ensure_sfx_file(sfx_name):
    if not sfx_name:
        return None
    local_sfx = os.path.join(PROJECT_SFX_DIR, sfx_name)
    if os.path.exists(local_sfx):
        return f"assets/sfx/{sfx_name}"

    candidates = [
        os.path.join(PROJECT_DIR, "..", "..", ".agent", "skills", "cocina-audiovisual-flow", "assets", "sfx", sfx_name),
        os.path.join(PROJECT_DIR, "..", "P007_triple_smash_carnivore_burger", "assets", "sfx", sfx_name),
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

        m_start = media_start if media_start is not None else DEFAULT_MEDIA_START

        if asset_path and kind == "video":
            found_videos += 1
            clip_blocks.append(
                f'      <video id="{shot_id}" class="clip" src="{asset_path}" data-start="{start_t}" data-duration="{dur}" data-media-start="{m_start}" data-track-index="{track_idx}" playsinline data-has-audio="true" data-volume="{FOLEY_VOL}" style="{geo}"></video>'
            )
        elif asset_path and kind == "image":
            found_images += 1
            clip_blocks.append(
                f'      <img id="{shot_id}" class="clip" src="{asset_path}" alt="{code}" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" style="{geo}" />'
            )
            # Inyección automática de SFX percusivo para Jump-Cuts de imagen
            sfx_rel = ensure_sfx_file(sfx_file)
            if sfx_rel:
                max_f_dur = SFX_EXACT_DURATIONS.get(sfx_file, 0.30)
                sfx_dur = round(min(max_f_dur, dur), 2)
                audio_blocks.append(
                    f'      <audio id="sfx-{code.lower()}" class="clip" src="{sfx_rel}" data-start="{start_t}" data-duration="{sfx_dur}" data-track-index="{50 + idx}" data-volume="{SFX_VOL}"></audio>'
                )
        else:
            kind_badge = "IMG .PNG" if pref_kind == "image" else "VID .MP4"
            label_clean = f"{code} ({kind_badge}) · {cue}<br><span style='font-size:28px;color:#a8a29e;font-weight:400'>{label} ({start_t:.2f}s–{end_t:.2f}s)</span>"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{track_idx}" data-layout-ignore="true" style="{ph_geo};background:#1c1917;color:#f59e0b;font-family:Inter,system-ui,sans-serif;font-size:32px;font-weight:700;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:60px;z-index:{z_idx};line-height:1.4">{label_clean}</div>'
            )
            # Incluir audio SFX de prueba si es imagen para comprobar el grafo sonoro
            if pref_kind == "image":
                sfx_rel = ensure_sfx_file(sfx_file)
                if sfx_rel:
                    max_f_dur = SFX_EXACT_DURATIONS.get(sfx_file, 0.30)
                    sfx_dur = round(min(max_f_dur, dur), 2)
                    audio_blocks.append(
                        f'      <audio id="sfx-{code.lower()}" class="clip" src="{sfx_rel}" data-start="{start_t}" data-duration="{sfx_dur}" data-track-index="{50 + idx}" data-volume="{SFX_VOL}"></audio>'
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
                f'      <audio id="bgm-main" class="clip" src="{bgm_rel}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="{BGM_VOL}" data-fx-chain="{bgm_fx_chain}"></audio>'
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
    print(f"Assets detectados: {found_videos} videos (.mp4), {found_images} imágenes (.png) de {len(SHOTS)} planos")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    use_bgm = "--no-bgm" not in sys.argv
    build_html(include_bgm=use_bgm)
