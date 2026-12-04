#!/usr/bin/env python3
"""
Configuración del Episodio P028 (Patacones Ultra Crocantes con Secreto de Agua con Ajo)
para HyperFrames — `personajes-cocina-3d`.
Solo define los datos del episodio (`SHOTS`, `CAPTIONS`, metadatos) y delega
la validación y construcción HTML/GSAP al motor compartido de la skill.

Uso:
  python3 projects/P028_patacones_crujientes_ajo/assemble.py
  python3 projects/P028_patacones_crujientes_ajo/assemble.py --raw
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
PROJECT_NAME = "Patacones Ultra Crocantes con Secreto de Agua con Ajo (Cero Migas, Cero Grasa)"
TOTAL_DURATION = 59.450
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Etalonaje aplicado: --preset inteligente --golden-from 8
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (calibrados con `analyze_episode.py` + F0/scene)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.950, 0.000, False, "50% 44%", [], "S01 · HOOK EXPLOSIVO: Patacón desbaratado y grasoso (S01_END->S01)"),
    ("S02",  4.950,  9.900, 0.000, True,  "68% 48%", [(0.25, 1.50, 1.05, 0, 0)], "S02 · Dúo diagnóstico: Error del fuego alto"),
    ("S03",  9.900, 14.850, 0.000, True,  "52% 45%", [(0.20, 1.80, 1.04, 0, 0)], "S03 · Don Patacón: Plátano bien verde, trozos gruesos y fritura suave"),
    ("S04a", 14.850, 16.430, 0.000, False, "50% 52%", [], "S04a · Jump-cut #1: Corte de trozos gruesos parejos"),
    ("S04b", 16.430, 18.050, 1.580, False, "50% 50%", [(0.045, 0.10, 1.06, 0, 0)], "S04b · Jump-cut #2: 1ª fritura suave en aceite medio-bajo"),
    ("S04c", 18.050, 19.800, 3.200, False, "50% 52%", [(0.092, 0.10, 1.08, 0, 0)], "S04c · Jump-cut #3: Prueba del tenedor entrando suave"),
    ("S05",  19.800, 24.750, 0.000, True,  "72% 48%", [(0.25, 1.50, 1.05, 0, 0)], "S05 · Dúo pataconera: Aplastar EN CALIENTE de una"),
    ("S06",  24.750, 29.600, 0.000, False, "52% 52%", [(0.30, 2.00, 1.04, 0, 0)], "S06 · Food Porn VO #2: Presión firme sin una sola grieta"),
    ("S07",  29.600, 34.700, 0.000, True,  "68% 48%", [(0.25, 1.50, 1.05, 0, 0)], "S07 · Dúo giro viral: Baño 2s en agua con ajo y sal (padded +180ms)"),
    ("S08a", 34.700, 37.200, 0.000, False, "50% 50%", [], "S08a · Jump-cut #1: Baño relámpago + 2ª fritura burbujeante"),
    ("S08b", 37.200, 39.650, 2.500, False, "50% 52%", [(0.00, 0.10, 1.07, 0, 0)], "S08b · Jump-cut #2: Escurrido en rejilla con lluvia de sal"),
    ("S09",  39.650, 44.600, 0.000, True,  "50% 48%", [], "S09 · Don Patacón Estado C dorado crocante (L17)"),
    ("S10",  44.600, 49.550, 0.000, True,  "50% 48%", [], "S10 · Clímax ASMR (1.32s silencio vocal): Patacón partiéndose en dos"),
    ("S11",  49.550, 54.500, 0.000, False, "42% 48%", [(0.20, 1.50, 1.05, 0, 0)], "S11 · Estado C 3/4: Debate patacones/tostones + hogao/suero/guacamole"),
    ("S12",  54.500, 59.450, 0.000, False, "48% 50%", [(1.06, 0.12, 1.09, 0, 0)], "S12 · Twist Arquetipo 2: Don Ajo muerde al primo con hogao + loop"),
]

# ==============================================================================
# 3. MÚSICA POR MOMENTOS Y VOZ ELEVENLABS (Opcional)
# ==============================================================================
MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD (159 palabras calibradas contra audio real F0 20ms)
# Reglas estrictas: 1 palabra, siempre minúsculas, sin signos (¡!¿?.,:),
# conservando tildes en español, sin solapamientos y sin cruzar dips.
# ==============================================================================
def _offset(base, items):
    return [(round(base + s, 3), round(base + e, 3), w) for (s, e, w) in items]


CAPTIONS = (
    # S01 (0.000 -> 4.950): ¡AAAH! ¿Me aplastas y me desbarato en migas o te quedo chorreando aceite?
    _offset(0.000, [
        (0.12, 0.98, "aaah"),
        (1.24, 1.44, "me"),
        (1.48, 1.90, "aplastas"),
        (1.94, 2.06, "y"),
        (2.06, 2.24, "me"),
        (2.32, 2.88, "desbarato"),
        (2.88, 3.00, "en"),
        (3.00, 3.22, "migas"),
        (3.32, 3.46, "o"),
        (3.46, 3.60, "te"),
        (3.60, 3.86, "quedo"),
        (3.86, 4.38, "chorreando"),
        (4.40, 4.82, "aceite"),
    ])
    # S02 (4.950 -> 9.900): ¡Pues claro! Lo fríes a fuego alto, se quema afuera y queda crudo adentro.
    + _offset(4.950, [
        (0.30, 0.50, "pues"),
        (0.52, 0.98, "claro"),
        (1.22, 1.40, "lo"),
        (1.42, 1.78, "fríes"),
        (1.80, 1.90, "a"),
        (1.90, 2.24, "fuego"),
        (2.24, 2.46, "alto"),
        (2.66, 2.82, "se"),
        (2.82, 3.14, "quema"),
        (3.16, 3.48, "afuera"),
        (3.62, 3.74, "y"),
        (3.76, 4.02, "queda"),
        (4.04, 4.38, "crudo"),
        (4.38, 4.82, "adentro"),
    ])
    # S03 (9.900 -> 14.850): Ojo pues, plátano bien verde, trozos gruesos y fritura suave para ablandarlo.
    + _offset(9.900, [
        (0.38, 0.62, "ojo"),
        (0.64, 0.90, "pues"),
        (1.24, 1.64, "plátano"),
        (1.64, 1.88, "bien"),
        (1.88, 2.14, "verde"),
        (2.44, 2.78, "trozos"),
        (2.78, 3.18, "gruesos"),
        (3.28, 3.42, "y"),
        (3.42, 3.88, "fritura"),
        (3.88, 4.16, "suave"),
        (4.18, 4.36, "para"),
        (4.36, 4.76, "ablandarlo"),
    ])
    # S04a (14.850 -> 16.430): Trozos gruesos parejos
    + _offset(14.850, [
        (0.12, 0.44, "trozos"),
        (0.44, 0.82, "gruesos"),
        (0.86, 1.30, "parejos"),
    ])
    # S04b (16.430 -> 18.050, media_start=1.580): aceite suave seis minutos
    + _offset(16.430, [
        (0.04, 0.34, "aceite"),
        (0.36, 0.78, "suave"),
        (0.80, 1.00, "seis"),
        (1.00, 1.30, "minutos"),
    ])
    # S04c (18.050 -> 19.800, media_start=3.200): y el tenedor entra como mantequilla
    + _offset(18.050, [
        (0.06, 0.14, "y"),
        (0.14, 0.24, "el"),
        (0.26, 0.64, "tenedor"),
        (0.64, 0.92, "entra"),
        (0.94, 1.14, "como"),
        (1.14, 1.62, "mantequilla"),
    ])
    # S05 (19.800 -> 24.750): ¡Ponga cuidado! Aplástalos en caliente de una, si se enfrían se parten todos.
    + _offset(19.800, [
        (0.42, 0.66, "ponga"),
        (0.68, 1.06, "cuidado"),
        (1.30, 1.86, "aplástalos"),
        (1.88, 2.04, "en"),
        (2.06, 2.38, "caliente"),
        (2.40, 2.50, "de"),
        (2.50, 2.84, "una"),
        (3.08, 3.24, "si"),
        (3.24, 3.42, "se"),
        (3.44, 3.78, "enfrían"),
        (3.78, 3.94, "se"),
        (3.96, 4.32, "parten"),
        (4.36, 4.66, "todos"),
    ])
    # S06 (24.750 -> 29.600): Presión firme y pareja, disco delgadito sin una sola grieta.
    + _offset(24.750, [
        (0.18, 0.64, "presión"),
        (0.72, 1.10, "firme"),
        (1.14, 1.24, "y"),
        (1.24, 1.56, "pareja"),
        (1.92, 2.20, "disco"),
        (2.22, 2.84, "delgadito"),
        (2.92, 3.22, "sin"),
        (3.22, 3.50, "una"),
        (3.50, 3.82, "sola"),
        (3.84, 4.34, "grieta"),
    ])
    # S07 (29.600 -> 34.700): ¡Truco secreto! Dos segundos en agua con ajo y sal, sacudes y aceite caliente.
    + _offset(29.600, [
        (0.12, 0.44, "truco"),
        (0.46, 0.96, "secreto"),
        (1.24, 1.46, "dos"),
        (1.48, 1.92, "segundos"),
        (1.94, 2.06, "en"),
        (2.06, 2.32, "agua"),
        (2.34, 2.56, "con"),
        (2.58, 2.76, "ajo"),
        (2.76, 2.84, "y"),
        (2.84, 3.06, "sal"),
        (3.24, 3.76, "sacudes"),
        (3.94, 4.06, "y"),
        (4.06, 4.44, "aceite"),
        (4.46, 4.96, "caliente"),
    ])
    # S08a (34.700 -> 37.200): Ese baño sella y burbujea al instante
    + _offset(34.700, [
        (0.18, 0.38, "ese"),
        (0.38, 0.68, "baño"),
        (0.72, 0.96, "sella"),
        (0.96, 1.06, "y"),
        (1.06, 1.48, "burbujea"),
        (1.50, 1.62, "al"),
        (1.62, 2.22, "instante"),
    ])
    # S08b (37.200 -> 39.650, media_start=2.500): salen doraditos con lluvia de sal
    + _offset(37.200, [
        (0.24, 0.56, "salen"),
        (0.56, 1.02, "doraditos"),
        (1.08, 1.26, "con"),
        (1.30, 1.72, "lluvia"),
        (1.72, 1.90, "de"),
        (1.90, 2.28, "sal"),
    ])
    # S09 (39.650 -> 44.600): ¡Mírame esta belleza dorada! Parejito, cero grasa en los dedos y suena a tostada.
    + _offset(39.650, [
        (0.16, 0.54, "mírame"),
        (0.58, 0.84, "esta"),
        (0.86, 1.18, "belleza"),
        (1.18, 1.52, "dorada"),
        (1.60, 2.04, "parejito"),
        (2.12, 2.44, "cero"),
        (2.44, 2.76, "grasa"),
        (2.76, 2.90, "en"),
        (2.90, 3.06, "los"),
        (3.08, 3.40, "dedos"),
        (3.60, 3.74, "y"),
        (3.76, 4.06, "suena"),
        (4.08, 4.22, "a"),
        (4.32, 4.64, "tostada"),
    ])
    # S10 (44.600 -> 49.550): [0.00-1.32s ASMR CRAAACK sin subtítulo] Oye cómo cruje ese borde, puro oro crocante, cero grasa.
    + _offset(44.600, [
        (1.34, 1.60, "oye"),
        (1.62, 1.88, "cómo"),
        (1.94, 2.30, "cruje"),
        (2.30, 2.46, "ese"),
        (2.46, 2.76, "borde"),
        (2.78, 3.14, "puro"),
        (3.20, 3.38, "oro"),
        (3.42, 3.86, "crocante"),
        (4.08, 4.42, "cero"),
        (4.44, 4.78, "grasa"),
    ])
    # S11 (49.550 -> 54.500): Debate serio hoy: patacones o tostones, y con hogao, suero costeño o guacamole.
    + _offset(49.550, [
        (0.16, 0.54, "debate"),
        (0.56, 0.86, "serio"),
        (0.86, 1.10, "hoy"),
        (1.30, 1.86, "patacones"),
        (1.88, 2.02, "o"),
        (2.04, 2.54, "tostones"),
        (2.58, 2.70, "y"),
        (2.70, 2.86, "con"),
        (2.86, 3.18, "hogao"),
        (3.34, 3.62, "suero"),
        (3.62, 4.12, "costeño"),
        (4.14, 4.26, "o"),
        (4.26, 4.78, "guacamole"),
    ])
    # S12 (54.500 -> 59.450): [0.00-1.02s ASMR mordisco Don Ajo] ¡Ey, Don Ajo! ¿Te estás comiendo a mi primo con hogao? ¡NOOO!
    + _offset(54.500, [
        (1.06, 1.26, "ey"),
        (1.30, 1.52, "don"),
        (1.52, 1.86, "ajo"),
        (2.12, 2.24, "te"),
        (2.26, 2.42, "estás"),
        (2.44, 2.96, "comiendo"),
        (3.02, 3.12, "a"),
        (3.12, 3.26, "mi"),
        (3.28, 3.54, "primo"),
        (3.54, 3.68, "con"),
        (3.68, 3.90, "hogao"),
        (3.96, 4.92, "nooo"),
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
