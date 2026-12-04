# Pipeline de Audio, Color, Calibración Acústica y Ensamblaje HyperFrames

Especificación técnica validada en `P016` y `P017` y ampliada en `v1.1.0` para transformar los clips `.mp4` de Google Flow (`~55–75 s`, `14–20+` cortes incluyendo *jump cuts* y postres/frutas) en un master `1080×1920 @ 30 fps` listo para Shorts, Reels y TikTok.

---

## 1. Audio Two-Pass `loudnorm` (`-14.5 LUFS`)

En videos hablados donde `S01` y los remates tienen gritos y otros planos tienen explicación o VO sobre *Food Porn*, normalizar solo por picos (`-10 dBFS`) deja diferencias fuertes de sonoridad percibida. Por eso `personajes-cocina-3d` usa **always-two-pass `loudnorm` lineal**:

```bash
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/<nombre_proyecto>
```

Qué garantiza el script:
1. **Respaldo inmutable:** Copia los crudos originales a `assets_flow/originals_raw/` antes de tocar nada y siempre lee desde ahí.
2. **Protección de silencio digital (`< -30 dBFS`):** Evita amplificar zumbidos si algún plano tuviera silencio absoluto.
3. **Pass 1 + Pass 2 (`I=-14.5:TP=-1.0:LRA=11:linear=true`):** Mide `input_i`, `input_tp`, `input_lra`, `input_thresh`, `target_offset` y normaliza manteniendo intacto el stream de video (`-c:v copy`) y codificando audio AAC `48000 Hz` (`aac_at` en macOS).
4. **Foley diegético + Música por Momentos ElevenLabs (`MUSIC_CUES`) + Voz ElevenLabs (`VOICE_TRACKS`):**
   - **Flow siempre sin música:** En los prompts `[VID]` pedir `NO background music` para que Flow no genere música sucia encima de la voz.
   - **Música dinámica por actos (`MUSIC_CUES` en `assemble.py`):** `build_hyperframes.py` procesa cada *cue* de ElevenLabs con filtro paso alto (`80 Hz`), **muesca vocal (`2600 Hz`, `-4.5 dB`)**, *fades* sin *clicks* y `duck_windows` automáticos (sube energía en *jump cuts* y silencia a `0.0` durante las ventanas ASMR de corte/crunch).
   - **Sincronización minuciosa de Voz ElevenLabs (`VOICE_TRACKS` + `SHOT_VOL_OVERRIDES`):** Para conservar el *lip-sync* exacto en planos hablados, pasa los `.wav` extraídos por `analyze_episode.py` (`.calibration/wavs/SXX.wav`) por **ElevenLabs Voice Changer (Speech-to-Speech)**; para *voice-overs* sin boca en cuadro (`Food Porn`), genera TTS en ElevenLabs y atenúa el clip de Flow con `SHOT_VOL_OVERRIDES` (ej. `"0.26"`) para conservar solo el Foley real por debajo. `build_hyperframes.py` nivela cada `VOICE_TRACK` a `-14.5 LUFS` con `atempo` opcional y caché en `assets/.audio_cache/`.

---

## 2. Etalonaje Adaptativo por Categoría y Estado (`color_grade.py`)

```bash
# Platos salados / frituras / asados (pale_pop -> golden_pop):
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/<nombre_proyecto> --preset inteligente --golden-from <N> --stats

# Postres con frutas / cremas blancas / chocolate (pale_pop -> berry_pop):
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/<nombre_proyecto> --preset inteligente_dulce --golden-from <N> --stats
```

- Escribe en `assets_flow/graded/` conservando intacto el audio normalizado (`-c:a copy`).
- **`pale_pop` (`S01` hasta `S(golden_from - 1)`):** Profundiza negros y mantiene balance neutro-fresco para que el desastre (`S01`) y las etapas crudas no se tiñan de amarillo prematuramente.
- **`golden_pop` (salados desde `--golden-from`):** Calienta medios hacia ámbar comercial para costras Maillard, salsas doradas y frituras.
- **`berry_pop` (dulces/postres desde `--golden-from`, o vía `--preset inteligente_dulce`):** Mantiene **blancos limpios en crema batida, queso crema o merengue** sin amarillearlos, mientras realza rojos rubí (fresa, frutos rojos) y contraste de chocolate brillante.

---

## 3. Calibración Acústica + Hojas de Contacto + *Jump Cuts* (`analyze_episode.py`)

> **Restricción crítica de macOS:** **NUNCA** usar `SFSpeechRecognizer` en scripts Swift/CLI headless (`exit 137 / __TCC_CRASHING_DUE_TO_PRIVACY_VIOLATION__`). Usar siempre análisis espectral en banda vocal + auditoría directa del audio/video.

```bash
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/<nombre_proyecto>
```

