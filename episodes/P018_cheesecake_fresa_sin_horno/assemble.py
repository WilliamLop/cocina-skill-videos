#!/usr/bin/env python3
"""
Configuración del Episodio para HyperFrames —  (v1.2.0).
Proyecto: P018_cheesecake_fresa_sin_horno
Video Editado por Usuario (73.633s con animaciones de entrada y salida)
Color Grade Inteligente Dulce (pale_pop + berry_pop) + Música 4 Momentos + Subtítulos Palabra por Palabra
"""

import os
import sys

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))


def _find_skill_scripts_dir(start_dir):
    curr = start_dir
    for _ in range(8):
        candidate = os.path.join(curr, ".agent", "skills", "personajes-cocina-3d", "scripts")
        if os.path.isdir(candidate):
            return candidate
        parent = os.path.dirname(curr)
        if parent == curr:
            break
        curr = parent
    raise RuntimeError("No se encontró scripts dir.")


SKILL_SCRIPTS_DIR = _find_skill_scripts_dir(PROJECT_DIR)
if SKILL_SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, SKILL_SCRIPTS_DIR)

from build_hyperframes import build_episode

# ==============================================================================
# 1. CONFIGURACIÓN DEL EPISODIO (Video editado por usuario: 73.633s)
# ==============================================================================
PROJECT_NAME = "Cheesecake de Fresa Sin Horno (Compota Casera Espejo)"
TOTAL_DURATION = 73.633
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. PLANO BASE (Video editado continuo con transiciones de usuario)
# ==============================================================================
SHOTS = [
    ("video_editado", 0.000, 73.633, 0.00, False, "50% 50%", [], "Episodio Editado por Usuario con Animaciones In/Out"),
]

# ==============================================================================
# 3. MÚSICA SINCRONIZADA POR MOMENTOS (4 Momentos con Ducking Dinámico)
# ==============================================================================
MUSIC_CUES = [
    {
        "id": "hook",
        "src": "assets/music_01_hook.wav",
        "start_t": 0.000,
        "end_t": 5.277,
        "volume": "0.15",
        "fade_in": 0.04,
        "fade_out": 0.15,
    },
    {
        "id": "groove",
        "src": "assets/music_02_groove.wav",
        "start_t": 5.277,
        "end_t": 47.300,
        "volume": "0.12",
        "fade_in": 0.15,
        "fade_out": 0.25,
        # Sube a 1.55x en las tres ventanas Food Porn
        "duck_windows": [(9.87, 15.38, 1.55), (25.17, 30.84, 1.55), (41.43, 47.30, 1.55)],
    },
    {
        "id": "climax",
        "src": "assets/music_03_climax.wav",
        "start_t": 47.300,
        "end_t": 68.072,
        "volume": "0.15",
        "fade_in": 0.25,
        "fade_out": 0.20,
        # Silencio total (0.0) durante el ASMR del corte en S12 (58.00–59.15s)
        "duck_windows": [(58.00, 59.15, 0.0)],
    },
    {
        "id": "sting",
        "src": "assets/music_04_sting.wav",
        "start_t": 68.072,
        "end_t": 73.633,
        "volume": "0.16",
        "fade_in": 0.05,
        "fade_out": 0.15,
    },
]

