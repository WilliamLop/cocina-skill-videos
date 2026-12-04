#!/usr/bin/env python3
"""
Configuración del Episodio para HyperFrames — `personajes-cocina-3d` (Formato 3).
Proyecto: P021_bistec_costra_maillard
Duración íntegra: 54.367 s (11 clips intactos sin recortar, voz seca + Foley puro a -14.5 LUFS, cero BGM).

Uso:
  python3 projects/P021_bistec_costra_maillard/assemble.py
  python3 projects/P021_bistec_costra_maillard/assemble.py --raw
"""

import os
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))


def _find_skill_scripts_dir(start_dir):
    """Localiza `.agent/skills/personajes-cocina-3d/scripts` subiendo desde el episodio."""
    curr = start_dir
    for _ in range(8):
        candidate = os.path.join(curr, ".agent", "skills", "personajes-cocina-3d", "scripts")
        if os.path.isdir(candidate):
            return candidate
        parent = os.path.dirname(curr)
        if parent == curr:
            break
        curr = parent
    raise RuntimeError(
        "No se encontró '.agent/skills/personajes-cocina-3d/scripts'. "
        "Ejecuta este script dentro del workspace resetasfenbaru."
    )


SKILL_SCRIPTS_DIR = _find_skill_scripts_dir(PROJECT_DIR)
if SKILL_SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SKILL_SCRIPTS_DIR)

from build_hyperframes import build_episode

# ==============================================================================
# 1. CONFIGURACIÓN DEL EPISODIO
# ==============================================================================
PROJECT_NAME = "Corte / Bistec Jugoso con Costra Maillard (¡Deja de Hervir tu Carne!)"
TOTAL_DURATION = 54.367
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (54.367 s — TIEMPOS ÍNTEGROS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Dips-to-black de 0.14s (0.07s in + 0.07s out) al cambiar de estación.
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  5.292, 0.00, False, "50% 45%", [], "S01 · HOOK EXPLOSIVO: Carne gris hervida en sartén fría"),
    ("S02",  5.292, 10.071, 0.00, True,  "55% 48%", [(0.15, 1.80, 1.04, 0, 0), (3.40, 0.12, 1.09, 0, 0)], "S02 · Dúo diagnóstico: Don Corte y Doña Mantequilla"),
    ("S03", 10.071, 14.999, 0.00, False, "54% 48%", [(0.20, 1.80, 1.04, 0, 0), (4.00, 0.10, 1.10, 0, 0)], "S03 · Temperatura ambiente y regla de las pinzas"),
    ("S04", 14.999, 19.874, 0.00, True,  "50% 62%", [(0.15, 2.80, 1.05, 0, 0)], "S04 · Food Porn VO: Sal gruesa, pimienta y aceite"),
    ("S05", 19.874, 24.832, 0.00, False, "55% 50%", [(0.10, 1.40, 1.04, 0, 0)], "S05 · Food Porn VO: Hierro humeante, ajo y romero"),
    ("S06", 24.832, 29.790, 0.00, True,  "54% 46%", [(0.15, 2.00, 1.04, 0, 0), (3.70, 0.10, 1.10, 0, 0)], "S06 · Sellado Maillard: 190°C y costra caoba"),
    ("S07", 29.790, 35.059, 0.00, False, "52% 48%", [(0.20, 3.20, 1.05, 0, 0)], "S07 · Butter Basting con Doña Mantequilla"),
    ("S08", 35.059, 39.851, 0.00, True,  "52% 52%", [(0.20, 2.60, 1.04, 0, 0)], "S08 · Reposo sagrado de 5 min en rejilla"),
    ("S09", 39.851, 44.694, 0.00, True,  "50% 56%", [(0.20, 2.50, 1.05, 0, 0), (3.60, 0.10, 1.10, 0, 0)], "S09 · Clímax ASMR: Corte a contrapelo término medio"),
    ("S10", 44.694, 49.409, 0.00, False, "60% 48%", [(0.15, 1.80, 1.05, 0, 0), (2.40, 0.10, 1.09, 0, 0)], "S10 · Estado C triunfante y debate de cocción"),
    ("S11", 49.409, 54.367, 0.00, False, "55% 52%", [(0.40, 0.15, 1.05, 0, 0), (4.10, 0.12, 1.11, 0, 0)], "S11 · Twist final: Sabotaje humano con kétchup"),
]

MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 3. SUBTÍTULOS PALABRA POR PALABRA (calibrados sobre audio real 250-3500 Hz)
# ==============================================================================
def _offset_captions(offset_s, items):
    """Convierte tiempos locales de un plano a línea de tiempo global."""
    return [(round(offset_s + st, 3), round(offset_s + et, 3), word) for st, et, word in items]


