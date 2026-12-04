#!/usr/bin/env python3
"""
Configuración del Episodio para HyperFrames — `personajes-cocina-3d` (Formato 3).
Solo define los datos del episodio (`SHOTS`, `CAPTIONS`, metadatos) y delega
la validación y construcción HTML/GSAP al motor compartido de la skill.

Uso:
  python3 assemble.py             # Sin BGM (voz seca + Foley limpio)
  python3 assemble.py --with-bgm  # Opcional: cama musical atenuada con muesca EQ 2600 Hz
  python3 assemble.py --raw       # Omite assets_flow/graded/ y usa assets_flow/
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
PROJECT_NAME = "[TÍTULO DEL EPISODIO]"
TOTAL_DURATION = 50.00  # Meta Facebook 100K-500K (v1.3.0): 48.00–53.00 s (o turbo 38–46 s)
DEFAULT_MEDIA_START = 0.20
USE_COLOR_GRADE = True
VOICE_FOLEY_VOL = "1.00"  # 1.00 tras `prepare_audio.py` (-14.5 LUFS)
ENABLE_CAPTIONS = True

# Rótulo superior opcional para audiencia en MUTE en Facebook Reels (0.0–2.5 s, 3–5 palabras)
# Ejemplo: HOOK_BANNER = {"text": "¿SE TE PEGA EL HUEVO?", "start_t": 0.0, "end_t": 2.5, "top": 230}
# Pasar `--no-hook-banner` si deseas renderizar sin el rótulo (ej. para extraer portada 00:01.0 limpia).
HOOK_BANNER = None

# ==============================================================================
# 2. MAPA DE PLANOS Y SUB-CORTES (calibrados con `analyze_episode.py`)
# Tupla: (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label)
#   - Soporta sub-cortes/jump-cuts desde un mismo clip: `S04a`, `S04b`, `S04c`
#     apuntan automáticamente a `S04*.mp4` con distintos `media_start`.
#   - cam_moves: lista de (offset_s, dur_s, scale, x_px, y_px)
# ==============================================================================
SHOTS = [
    ("S01", 0.000, 4.500, 0.10, False, "50% 45%", [], "S01 · HOOK EXPLOSIVO: Desastre específico + grito"),
    ("S02", 4.500, 8.500, 0.20, True, "50% 45%", [(0.10, 1.4, 1.05, 0, 0)], "S02 · Diagnóstico / acción física"),
    # Ejemplo de Jump-Cuts rápidos sobre S04.mp4 (descomentar/adaptar al episodio):
    # ("S04a", 12.000, 12.750, 0.25, False, "50% 50%", [], "S04a · Jump-cut Food Porn #1"),
    # ("S04b", 12.750, 13.450, 1.40, False, "50% 50%", [(0.00, 0.08, 1.08, 0, 0)], "S04b · Jump-cut Food Porn #2"),
    # Completar cortes del episodio después de correr `analyze_episode.py`
]

# ==============================================================================
# 3. MÚSICA POR MOMENTOS Y VOZ ELEVENLABS (Opcional)
# ==============================================================================
# Cues de ElevenLabs por acto: {"id", "src", "start_t", "end_t", "volume", "fade_in", "fade_out", "duck_windows"}
MUSIC_CUES = []

# Pistas de voz ElevenLabs sincronizadas por plano/tramo: (id, src, start_t, end_t, media_start, volume, atempo)
VOICE_TRACKS = []

# Atenuar o silenciar audio nativo de Flow cuando entra VO o Voice Changer ElevenLabs (ej. {"S03a": "0.25", "S01": "0.00"})
SHOT_VOL_OVERRIDES = {}

# ==============================================================================
# 4. SUBTÍTULOS WORD-BY-WORD
# Reglas estrictas: 1 palabra, siempre minúsculas, sin signos (¡!¿?.,:),
# conservando tildes en español, sin solapamientos y sin cruzar dips.
# ==============================================================================
CAPTIONS = [
    # (0.120, 0.780, "aaah"),
]


if __name__ == "__main__":
    use_music = ("--no-bgm" not in sys.argv) if MUSIC_CUES else ("--with-bgm" in sys.argv)
    active_banner = None if ("--no-hook-banner" in sys.argv) else HOOK_BANNER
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
        hook_banner=active_banner,
    )
