# Changelog — `personajes-cocina-3d`

## v1.3.0 — 2026-12-04
- **Estrategia Viral Facebook Reels `100K–500K+` (Auditoría de los 14 Reels `P016`–`P029`):**
  - Nuevo manual maestro [`references/ESTRATEGIA_FACEBOOK_100K_500K.md`](./references/ESTRATEGIA_FACEBOOK_100K_500K.md) con el análisis real de vistas (`P024` 75K, `P021` 63K, `P027` 61K, `P020` 50K vs. `0.8K–3.6K`), la **fórmula de las 3 piezas juntas**, los **5 giros de retención** y el **Banco de Propuestas `100K–500K`** (Top 6 prioritarias + 2 en reserva + plan `P030`–`P033`).
  - Nuevas reglas canónicas **`L33`–`L36`** en `SKILL.md`, `NARRATIVA_Y_PROMPTS_3D.md`, `PACKAGING_Y_PUBLICACION.md` y plantillas: **cadencia sagrada `3-1 -> 1-1`** (`S01–S03` caricatura $\rightarrow$ `S04` narrador real Food Porn $\rightarrow$ alternancia `1 a 1`), **bucle abierto en `S03`**, **duración ágil `48–53 s`** (o turbo `38–46 s`), **4 dinámicas narrativas anti-déjà-vu**, **1 villano + 1 truco compartible en 1 frase**, y **Filtro Obligatorio de Portada `100K`** (Encuadre A `80–85 %` rostro / Encuadre B tenedor+lágrimas + Test `0.5 s`).
  - **Promoción a script:** `build_hyperframes.py` y `ASSEMBLE_TEMPLATE.py` agregan soporte nativo para **`HOOK_BANNER`** (rótulo superior `0.0–2.5 s` para scrollers en MUTE en Facebook Reels, con validación y flag `--no-hook-banner`).
  - `EVOLUTION_LOG.md` actualizado con las métricas reales de Facebook de los 14 episodios publicados.

## v1.2.2 — 2026-12-02
- **Promoción a script (`P027` + `P028`):**
  - `analyze_episode.py` ahora mide automáticamente `tail_margin_s = dur - last_speech_s` por clip, guarda `needs_tail_pad` en `analysis_summary.json` y dispara alerta `⚠️TAIL` cuando la última sílaba termina a `< 80 ms` del final (previniendo que el *fade-out* automático de `~50 ms` de HyperFrames recorte sílabas finales como en `P027 S02` y `P028 S07`).

## v1.2.1 — 2026-11-17
- **Promoción a script (`P022` + `P023`):**
  - `media_utils.py` (`SHOT_PATTERN` y `find_asset`) ahora reconoce automáticamente el sufijo `vid` en nombres descargados como `S01VID_*.mp4` o `s02vid_*.mp4`, evitando renombrados manuales y asegurando que `color_grade.py --preset inteligente` y `build_hyperframes.py` resuelvan `S01..SXX` directamente.

## v1.2.0 — 2026-11-12
- **Música por Momentos (`MUSIC_CUES`) + Sincronización Voz ElevenLabs (`VOICE_TRACKS`):**
  - `build_hyperframes.py` incorpora `prepare_music_cue()` (EQ vocal `2600 Hz`, *fades* y `duck_windows` dinámicos por acto/ASMR con caché en `assets/.audio_cache/`), `prepare_voice_track()` (`loudnorm` a `-14.5 LUFS` + `atempo` fino) y `shot_vol_overrides`.
  - `ASSEMBLE_TEMPLATE.py`, `AUDIO_COLOR_Y_ENSAMBLAJE.md` y `NARRATIVA_Y_PROMPTS_3D.md` actualizados con guion humanizado mediante conectores orales (70/30 paisa pan-latino) y flujo híbrido Google Flow + ElevenLabs.

## v1.1.0 — 2026-11-11
- **Liberación anti-fotocopia tras auditoría `P016`/`P017` vs. 9 referencias (`55–75 s`):**
  - `SKILL.md`, `NARRATIVA_Y_PROMPTS_3D.md` y `GUIA_GENERACION_TEMPLATE.md` abandonan el molde fijo de 12 planos de papa frita: ahora la receta real dicta el arco, con presupuesto flexible de **`55–75 s`** (`14–20` cortes), regla visual **`35/30/35`** (sufrimiento físico + *Food Porn* VO sin personaje + 2º personaje), 4 arquetipos de twist y prohibición expresa de reciclar gags (`L29–L30`).
- **Soporte nativo de *Jump Cuts* (`L31`):**
  - `media_utils.py` (`_resolve_base_shot_code` + `find_asset`) resuelve sub-cortes (`S04a`, `S04b`, `S04c` -> `S04*.mp4`) sin duplicar archivos en `assets_flow/`.
  - `build_hyperframes.py` garantiza IDs únicos en DOM (`shot-sXX-N`) si se repite un mismo código de plano en `SHOTS`, y `ASSEMBLE_TEMPLATE.py` documenta el patrón.
- **Soporte para Postres de Frutas / Cremas (`L32`):**
  - `color_grade.py` añade el preset `berry_pop` (blancos limpios en crema/queso sin amarillear + rojos rubí y chocolate vibrantes) y `--preset inteligente_dulce` (`pale_pop -> berry_pop`).
  - `AUDIO_COLOR_Y_ENSAMBLAJE.md`, `PACKAGING_Y_PUBLICACION.md`, `FICHA_PUBLICACION_TEMPLATE.md` y `EVOLUTION_LOG.md` actualizados para flujos salados y dulces.

## v1.0.0 — 2026-11-11
- Creación inicial de la skill exclusiva para episodios de **personajes alimenticios 3D parlantes (Formato 3: De Desastre a Leyenda · La Prueba de Fuego)**, separada de `cocina-audiovisual-flow` (Formato 1 POV y Formato 2 Split-Screen Caricaturas).
- Herencia coherente del flujo en 6 fases, continuidad `L17` y protocolo de packaging de `cocina-audiovisual-flow` (`L01–L19` adaptadas).
- Incorporación directa de los aprendizajes de `P016` y `P017` (`L20–L28`):
  - `prepare_audio.py`: respaldo inmutable en `originals_raw/` + `loudnorm` two-pass real (`-14.5 LUFS`, `TP <= -1.0 dBTP`) + auditoría `--audit-file`.
  - `color_grade.py`: perfiles por estado (`pale_pop` -> `golden_pop` con `--golden-from`).
  - `analyze_episode.py`: detector en banda vocal `250–3500 Hz` + hojas de contacto con grilla `25/50/75 %` (sin depender de `SFSpeechRecognizer` en macOS).
  - `build_hyperframes.py`: motor compartido HTML/GSAP + validador estricto de `SHOTS` y `CAPTIONS` + `ASSEMBLE_TEMPLATE.py` desacoplado.
  - `extract_frame.py`: extracción tanto de último frame (`L17`) como de portadas exactas (`--at`).
  - `EVOLUTION_LOG.md`: bitácora obligatoria de retrospectiva y métricas para mejora continua.
