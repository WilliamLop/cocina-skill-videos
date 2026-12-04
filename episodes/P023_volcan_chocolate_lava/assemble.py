#!/usr/bin/env python3
"""
Configuración del Episodio P023 (Volcán de Chocolate para Impresionar) para HyperFrames — `personajes-cocina-3d`.
Duración íntegra sincronizada: 63.109 s (13 clips calibrados respetando los recortes exactos de cada clip,
voz seca + Foley puro a -14.5 LUFS, etalonaje inteligente_dulce / berry_pop desde S09, cero BGM).

Uso:
  python3 projects/P023_volcan_chocolate_lava/assemble.py
  python3 projects/P023_volcan_chocolate_lava/assemble.py --raw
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
PROJECT_NAME = "Volcán de Chocolate para Impresionar (De Ladrillo Seco a Lava Fundente)"
TOTAL_DURATION = 63.209
DEFAULT_MEDIA_START = 0.00
USE_COLOR_GRADE = True  # Color grade aplicado: --preset inteligente_dulce --golden-from 9
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# ==============================================================================
# 2. MAPA DE PLANOS SINCRONIZADOS (63.209 s — TIEMPOS ÍNTEGROS DE CADA CLIP)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - media_start=0.00 en todos para respetar al milisegundo los recortes sincronizados.
#   - Dips-to-black de 0.14s solo en pausas naturales de estación (`S05`, `S08`, `S10`).
#   - origin y cam_moves calibrados con grillas 25/50/75% (.calibration/sheets/).
# ==============================================================================
SHOTS = [
    ("S01",  0.000,  4.708, 0.00, False, "50% 45%", [], "S01 · HOOK MISIÓN: ¿Postre de lujo y le sacas este ladrillo? (S01_END->S01)"),
    ("S02",  4.708,  9.458, 0.00, False, "62% 52%", [(0.15, 1.80, 1.05, 0, 0), (3.40, 0.12, 1.10, 0, 0)], "S02 · Dúo coach: Tranquilo Romeo, bota esa harina blanca"),
    ("S03",  9.458, 14.408, 0.00, False, "35% 48%", [(0.20, 2.00, 1.05, 0, 0)], "S03 · Don Volcán físico: Chocolate 70% + mantequilla a baño María"),
    ("S04", 14.408, 19.366, 0.00, False, "50% 56%", [(0.20, 2.40, 1.05, 0, 0), (3.40, 0.12, 1.08, 0, 0)], "S04 · Food Porn VO: Huevo batido, chocolate tibio y pizca de harina"),
    ("S05", 19.366, 24.241, 0.00, True,  "50% 58%", [(0.20, 1.80, 1.05, 0, 0), (2.55, 0.12, 1.10, 0, 0)], "S05 · Food Porn VO: Truco de restaurante con cacao en molde"),
    ("S06", 24.241, 29.126, 0.00, False, "64% 58%", [(0.20, 2.00, 1.05, 0, 0), (4.20, 0.10, 1.09, 0, 0)], "S06 · Dúo frente al horno: 10 minutos exactos, centro temblando"),
    ("S07", 29.126, 33.959, 0.00, False, "50% 52%", [(0.35, 0.12, 1.08, 0, 0), (1.40, 1.80, 1.04, 0, 0)], "S07 · Don Volcán físico: Frenar manos, 1 minuto de reposo"),
    ("S08", 33.959, 38.917, 0.00, True,  "50% 58%", [(0.25, 2.40, 1.06, 0, 0)], "S08 · Food Porn VO (Estado C): Desmoldado negro + nieve blanca"),
    ("S09", 38.917, 43.667, 0.00, False, "50% 48%", [(0.40, 1.80, 1.05, 0, 0), (2.80, 0.12, 1.10, 0, 0)], "S09 · Don Volcán Estado C galán (hasta la suegra te aplaude)"),
    ("S10", 43.667, 48.625, 0.00, True,  "50% 58%", [(0.85, 2.60, 1.06, 0, 0)], "S10 · Clímax ASMR (0.86s silencio): Corte + cascada de lava tibia"),
    ("S11", 48.625, 53.500, 0.00, False, "65% 54%", [(0.20, 1.80, 1.05, 0, 0), (2.85, 0.10, 1.09, 0, 0)], "S11 · Dúo Estado C: Llegada triunfal de Doña Vainilla"),
    ("S12", 53.500, 58.292, 0.00, False, "36% 50%", [(0.25, 1.80, 1.05, 0, 0), (3.55, 0.12, 1.10, 0, 0)], "S12 · Estado C 3/4 + Debate: ¿Impresiona más a tu pareja o a tu mamá?"),
    ("S13", 58.292, 63.209, 0.00, False, "64% 52%", [(0.60, 0.14, 1.06, 0, 0), (3.60, 0.12, 1.12, 0, 0)], "S13 · Twist misión: Corre que me derrito antes de la mesa + corte a S01"),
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
    # S01 (0.000s - 4.708s): "ey la tienes en la sala esperando postre de lujo y le sacas este ladrillo"
    _offset_captions(0.000, [
        (0.16, 0.52, "ey"),
        (0.68, 0.85, "la"),
        (0.86, 1.11, "tienes"),
        (1.12, 1.24, "en"),
        (1.25, 1.41, "la"),
        (1.42, 1.76, "sala"),
        (1.82, 2.24, "esperando"),
        (2.28, 2.66, "postre"),
        (2.67, 2.81, "de"),
        (2.82, 3.29, "lujo"),
        (3.32, 3.45, "y"),
        (3.46, 3.61, "le"),
        (3.62, 4.09, "sacas"),
        (4.10, 4.33, "este"),
        (4.34, 4.62, "ladrillo"),
    ])
    # S02 (4.708s - 9.458s): "tranquilo romeo en diez minutos la dejas sin palabras pero bota esa harina blanca"
    + _offset_captions(4.708, [
        (0.04, 0.64, "tranquilo"),
        (0.65, 1.05, "romeo"),
        (1.22, 1.38, "en"),
        (1.39, 1.59, "diez"),
        (1.60, 1.88, "minutos"),
        (1.89, 1.99, "la"),
        (2.00, 2.24, "dejas"),
        (2.26, 2.41, "sin"),
        (2.42, 2.96, "palabras"),
        (3.18, 3.41, "pero"),
        (3.42, 3.59, "bota"),
        (3.60, 3.75, "esa"),
        (3.76, 4.12, "harina"),
        (4.13, 4.68, "blanca"),
    ])
    # S03 (9.458s - 14.308s): "ojo pues chocolate setenta por ciento y mantequilla a baño maría cero microondas quemado"
    + _offset_captions(9.458, [
        (0.02, 0.28, "ojo"),
        (0.32, 0.54, "pues"),
        (0.92, 1.38, "chocolate"),
        (1.40, 1.77, "setenta"),
        (1.78, 1.94, "por"),
        (1.95, 2.38, "ciento"),
        (2.40, 2.54, "y"),
        (2.55, 2.96, "mantequilla"),
        (2.97, 3.04, "a"),
        (3.05, 3.21, "baño"),
        (3.22, 3.42, "maría"),
        (3.68, 3.94, "cero"),
        (3.95, 4.46, "microondas"),
        (4.50, 4.88, "quemado"),
    ])
    # S04 (14.408s - 19.366s): "bates huevo con azúcar sumas ese chocolate tibio y apenas una pizca de harina"
    + _offset_captions(14.408, [
        (0.14, 0.46, "bates"),
        (0.47, 0.72, "huevo"),
        (0.73, 0.90, "con"),
        (0.98, 1.28, "azúcar"),
        (1.78, 2.06, "sumas"),
        (2.07, 2.26, "ese"),
        (2.28, 2.78, "chocolate"),
        (2.84, 3.22, "tibio"),
        (3.38, 3.56, "y"),
        (3.60, 3.88, "apenas"),
        (3.90, 4.12, "una"),
        (4.20, 4.44, "pizca"),
        (4.45, 4.56, "de"),
        (4.57, 4.84, "harina"),
    ])
    # S05 (19.366s - 24.241s, dip_in=True): "truco de restaurante engrasa el molde con cacao en polvo cero manchas"
    + _offset_captions(19.366, [
        (0.14, 0.46, "truco"),
        (0.47, 0.66, "de"),
        (0.72, 1.16, "restaurante"),
        (1.50, 1.92, "engrasa"),
        (1.93, 2.05, "el"),
        (2.06, 2.36, "molde"),
        (2.38, 2.56, "con"),
        (2.58, 2.94, "cacao"),
        (2.95, 3.08, "en"),
        (3.12, 3.44, "polvo"),
        (3.80, 4.10, "cero"),
        (4.11, 4.48, "manchas"),
    ])
    # S06 (24.241s - 29.126s): "horno caliente diez minutos exactos bordes firmes pero el centro temblando galán"
    + _offset_captions(24.241, [
        (0.04, 0.34, "horno"),
        (0.35, 0.78, "caliente"),
        (0.80, 1.14, "diez"),
        (1.15, 1.74, "minutos"),
        (1.80, 2.14, "exactos"),
        (2.40, 2.76, "bordes"),
        (2.86, 3.22, "firmes"),
        (3.42, 3.68, "pero"),
        (3.74, 3.90, "el"),
        (3.91, 4.24, "centro"),
        (4.25, 4.64, "temblando"),
        (4.65, 4.88, "galán"),
    ])
    # S07 (29.126s - 33.959s): "quieto ahí déjalo reposar un minuto afuera o se desbarata frente a ella"
    + _offset_captions(29.126, [
        (0.36, 0.62, "quieto"),
        (0.66, 1.04, "ahí"),
        (1.34, 1.82, "déjalo"),
        (1.96, 2.42, "reposar"),
        (2.43, 2.58, "un"),
        (2.62, 2.92, "minuto"),
        (2.98, 3.36, "afuera"),
        (3.37, 3.45, "o"),
        (3.46, 3.60, "se"),
        (3.62, 3.98, "desbarata"),
        (3.99, 4.18, "frente"),
        (4.19, 4.26, "a"),
        (4.27, 4.42, "ella"),
    ])
    # S08 (33.959s - 38.917s, dip_in=True): "desmoldas suave sobre el plato y tiras su nieve blanca de cinco estrellas"
    + _offset_captions(33.959, [
        (0.18, 0.68, "desmoldas"),
        (0.78, 1.12, "suave"),
        (1.13, 1.40, "sobre"),
        (1.41, 1.58, "el"),
        (1.64, 2.04, "plato"),
        (2.12, 2.36, "y"),
        (2.42, 2.74, "tiras"),
        (2.75, 2.92, "su"),
        (2.93, 3.22, "nieve"),
        (3.23, 3.48, "blanca"),
        (3.60, 3.75, "de"),
        (3.76, 3.96, "cinco"),
        (4.04, 4.36, "estrellas"),
    ])
    # S09 (38.917s - 43.667s): "mírame esa pinta pues con esta elegancia hasta la suegra te aplaude hoy"
    + _offset_captions(38.917, [
        (0.40, 0.80, "mírame"),
        (0.81, 1.02, "esa"),
        (1.06, 1.48, "pinta"),
        (1.54, 1.78, "pues"),
        (2.12, 2.38, "con"),
        (2.42, 2.66, "esta"),
        (2.67, 3.08, "elegancia"),
        (3.12, 3.36, "hasta"),
        (3.37, 3.48, "la"),
        (3.49, 3.78, "suegra"),
        (3.79, 3.92, "te"),
        (3.93, 4.24, "aplaude"),
        (4.25, 4.46, "hoy"),
    ])
    # S10 (43.667s - 48.625s, dip_in=True, 0.00-0.86s ASMR puro): "escucha ese corte ahí es donde se queda muda mirando el plato"
    + _offset_captions(43.667, [
        (0.86, 1.26, "escucha"),
        (1.27, 1.50, "ese"),
        (1.54, 1.88, "corte"),
        (2.48, 2.72, "ahí"),
        (2.73, 2.86, "es"),
        (2.87, 3.14, "donde"),
        (3.18, 3.32, "se"),
        (3.33, 3.58, "queda"),
        (3.59, 3.88, "muda"),
        (3.89, 4.32, "mirando"),
        (4.36, 4.48, "el"),
        (4.49, 4.72, "plato"),
    ])
    # S11 (48.625s - 53.500s): "y falto yo volcán tibio más vainilla helada jaque mate garantizado campeón"
    + _offset_captions(48.625, [
        (0.04, 0.16, "y"),
        (0.18, 0.52, "falto"),
        (0.54, 0.84, "yo"),
        (1.00, 1.42, "volcán"),
        (1.43, 1.78, "tibio"),
        (1.79, 1.96, "más"),
        (1.97, 2.34, "vainilla"),
        (2.35, 2.66, "helada"),
        (2.84, 3.10, "jaque"),
        (3.11, 3.36, "mate"),
        (3.40, 3.92, "garantizado"),
        (4.00, 4.72, "campeón"),
    ])
    # S12 (53.500s - 58.292s): "ahora confiesa sin pena este postre impresiona más a tu pareja o a tu mamá"
    + _offset_captions(53.500, [
        (0.24, 0.58, "ahora"),
        (0.60, 1.06, "confiesa"),
        (1.07, 1.26, "sin"),
        (1.27, 1.56, "pena"),
        (1.90, 2.18, "este"),
        (2.24, 2.44, "postre"),
        (2.46, 3.04, "impresiona"),
        (3.05, 3.28, "más"),
        (3.29, 3.48, "a"),
        (3.52, 3.66, "tu"),
        (3.67, 3.96, "pareja"),
        (4.04, 4.14, "o"),
        (4.15, 4.24, "a"),
        (4.25, 4.38, "tu"),
        (4.39, 4.66, "mamá"),
    ])
    # S13 (58.292s - 63.209s): "corre que me derrito antes de la mesa no te desmayes diva"
    + _offset_captions(58.292, [
        (0.54, 0.92, "corre"),
        (0.94, 1.12, "que"),
        (1.13, 1.46, "me"),
        (1.50, 1.88, "derrito"),
        (1.89, 2.14, "antes"),
        (2.15, 2.34, "de"),
        (2.40, 2.50, "la"),
        (2.51, 2.72, "mesa"),
        (2.96, 3.12, "no"),
        (3.13, 3.26, "te"),
        (3.27, 3.56, "desmayes"),
        (3.58, 4.12, "diva"),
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
