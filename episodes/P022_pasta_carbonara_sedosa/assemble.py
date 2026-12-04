#!/usr/bin/env python3
"""
Configuración del Episodio P022 (Pasta Carbonara Sedosa) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 57.914 s (12 clips calibrados con analyze_episode.py, voz seca + Foley puro a -14.5 LUFS, cero BGM).

Uso:
  python3 projects/P022_pasta_carbonara_sedosa/assemble.py
  python3 projects/P022_pasta_carbonara_sedosa/assemble.py --raw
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
PROJECT_NAME = "Pasta Carbonara Real Sin Crema (De Huevo Revuelto a Seda Pura)"
TOTAL_DURATION = 57.914
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (57.914 s — TIEMPOS ÍNTEGROS)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Dips-to-black de 0.14s solo al cambiar de estación (S02, S03, S05, S06, S10).
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.843, 0.00, False, "50% 42%", [], "S01 · HOOK EXPLOSIVO: Pasta con huevo revuelto (S01_END->S01)"),
    ("S02",  4.843,  9.643, 0.00, True,  "60% 48%", [(0.15, 1.80, 1.05, 0, 0), (3.50, 0.12, 1.10, 0, 0)], "S02 · Dúo diagnóstico: Don Espagueti y Doña Yema"),
    ("S03",  9.643, 14.187, 0.00, True,  "42% 48%", [(0.20, 1.60, 1.05, 0, 0), (3.70, 0.10, 1.10, 0, 0)], "S03 · Olla hirviendo: No partir la pasta ni echar aceite"),
    ("S04", 14.187, 19.187, 0.00, False, "50% 56%", [(0.15, 1.50, 1.04, 0, 0), (2.50, 0.12, 1.08, 0, 0)], "S04 · Food Porn VO: Guanciale sin aceite y pimienta negra"),
    ("S05", 19.187, 23.987, 0.00, True,  "50% 48%", [(0.15, 2.20, 1.05, 0, 0)], "S05 · Doña Yema batiéndose con Pecorino y pimienta"),
    ("S06", 23.987, 28.744, 0.00, True,  "48% 48%", [(0.15, 1.80, 1.05, 0, 0), (3.45, 0.12, 1.10, 0, 0)], "S06 · Don Espagueti al dente + agua de almidón"),
    ("S07", 28.744, 33.644, 0.00, False, "55% 44%", [(0.55, 1.60, 1.05, 0, 0), (2.25, 0.10, 1.09, 0, 0)], "S07 · Apagar la llama antes de verter la mezcla"),
    ("S08", 33.644, 38.644, 0.00, False, "50% 52%", [(0.15, 2.40, 1.06, 0, 0)], "S08 · Food Porn VO: Emulsión brillante en sartén"),
    ("S09", 38.644, 43.477, 0.00, False, "50% 44%", [(0.20, 2.00, 1.05, 0, 0), (3.55, 0.12, 1.10, 0, 0)], "S09 · Estado C: Don Espagueti cubierto en salsa terciopelo"),
    ("S10", 43.477, 48.435, 0.00, True,  "52% 48%", [(0.20, 2.60, 1.05, 0, 0)], "S10 · Clímax ASMR (0.74s silencio): Twirl cremoso + Pecorino"),
    ("S11", 48.435, 53.135, 0.00, False, "64% 48%", [(0.20, 1.80, 1.05, 0, 0), (2.40, 0.10, 1.09, 0, 0)], "S11 · Estado C 3/4: Pregunta debate crema de leche"),
    ("S12", 53.135, 57.914, 0.00, False, "68% 48%", [(0.95, 0.14, 1.05, 0, 0), (4.30, 0.12, 1.12, 0, 0)], "S12 · Twist Final: Sabotaje con jarra de crema blanca"),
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
    # S01 (0.000s - 4.843s): "nooo me hiciste huevo revuelto encima esto parece desayuno triste no carbonara"
    _offset_captions(0.000, [
        (0.02, 0.56, "nooo"),
        (0.78, 0.96, "me"),
        (0.97, 1.26, "hiciste"),
        (1.27, 1.58, "huevo"),
        (1.59, 2.08, "revuelto"),
        (2.16, 2.48, "encima"),
        (2.62, 2.86, "esto"),
        (2.87, 3.30, "parece"),
        (3.31, 3.88, "desayuno"),
        (3.98, 4.22, "triste"),
        (4.23, 4.38, "no"),
        (4.39, 4.75, "carbonara"),
    ])
    # S02 (4.843s - 9.643s): "claro me tiras con el fuego prendido y me vuelvo tortilla y esto no lleva crema"
    + _offset_captions(4.843, [
        (0.12, 0.66, "claro"),
        (0.94, 1.10, "me"),
        (1.11, 1.38, "tiras"),
        (1.39, 1.56, "con"),
        (1.57, 1.67, "el"),
        (1.68, 1.95, "fuego"),
        (1.96, 2.48, "prendido"),
        (2.49, 2.58, "y"),
        (2.59, 2.76, "me"),
        (2.77, 3.02, "vuelvo"),
        (3.03, 3.38, "tortilla"),
        (3.58, 3.68, "y"),
        (3.69, 3.86, "esto"),
        (3.87, 4.08, "no"),
        (4.09, 4.36, "lleva"),
        (4.37, 4.71, "crema"),
    ])
    # S03 (9.643s - 14.187s): "ni se te ocurra partirme en dos ni echar aceite al agua solo buena sal"
    + _offset_captions(9.643, [
        (0.24, 0.38, "ni"),
        (0.39, 0.50, "se"),
        (0.51, 0.66, "te"),
        (0.67, 1.08, "ocurra"),
        (1.09, 1.56, "partirme"),
        (1.57, 1.70, "en"),
        (1.71, 2.02, "dos"),
        (2.30, 2.42, "ni"),
        (2.43, 2.66, "echar"),
        (2.67, 3.02, "aceite"),
        (3.03, 3.16, "al"),
        (3.17, 3.54, "agua"),
        (3.80, 4.04, "solo"),
        (4.05, 4.30, "buena"),
        (4.31, 4.53, "sal"),
    ])
    # S04 (14.187s - 19.187s): "guanciale o tocineta en sartén sin aceite que suelte su grasa y tueste pimienta negra"
    + _offset_captions(14.187, [
        (0.14, 0.56, "guanciale"),
        (0.57, 0.66, "o"),
        (0.67, 1.14, "tocineta"),
        (1.15, 1.26, "en"),
        (1.27, 1.64, "sartén"),
        (1.65, 1.84, "sin"),
        (1.85, 2.26, "aceite"),
        (2.62, 2.74, "que"),
        (2.75, 3.04, "suelte"),
        (3.05, 3.18, "su"),
        (3.19, 3.52, "grasa"),
        (3.53, 3.62, "y"),
        (3.63, 3.94, "tueste"),
        (4.16, 4.52, "pimienta"),
        (4.53, 4.82, "negra"),
    ])
    # S05 (19.187s - 23.987s): "me bates con harto queso rallado y pimienta hasta formar esta pastica dorada espesa"
    + _offset_captions(19.187, [
        (0.08, 0.22, "me"),
        (0.23, 0.48, "bates"),
        (0.54, 0.68, "con"),
        (0.69, 0.94, "harto"),
        (0.95, 1.22, "queso"),
        (1.23, 1.56, "rallado"),
        (1.57, 1.68, "y"),
        (1.69, 2.16, "pimienta"),
        (2.17, 2.42, "hasta"),
        (2.43, 2.72, "formar"),
        (2.73, 2.94, "esta"),
        (2.95, 3.38, "pastica"),
        (3.54, 3.98, "dorada"),
        (3.99, 4.50, "espesa"),
    ])
    # S06 (23.987s - 28.744s): "ojo con esto el secreto es el agua de cocción puro almidón mágico"
    + _offset_captions(23.987, [
        (0.08, 0.30, "ojo"),
        (0.31, 0.42, "con"),
        (0.43, 0.60, "esto"),
        (1.16, 1.32, "el"),
        (1.33, 1.74, "secreto"),
        (1.75, 1.92, "es"),
        (2.04, 2.18, "el"),
        (2.19, 2.46, "agua"),
        (2.47, 2.58, "de"),
        (2.59, 2.88, "cocción"),
        (3.04, 3.32, "puro"),
        (3.50, 3.98, "almidón"),
        (3.99, 4.38, "mágico"),
    ])
    # S07 (28.744s - 33.644s): "sartén fuera del fuego si apagas la llama ya nadie se corta aquí"
    + _offset_captions(28.744, [
        (0.62, 0.96, "sartén"),
        (0.97, 1.36, "fuera"),
        (1.37, 1.56, "del"),
        (1.57, 2.00, "fuego"),
        (2.30, 2.44, "si"),
        (2.45, 2.78, "apagas"),
        (2.79, 2.90, "la"),
        (2.91, 3.20, "llama"),
        (3.21, 3.42, "ya"),
        (3.56, 3.86, "nadie"),
        (3.87, 4.02, "se"),
        (4.03, 4.36, "corta"),
        (4.37, 4.68, "aquí"),
    ])
    # S08 (33.644s - 38.644s): "vierte la mezcla y mueve rápido calor residual más almidón igual a seda pura"
    + _offset_captions(33.644, [
        (0.20, 0.52, "vierte"),
        (0.53, 0.66, "la"),
        (0.67, 0.96, "mezcla"),
        (0.97, 1.06, "y"),
        (1.10, 1.42, "mueve"),
        (1.43, 1.82, "rápido"),
        (2.16, 2.50, "calor"),
        (2.51, 2.98, "residual"),
        (2.99, 3.20, "más"),
        (3.21, 3.64, "almidón"),
        (3.68, 3.92, "igual"),
        (3.93, 4.08, "a"),
        (4.22, 4.46, "seda"),
        (4.47, 4.72, "pura"),
    ])
    # S09 (38.644s - 43.477s): "mírame ese brillo qué belleza ni una gota de crema y parezco terciopelo"
    + _offset_captions(38.644, [
        (0.02, 0.44, "mírame"),
        (0.45, 0.62, "ese"),
        (0.63, 1.00, "brillo"),
        (1.18, 1.44, "qué"),
        (1.45, 1.88, "belleza"),
        (2.18, 2.34, "ni"),
        (2.35, 2.58, "una"),
        (2.59, 2.84, "gota"),
        (2.85, 3.04, "de"),
        (3.05, 3.44, "crema"),
        (3.54, 3.64, "y"),
        (3.65, 4.14, "parezco"),
        (4.15, 4.72, "terciopelo"),
    ])
    # S10 (43.477s - 48.435s): 0.00-0.74s ASMR puro + "escucha esa cremosidad sin crema de caja pura física en tu sartén"
    + _offset_captions(43.477, [
        (0.74, 1.12, "escucha"),
        (1.13, 1.40, "esa"),
        (1.41, 2.00, "cremosidad"),
        (2.38, 2.56, "sin"),
        (2.57, 2.88, "crema"),
        (2.89, 3.02, "de"),
        (3.03, 3.32, "caja"),
        (3.60, 3.88, "pura"),
        (3.89, 4.20, "física"),
        (4.21, 4.36, "en"),
        (4.37, 4.54, "tu"),
        (4.55, 4.88, "sartén"),
    ])
    # S11 (48.435s - 53.135s): "ahora sí dígame la verdad carbonara con crema de leche o pecado mortal"
    + _offset_captions(48.435, [
        (0.04, 0.36, "ahora"),
        (0.37, 0.56, "sí"),
        (0.84, 1.14, "dígame"),
        (1.15, 1.28, "la"),
        (1.29, 1.54, "verdad"),
        (1.98, 2.46, "carbonara"),
        (2.47, 2.64, "con"),
        (2.65, 2.92, "crema"),
        (2.93, 3.06, "de"),
        (3.07, 3.36, "leche"),
        (3.37, 3.50, "o"),
        (3.51, 3.98, "pecado"),
        (3.99, 4.46, "mortal"),
    ])
    # S12 (53.135s - 57.914s): 0.00-1.10s caída crema + "epa quieto qué es esa jarra blanca no le eches crema de leche nooo"
    + _offset_captions(53.135, [
        (1.10, 1.24, "epa"),
        (1.25, 1.56, "quieto"),
        (1.57, 1.70, "qué"),
        (1.71, 1.84, "es"),
        (1.98, 2.12, "esa"),
        (2.13, 2.54, "jarra"),
        (2.55, 3.02, "blanca"),
        (3.18, 3.32, "no"),
        (3.33, 3.44, "le"),
        (3.45, 3.68, "eches"),
        (3.69, 3.92, "crema"),
        (3.93, 4.04, "de"),
        (4.05, 4.32, "leche"),
        (4.40, 4.76, "nooo"),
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
