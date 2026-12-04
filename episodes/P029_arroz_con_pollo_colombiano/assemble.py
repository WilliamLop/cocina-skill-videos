#!/usr/bin/env python3
"""
Configuración del Episodio P029 (Arroz con Pollo Colombiano Sueltico y Jugoso)
para HyperFrames — `personajes-cocina-3d`.
Solo define los datos del episodio (`SHOTS`, `CAPTIONS`, metadatos) y delega
la validación y construcción HTML/GSAP al motor compartido de la skill.

Uso:
  python3 projects/P029_arroz_con_pollo_colombiano/assemble.py
  python3 projects/P029_arroz_con_pollo_colombiano/assemble.py --raw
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
PROJECT_NAME = "Arroz con Pollo Colombiano Sueltico y Jugoso (Cero Masudo, Cero Pollo Seco)"
TOTAL_DURATION = 59.550
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Etalonaje aplicado: --preset inteligente --golden-from 8
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (calibrados con `analyze_episode.py` + F0/scene)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.950, 0.000, False, "50% 44%", [], "S01 · HOOK EXPLOSIVO: Don Muslito seco en arroz masudo y pálido (S01_END->S01)"),
    ("S02",  4.950,  9.900, 0.000, True,  "72% 48%", [(0.25, 1.50, 1.05, 0, 0)], "S02 · Dúo diagnóstico: Agua sola y arroz sin guiso"),
    ("S03",  9.900, 15.000, 0.000, True,  "52% 42%", [(0.20, 1.80, 1.04, 0, 0)], "S03 · Don Muslito: Pollo con hueso + aromáticos para caldo dorado (padded +180ms)"),
    ("S04a", 15.000, 16.240, 0.000, False, "50% 52%", [], "S04a · Jump-cut #1: Sellar muslitos en caldero"),
    ("S04b", 16.240, 18.340, 1.240, False, "50% 50%", [(0.550, 0.10, 1.06, 0, 0)], "S04b · Jump-cut #2: Hervor con aromáticos 20 min"),
    ("S04c", 18.340, 19.950, 3.340, False, "50% 52%", [(0.000, 0.10, 1.08, 0, 0)], "S04c · Jump-cut #3: Colar oro líquido dorado"),
    ("S05",  19.950, 24.900, 0.000, True,  "72% 54%", [(0.25, 1.50, 1.05, 0, 0)], "S05 · Dúo sofrito: Cebolla, pimentón, achiote + tostar arroz"),
    ("S06",  24.900, 29.850, 0.000, False, "50% 52%", [(0.30, 2.00, 1.04, 0, 0)], "S06 · Food Porn VO #2: Nacarado + caldo caliente y cero revolver"),
    ("S07",  29.850, 34.800, 0.000, True,  "70% 44%", [(0.25, 1.50, 1.05, 0, 0)], "S07 · Dúo truco de fiesta: Pollo caliente hidratado con guiso y caldo"),
    ("S08a", 34.800, 36.900, 0.000, False, "50% 52%", [], "S08a · Jump-cut #1: Pollo jugoso con guiso y salsa inglesa"),
    ("S08b", 36.900, 39.750, 2.100, False, "50% 50%", [(0.358, 0.10, 1.07, 0, 0)], "S08b · Jump-cut #2: Mezclar con arveja, zanahoria y arroz sueltico"),
    ("S09",  39.750, 44.700, 0.000, True,  "68% 48%", [], "S09 · Don Muslito Estado C dorado achiotado y jugoso (L17)"),
    ("S10",  44.700, 49.650, 0.000, True,  "48% 50%", [], "S10 · Clímax ASMR: Arroz dorado cayendo grano por grano"),
    ("S11",  49.650, 54.600, 0.000, False, "46% 48%", [(0.20, 1.50, 1.05, 0, 0)], "S11 · Estado C 3/4: Debate salsa de tomate + papas fritas o tajada"),
    ("S12",  54.600, 59.550, 0.000, False, "48% 52%", [(0.98, 0.12, 1.09, 0, 0)], "S12 · Twist Arquetipo 3: Sabotaje de botella de salsa de tomate + loop"),
]

# ==============================================================================
# 3. MÚSICA POR MOMENTOS Y VOZ ELEVENLABS (Opcional)
# ==============================================================================
MUSIC_CUES = []
VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD (149 palabras calibradas contra audio real F0 20ms)
# Reglas estrictas: 1 palabra, siempre minúsculas, sin signos (¡!¿?.,:),
# conservando tildes en español, sin solapamientos y sin cruzar dips.
# ==============================================================================
def _offset(base, items):
    return [(round(base + s, 3), round(base + e, 3), w) for (s, e, w) in items]


CAPTIONS = (
    # S01 (0.000 -> 4.950): ¡Ah! ¿Por qué te quedó seco como cartón en este arroz masudo y pálido?
    _offset(0.000, [
        (0.14, 0.88, "aaah"),
        (1.12, 1.28, "por"),
        (1.32, 1.40, "qué"),
        (1.46, 1.54, "te"),
        (1.60, 1.84, "quedó"),
        (1.92, 2.18, "seco"),
        (2.18, 2.44, "como"),
        (2.50, 3.10, "cartón"),
        (3.18, 3.28, "en"),
        (3.28, 3.50, "este"),
        (3.50, 3.70, "arroz"),
        (3.76, 4.08, "masudo"),
        (4.16, 4.24, "y"),
        (4.24, 4.70, "pálido"),
    ])
    # S02 (4.950 -> 9.900): ¡Pues claro! Hierves el pollo en agua sola y cocinas el arroz sin guiso.
    + _offset(4.950, [
        (0.24, 0.36, "pues"),
        (0.46, 0.96, "claro"),
        (1.24, 1.62, "hierves"),
        (1.70, 1.84, "el"),
        (1.90, 2.20, "pollo"),
        (2.20, 2.34, "en"),
        (2.34, 2.52, "agua"),
        (2.58, 2.88, "sola"),
        (3.14, 3.26, "y"),
        (3.32, 3.70, "cocinas"),
        (3.74, 3.84, "el"),
        (3.84, 4.12, "arroz"),
        (4.18, 4.36, "sin"),
        (4.38, 4.72, "guiso"),
    ])
    # S03 (9.900 -> 15.000): Ojo pues, pollo con hueso, cebolla, ajo y cilantro para sacar caldo dorado.
    + _offset(9.900, [
        (0.16, 0.40, "ojo"),
        (0.46, 0.62, "pues"),
        (1.16, 1.44, "pollo"),
        (1.48, 1.66, "con"),
        (1.66, 2.02, "hueso"),
        (2.38, 2.84, "cebolla"),
        (2.88, 3.14, "ajo"),
        (3.22, 3.36, "y"),
        (3.40, 3.88, "cilantro"),
        (3.96, 4.20, "para"),
        (4.24, 4.46, "sacar"),
        (4.48, 4.68, "caldo"),
        (4.70, 4.96, "dorado"),
    ])
    # S04a (15.000 -> 16.240): Sellas los muslitos
    + _offset(15.000, [
        (0.16, 0.44, "sellas"),
        (0.44, 0.58, "los"),
        (0.58, 1.12, "muslitos"),
    ])
    # S04b (16.240 -> 18.340, media_start=1.240): hierves con aromáticos veinte minutos
    + _offset(16.240, [
        (0.10, 0.46, "hierves"),
        (0.50, 0.64, "con"),
        (0.64, 1.28, "aromáticos"),
        (1.32, 1.64, "veinte"),
        (1.66, 2.04, "minutos"),
    ])
    # S04c (18.340 -> 19.950, media_start=3.340): y cuelas oro líquido
    + _offset(18.340, [
        (0.12, 0.24, "y"),
        (0.30, 0.68, "cuelas"),
        (0.84, 1.04, "oro"),
        (1.04, 1.28, "líquido"),
    ])
    # S05 (19.950 -> 24.900): Ponga cuidado, sofrito de cebolla, pimentón, achiote y tuestas el arroz ahí mismo.
    + _offset(19.950, [
        (0.14, 0.40, "ponga"),
        (0.44, 0.84, "cuidado"),
        (1.16, 1.50, "sofrito"),
        (1.52, 1.70, "de"),
        (1.76, 2.12, "cebolla"),
        (2.18, 2.64, "pimentón"),
        (2.76, 3.10, "achiote"),
        (3.38, 3.50, "y"),
        (3.56, 3.88, "tuestas"),
        (3.88, 4.00, "el"),
        (4.00, 4.30, "arroz"),
        (4.36, 4.56, "ahí"),
        (4.56, 4.88, "mismo"),
    ])
    # S06 (24.900 -> 29.850): Cada grano bebe color, [TSZZZZZ vapor] caldo caliente y cero revolver.
    + _offset(24.900, [
        (0.16, 0.42, "cada"),
        (0.48, 0.80, "grano"),
        (0.82, 1.08, "bebe"),
        (1.16, 1.48, "color"),
        (2.44, 2.74, "caldo"),
        (2.78, 3.38, "caliente"),
        (3.50, 3.64, "y"),
        (3.76, 4.06, "cero"),
        (4.08, 4.56, "revolver"),
    ])
    # S07 (29.850 -> 34.800): Truco de fiesta, desmecha el pollo caliente con guiso y caldo, jamás reseco.
    + _offset(29.850, [
        (0.14, 0.34, "truco"),
        (0.36, 0.56, "de"),
        (0.58, 1.12, "fiesta"),
        (1.36, 1.74, "desmecha"),
        (1.78, 1.94, "el"),
        (1.98, 2.24, "pollo"),
        (2.26, 2.68, "caliente"),
        (2.72, 2.90, "con"),
        (2.92, 3.10, "guiso"),
        (3.12, 3.24, "y"),
        (3.28, 3.60, "caldo"),
        (3.80, 4.18, "jamás"),
        (4.22, 4.66, "reseco"),
    ])
    # S08a (34.800 -> 36.900): Pollo jugoso con salsa inglesa
    + _offset(34.800, [
        (0.14, 0.44, "pollo"),
        (0.48, 0.94, "jugoso"),
        (0.98, 1.14, "con"),
        (1.16, 1.38, "salsa"),
        (1.40, 1.92, "inglesa"),
    ])
    # S08b (36.900 -> 39.750, media_start=2.100): mezclas con arveja, zanahoria y arroz sueltico
    + _offset(36.900, [
        (0.12, 0.48, "mezclas"),
        (0.52, 0.76, "con"),
        (0.80, 1.16, "arveja"),
        (1.22, 1.82, "zanahoria"),
        (1.84, 1.96, "y"),
        (1.98, 2.24, "arroz"),
        (2.26, 2.72, "sueltico"),
    ])
    # S09 (39.750 -> 44.700): Mírame este brillo dorado, grano sueltico, pollo jugoso y aroma de domingo.
    + _offset(39.750, [
        (0.12, 0.46, "mírame"),
        (0.52, 0.70, "este"),
        (0.72, 1.02, "brillo"),
        (1.04, 1.42, "dorado"),
        (1.60, 1.92, "grano"),
        (1.96, 2.52, "sueltico"),
        (2.58, 2.88, "pollo"),
        (2.90, 3.40, "jugoso"),
        (3.62, 3.74, "y"),
        (3.76, 4.10, "aroma"),
        (4.12, 4.28, "de"),
        (4.30, 4.76, "domingo"),
    ])
    # S10 (44.700 -> 49.650): [0.00-0.24s ASMR limpio] Mira cómo cae grano por grano, [pausa ASMR] puro sabor, cero mazacote.
    + _offset(44.700, [
        (0.26, 0.52, "mira"),
        (0.56, 0.86, "cómo"),
        (0.92, 1.24, "cae"),
        (1.30, 1.70, "grano"),
        (1.76, 1.94, "por"),
        (1.96, 2.34, "grano"),
        (2.78, 3.08, "puro"),
        (3.12, 3.58, "sabor"),
        (3.82, 4.12, "cero"),
        (4.14, 4.62, "mazacote"),
    ])
    # S11 (49.650 -> 54.600): Debate serio hoy, con salsa de tomate encima o crimen, papas fritas o tajada.
    + _offset(49.650, [
        (0.14, 0.52, "debate"),
        (0.56, 0.82, "serio"),
        (0.84, 1.06, "hoy"),
        (1.24, 1.40, "con"),
        (1.44, 1.62, "salsa"),
        (1.64, 1.78, "de"),
        (1.82, 2.14, "tomate"),
        (2.16, 2.64, "encima"),
        (2.70, 2.82, "o"),
        (2.82, 3.08, "crimen"),
        (3.42, 3.68, "papas"),
        (3.74, 4.12, "fritas"),
        (4.22, 4.36, "o"),
        (4.44, 4.78, "tajada"),
    ])
    # S12 (54.600 -> 59.550): [0.00-0.96s PFFFT-SQUIRT! ketchup] ¡Ey, quieto! Baja esa salsa de tomate que me tapas el guiso, ¡nooo!
    + _offset(54.600, [
        (0.98, 1.28, "ey"),
        (1.40, 1.88, "quieto"),
        (2.12, 2.44, "baja"),
        (2.46, 2.60, "esa"),
        (2.62, 2.88, "salsa"),
        (2.90, 3.00, "de"),
        (3.02, 3.34, "tomate"),
        (3.36, 3.54, "que"),
        (3.58, 3.72, "me"),
        (3.74, 4.02, "tapas"),
        (4.04, 4.22, "el"),
        (4.26, 4.50, "guiso"),
        (4.52, 4.94, "nooo"),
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
