#!/usr/bin/env python3
"""
Configuración del Episodio para HyperFrames — `personajes-cocina-3d` (Formato 3).
Proyecto: P020_arroz_blanco_graneado
Decisión editorial: Opción A (duración íntegra de 63.792 s sin recortar clips).
Voz seca + Foley puro (-14.5 LUFS, cero música de fondo).

Uso:
  python3 projects/P020_arroz_blanco_graneado/assemble.py
  python3 projects/P020_arroz_blanco_graneado/assemble.py --raw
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
PROJECT_NAME = "Arroz Blanco Graneado Perfecto (Cero Masudo)"
TOTAL_DURATION = 63.792
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (63.792 s — OPCIÓN A ÍNTEGRA)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Dips-to-black sutiles de 0.14s (0.07s in + 0.07s out) en cambios clave de estación.
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.608, 0.00, False, "50% 42%", [], "S01 · HOOK EXPLOSIVO: Arroz masudo tipo cemento + grito"),
    ("S02",  4.608,  9.566, 0.00, True,  "58% 48%", [(0.15, 1.80, 1.04, 0, 0), (3.85, 0.12, 1.09, 0, 0)], "S02 · Diagnóstico con Don Ajo: almidón suelto"),
    ("S03",  9.566, 14.524, 0.00, False, "50% 42%", [(0.20, 2.00, 1.05, 0, 0), (3.10, 0.10, 1.10, 0, 0)], "S03 · Paso 1: Lavado purificador en agua fría"),
    ("S04", 14.524, 21.524, 0.00, True,  "42% 52%", [(0.15, 3.20, 1.05, 0, 0), (5.40, 0.12, 1.10, 0, 0)], "S04 · Paso 2: Nacarado con Don Ajo en aceite caliente"),
    ("S05", 21.524, 27.494, 0.00, False, "50% 52%", [(0.15, 3.00, 1.05, 0, 0)], "S05 · Proporción 1:1.5: agua hirviendo a borbotones"),
    ("S06", 27.494, 33.286, 0.00, False, "50% 50%", [(0.20, 3.50, 1.05, 0, 0)], "S06 · Macro hervido: cráteres volcánicos de vapor"),
    ("S07", 33.286, 40.286, 0.00, True,  "72% 45%", [(0.20, 2.50, 1.04, 0, 0), (5.10, 0.10, 1.10, 0, 0)], "S07 · Tapa hermética y fuego mínimo 15 minutos"),
    ("S08", 40.286, 46.256, 0.00, False, "75% 55%", [(0.15, 3.00, 1.05, 0, 0)], "S08 · Reposo al vapor 5 minutos con Don Ajo"),
    ("S09", 46.256, 51.589, 0.00, True,  "50% 48%", [(0.20, 2.20, 1.05, 0, 0), (3.40, 0.12, 1.10, 0, 0)], "S09 · Clímax ASMR: desgrane con tenedor"),
    ("S10", 51.589, 57.968, 0.00, True,  "55% 42%", [(0.40, 0.12, 1.07, 0, 0), (2.00, 2.50, 1.04, 0, 0)], "S10 · Estado C: Granito libre y suelto"),
    ("S11", 57.968, 63.792, 0.00, False, "65% 68%", [(0.20, 3.20, 1.05, 0, 0)], "S11 · Cierre y pregunta de debate: ¿lo lavan o directo?"),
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
    # S01 (0.000s - 4.608s): "sácame de aquí estamos pegados como cemento ayuda"
    _offset_captions(0.000, [
        (0.14, 0.55, "sácame"),
        (0.56, 0.75, "de"),
        (0.76, 1.24, "aquí"),
        (1.48, 1.95, "estamos"),
        (1.96, 2.50, "pegados"),
        (2.51, 2.84, "como"),
        (2.85, 3.44, "cemento"),
        (3.64, 4.42, "ayuda"),
    ])
    # S02 (4.608s - 9.566s): "te ahogaste en tu propio almidón novato si no me lavas ese polvo suelto vas a crear engrudo de piñata"
    + _offset_captions(4.608, [
        (0.14, 0.28, "te"),
        (0.29, 0.65, "ahogaste"),
        (0.66, 0.80, "en"),
        (0.81, 0.94, "tu"),
        (0.95, 1.26, "propio"),
        (1.27, 1.62, "almidón"),
        (1.63, 1.96, "novato"),
        (2.38, 2.50, "si"),
        (2.51, 2.63, "no"),
        (2.64, 2.76, "me"),
        (2.96, 3.20, "lavas"),
        (3.21, 3.36, "ese"),
        (3.37, 3.58, "polvo"),
        (3.59, 3.82, "suelto"),
        (3.85, 3.98, "vas"),
        (3.99, 4.08, "a"),
        (4.09, 4.28, "crear"),
        (4.29, 4.52, "engrudo"),
        (4.53, 4.62, "de"),
        (4.63, 4.84, "piñata"),
    ])
    # S03 (9.566s - 14.524s): "agua fría en el colador hasta que salga limpia como lágrima de envidioso"
    + _offset_captions(9.566, [
        (0.38, 0.72, "agua"),
        (0.78, 1.20, "fría"),
        (1.24, 1.44, "en"),
        (1.45, 1.64, "el"),
        (1.65, 2.06, "colador"),
        (2.26, 2.52, "hasta"),
        (2.53, 2.72, "que"),
        (2.73, 3.00, "salga"),
        (3.01, 3.28, "limpia"),
        (3.29, 3.50, "como"),
        (3.51, 3.80, "lágrima"),
        (3.81, 3.94, "de"),
        (3.95, 4.30, "envidioso"),
    ])
    # S04 (14.524s - 21.524s): "aceite caliente diente de ajo aplastado y sofríes dos minutos hasta nacarar cada grano eso sella el almidón exterior"
    + _offset_captions(14.524, [
        (0.52, 0.92, "aceite"),
        (0.93, 1.42, "caliente"),
        (1.70, 1.96, "diente"),
        (1.97, 2.14, "de"),
        (2.15, 2.36, "ajo"),
        (2.37, 2.80, "aplastado"),
        (2.88, 3.00, "y"),
        (3.01, 3.36, "sofríes"),
        (3.37, 3.58, "dos"),
        (3.59, 3.96, "minutos"),
        (3.97, 4.24, "hasta"),
        (4.25, 4.64, "nacarar"),
        (4.65, 4.90, "cada"),
        (4.91, 5.26, "grano"),
        (5.46, 5.68, "eso"),
        (5.69, 5.94, "sella"),
        (5.95, 6.08, "el"),
        (6.09, 6.44, "almidón"),
        (6.45, 6.86, "exterior"),
    ])
    # S05 (21.524s - 27.494s): "y nada de agua fría agua hirviendo a borbotones taza y media por taza de arroz sal y nada más"
    + _offset_captions(21.524, [
        (0.14, 0.26, "y"),
        (0.27, 0.50, "nada"),
        (0.51, 0.64, "de"),
        (0.65, 0.86, "agua"),
        (0.87, 1.14, "fría"),
        (1.56, 1.84, "agua"),
        (1.85, 2.20, "hirviendo"),
        (2.21, 2.32, "a"),
        (2.33, 2.76, "borbotones"),
        (3.12, 3.34, "taza"),
        (3.35, 3.44, "y"),
        (3.45, 3.68, "media"),
        (3.69, 3.84, "por"),
        (3.85, 4.06, "taza"),
        (4.07, 4.20, "de"),
        (4.21, 4.48, "arroz"),
        (4.86, 5.06, "sal"),
        (5.07, 5.18, "y"),
        (5.19, 5.42, "nada"),
        (5.43, 5.66, "más"),
    ])
    # S06 (27.494s - 33.286s): "fuego vivo destapado hasta que el agua baje y veas estos cráteres de vapor"
    + _offset_captions(27.494, [
        (0.56, 0.86, "fuego"),
        (0.87, 1.12, "vivo"),
        (1.13, 1.60, "destapado"),
        (1.61, 1.86, "hasta"),
        (1.87, 2.04, "que"),
        (2.05, 2.18, "el"),
        (2.19, 2.48, "agua"),
        (2.49, 2.84, "baje"),
        (3.44, 3.58, "y"),
        (3.59, 3.86, "veas"),
        (3.87, 4.16, "estos"),
        (4.17, 4.68, "cráteres"),
        (4.69, 4.86, "de"),
        (4.87, 5.28, "vapor"),
    ])
    # S07 (33.286s - 40.286s): "ahora fuego mínimo tapas hermético y por lo que más quieras prohibido destapar quince minutos"
    + _offset_captions(33.286, [
        (0.92, 1.24, "ahora"),
        (1.25, 1.60, "fuego"),
        (1.61, 2.02, "mínimo"),
        (2.36, 2.76, "tapas"),
        (2.77, 3.34, "hermético"),
        (3.66, 3.78, "y"),
        (3.79, 3.94, "por"),
        (3.95, 4.08, "lo"),
        (4.09, 4.22, "que"),
        (4.23, 4.42, "más"),
        (4.43, 4.70, "quieras"),
        (5.12, 5.52, "prohibido"),
        (5.53, 5.94, "destapar"),
        (5.95, 6.28, "quince"),
        (6.29, 6.70, "minutos"),
    ])
    # S08 (40.286s - 46.256s): "apagas el fuego y lo dejas descansar cinco minutos tapado la humedad tiene que repartirse sola de arriba a abajo"
    + _offset_captions(40.286, [
        (0.14, 0.46, "apagas"),
        (0.47, 0.60, "el"),
        (0.61, 0.90, "fuego"),
        (0.91, 1.02, "y"),
        (1.03, 1.16, "lo"),
        (1.17, 1.46, "dejas"),
        (1.47, 1.92, "descansar"),
        (1.93, 2.18, "cinco"),
        (2.19, 2.50, "minutos"),
        (2.51, 2.86, "tapado"),
        (3.46, 3.62, "la"),
        (3.63, 3.96, "humedad"),
        (3.97, 4.20, "tiene"),
        (4.21, 4.36, "que"),
        (4.37, 4.82, "repartirse"),
        (4.83, 5.04, "sola"),
        (5.05, 5.18, "de"),
        (5.19, 5.40, "arriba"),
        (5.41, 5.48, "a"),
        (5.49, 5.70, "abajo"),
    ])
    # S09 (46.256s - 51.589s): "mira esta nube de gloria cada grano suelto hinchado y sin pegarse"
    + _offset_captions(46.256, [
        (0.28, 0.66, "mira"),
        (0.72, 0.98, "esta"),
        (0.99, 1.32, "nube"),
        (1.33, 1.48, "de"),
        (1.49, 1.86, "gloria"),
        (2.08, 2.46, "cada"),
        (2.47, 2.92, "grano"),
        (2.93, 3.36, "suelto"),
        (3.37, 4.00, "hinchado"),
        (4.42, 4.56, "y"),
        (4.57, 4.78, "sin"),
        (4.79, 5.22, "pegarse"),
    ])
    # S10 (51.589s - 57.968s): "soy libre mírame rodar sin una sola gota de goma pegajosa jajaja"
    + _offset_captions(51.589, [
        (0.60, 1.08, "soy"),
        (1.09, 1.72, "libre"),
        (2.10, 2.54, "mírame"),
        (2.55, 2.96, "rodar"),
        (3.04, 3.26, "sin"),
        (3.27, 3.52, "una"),
        (3.60, 3.88, "sola"),
        (3.89, 4.18, "gota"),
        (4.19, 4.34, "de"),
        (4.42, 4.82, "goma"),
        (4.83, 5.50, "pegajosa"),
        (5.92, 6.30, "jajaja"),
    ])
    # S11 (57.968s - 63.792s): "en tu casa lo lavan antes o lo echan directo como viene cuéntame abajo antes de que se te vuelva a batir"
    + _offset_captions(57.968, [
        (0.16, 0.30, "en"),
        (0.31, 0.44, "tu"),
        (0.45, 0.72, "casa"),
        (0.73, 0.88, "lo"),
        (0.89, 1.18, "lavan"),
        (1.19, 1.48, "antes"),
        (1.49, 1.62, "o"),
        (1.63, 1.80, "lo"),
        (1.81, 2.08, "echan"),
        (2.09, 2.46, "directo"),
        (2.47, 2.70, "como"),
        (2.71, 2.98, "viene"),
        (3.54, 3.92, "cuéntame"),
        (3.93, 4.24, "abajo"),
        (4.25, 4.50, "antes"),
        (4.51, 4.66, "de"),
        (4.67, 4.80, "que"),
        (4.81, 4.94, "se"),
        (4.95, 5.06, "te"),
        (5.07, 5.28, "vuelva"),
        (5.29, 5.36, "a"),
        (5.37, 5.58, "batir"),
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
