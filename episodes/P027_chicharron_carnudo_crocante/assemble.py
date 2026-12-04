#!/usr/bin/env python3
"""
Configuración del Episodio P027 (Chicharrón Carnudo Ultra Crocante) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 58.580 s (12 clips calibrados -> 15 cortes con jump-cuts S04a/b/c y S08a/b,
voz seca + Foley puro a -14.5 LUFS, etalonaje inteligente golden_pop desde S08, cero BGM).

Uso:
  python3 projects/P027_chicharron_carnudo_crocante/assemble.py
  python3 projects/P027_chicharron_carnudo_crocante/assemble.py --raw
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
PROJECT_NAME = "Chicharrón Carnudo Ultra Crocante (Cero Aceite Extra ni Salpicaduras)"
TOTAL_DURATION = 58.580
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Color grade aplicado: --preset inteligente --golden-from 8
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (58.580 s — 15 CORTES CALIBRADOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - S02 incluye +140ms de respiro limpio al cierre (4.980s) para que "estufa"
#     termine íntegra antes del fade-out de pista y el dip-to-black de S03.
#   - Jump-cuts en S04 (S04a/b/c en 1.625s y 2.800s) y S08 (S08a/b en 2.375s)
#     cortados exactamente dentro de pausas vocales y cambios de plano.
#   - S10 conserva íntegros 0.00–1.35s de ASMR CRACK puro (sin voz -> Portada #2).
#   - S12 conserva íntegros 0.00–0.54s de chorro de limón y corta en el grito final.
#   - Dips-to-black de 0.14s solo en cambios de estación (S02, S03, S05, S07, S09, S10).
#   - origin y cam_moves calibrados sobre grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.715, 0.000, False, "50% 42%", [], "S01 · HOOK DESASTRE: Aceite metralla y cuero de caucho"),
    ("S02",  4.715,  9.695, 0.000, True,  "68% 46%", [(0.20, 1.80, 1.05, 0, 0), (3.05, 0.12, 1.10, 0, 0)], "S02 · Dúo diagnóstico: Tocino frío en aceite hirviendo"),
    ("S03",  9.695, 14.595, 0.000, True,  "55% 40%", [(0.20, 1.80, 1.05, 0, 0), (3.25, 0.12, 1.09, 0, 0)], "S03 · Don Chicharrón: Cortes en cuadros sin romper el cuero"),
    ("S04a", 14.595, 16.220, 0.000, False, "50% 56%", [(0.10, 1.30, 1.05, 0, 0)], "S04a · Jump-cut #1: Cortes firmes hasta la grasa"),
    ("S04b", 16.220, 17.395, 1.625, False, "50% 54%", [(0.00, 0.08, 1.07, 0, 0)], "S04b · Jump-cut #2: Sal gruesa en la carne"),
    ("S04c", 17.395, 19.545, 2.800, False, "50% 55%", [(0.49, 0.08, 1.09, 0, 0), (0.80, 1.10, 1.04, 0, 0)], "S04c · Jump-cut #3: Bicarbonato solo sobre la piel"),
    ("S05",  19.545, 24.495, 0.000, True,  "66% 62%", [(0.20, 1.80, 1.05, 0, 0), (2.35, 0.12, 1.09, 0, 0)], "S05 · Dúo sartén: Guarda el aceite, arranque con agua y cuero abajo"),
    ("S06",  24.495, 29.395, 0.000, False, "50% 58%", [(0.15, 2.20, 1.05, 0, 0)], "S06 · Food Porn VO #2: Agua cocina tierno y derrite grasa propia"),
    ("S07",  29.395, 34.215, 0.000, True,  "70% 42%", [(0.20, 1.80, 1.05, 0, 0), (3.65, 0.12, 1.09, 0, 0)], "S07 · Dúo sartén: Agua seca, fuego medio para galleta dorada"),
    ("S08a", 34.215, 36.590, 0.000, False, "52% 50%", [(0.15, 1.80, 1.05, 0, 0)], "S08a · Jump-cut #1: Cuero soplando en burbujas doradas"),
    ("S08b", 36.590, 39.165, 2.375, False, "52% 52%", [(0.00, 0.08, 1.07, 0, 0), (0.60, 1.50, 1.04, 0, 0)], "S08b · Jump-cut #2: Pinzas pasando a rejilla a reposar"),
    ("S09",  39.165, 43.985, 0.000, True,  "46% 48%", [(0.35, 1.40, 1.04, 0, 0), (2.85, 0.12, 1.07, 0, 0)], "S09 · Don Chicharrón Estado C armadura de oro (L17)"),
    ("S10",  43.985, 48.935, 0.000, True,  "50% 52%", [(1.50, 2.50, 1.06, 0, 0)], "S10 · Clímax ASMR (0.0-1.35s CRACK + vapor) + VO"),
    ("S11",  48.935, 53.625, 0.000, False, "46% 46%", [(0.20, 1.50, 1.04, 0, 0), (3.55, 0.12, 1.07, 0, 0)], "S11 · Estado C 3/4 + Debate: ¿Arepa o patacón y limón sí o no?"),
    ("S12",  53.625, 58.580, 0.000, False, "50% 52%", [(0.54, 0.10, 1.06, 0, 0), (4.36, 0.12, 1.11, 0, 0)], "S12 · Twist Arquetipo 1: Ataque de Don Limón + corte en bucle"),
]

# ==============================================================================
# 3. MÚSICA POR MOMENTOS Y VOZ ELEVENLABS (Opcional)
# ==============================================================================
MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD (166 palabras calibradas sobre banda vocal + F0)
# ==============================================================================
def _offset_captions(offset_s, items):
    """Convierte tiempos locales de un plano a línea de tiempo global."""
    return [(round(offset_s + st, 3), round(offset_s + et, 3), word) for st, et, word in items]


CAPTIONS = (
    # S01 (0.000s - 4.715s): "auch el aceite te salta como metralla y mi cuero queda duro como caucho"
    _offset_captions(0.000, [
        (0.14, 0.56, "auch"),
        (0.88, 1.00, "el"),
        (1.00, 1.36, "aceite"),
        (1.40, 1.52, "te"),
        (1.54, 1.86, "salta"),
        (1.90, 2.04, "como"),
        (2.04, 2.40, "metralla"),
        (2.46, 2.54, "y"),
        (2.54, 2.68, "mi"),
        (2.70, 3.02, "cuero"),
        (3.06, 3.36, "queda"),
        (3.40, 3.88, "duro"),
        (3.94, 4.16, "como"),
        (4.20, 4.63, "caucho"),
    ])
    # S02 (4.715s - 9.695s, dip_in=True): "pues claro campeón lo tiras frío en aceite hirviendo y pum balacera en la estufa"
    + _offset_captions(4.715, [
        (0.19, 0.36, "pues"),
        (0.40, 0.76, "claro"),
        (0.80, 1.22, "campeón"),
        (1.38, 1.52, "lo"),
        (1.55, 1.80, "tiras"),
        (1.85, 2.18, "frío"),
        (2.24, 2.38, "en"),
        (2.42, 2.66, "aceite"),
        (2.66, 2.94, "hirviendo"),
        (3.08, 3.24, "y"),
        (3.32, 3.66, "pum"),
        (3.80, 4.14, "balacera"),
        (4.16, 4.28, "en"),
        (4.28, 4.40, "la"),
        (4.40, 4.86, "estufa"),
    ])
    # S03 (9.695s - 14.595s, dip_in=True): "vea pues el truco real cortas la carne en cuadros sin romper jamás el cuero"
    + _offset_captions(9.695, [
        (0.22, 0.40, "vea"),
        (0.43, 0.56, "pues"),
        (0.57, 0.70, "el"),
        (0.74, 0.90, "truco"),
        (0.90, 1.36, "real"),
        (1.70, 1.92, "cortas"),
        (1.93, 2.12, "la"),
        (2.20, 2.42, "carne"),
        (2.42, 2.55, "en"),
        (2.58, 2.94, "cuadros"),
        (3.26, 3.44, "sin"),
        (3.44, 3.72, "romper"),
        (3.76, 4.22, "jamás"),
        (4.25, 4.40, "el"),
        (4.43, 4.78, "cuero"),
    ])
    # S04a/b/c (14.595s - 19.545s): "cortes firmes hasta la grasa sal en la carne y bicarbonato solo sobre la piel"
    + _offset_captions(14.595, [
        (0.10, 0.48, "cortes"),
        (0.52, 0.94, "firmes"),
        (0.99, 1.18, "hasta"),
        (1.18, 1.28, "la"),
        (1.28, 1.54, "grasa"),
        (1.86, 2.04, "sal"),
        (2.04, 2.16, "en"),
        (2.16, 2.28, "la"),
        (2.33, 2.74, "carne"),
        (2.86, 3.04, "y"),
        (3.09, 3.54, "bicarbonato"),
        (3.58, 3.80, "solo"),
        (3.83, 4.14, "sobre"),
        (4.15, 4.38, "la"),
        (4.46, 4.72, "piel"),
    ])
    # S05 (19.545s - 24.495s, dip_in=True): "guarda ese aceite hermano aquí arrancamos con agua y cuero abajo cero salpicaduras"
    + _offset_captions(19.545, [
        (0.22, 0.54, "guarda"),
        (0.58, 0.72, "ese"),
        (0.74, 0.96, "aceite"),
        (0.98, 1.44, "hermano"),
        (1.58, 1.74, "aquí"),
        (1.76, 2.08, "arrancamos"),
        (2.10, 2.32, "con"),
        (2.38, 2.66, "agua"),
        (2.66, 2.84, "y"),
        (2.90, 3.16, "cuero"),
        (3.16, 3.50, "abajo"),
        (3.76, 4.06, "cero"),
        (4.10, 4.78, "salpicaduras"),
    ])
    # S06 (24.495s - 29.395s): "el agua cocina tierno por dentro y derrite nuestra propia grasa limpia"
    + _offset_captions(24.495, [
        (0.16, 0.32, "el"),
        (0.32, 0.62, "agua"),
        (0.66, 1.08, "cocina"),
        (1.16, 1.56, "tierno"),
        (1.60, 1.77, "por"),
        (1.78, 2.26, "dentro"),
        (2.54, 2.68, "y"),
        (2.68, 3.04, "derrite"),
        (3.09, 3.36, "nuestra"),
        (3.44, 3.78, "propia"),
        (3.82, 4.18, "grasa"),
        (4.22, 4.76, "limpia"),
    ])
    # S07 (29.395s - 34.215s, dip_in=True): "apenas se seca el agua bajas el fuego y dejas que reviente en galleta dorada"
    + _offset_captions(29.395, [
        (0.20, 0.62, "apenas"),
        (0.67, 0.78, "se"),
        (0.80, 0.94, "seca"),
        (0.95, 1.08, "el"),
        (1.08, 1.40, "agua"),
        (1.52, 1.82, "bajas"),
        (1.85, 2.00, "el"),
        (2.05, 2.40, "fuego"),
        (2.64, 2.74, "y"),
        (2.74, 3.00, "dejas"),
        (3.08, 3.22, "que"),
        (3.22, 3.54, "reviente"),
        (3.54, 3.66, "en"),
        (3.70, 4.20, "galleta"),
        (4.26, 4.74, "dorada"),
    ])
    # S08a/b (34.215s - 39.165s): "mira ese cuero soplando en burbujas dorado parejo y directo a rejilla a reposar"
    + _offset_captions(34.215, [
        (0.14, 0.38, "mira"),
        (0.40, 0.54, "ese"),
        (0.58, 0.88, "cuero"),
        (0.92, 1.38, "soplando"),
        (1.38, 1.54, "en"),
        (1.54, 2.20, "burbujas"),
        (2.46, 2.90, "dorado"),
        (2.96, 3.36, "parejo"),
        (3.36, 3.48, "y"),
        (3.48, 3.84, "directo"),
        (3.85, 3.94, "a"),
        (3.95, 4.38, "rejilla"),
        (4.39, 4.50, "a"),
        (4.54, 4.84, "reposar"),
    ])
    # S09 (39.165s - 43.985s, dip_in=True): "mírame esta armadura de oro carne jugosita abajo y puro cristal crujiente arriba"
    + _offset_captions(39.165, [
        (0.34, 0.72, "mírame"),
        (0.78, 1.00, "esta"),
        (1.02, 1.38, "armadura"),
        (1.38, 1.48, "de"),
        (1.48, 1.74, "oro"),
        (2.08, 2.38, "carne"),
        (2.38, 2.80, "jugosita"),
        (2.84, 3.16, "abajo"),
        (3.18, 3.32, "y"),
        (3.40, 3.66, "puro"),
        (3.68, 4.02, "cristal"),
        (4.04, 4.38, "crujiente"),
        (4.42, 4.73, "arriba"),
    ])
    # S10 (43.985s - 48.935s, dip_in=True, 0.00-1.35s ASMR CRACK puro): "escucha ese trueno ni el vecino se salva de oír este crujido"
    + _offset_captions(43.985, [
        (1.36, 1.72, "escucha"),
        (1.75, 1.98, "ese"),
        (2.03, 2.40, "trueno"),
        (2.54, 2.68, "ni"),
        (2.68, 2.80, "el"),
        (2.80, 3.12, "vecino"),
        (3.12, 3.28, "se"),
        (3.28, 3.58, "salva"),
        (3.58, 3.72, "de"),
        (3.72, 3.96, "oír"),
        (3.98, 4.24, "este"),
        (4.28, 4.84, "crujido"),
    ])
    # S11 (48.935s - 53.625s): "a ver debate serio chicharrón con arepa o patacón y limón sí o no"
    + _offset_captions(48.935, [
        (0.18, 0.30, "a"),
        (0.30, 0.48, "ver"),
        (0.52, 0.86, "debate"),
        (0.92, 1.24, "serio"),
        (1.52, 2.00, "chicharrón"),
        (2.02, 2.18, "con"),
        (2.18, 2.52, "arepa"),
        (2.54, 2.66, "o"),
        (2.70, 3.40, "patacón"),
        (3.54, 3.66, "y"),
        (3.66, 4.06, "limón"),
        (4.14, 4.32, "sí"),
        (4.32, 4.44, "o"),
        (4.44, 4.64, "no"),
    ])
    # S12 (53.625s - 58.580s): "ey frena limón me vas a mojar el cuero antes del primer mordisco nooo"
    + _offset_captions(53.625, [
        (0.54, 0.82, "ey"),
        (0.88, 1.24, "frena"),
        (1.24, 1.74, "limón"),
        (1.88, 2.04, "me"),
        (2.04, 2.20, "vas"),
        (2.20, 2.30, "a"),
        (2.30, 2.58, "mojar"),
        (2.62, 2.74, "el"),
        (2.74, 2.96, "cuero"),
        (2.98, 3.26, "antes"),
        (3.28, 3.46, "del"),
        (3.46, 3.76, "primer"),
        (3.78, 4.18, "mordisco"),
        (4.36, 4.93, "nooo"),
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