CAPTIONS = (
    # S01 (0.000s - 5.292s): "sácame de aquí me estás hirviendo en agua gris parezco carne de hospital"
    _offset_captions(0.000, [
        (0.44, 0.84, "sácame"),
        (0.85, 1.06, "de"),
        (1.07, 1.50, "aquí"),
        (1.70, 1.92, "me"),
        (1.93, 2.26, "estás"),
        (2.27, 2.66, "hirviendo"),
        (2.67, 2.82, "en"),
        (2.83, 3.08, "agua"),
        (3.09, 3.38, "gris"),
        (3.72, 4.16, "parezco"),
        (4.17, 4.56, "carne"),
        (4.57, 4.76, "de"),
        (4.77, 5.21, "hospital"),
    ])
    # S02 (5.292s - 10.071s): "con razón quedas chicloso mi rey sartén fría y carne amontonada es sopa triste"
    + _offset_captions(5.292, [
        (0.16, 0.36, "con"),
        (0.37, 0.68, "razón"),
        (0.69, 1.00, "quedas"),
        (1.01, 1.42, "chicloso"),
        (1.43, 1.60, "mi"),
        (1.61, 1.88, "rey"),
        (2.18, 2.54, "sartén"),
        (2.55, 2.88, "fría"),
        (2.89, 3.00, "y"),
        (3.01, 3.34, "carne"),
        (3.35, 3.84, "amontonada"),
        (3.85, 4.02, "es"),
        (4.03, 4.32, "sopa"),
        (4.33, 4.64, "triste"),
    ])
    # S03 (10.071s - 14.999s): "media hora afuera de la nevera y jamás me pinches con tenedor usa pinzas"
    + _offset_captions(10.071, [
        (0.08, 0.38, "media"),
        (0.39, 0.64, "hora"),
        (0.65, 0.96, "afuera"),
        (0.97, 1.10, "de"),
        (1.11, 1.22, "la"),
        (1.23, 1.50, "nevera"),
        (1.80, 1.94, "y"),
        (1.95, 2.34, "jamás"),
        (2.35, 2.54, "me"),
        (2.55, 2.94, "pinches"),
        (2.95, 3.14, "con"),
        (3.15, 3.56, "tenedor"),
        (3.84, 4.14, "usa"),
        (4.15, 4.64, "pinzas"),
    ])
    # S04 (14.999s - 19.874s): "sal gruesa sin miedo pimienta recién molida y solo un hilo de aceite neutro"
    + _offset_captions(14.999, [
        (0.10, 0.32, "sal"),
        (0.33, 0.60, "gruesa"),
        (0.61, 0.78, "sin"),
        (0.79, 1.10, "miedo"),
        (1.58, 1.98, "pimienta"),
        (1.99, 2.36, "recién"),
        (2.37, 2.78, "molida"),
        (3.04, 3.16, "y"),
        (3.17, 3.42, "solo"),
        (3.43, 3.56, "un"),
        (3.57, 3.80, "hilo"),
        (3.81, 3.94, "de"),
        (3.95, 4.26, "aceite"),
        (4.27, 4.56, "neutro"),
    ])
    # S05 (19.874s - 24.832s): "hierro echando humo diente de ajo aplastado y romero fresco esperando el golpe"
    + _offset_captions(19.874, [
        (0.10, 0.44, "hierro"),
        (0.45, 0.84, "echando"),
        (0.85, 1.16, "humo"),
        (1.58, 1.90, "diente"),
        (1.91, 2.06, "de"),
        (2.07, 2.30, "ajo"),
        (2.31, 2.78, "aplastado"),
        (2.79, 2.90, "y"),
        (2.91, 3.18, "romero"),
        (3.19, 3.44, "fresco"),
        (3.84, 4.32, "esperando"),
        (4.33, 4.48, "el"),
        (4.49, 4.86, "golpe"),
    ])
    # S06 (24.832s - 29.790s): "ahí está ciento noventa grados sin moverme dos minutos siente esa costra"
    + _offset_captions(24.832, [
        (0.18, 0.40, "ahí"),
        (0.41, 0.68, "está"),
        (0.94, 1.26, "ciento"),
        (1.27, 1.64, "noventa"),
        (1.65, 2.02, "grados"),
        (2.03, 2.22, "sin"),
        (2.23, 2.62, "moverme"),
        (2.63, 2.84, "dos"),
        (2.85, 3.24, "minutos"),
        (3.60, 3.98, "siente"),
        (3.99, 4.24, "esa"),
        (4.25, 4.76, "costra"),
    ])
    # S07 (29.790s - 35.059s): "ahora entro yo papi baño de mantequilla espumosa con ajo y romero sin parar"
    + _offset_captions(29.790, [
        (0.04, 0.40, "ahora"),
        (0.41, 0.72, "entro"),
        (0.73, 0.94, "yo"),
        (0.95, 1.34, "papi"),
        (1.84, 2.16, "baño"),
        (2.17, 2.32, "de"),
        (2.33, 2.86, "mantequilla"),
        (2.87, 3.40, "espumosa"),
        (3.41, 3.64, "con"),
        (3.65, 3.90, "ajo"),
        (3.91, 4.02, "y"),
        (4.03, 4.38, "romero"),
        (4.39, 4.60, "sin"),
        (4.61, 4.98, "parar"),
    ])
    # S08 (35.059s - 39.851s): "cinco minutos quietecito en tabla antes de cortar o pierdes todo el jugo"
    + _offset_captions(35.059, [
        (0.08, 0.40, "cinco"),
        (0.41, 0.80, "minutos"),
        (0.81, 1.36, "quietecito"),
        (1.37, 1.52, "en"),
        (1.53, 1.88, "tabla"),
        (1.89, 2.26, "antes"),
        (2.27, 2.42, "de"),
        (2.43, 2.88, "cortar"),
        (3.36, 3.48, "o"),
        (3.49, 3.90, "pierdes"),
        (3.91, 4.18, "todo"),
        (4.19, 4.36, "el"),
        (4.37, 4.70, "jugo"),
    ])
    # S09 (39.851s - 44.694s): 0.00-1.25s ASMR puro del cuchillo + "escucha esa costra y se corta siempre a contrapelo"
    + _offset_captions(39.851, [
        (1.26, 1.76, "escucha"),
        (1.77, 2.06, "esa"),
        (2.07, 2.52, "costra"),
        (2.82, 2.94, "y"),
        (2.95, 3.12, "se"),
        (3.13, 3.48, "corta"),
        (3.49, 3.94, "siempre"),
        (3.95, 4.08, "a"),
        (4.09, 4.64, "contrapelo"),
    ])
    # S10 (44.694s - 49.409s): "mírame ese rosado perfecto término medio jugoso o suela bien cocida"
    + _offset_captions(44.694, [
        (0.02, 0.48, "mírame"),
        (0.49, 0.78, "ese"),
        (0.79, 1.26, "rosado"),
        (1.27, 1.84, "perfecto"),
        (2.40, 2.86, "término"),
        (2.87, 3.22, "medio"),
        (3.23, 3.68, "jugoso"),
        (3.69, 3.82, "o"),
        (3.83, 4.12, "suela"),
        (4.13, 4.32, "bien"),
        (4.33, 4.62, "cocida"),
    ])
    # S11 (49.409s - 54.367s): 0.30s puff de botella + "qué haces con esa salsa de tomate ni se te ocurra echarme kétchup nooo"
    + _offset_captions(49.409, [
        (0.62, 0.80, "qué"),
        (0.81, 1.08, "haces"),
        (1.09, 1.26, "con"),
        (1.27, 1.48, "esa"),
        (1.49, 1.78, "salsa"),
        (1.79, 1.92, "de"),
        (1.93, 2.24, "tomate"),
        (2.40, 2.54, "ni"),
        (2.55, 2.68, "se"),
        (2.69, 2.82, "te"),
        (2.83, 3.18, "ocurra"),
        (3.19, 3.54, "echarme"),
        (3.55, 3.92, "kétchup"),
        (4.20, 4.94, "nooo"),
    ])
)


if __name__ == "__main__":
    use_music = ("--no-bgm" not in sys.argv) if MUSIC_CUES else ("--with-bgm" in sys.argv)
    build_episode(
        project_dir=PROJECT_DIR,
        project_name=PROJECT_NAME,
        total_duration=TOTAL_DURATION,
        shots=SHOTS,
        captions=CAPTIONS,
        enable_captions=ENABLE_CAPTIONS,
        voice_foley_vol=VOICE_FOLEY_VOL,
        default_media_start=DEFAULT_MEDIA_START,
        use_color_grade=USE_COLOR_GRADE and ("--raw" not in sys.argv),
        include_bgm=use_music,
        music_cues=MUSIC_CUES,
        voice_tracks=VOICE_TRACKS,
        shot_vol_overrides=SHOT_VOL_OVERRIDES,
    )
