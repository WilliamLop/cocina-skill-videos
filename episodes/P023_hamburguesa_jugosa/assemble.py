#!/usr/bin/env python3
"""
Configuración del Episodio P023 (Hamburguesa Gruesa Ultra Jugosa 80/20) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 59.355 s (12 clips calibrados con analyze_episode.py, voz seca + Foley puro a -14.5 LUFS, cero BGM).

Uso:
  python3 projects/P023_hamburguesa_jugosa/assemble.py
  python3 projects/P023_hamburguesa_jugosa/assemble.py --raw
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
PROJECT_NAME = "Hamburguesa Gruesa Ultra Jugosa 80/20 (¡Deja de Exprimirla!)"
TOTAL_DURATION = 59.355
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (59.355 s — TIEMPOS ÍNTEGROS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Dips-to-black de 0.14s solo al cambiar de estación (S02, S05, S09).
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.875, 0.00, False, "50% 42%", [], "S01 · HOOK EXPLOSIVO: Medallón gris aplastado por espátula (S01_END->S01)"),
    ("S02",  4.875,  9.718, 0.00, True,  "55% 48%", [(0.15, 1.80, 1.05, 0, 0), (3.40, 0.12, 1.10, 0, 0)], "S02 · Dúo diagnóstico: Don Medallón y Don Cheddar vs huevo/pan rallado"),
    ("S03",  9.718, 14.718, 0.00, False, "60% 45%", [(0.15, 2.20, 1.05, 0, 0)], "S03 · Food Porn VO: Carne 80/20 formada sin amasar ni sal por dentro"),
    ("S04", 14.718, 19.718, 0.00, False, "50% 46%", [(0.50, 1.60, 1.05, 0, 0), (3.80, 0.12, 1.09, 0, 0)], "S04 · Físico: El truco del hoyuelo con el pulgar + sal por fuera"),
    ("S05", 19.718, 24.718, 0.00, True,  "50% 54%", [(0.15, 2.00, 1.05, 0, 0), (3.40, 0.12, 1.09, 0, 0)], "S05 · Food Porn VO: Sellado Maillard en plancha caliente sin aplastar"),
    ("S06", 24.718, 29.539, 0.00, False, "50% 44%", [(0.15, 1.80, 1.05, 0, 0), (3.40, 0.10, 1.09, 0, 0)], "S06 · Estado C: Don Medallón con costra Maillard oscura sellada"),
    ("S07", 29.539, 34.539, 0.00, False, "54% 40%", [(0.15, 1.80, 1.05, 0, 0)], "S07 · Dúo: Don Cheddar + gota de agua y tapa para fundir al vapor"),
    ("S08", 34.539, 39.539, 0.00, False, "50% 56%", [(0.15, 2.20, 1.05, 0, 0)], "S08 · Food Porn VO: Cheddar fundido como manto + pan brioche tostado"),
    ("S09", 39.539, 44.539, 0.00, True,  "58% 48%", [(0.15, 1.80, 1.05, 0, 0), (3.30, 0.12, 1.09, 0, 0)], "S09 · Dúo Estado C: Don Medallón con capa cheddar junto a burger armada"),
    ("S10", 44.539, 49.497, 0.00, False, "50% 48%", [(0.20, 2.40, 1.05, 0, 0)], "S10 · Clímax ASMR (1.18s silencio): Corte a la mitad revelando jugo real"),
    ("S11", 49.497, 54.397, 0.00, False, "50% 48%", [(0.20, 1.80, 1.05, 0, 0), (3.25, 0.12, 1.09, 0, 0)], "S11 · Estado C 3/4: Pregunta debate gruesa jugosa vs smash"),
    ("S12", 54.397, 59.355, 0.00, False, "55% 48%", [(0.45, 0.14, 1.05, 0, 0), (4.35, 0.12, 1.12, 0, 0)], "S12 · Twist Final: Manos bajando a aplastarla para el video -> loop S01"),
]

MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 3. SUBTÍTULOS PALABRA POR PALABRA (calibrados sobre banda vocal 250-3500 Hz)
# ==============================================================================
def _offset_captions(offset_s, items):
    """Convierte tiempos locales de un plano a línea de tiempo global."""
    return [(round(offset_s + st, 3), round(offset_s + et, 3), word) for st, et, word in items]


CAPTIONS = (
    # S01 (0.000s - 4.875s): "para ya me estás exprimiendo todo el jugo con esa espátula parezco pelota de goma"
    _offset_captions(0.000, [
        (0.04, 0.36, "para"),
        (0.40, 0.76, "ya"),
        (0.98, 1.14, "me"),
        (1.15, 1.36, "estás"),
        (1.50, 1.94, "exprimiendo"),
        (1.95, 2.24, "todo"),
        (2.25, 2.36, "el"),
        (2.37, 2.62, "jugo"),
        (2.63, 2.75, "con"),
        (2.76, 2.90, "esa"),
        (3.02, 3.46, "espátula"),
        (3.56, 3.94, "parezco"),
        (3.95, 4.32, "pelota"),
        (4.33, 4.46, "de"),
        (4.47, 4.79, "goma"),
    ])
    # S02 (4.875s - 9.718s): "huevo y pan rallado soy hamburguesa no albóndiga y la carne va ochenta veinte"
    + _offset_captions(4.875, [
        (0.10, 0.42, "huevo"),
        (0.43, 0.52, "y"),
        (0.53, 0.76, "pan"),
        (0.77, 1.12, "rallado"),
        (1.50, 1.74, "soy"),
        (1.75, 2.32, "hamburguesa"),
        (2.38, 2.58, "no"),
        (2.62, 3.14, "albóndiga"),
        (3.36, 3.52, "y"),
        (3.53, 3.68, "la"),
        (3.69, 4.04, "carne"),
        (4.12, 4.26, "va"),
        (4.32, 4.64, "ochenta"),
        (4.65, 4.82, "veinte"),
    ])
    # S03 (9.718s - 14.718s): "carne molida ochenta veinte sin amasar duro y jamás le pongas sal por dentro"
    + _offset_captions(9.718, [
        (0.14, 0.44, "carne"),
        (0.45, 0.82, "molida"),
        (0.83, 1.22, "ochenta"),
        (1.23, 1.60, "veinte"),
        (1.90, 2.08, "sin"),
        (2.09, 2.48, "amasar"),
        (2.49, 2.84, "duro"),
        (3.04, 3.14, "y"),
        (3.15, 3.48, "jamás"),
        (3.49, 3.62, "le"),
        (3.63, 3.92, "pongas"),
        (3.93, 4.14, "sal"),
        (4.15, 4.32, "por"),
        (4.33, 4.64, "dentro"),
    ])
    # S04 (14.718s - 19.718s): "ojo al truco un hoyuelo en el centro para no inflarme y sal solo por fuera"
    + _offset_captions(14.718, [
        (0.60, 0.84, "ojo"),
        (0.85, 0.98, "al"),
        (0.99, 1.28, "truco"),
        (1.64, 1.80, "un"),
        (1.81, 2.18, "hoyuelo"),
        (2.19, 2.30, "en"),
        (2.31, 2.42, "el"),
        (2.43, 2.72, "centro"),
        (2.73, 2.94, "para"),
        (2.95, 3.08, "no"),
        (3.09, 3.44, "inflarme"),
        (3.80, 3.92, "y"),
        (3.93, 4.14, "sal"),
        (4.15, 4.40, "solo"),
        (4.41, 4.58, "por"),
        (4.59, 4.86, "fuera"),
    ])
    # S05 (19.718s - 24.718s): "plancha bien caliente sella tres minutos sin tocar y prohibido aplastarme después"
    + _offset_captions(19.718, [
        (0.08, 0.40, "plancha"),
        (0.41, 0.66, "bien"),
        (0.67, 1.20, "caliente"),
        (1.58, 1.86, "sella"),
        (1.87, 2.06, "tres"),
        (2.07, 2.48, "minutos"),
        (2.58, 2.80, "sin"),
        (2.81, 3.34, "tocar"),
        (3.44, 3.56, "y"),
        (3.57, 3.96, "prohibido"),
        (3.97, 4.48, "aplastarme"),
        (4.49, 4.78, "después"),
    ])
    # S06 (24.718s - 29.539s): "mira esa costra caramelizada así todo el jugo se queda atrapado aquí adentro"
    + _offset_captions(24.718, [
        (0.12, 0.46, "mira"),
        (0.47, 0.68, "esa"),
        (0.69, 1.12, "costra"),
        (1.13, 2.02, "caramelizada"),
        (2.28, 2.50, "así"),
        (2.51, 2.74, "todo"),
        (2.75, 2.86, "el"),
        (2.87, 3.24, "jugo"),
        (3.44, 3.58, "se"),
        (3.59, 3.82, "queda"),
        (3.83, 4.14, "atrapado"),
        (4.15, 4.32, "aquí"),
        (4.33, 4.52, "adentro"),
    ])
    # S07 (29.539s - 34.539s): "mi turno rey unas gotitas de agua y tapa treinta segundos para fundirme perfecto"
    + _offset_captions(29.539, [
        (0.04, 0.22, "mi"),
        (0.23, 0.58, "turno"),
        (0.59, 0.94, "rey"),
        (1.36, 1.64, "unas"),
        (1.65, 2.02, "gotitas"),
        (2.03, 2.16, "de"),
        (2.17, 2.54, "agua"),
        (2.58, 2.70, "y"),
        (2.71, 3.02, "tapa"),
        (3.03, 3.36, "treinta"),
        (3.37, 3.84, "segundos"),
        (3.90, 4.08, "para"),
        (4.09, 4.42, "fundirme"),
        (4.43, 4.68, "perfecto"),
    ])
    # S08 (34.539s - 39.539s): "vapor mágico cheddar fundido como manto y pan brioche bien tostado en mantequilla"
    + _offset_captions(34.539, [
        (0.12, 0.52, "vapor"),
        (0.53, 0.94, "mágico"),
        (1.22, 1.56, "cheddar"),
        (1.57, 2.00, "fundido"),
        (2.01, 2.26, "como"),
        (2.27, 2.60, "manto"),
        (2.80, 2.92, "y"),
        (2.93, 3.16, "pan"),
        (3.17, 3.48, "brioche"),
        (3.56, 3.80, "bien"),
        (3.81, 4.20, "tostado"),
        (4.21, 4.38, "en"),
        (4.39, 4.91, "mantequilla"),
    ])
    # S09 (39.539s - 44.539s): "qué belleza de altura cero pelota gris esto sí es hamburguesa de verdad"
    + _offset_captions(39.539, [
        (0.18, 0.38, "qué"),
        (0.42, 0.86, "belleza"),
        (0.87, 1.04, "de"),
        (1.05, 1.68, "altura"),
        (2.10, 2.36, "cero"),
        (2.37, 2.68, "pelota"),
        (2.69, 2.98, "gris"),
        (3.18, 3.36, "esto"),
        (3.37, 3.52, "sí"),
        (3.53, 3.72, "es"),
        (3.73, 4.24, "hamburguesa"),
        (4.25, 4.42, "de"),
        (4.43, 4.86, "verdad"),
    ])
    # S10 (44.539s - 49.497s): 0.00-1.18s ASMR puro + "escucha ese pan y mira cómo corre el jugo sin apretarla"
    + _offset_captions(44.539, [
        (1.18, 1.50, "escucha"),
        (1.51, 1.72, "ese"),
        (1.73, 2.04, "pan"),
        (2.44, 2.56, "y"),
        (2.57, 2.80, "mira"),
        (2.81, 3.04, "cómo"),
        (3.05, 3.36, "corre"),
        (3.37, 3.50, "el"),
        (3.51, 3.78, "jugo"),
        (3.84, 4.08, "sin"),
        (4.09, 4.58, "apretarla"),
    ])
    # S11 (49.497s - 54.397s): "dígame la verdad ahora hamburguesa gruesa jugosa o smash delgadita crujiente"
    + _offset_captions(49.497, [
        (0.28, 0.58, "dígame"),
        (0.59, 0.72, "la"),
        (0.73, 0.98, "verdad"),
        (0.99, 1.24, "ahora"),
        (1.56, 2.16, "hamburguesa"),
        (2.17, 2.54, "gruesa"),
        (2.55, 3.02, "jugosa"),
        (3.28, 3.40, "o"),
        (3.41, 3.76, "smash"),
        (3.77, 4.32, "delgadita"),
        (4.33, 4.86, "crujiente"),
    ])
    # S12 (54.397s - 59.355s): 0.00-0.50s caída manos + "epa quietas esas manos no la aplastes para el video nooo"
    + _offset_captions(54.397, [
        (0.50, 0.80, "epa"),
        (0.92, 1.38, "quietas"),
        (1.52, 1.72, "esas"),
        (1.76, 2.16, "manos"),
        (2.17, 2.36, "no"),
        (2.37, 2.52, "la"),
        (2.80, 3.22, "aplastes"),
        (3.23, 3.44, "para"),
        (3.45, 3.58, "el"),
        (3.59, 4.26, "video"),
        (4.44, 4.94, "nooo"),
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