1. **Banda vocal (`250–3500 Hz`) y Alerta `⚠️TAIL` (`v1.2.2`):** Calcula `first_speech_s`, `last_speech_s`, `tail_margin_s = dur - last_speech_s`, `suggested_media_start` (`~0.14 s` antes del primer fonema sostenido) y ventanas de habla/pausas cada `20 ms`.
   - En `S01` mantener `media_start` bajo (`0.08–0.12 s`) para no cortar el grito de arranque.
   - En el plano clímax/Prueba de Fuego respetar los **`0.0–0.7 s`** iniciales de ASMR físico sin acelerar el corte antes de la primera palabra.
   - **Protección contra *fade-out* final de HyperFrames (`⚠️TAIL < 80 ms`):** Si `analyze_episode.py` marca `⚠️TAIL` (`needs_tail_pad = True`), añadir `150–180 ms` de respiro al clip en `graded/` (`tpad=stop_mode=clone:stop_duration=0.18` + `apad=pad_dur=0.18`) antes de ensamblar, salvo corte abrupto intencional en `S12` para loop.
2. **Hojas de contacto (`25% / 50% / 75%`):** Dibuja una grilla cian exacta de cuartos en 5 cuadros por clip (`sheet_S01_S06.jpg`, `sheet_S07_S12.jpg`, etc.). Con esa grilla se fijan:
   - `origin` (`"X% Y%"`) apuntando al rostro o al foco de la acción.
   - `cam_moves`: *push-in* suave (`1.04x–1.08x`) o *punch-in* rápido (`0.08–0.12 s`, `1.09x–1.15x`) justo en la palabra remate o twist.
3. **Sub-cortes / *Jump Cuts* + Soporte nativo `SXXVID_` (`build_hyperframes.py` + `media_utils.py`):**
   - Puedes dividir un solo clip rico en acción (ej. `S04.mp4` picando o batiendo) en `S04a`, `S04b`, `S04c` dentro de `SHOTS` con duraciones de `0.4–1.0 s` y distintos `media_start`. `find_asset()` resuelve automáticamente tanto `S04_*.mp4` como `S04VID_*.mp4` y asigna IDs únicos en el DOM.

---

## 4. Reglas Estrictas de Subtítulos, `HOOK_BANNER` Mute y `build_hyperframes.py`

1. **Un bloque por palabra (`CAPTIONS`):**
   - **Siempre en minúsculas**, **sin signos de puntuación** (`¡!¿?.,:`) y **conservando tildes reales en español** (`sí`, `qué`, `emparéjame`, `fría`, `sécame`, `sellé`, `báñame`).
   - Estilo CSS estándar: `top: 1470px`, `font-size: 76px`, `font-weight: 900`, `-webkit-text-stroke: 12px #000000`, `z-index: 950` (encima de `#dip-overlay` con `z-index: 900`).
   - **Cero solapamientos:** Ninguna palabra puede empezar antes de terminar la anterior (`prev_end <= next_start`), y no debe cruzar un dip a negro. `build_hyperframes.py` audita esto automáticamente antes de escribir `index.html`.
2. **Rótulo Superior en MUTE (`HOOK_BANNER`, Facebook Reels `100K–500K`):**
   - Opcional en `assemble.py`: `HOOK_BANNER = {"text": "¿SE TE PEGA EL HUEVO?", "start_t": 0.0, "end_t": 2.5, "top": 230}`.
   - Engancha a quienes navegan Facebook sin sonido durante los primeros `2.5 s` con `3–5` palabras de alto contraste en la zona segura superior (`z-index: 940`) y desaparece limpiamente con fade de `0.18 s`. Usar `--no-hook-banner` si se requiere un render momentáneo sin rótulo para portada limpia en `00:01.0` (o extraer portada directamente desde `assets_flow/graded/S01*.mp4`).
3. **Validación en HyperFrames:**
   ```bash
   python3 projects/<nombre_proyecto>/assemble.py
   npx hyperframes check projects/<nombre_proyecto>
   ```
   - **Criterio de aprobación:** `0 errors` globales y `0 warnings` en `Lint`, `Runtime`, `Layout`, `Motion`, `Contrast` y `Audio`. En `Craft`, es normal y esperado ver avisos `line_unread` por subtítulos rápidos de 1 palabra (ya validado en `P016` y `P017`).

---

## 5. Render Master, Revisión Audiovisual y Portadas

```bash
npx hyperframes render projects/<nombre_proyecto> --quality delivery --output projects/<nombre_proyecto>/renders/<codigo>_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/<nombre_proyecto>/renders/<codigo>_final.mp4
```

Antes de aprobar y empaquetar:
1. Verificar que el master mida `1080×1920`, `30 fps`, duración real esperada (`~55–75 s`, o `~48–52 s` si fue corto), y `input_i` alrededor de **`-14.5 LUFS`** (`TP <= -0.9 dBTP`).
2. Reproducir/revisar una copia ligera de revisión completa para confirmar *lip-sync*, ausencia de artefactos en dedos/utensilios, transición limpia de color y loop o remate final.
3. Extraer con `extract_frame.py` los frames candidatos de **Portada 1** (`~00:01.0` en `S01`) y **Portada 2** (en la ventana ASMR limpia del clímax/resultado final, **antes** de que aparezca el subtítulo sobre ese frame) y verificar visualmente que no tengan texto encima ni transición a negro.