VOICE_TRACKS = []
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD SINCRONIZADOS
# ==============================================================================
CAPTIONS = [
    (0.160, 0.400, "ay"),
    (0.400, 0.650, "ave"),
    (0.650, 1.050, "maría"),
    (1.050, 1.180, "me"),
    (1.180, 1.380, "estoy"),
    (1.380, 1.640, "ahogando"),
    (1.740, 2.050, "oye"),
    (2.050, 2.560, "hiciste"),
    (2.820, 3.260, "cheesecake"),
    (3.320, 3.450, "o"),
    (3.660, 4.200, "sopa"),
    (4.260, 4.380, "de"),
    (4.420, 4.760, "yogur"),
    (4.800, 5.340, "pues"),
    (5.697, 5.877, "vea"),
    (5.957, 6.157, "pues"),
    (6.517, 6.717, "sabes"),
    (6.777, 6.877, "por"),
    (6.877, 7.057, "qué"),
    (7.057, 7.257, "esa"),
    (7.257, 7.527, "base"),
    (7.527, 7.657, "se"),
    (7.657, 7.957, "desarma"),
    (7.957, 8.157, "como"),
    (8.157, 8.457, "arena"),
    (8.777, 8.907, "es"),
    (8.907, 9.027, "que"),
    (9.027, 9.157, "la"),
    (9.157, 9.457, "armas"),
    (9.457, 9.587, "al"),
    (9.587, 9.787, "ojo"),
    (9.817, 10.217, "campeón"),
    (10.530, 10.792, "hagamos"),
    (10.792, 10.922, "una"),
    (10.922, 11.092, "cosa"),
    (11.092, 11.392, "galleta"),
    (11.392, 11.630, "bien"),
    (11.630, 11.942, "molida"),
    (11.950, 12.442, "mantequilla"),
    (12.442, 12.730, "medida"),
    (13.150, 13.292, "y"),
    (13.510, 13.942, "aplastas"),
    (13.942, 14.292, "firme"),
    (14.370, 14.592, "con"),
    (14.592, 15.670, "vaso"),
    (15.847, 16.067, "ojo"),
    (16.147, 16.389, "pues"),
    (16.707, 17.039, "quince"),
    (17.039, 17.389, "minutos"),
    (17.389, 17.567, "al"),
    (17.647, 17.989, "frío"),
    (18.387, 18.589, "porque"),
    (18.589, 18.739, "si"),
    (18.739, 18.889, "no"),
    (18.889, 19.307, "endurece"),
    (19.367, 19.767, "primero"),
    (20.107, 20.227, "la"),
    (20.307, 20.589, "crema"),
    (20.589, 20.719, "la"),
    (20.719, 21.007, "rompe"),
    (21.017, 21.137, "y"),
    (21.147, 21.372, "aquí"),
    (21.372, 21.640, "viene"),
    (21.680, 21.860, "el"),
    (22.420, 22.760, "secreto"),
    (22.820, 22.980, "queso"),
    (22.980, 23.140, "a"),
    (23.200, 23.740, "temperatura"),
    (24.200, 24.772, "ambiente"),
    (24.772, 25.000, "y"),
    (25.080, 25.372, "crema"),
    (25.372, 25.672, "helada"),
    (25.672, 25.922, "papá"),
    (25.922, 26.022, "o"),
    (26.022, 26.122, "ni"),
    (26.122, 26.322, "sube"),
    (26.332, 26.452, "sí"),
    (26.462, 26.582, "me"),
    (26.592, 26.712, "entiendes"),
    (26.722, 26.842, "bates"),
    (26.852, 26.972, "el"),
    (26.982, 27.102, "queso"),
    (27.112, 27.245, "suave"),
    (27.753, 28.095, "levantas"),
    (28.095, 28.393, "picos"),
    (28.473, 28.945, "firmes"),
    (28.945, 29.095, "y"),
    (29.433, 29.793, "mezclas"),
    (29.853, 30.045, "sin"),
    (30.045, 30.445, "bajarle"),
    (30.445, 30.545, "el"),
    (30.545, 30.845, "aire"),
    (31.273, 31.505, "sin"),
    (31.505, 31.673, "mis"),
    (31.673, 31.973, "gotas"),
    (32.093, 32.373, "quedas"),
    (32.373, 32.573, "más"),
    (32.573, 33.113, "empalagoso"),
    (33.173, 33.255, "que"),
    (33.255, 33.405, "tu"),
    (33.473, 33.755, "ex"),
    (34.133, 34.405, "eh"),
    (34.405, 34.705, "ave"),
    (34.705, 35.105, "maría"),
    (35.293, 35.655, "poquito"),
    (35.655, 35.805, "que"),
    (35.805, 35.955, "no"),
    (35.955, 36.105, "es"),
    (36.105, 36.555, "limonada"),
    (37.060, 37.240, "ni"),
    (37.320, 37.522, "por"),
    (37.522, 37.722, "el"),
    (37.722, 38.122, "berraco"),
    (38.122, 38.340, "me"),
    (38.420, 38.672, "quitas"),
    (38.672, 38.822, "la"),
    (38.822, 39.222, "corona"),
    (39.580, 39.722, "o"),
    (39.740, 39.972, "qué"),
    (39.972, 40.260, "vas"),
    (40.260, 40.372, "a"),
    (40.372, 40.772, "comprar"),
    (40.772, 41.240, "mermelada"),
    (41.320, 41.500, "falsa"),
    (41.500, 41.592, "de"),
    (41.592, 41.772, "frasco"),
    (41.782, 41.805, "ponga"),
    (41.813, 42.205, "cuidado"),
    (42.573, 42.955, "fresas"),
    (42.955, 43.333, "reales"),
    (43.673, 44.005, "azúcar"),
    (44.073, 44.273, "y"),
    (44.393, 44.855, "limón"),
    (45.153, 45.505, "cero"),
    (45.505, 45.905, "agua"),
    (45.973, 46.105, "y"),
    (46.105, 46.405, "cero"),
    (46.413, 46.705, "pintura"),
    (46.705, 47.055, "roja"),
    (47.360, 47.822, "déjelo"),
    (47.880, 48.172, "hervir"),
    (48.240, 48.622, "espesito"),
    (48.622, 48.822, "hasta"),
    (48.840, 48.980, "que"),
    (49.040, 49.322, "saque"),
    (49.322, 49.572, "este"),
    (49.572, 49.972, "espejo"),
    (50.080, 50.472, "rubí"),
    (50.472, 51.072, "natural"),
    (51.760, 52.022, "qué"),
    (52.022, 52.620, "belleza"),
    (52.720, 53.122, "pues"),
    (53.496, 53.898, "soy"),
    (53.898, 54.248, "limón"),
    (54.256, 54.448, "no"),
    (54.556, 55.148, "esponja"),
    (55.696, 56.098, "aguanta"),
    (56.136, 56.576, "mijo"),
    (56.816, 56.948, "que"),
    (56.976, 57.298, "eso"),
    (57.298, 57.448, "me"),
    (57.448, 57.798, "deja"),
    (57.798, 58.176, "brillando"),
    (58.176, 58.328, "como"),
    (58.328, 58.548, "espejo"),
    (59.400, 59.622, "epa"),
    (59.680, 60.022, "viste"),
    (60.160, 60.322, "ese"),
    (60.380, 60.722, "corte"),
    (60.722, 61.122, "firme"),
    (61.122, 61.372, "como"),
    (61.540, 61.972, "roca"),
    (61.972, 62.122, "y"),
    (62.122, 62.322, "ni"),
    (62.380, 62.572, "una"),
    (62.620, 63.022, "gota"),
    (63.022, 63.172, "de"),
    (63.260, 63.672, "sopa"),
    (63.753, 64.105, "ahora"),
    (64.105, 64.355, "sí"),
    (64.513, 64.955, "confiesa"),
    (64.973, 65.255, "sin"),
    (65.255, 65.655, "pelear"),
    (65.753, 66.055, "esto"),
    (66.055, 66.405, "lleva"),
    (66.673, 67.205, "grenetina"),
    (67.205, 67.325, "o"),
    (67.333, 67.705, "cuaja"),
    (67.705, 67.905, "con"),
    (67.913, 68.155, "pura"),
    (68.173, 68.505, "crema"),
    (68.515, 68.524, "eso"),
    (68.552, 68.674, "sí"),
    (68.732, 69.024, "respeta"),
    (69.052, 69.274, "cuatro"),
    (69.312, 69.524, "horas"),
    (69.612, 69.874, "llevaba"),
    (69.874, 70.324, "escondido"),
    (70.592, 70.874, "desde"),
    (70.874, 71.024, "la"),
    (71.024, 71.374, "base"),
    (71.412, 71.924, "qué"),
    (72.032, 72.574, "pecao"),
    (72.632, 73.124, "rata"),
    (73.134, 73.550, "cítrica"),
]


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
