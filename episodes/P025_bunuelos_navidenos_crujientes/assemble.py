#!/usr/bin/env python3
"""
Configuración del Episodio P025 (Buñuelos Navideños Crujientes) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 57.416 s (12 clips calibrados -> 15 cortes con jump-cuts S04a/b/c y S08a/b,
voz seca + Foley puro a -14.5 LUFS, etalonaje inteligente golden_pop desde S08, cero BGM).

Uso:
  python3 projects/P025_bunuelos_navidenos_crujientes/assemble.py
  python3 projects/P025_bunuelos_navidenos_crujientes/assemble.py --raw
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
PROJECT_NAME = "Buñuelos Navideños Crujientes (Sin Explotar en el Aceite)"
TOTAL_DURATION = 57.416
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Color grade aplicado: --preset inteligente --golden-from 8
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (57.416 s — 15 CORTES CALIBRADOS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Jump-cuts en S04 (S04a/b/c) y S08 (S08a/b) cortados exactamente en pausas y cambios de plano.
#   - S10 conserva 0.00–0.94s iniciales de ASMR CRUNCH puro (sin voz).
#   - Dips-to-black de 0.14s solo en cambios de estación (S02, S03, S05, S07, S09, S10).
#   - origin y cam_moves calibrados sobre grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.920, 0.00, False, "50% 42%", [], "S01 · HOOK DESASTRE: Buñuelo reventando en aceite (S01_END->S01)"),
    ("S02",  4.920,  9.778, 0.10, True,  "65% 46%", [(0.20, 1.60, 1.05, 0, 0), (2.95, 0.12, 1.10, 0, 0)], "S02 · Dúo diagnóstico: Queso aguado + aceite hirviendo"),
    ("S03",  9.778, 14.178, 0.25, True,  "50% 44%", [(0.20, 1.80, 1.05, 0, 0), (3.40, 0.12, 1.09, 0, 0)], "S03 · Don Buñuelo: Regla de oro 1:1 queso seco y almidones"),
    ("S04a", 14.178, 16.598, 0.00, False, "50% 55%", [(0.10, 1.80, 1.05, 0, 0)], "S04a · Jump-cut #1: Rallar queso costeño y mezcla seca"),
    ("S04b", 16.598, 17.478, 2.42, False, "50% 52%", [(0.00, 0.08, 1.07, 0, 0)], "S04b · Jump-cut #2: Huevo y leche fría"),
    ("S04c", 17.478, 19.078, 3.30, False, "50% 50%", [(0.00, 0.08, 1.09, 0, 0), (0.30, 1.00, 1.04, 0, 0)], "S04c · Jump-cut #3: Boleo suave sin grietas"),
    ("S05",  19.078, 23.828, 0.15, True,  "65% 42%", [(0.20, 1.80, 1.05, 0, 0), (3.10, 0.12, 1.09, 0, 0)], "S05 · Dúo olla: Truco de la bolita testigo en 10 segundos"),
    ("S06",  23.828, 28.608, 0.04, False, "50% 55%", [(0.15, 2.20, 1.06, 0, 0)], "S06 · Food Porn VO #2: Calibración aceite tibio a 160 °C"),
    ("S07",  28.608, 33.108, 0.20, True,  "66% 45%", [(0.12, 0.12, 1.07, 0, 0), (1.80, 1.60, 1.05, 0, 0)], "S07 · Dúo olla: Quieta esa espumaza, se voltean solos"),
    ("S08a", 33.108, 35.608, 0.00, False, "50% 52%", [(0.15, 1.80, 1.06, 0, 0)], "S08a · Jump-cut #1: Girando solos y dorando parejo"),
    ("S08b", 35.608, 37.958, 2.50, False, "50% 55%", [(0.00, 0.08, 1.07, 0, 0), (0.80, 1.20, 1.05, 0, 0)], "S08b · Jump-cut #2: Escurrido en papel absorbente"),
    ("S09",  37.958, 42.698, 0.18, True,  "48% 46%", [(0.20, 1.80, 1.05, 0, 0), (2.40, 0.12, 1.10, 0, 0)], "S09 · Don Buñuelo Estado C dorado de diciembre (L17)"),
    ("S10",  42.698, 47.658, 0.00, True,  "50% 50%", [(1.10, 2.40, 1.06, 0, 0)], "S10 · Clímax ASMR (0.0-0.94s CRUNCH + vapor) + VO"),
    ("S11",  47.658, 52.458, 0.18, False, "50% 42%", [(0.20, 1.80, 1.05, 0, 0), (2.40, 0.10, 1.09, 0, 0)], "S11 · Estado C 3/4 + Debate: ¿Natilla, chocolate o solito?"),
    ("S12",  52.458, 57.416, 0.00, False, "50% 44%", [(0.65, 0.12, 1.07, 0, 0), (4.20, 0.12, 1.12, 0, 0)], "S12 · Twist Final: Robo en la novena + corte en bucle"),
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
    # S01 (0.000s - 4.920s): "nooo exploto en el aceite cada diciembre y te dejo la cocina vuelta un desastre"
    _offset_captions(0.000, [
        (0.10, 0.58, "nooo"),
        (0.82, 1.58, "exploto"),
        (1.66, 1.78, "en"),
        (1.96, 2.10, "el"),
        (2.12, 2.74, "aceite"),
        (2.94, 3.18, "cada"),
        (3.20, 3.62, "diciembre"),
        (3.66, 3.74, "y"),
        (3.75, 3.86, "te"),
        (3.87, 4.02, "dejo"),
        (4.04, 4.14, "la"),
        (4.15, 4.38, "cocina"),
        (4.39, 4.54, "vuelta"),
        (4.55, 4.62, "un"),
        (4.63, 4.82, "desastre"),
    ])
    # S02 (4.920s - 9.778s, media_start=0.10, dip_in=True): "pues claro metes queso aguado con aceite hirviendo y boom bomba en plena novena"
    + _offset_captions(4.920, [
        (0.18, 0.34, "pues"),
        (0.36, 0.76, "claro"),
        (0.92, 1.30, "metes"),
        (1.38, 1.72, "queso"),
        (1.80, 2.10, "aguado"),
        (2.18, 2.30, "con"),
        (2.34, 2.76, "aceite"),
        (2.84, 2.98, "hirviendo"),
        (2.99, 3.04, "y"),
        (3.05, 3.16, "boom"),
        (3.58, 4.00, "bomba"),
        (4.08, 4.20, "en"),
        (4.21, 4.44, "plena"),
        (4.45, 4.77, "novena"),
    ])
    # S03 (9.778s - 14.178s, media_start=0.25, dip_in=True): "ojo pues a la regla de oro partes iguales de queso seco y almidones"
    + _offset_captions(9.778, [
        (0.21, 0.47, "ojo"),
        (0.57, 0.75, "pues"),
        (0.85, 0.96, "a"),
        (0.97, 1.09, "la"),
        (1.10, 1.36, "regla"),
        (1.37, 1.48, "de"),
        (1.49, 1.71, "oro"),
        (1.93, 2.13, "partes"),
        (2.15, 2.61, "iguales"),
        (2.69, 2.77, "de"),
        (2.81, 3.21, "queso"),
        (3.29, 3.43, "seco"),
        (3.61, 3.71, "y"),
        (3.72, 4.09, "almidones"),
    ])
    # S04a/b/c (14.178s - 19.078s): "queso costeño molido fécula yuca huevo leche fría y boleas suave sin grietas"
    + _offset_captions(14.178, [
        (0.12, 0.50, "queso"),
        (0.60, 0.94, "costeño"),
        (0.95, 1.24, "molido"),
        (1.40, 1.82, "fécula"),
        (2.04, 2.38, "yuca"),
        (2.52, 2.76, "huevo"),
        (2.77, 3.04, "leche"),
        (3.08, 3.22, "fría"),
        (3.30, 3.38, "y"),
        (3.39, 3.62, "boleas"),
        (3.66, 3.98, "suave"),
        (4.08, 4.26, "sin"),
        (4.27, 4.72, "grietas"),
    ])
    # S05 (19.078s - 23.828s, media_start=0.15, dip_in=True): "epa antes de echarnos tira una bolita testigo si sube en diez segundos entra"
    + _offset_captions(19.078, [
        (0.17, 0.51, "epa"),
        (0.71, 1.01, "antes"),
        (1.05, 1.13, "de"),
        (1.19, 1.53, "echarnos"),
        (1.83, 2.04, "tira"),
        (2.05, 2.22, "una"),
        (2.23, 2.53, "bolita"),
        (2.57, 3.01, "testigo"),
        (3.21, 3.33, "si"),
        (3.34, 3.57, "sube"),
        (3.58, 3.69, "en"),
        (3.70, 3.89, "diez"),
        (3.90, 4.25, "segundos"),
        (4.37, 4.67, "entra"),
    ])
    # S06 (23.828s - 28.608s, media_start=0.04): "si sube en dos segundos apaga el fuego aceite tibio a ciento sesenta"
    + _offset_captions(23.828, [
        (0.14, 0.30, "si"),
        (0.31, 0.58, "sube"),
        (0.59, 0.72, "en"),
        (0.73, 0.94, "dos"),
        (0.98, 1.34, "segundos"),
        (1.76, 2.04, "apaga"),
        (2.05, 2.16, "el"),
        (2.26, 2.58, "fuego"),
        (2.74, 3.04, "aceite"),
        (3.12, 3.44, "tibio"),
        (3.45, 3.56, "a"),
        (3.57, 3.98, "ciento"),
        (4.04, 4.64, "sesenta"),
    ])
    # S07 (28.608s - 33.108s, media_start=0.20, dip_in=True): "quieta esa espumaza al entrar por pura física se voltean solos"
    + _offset_captions(28.608, [
        (0.18, 0.42, "quieta"),
        (0.56, 0.74, "esa"),
        (0.82, 1.44, "espumaza"),
        (1.52, 1.66, "al"),
        (1.67, 2.04, "entrar"),
        (2.38, 2.52, "por"),
        (2.62, 2.84, "pura"),
        (2.92, 3.32, "física"),
        (3.36, 3.52, "se"),
        (3.53, 3.90, "voltean"),
        (3.96, 4.30, "solos"),
    ])
    # S08a/b (33.108s - 37.958s): "mira cómo giran solitos suben doraditos parejos y pasan directo a papel absorbente"
    + _offset_captions(33.108, [
        (0.04, 0.20, "mira"),
        (0.24, 0.44, "cómo"),
        (0.45, 0.74, "giran"),
        (0.80, 1.20, "solitos"),
        (1.40, 1.70, "suben"),
        (1.71, 2.10, "doraditos"),
        (2.12, 2.46, "parejos"),
        (2.88, 2.96, "y"),
        (3.04, 3.32, "pasan"),
        (3.33, 3.60, "directo"),
        (3.72, 3.82, "a"),
        (3.88, 4.22, "papel"),
        (4.24, 4.62, "absorbente"),
    ])
    # S09 (37.958s - 42.698s, media_start=0.18, dip_in=True): "mírame esta pinta de diciembre redondito dorado parejo y cero aceitoso al tacto"
    + _offset_captions(37.958, [
        (0.14, 0.54, "mírame"),
        (0.58, 0.72, "esta"),
        (0.74, 1.02, "pinta"),
        (1.03, 1.14, "de"),
        (1.15, 1.56, "diciembre"),
        (1.88, 2.38, "redondito"),
        (2.48, 2.92, "dorado"),
        (2.98, 3.40, "parejo"),
        (3.48, 3.58, "y"),
        (3.59, 3.84, "cero"),
        (3.85, 4.26, "aceitoso"),
        (4.30, 4.40, "al"),
        (4.42, 4.58, "tacto"),
    ])
    # S10 (42.698s - 47.658s, dip_in=True, 0.00-0.94s ASMR CRUNCH puro): "escucha esa corteza crujiente por fuera nube de queso por dentro"
    + _offset_captions(42.698, [
        (0.94, 1.32, "escucha"),
        (1.34, 1.52, "esa"),
        (1.54, 1.94, "corteza"),
        (2.18, 2.62, "crujiente"),
        (2.68, 2.94, "por"),
        (3.04, 3.32, "fuera"),
        (3.48, 3.82, "nube"),
        (3.83, 3.96, "de"),
        (4.02, 4.26, "queso"),
        (4.36, 4.46, "por"),
        (4.52, 4.88, "dentro"),
    ])
    # S11 (47.658s - 52.458s, media_start=0.18): "confiesa sin pena en la novena el buñuelo va con natilla chocolate o solito"
    + _offset_captions(47.658, [
        (0.16, 0.66, "confiesa"),
        (0.68, 0.84, "sin"),
        (0.86, 1.08, "pena"),
        (1.30, 1.42, "en"),
        (1.43, 1.56, "la"),
        (1.57, 1.92, "novena"),
        (2.14, 2.26, "el"),
        (2.32, 2.78, "buñuelo"),
        (2.82, 3.06, "va"),
        (3.16, 3.32, "con"),
        (3.33, 3.66, "natilla"),
        (3.68, 4.12, "chocolate"),
        (4.16, 4.28, "o"),
        (4.29, 4.68, "solito"),
    ])
    # S12 (52.458s - 57.416s): "epa quieto ni hemos rezado la novena y ya te estás acabando el plato nooo"
    + _offset_captions(52.458, [
        (0.66, 0.98, "epa"),
        (1.12, 1.52, "quieto"),
        (1.74, 1.86, "ni"),
        (1.87, 2.18, "hemos"),
        (2.22, 2.62, "rezado"),
        (2.63, 2.76, "la"),
        (2.77, 3.08, "novena"),
        (3.14, 3.22, "y"),
        (3.28, 3.36, "ya"),
        (3.40, 3.46, "te"),
        (3.52, 3.72, "estás"),
        (3.73, 4.08, "acabando"),
        (4.16, 4.22, "el"),
        (4.23, 4.34, "plato"),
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
