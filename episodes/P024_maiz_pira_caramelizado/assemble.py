#!/usr/bin/env python3
"""
Configuración del Episodio P024 (Maíz Pira Caramelizado de Cine) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 57.955 s (12 clips calibrados -> 15 cortes con jump-cuts S04a/b/c y S08a/b,
voz seca + Foley puro a -14.5 LUFS, etalonaje inteligente golden_pop desde S08, cero BGM).

Uso:
  python3 projects/P024_maiz_pira_caramelizado/assemble.py
  python3 projects/P024_maiz_pira_caramelizado/assemble.py --raw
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
PROJECT_NAME = "Maíz Pira Caramelizado de Cine (De Carbón Rompe-Muelas a Vidrio Crocante)"
TOTAL_DURATION = 57.955
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Color grade aplicado: --preset inteligente --golden-from 8
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (57.955 s — 15 CORTES CALIBRADOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Jump-cuts en S04 (S04a/b/c) y S08 (S08a/b) cortados en pausas naturales.
#   - S10 conserva 0.00–1.55s iniciales de ASMR puro (video 7ac0b298 + audio fca496a6).
#   - Dips-to-black de 0.14s en pausas de estación (S02, S03, S05, S08a, S10).
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.885, 0.00, False, "50% 42%", [], "S01 · HOOK DESASTRE: Carbón rompe-muelas en la olla (S01_END->S01)"),
    ("S02",  4.885,  9.735, 0.00, True,  "60% 48%", [(0.15, 1.80, 1.05, 0, 0), (3.45, 0.12, 1.10, 0, 0)], "S02 · Dúo diagnóstico: Azúcar y maíz crudos juntos"),
    ("S03",  9.735, 14.555, 0.00, True,  "35% 42%", [(0.20, 1.80, 1.05, 0, 0), (3.85, 0.12, 1.10, 0, 0)], "S03 · Don Crispeto físico: Aceite tibio y 3 granos testigo"),
    ("S04a", 14.555, 15.595, 0.00, False, "50% 56%", [(0.05, 0.90, 1.05, 0, 0)], "S04a · Jump-cut #1: Explotan los 3 granos testigo"),
    ("S04b", 15.595, 17.555, 1.04, False, "50% 50%", [(0.00, 0.08, 1.07, 0, 0), (0.80, 1.00, 1.10, 0, 0)], "S04b · Jump-cut #2: Lluvia de maíz y tapa de vidrio"),
    ("S04c", 17.555, 19.440, 3.00, False, "50% 54%", [(0.14, 0.10, 1.10, 0, 0), (0.75, 1.00, 1.05, 0, 0)], "S04c · Jump-cut #3: ¡BOOM! Olla llena de crispetas blancas"),
    ("S05",  19.440, 24.283, 0.00, True,  "64% 46%", [(0.10, 0.12, 1.07, 0, 0), (1.40, 1.80, 1.05, 0, 0)], "S05 · Dúo cacerola: ¡Quieta esa cuchara!"),
    ("S06",  24.283, 28.833, 0.25, False, "50% 55%", [(0.15, 2.20, 1.06, 0, 0), (3.60, 0.12, 1.10, 0, 0)], "S06 · Food Porn VO #2: Girar olla hasta tono ámbar dorado"),
    ("S07",  28.833, 33.733, 0.00, False, "50% 48%", [(0.20, 1.80, 1.05, 0, 0), (3.00, 0.12, 1.09, 0, 0)], "S07 · Dúo secreto cine: Mantequilla y bicarbonato"),
    ("S08a", 33.733, 36.123, 0.00, True,  "50% 55%", [(0.15, 1.60, 1.05, 0, 0)], "S08a · Jump-cut #1: Baño con espuma de caramelo en bowl"),
    ("S08b", 36.123, 38.633, 2.39, False, "50% 56%", [(0.00, 0.08, 1.06, 0, 0), (0.60, 1.60, 1.09, 0, 0)], "S08b · Jump-cut #2: Extendido en papel pergamino"),
    ("S09",  38.633, 43.476, 0.00, False, "50% 42%", [(0.20, 1.80, 1.05, 0, 0), (2.40, 0.12, 1.10, 0, 0)], "S09 · Don Crispeto Estado C: Joya de caramelo vítreo"),
    ("S10",  43.476, 48.434, 0.00, True,  "50% 48%", [(1.60, 2.40, 1.06, 0, 0)], "S10 · Clímax ASMR (0.0-1.5s CRACK vítreo + VO)"),
    ("S11",  48.434, 53.134, 0.00, False, "50% 40%", [(0.20, 1.80, 1.05, 0, 0), (2.40, 0.10, 1.09, 0, 0)], "S11 · Estado C 3/4 + Debate: ¿Caramelo dulce o mantequilla con sal?"),
    ("S12",  53.134, 57.955, 0.00, False, "52% 45%", [(0.65, 0.12, 1.07, 0, 0), (4.20, 0.12, 1.12, 0, 0)], "S12 · Twist Final: Sabotaje de los trailers + corte en bucle"),
]

# ==============================================================================
# 3. MÚSICA POR MOMENTOS Y VOZ ELEVENLABS (Opcional)
# ==============================================================================
MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD (calibrados sobre banda vocal 250-3500 Hz)
# ==============================================================================
def _offset_captions(offset_s, items):
    """Convierte tiempos locales de un plano a línea de tiempo global."""
    return [(round(offset_s + st, 3), round(offset_s + et, 3), word) for st, et, word in items]


CAPTIONS = (
    # S01 (0.000s - 4.885s): "nooo pagas fortuna en el cine porque en casa te sale carbón rompe muelas"
    _offset_captions(0.000, [
        (0.06, 0.80, "nooo"),
        (1.16, 1.42, "pagas"),
        (1.52, 1.92, "fortuna"),
        (1.93, 2.04, "en"),
        (2.05, 2.14, "el"),
        (2.22, 2.46, "cine"),
        (2.50, 2.65, "porque"),
        (2.67, 2.80, "en"),
        (2.86, 3.14, "casa"),
        (3.20, 3.32, "te"),
        (3.34, 3.76, "sale"),
        (3.85, 4.22, "carbón"),
        (4.30, 4.45, "rompe"),
        (4.46, 4.78, "muelas"),
    ])
    # S02 (4.885s - 9.735s, dip_in=True): "obvio genio si metes azúcar y maíz juntos desde cero me quemas antes de reventar"
    + _offset_captions(4.885, [
        (0.10, 0.50, "obvio"),
        (0.54, 0.96, "genio"),
        (1.24, 1.44, "si"),
        (1.45, 1.72, "metes"),
        (1.80, 2.28, "azúcar"),
        (2.42, 2.56, "y"),
        (2.60, 2.84, "maíz"),
        (3.04, 3.28, "juntos"),
        (3.44, 3.60, "desde"),
        (3.64, 3.90, "cero"),
        (3.94, 4.06, "me"),
        (4.07, 4.30, "quemas"),
        (4.31, 4.46, "antes"),
        (4.47, 4.56, "de"),
        (4.58, 4.76, "reventar"),
    ])
    # S03 (9.735s - 14.555s, dip_in=True): "vea pues aceite tibio y tres granos testigo cuando estallen los tres ahí sí vamos"
    + _offset_captions(9.735, [
        (0.14, 0.32, "vea"),
        (0.36, 0.50, "pues"),
        (0.80, 1.10, "aceite"),
        (1.12, 1.26, "tibio"),
        (1.30, 1.42, "y"),
        (1.43, 1.64, "tres"),
        (1.74, 2.02, "granos"),
        (2.04, 2.34, "testigo"),
        (2.40, 2.68, "cuando"),
        (3.08, 3.54, "estallen"),
        (3.55, 3.78, "los"),
        (3.86, 4.10, "tres"),
        (4.18, 4.32, "ahí"),
        (4.33, 4.46, "sí"),
        (4.47, 4.72, "vamos"),
    ])
    # S04a/b/c (14.555s - 19.440s): "entra todo el maíz agitas con tapa puesta y boom ni un grano duro"
    + _offset_captions(14.555, [
        (0.02, 0.28, "entra"),
        (0.34, 0.56, "todo"),
        (0.57, 0.68, "el"),
        (0.69, 0.90, "maíz"),
        (1.20, 1.60, "agitas"),
        (1.66, 1.84, "con"),
        (1.85, 2.26, "tapa"),
        (2.34, 2.86, "puesta"),
        (3.15, 3.24, "y"),
        (3.25, 3.52, "boom"),
        (3.76, 3.96, "ni"),
        (3.97, 4.08, "un"),
        (4.09, 4.36, "grano"),
        (4.37, 4.68, "duro"),
    ])
    # S05 (19.440s - 24.283s, dip_in=True): "quieta esa cuchara azúcar con chorrito de agua cero revolver o me vuelvo arena"
    + _offset_captions(19.440, [
        (0.10, 0.46, "quieta"),
        (0.64, 0.80, "esa"),
        (0.81, 1.08, "cuchara"),
        (1.26, 1.56, "azúcar"),
        (1.66, 1.78, "con"),
        (1.79, 2.28, "chorrito"),
        (2.29, 2.38, "de"),
        (2.40, 2.76, "agua"),
        (2.79, 2.94, "cero"),
        (3.18, 3.74, "revolver"),
        (3.75, 3.84, "o"),
        (3.85, 3.96, "me"),
        (3.97, 4.32, "vuelvo"),
        (4.34, 4.72, "arena"),
    ])
    # S06 (24.283s - 28.833s, media_start=0.25): "solo giras la olla suave hasta que tome este tono ámbar dorado brillante"
    + _offset_captions(24.283, [
        (0.22, 0.50, "solo"),
        (0.55, 0.84, "giras"),
        (0.85, 0.98, "la"),
        (0.99, 1.26, "olla"),
        (1.32, 1.84, "suave"),
        (2.14, 2.44, "hasta"),
        (2.64, 2.78, "que"),
        (2.79, 2.94, "tome"),
        (3.04, 3.24, "este"),
        (3.25, 3.48, "tono"),
        (3.50, 3.78, "ámbar"),
        (3.80, 4.14, "dorado"),
        (4.16, 4.38, "brillante"),
    ])
    # S07 (28.833s - 33.733s): "fuego fuera mantequilla y pizca de bicarbonato espuma aérea que jamás parte muelas"
    + _offset_captions(28.833, [
        (0.18, 0.44, "fuego"),
        (0.50, 0.78, "fuera"),
        (0.82, 1.48, "mantequilla"),
        (1.49, 1.58, "y"),
        (1.64, 1.84, "pizca"),
        (1.85, 1.98, "de"),
        (1.99, 2.74, "bicarbonato"),
        (2.84, 3.28, "espuma"),
        (3.29, 3.66, "aérea"),
        (3.82, 3.96, "que"),
        (3.97, 4.18, "jamás"),
        (4.19, 4.38, "parte"),
        (4.39, 4.72, "muelas"),
    ])
    # S08a/b (33.733s - 38.633s, dip_in=True): "bañas rápido extiendes en papel pergamino y dejas enfriar cinco minutos para que cristalice"
    + _offset_captions(33.733, [
        (0.08, 0.46, "bañas"),
        (0.52, 0.76, "rápido"),
        (1.10, 1.56, "extiendes"),
        (1.57, 1.74, "en"),
        (1.78, 2.02, "papel"),
        (2.03, 2.34, "pergamino"),
        (2.44, 2.54, "y"),
        (2.55, 2.78, "dejas"),
        (2.79, 3.04, "enfriar"),
        (3.05, 3.30, "cinco"),
        (3.31, 3.62, "minutos"),
        (3.63, 3.80, "para"),
        (3.82, 3.94, "que"),
        (3.98, 4.74, "cristalice"),
    ])
    # S09 (38.633s - 43.476s): "mírame este brillo de película parezco joya de caramelo y cero pegote en los dedos"
    + _offset_captions(38.633, [
        (0.08, 0.44, "mírame"),
        (0.50, 0.78, "este"),
        (0.82, 1.06, "brillo"),
        (1.09, 1.20, "de"),
        (1.21, 1.72, "película"),
        (2.02, 2.30, "parezco"),
        (2.32, 2.58, "joya"),
        (2.59, 2.72, "de"),
        (2.73, 3.24, "caramelo"),
        (3.25, 3.36, "y"),
        (3.39, 3.56, "cero"),
        (3.59, 3.88, "pegote"),
        (3.89, 4.02, "en"),
        (4.03, 4.22, "los"),
        (4.24, 4.58, "dedos"),
    ])
    # S10 (43.476s - 48.434s, dip_in=True, 0.00-1.64s ASMR puro): "escucha ese vidrio crujiente por fuera nube por dentro pura magia en casa"
    + _offset_captions(43.476, [
        (1.64, 2.04, "escucha"),
        (2.05, 2.22, "ese"),
        (2.23, 2.40, "vidrio"),
        (2.44, 2.78, "crujiente"),
        (2.79, 2.94, "por"),
        (2.95, 3.16, "fuera"),
        (3.18, 3.38, "nube"),
        (3.39, 3.54, "por"),
        (3.58, 3.78, "dentro"),
        (3.88, 4.10, "pura"),
        (4.11, 4.38, "magia"),
        (4.39, 4.52, "en"),
        (4.53, 4.74, "casa"),
    ])
    # S11 (48.434s - 53.134s): "confiesa sin pena en el cine eres equipo caramelo dulce o mantequilla con sal"
    + _offset_captions(48.434, [
        (0.02, 0.44, "confiesa"),
        (0.45, 0.68, "sin"),
        (0.74, 1.00, "pena"),
        (1.24, 1.36, "en"),
        (1.37, 1.48, "el"),
        (1.54, 1.84, "cine"),
        (1.88, 2.18, "eres"),
        (2.38, 2.66, "equipo"),
        (2.67, 3.08, "caramelo"),
        (3.10, 3.34, "dulce"),
        (3.48, 3.60, "o"),
        (3.61, 4.12, "mantequilla"),
        (4.14, 4.30, "con"),
        (4.34, 4.54, "sal"),
    ])
    # S12 (53.134s - 57.955s): "epa quieto ya te las estás comiendo y ni han terminado los trailers nooo"
    + _offset_captions(53.134, [
        (0.68, 0.84, "epa"),
        (0.86, 1.04, "quieto"),
        (1.12, 1.28, "ya"),
        (1.32, 1.46, "te"),
        (1.47, 1.58, "las"),
        (1.59, 1.82, "estás"),
        (1.83, 2.18, "comiendo"),
        (2.22, 2.34, "y"),
        (2.35, 2.48, "ni"),
        (2.49, 2.64, "han"),
        (2.65, 3.10, "terminado"),
        (3.11, 3.30, "los"),
        (3.31, 3.96, "trailers"),
        (4.24, 4.82, "nooo"),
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
