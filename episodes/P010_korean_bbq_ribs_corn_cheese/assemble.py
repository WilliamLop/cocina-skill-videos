#!/usr/bin/env python3
"""
Script de Auto-Ensamblaje para HyperFrames (cocina-audiovisual-flow v2.0).
Proyecto: P010_korean_bbq_ribs_corn_cheese
Matriz 2x2: FORMATO 1 (Full 9:16 POV ASMR) + ESTILO B (Híbrido: Jump-Cuts Percusivos + Video .mp4)
Duración: 18.50 segundos (16 planos sincronizados quirúrgicamente al beat)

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

PROJECT_NAME = "Costillas BBQ Glaseadas al Gochujang y Miel Ahumada con Sartén de Corn Cheese Fundente"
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
    ("S01", "full", "video", 0.000, 1.400, 0.35, "S01 · Hero Reveal: Costillar Gochujang sobre Sartén Corn Cheese", "Hero Reveal (0.00s)", None),
    ("S02", "full", "video", 1.400, 2.800, 0.35, "S02 · Doble Hook: Bone Pull Limpio + Cheese Pull Elástico", "Bone & Cheese Pull (1.40s)", None),

    # Bloque 2: Preparación y Rub en Seco (3 Jump-Cuts de 0.40s)
    ("S03", "full", "image", 2.800, 3.200, None, "S03 · Costillar Crudo en Tabla; Levantando Membrana Trasera", "Retiro Membrana", "knife_slice.wav"),
    ("S04", "full", "image", 3.200, 3.600, None, "S04 · Lluvia Densa de Rub Coreano Ahumado (5 Especias + Paprika)", "Lluvia de Rub", "spice_sprinkle.wav"),
    ("S05", "full", "image", 3.600, 4.000, None, "S05 · Costillar Masajeado con Rub Homogéneo en Tabla", "Frotado Rub", "knife_chop_wood.wav"),

    # Bloque 3: Reducción y Glaseado Rojo Rubí (Video Veo 3.1)
    ("S06", "full", "video", 4.000, 6.000, 0.30, "S06 · Salsa BBQ al Gochujang Burbujeando Espesa en Cazuela", "Burbujeo Salsa", None),
    ("S07", "full", "video", 6.000, 8.000, 0.30, "S07 · Brocha Glaseando Costillas + Toque de Soplete Dorado", "Brochazo & Soplete", None),

    # Bloque 4: La Sartén de Corn Cheese Coreano (3 Jump-Cuts + 1 Video)
    ("S08", "full", "image", 8.000, 8.400, None, "S08 · Maíz Dulce Desgranado y Cebollín Fresco en Tabla Limpia", "Ingredientes Corn", "knife_chop_wood.wav"),
    ("S09", "full", "image", 8.400, 8.800, None, "S09 · Cebollín en Rodajas Finas + Cuenco de Mayonesa Kewpie", "Cebollín Picado", "knife_slice.wav"),
    ("S10", "full", "image", 8.800, 9.200, None, "S10 · Bench Scraper Pasando Mezcla de Maíz a Sartén de Hierro", "Carga a Sartén", "bench_scraper.wav"),
    ("S11", "full", "video", 9.200, 10.400, 0.30, "S11 · Lluvia de Mozzarella y Soplete Dorando Burbujas de Queso", "Soplete Queso", None),

    # Bloque 5: Corte y Montaje en Sartén Crepitante (2 Jump-Cuts + 1 Video)
    ("S12", "full", "image", 10.400, 10.800, None, "S12 · Costillar Glaseado Entero en Tabla con Cuchillo Chef Apoyado", "Cuchillo Listo", "knife_chop_wood.wav"),
    ("S13", "full", "image", 10.800, 11.200, None, "S13 · Costillas Cortadas en Abanico Mostrando Smoke Ring Rosado", "Corte Abanico", "knife_slice.wav"),
    ("S14", "full", "video", 11.200, 12.800, 0.35, "S14 · Pinzas Asientan Costillas sobre Lecho de Queso Crepitante", "Montaje en Sartén", None),

    # Bloque 6: Payoff Supremo y Cheese Pull Clímax (Video Veo 3.1)
    ("S15", "full", "video", 12.800, 15.500, 0.30, "S15 · Lluvia de Sésamo Negro, Cebollín e Hilo de Miel Tibia", "Toppings & Miel", None),
    ("S16", "full", "video", 15.500, 18.500, 0.20, "S16 · Payoff Supremo: Cheese Pull Infinito de 25cm con Vapor Vivo", "Cheese Pull Clímax", None),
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
        if code.upper() in ("S15", "S16"):
            foley_vol = "0.50"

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
            "assets_flow/MUSICA-VIDEO.mp3",
            "assets_flow/musica-video.mp3",
            "assets_flow/musica video.mp3",
            "assets/music-video.mp3",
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
                f'      <audio id="bgm-main" class="clip" src="{chosen_bgm}" data-start="0" data-duration="{TOTAL_DURATION}" data-track-index="99" data-volume="0.45" data-fx-chain="{bgm_fx_chain}"></audio>'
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
    print(f"BGM integrado: {f'SÍ ({chosen_bgm})' if chosen_bgm else 'NO'}")
    print(f"Generado exitosamente: {out_file}")


if __name__ == "__main__":
    use_bgm = "--no-bgm" not in sys.argv
    build_html(include_bgm=use_bgm)
