# Registro Vivo de Evolución y Aprendizaje (`personajes-cocina-3d`)

Este archivo convierte cada episodio producido en conocimiento reutilizable para el siguiente.

## Regla de Mejora Continua (Ciclo Obligatorio)

1. **Al cerrar cada episodio (`P018+`):** Añadir una entrada usando la plantilla de abajo con:
   - Qué funcionó mejor y qué plano generó fricción en `Nano Banana Pro` / `Omni 1.2 Flash`.
   - Desviación real de tiempo/audio (`estimado` vs `final`, `LUFS`, `warnings` de HyperFrames).
   - Métricas reales tras publicar (cuando estén disponibles a los 3–7 días).
2. **Regla de Promoción a Script (Anti-Inflación):**
   - Si en **2 episodios** se repite el mismo ajuste manual o la misma revisión visual/acústica, **no se añade como texto largo al `SKILL.md`**: se implementa como parámetro, chequeo o automatización en `scripts/` y se registra en `CHANGELOG.md`.

---

## Histórico Consolidado: Pilotos Base (`P016` y `P017`)

### Episodio `P016` — Papas Fritas que NUNCA se Aguadan (2026-11-10)
- **Métricas reales:** Estimado `44.00 s` → Final **`49.00 s`** (`1080×1920`, `30 fps`, `98.5 MB`, `-14.4 LUFS / -1.1 dB` pico, `hyperframes check`: `0 errors`, solo avisos esperados `line_unread`).
- **Portadas:** `00:01.0` (`S01`) y `S10` Prueba de Fuego (raspado crujiente).
- **Qué validamos e incorporamos:**
  1. Un solo cuerpo protagonista con 3 estados (`A`: pálida doblada en U -> `B`: cruda firme -> `C`: dorada ámbar) retiene mucho mejor que cambiar personajes entre planos.
  2. El truco **`Start = S01_END -> End = S01` (`5 s`)** elimina silencios muertos al inicio y genera zoom-out explosivo desde el frame `0`.
  3. El doble anclaje en `S10` (`Frame S09` + `Frame S01`) clava exactamente el plato y fondo del segundo `0.0`.
  4. Etalonaje diferenciado (`pale_pop` en `S01–S07` y `golden_pop` desde `S08`) evita amarillear las tomas crudas mientras hace brillar el dorado final.
  5. Cero BGM + voz masculina latina seca + Foley puro maximiza nitidez del habla y del ASMR en `S10`.

### Episodio `P017` — Pechuga de Pollo que NUNCA se Seca (2026-11-11)
- **Métricas reales:** Estimado `41.60 s` → Final **`51.00 s`** (`1080×1920`, `30 fps`, `113.9 MB`, **`-14.41 LUFS / -0.96 dBTP`**, `LRA 1.50`, `126` subtítulos word-by-word, `hyperframes check`: `0 errors`, `83` avisos esperados `line_unread` en `Craft`).
- **Portadas:** `00:01.0` (`S01`) y **`00:38.6`** (`S10`, presión del tenedor liberando río de jugo, verificado sin subtítulos encima antes de la primera palabra en `39.19s`).
- **Qué descubrimos y convertimos en reglas/scripts de esta skill:**
  1. **Candado Estado C desde `S09` (`L17` evolucionado):** Nunca adjuntar `CHARACTER_ANCHOR` crudo en `S09–S12` o la IA revierte la costra dorada a pálida/cruda; encadenar desde `Frame S08`.
  2. **Regla `3/4` + silencio `0.6 s` en `S10`:** El personaje debe mirar en `3/4` hacia cámara (no perfil `90°`) para lip-sync limpio, dejando `0.6 s` iniciales solo para el sonido físico ASMR (que además sirve como frame limpio de portada sin subtítulo).
  3. **Aire superior (`25 %` headroom) en `S11` para `S12`:** Imprescindible para que la espátula/amenaza del twist final entre limpia desde arriba.
  4. **`loudnorm` two-pass obligatorio (`prepare_audio.py`):** La nivelación simple por pico (`-10 dBFS`) no igualaba la energía entre gritos (`S01`) y diálogos técnicos (`S07`).
  5. **Calibración acústica `250–3500 Hz` + grillas `25/50/75 %` (`analyze_episode.py`) + prohibición de `SFSpeechRecognizer` headless (`exit 137`):** Reemplaza el oído a ciegas al fijar `media_start`, `origin` y `cam_moves`.
  6. **Presupuesto realista de tiempo:** Con clips de `4–5 s` en Flow, 12 planos duran naturalmente **`48–52 s`** (no `41–44 s`).

### Auditoría Comparativa Post-`P017` vs. Referencias Virales (2026-11-11 -> `v1.1.0`)
- **Hallazgo crítico:** Al comparar hoja de contacto y guion de `P016` (papas) y `P017` (pechuga) contra las 9 referencias de `comida-animada` (`51–75 s`), detectamos que `P017` había clonado casi plano por plano el esquema de papa frita (pinzas en plato blanco -> tabla -> agua con sal -> toallita en hombros -> "¡quieto!" en sartén -> macro en borde -> callback -> objeto cayendo desde arriba) y dejaba al personaje estático en una esquina en la mayoría de tomas.
- **Acciones promovidas a skill y scripts (`v1.1.0`):**
  1. **La receta manda (`55–75 s`, `14–20` cortes):** Eliminado el molde único de `12` planos en `SKILL.md`, `NARRATIVA_Y_PROMPTS_3D.md` y `GUIA_GENERACION_TEMPLATE.md`; prohibición expresa de reciclar gags entre episodios (`L29`).
  2. **Regla visual `35/30/35` (`L30`):** Intercalar sufrimiento físico directo del personaje (`35%`), planos puros *Food Porn VO* sin muñeco (`30%`) y duetos/choque con un **2º personaje** (`35%`).
  3. **Soporte nativo de *Jump Cuts* (`L31`):** `media_utils.py` y `build_hyperframes.py` ahora resuelven sub-cortes (`S04a`, `S04b`, `S04c` -> `S04.mp4`) con IDs únicos en DOM para ráfagas rápidas (`0.4–1.0 s`).
  4. **Soporte de Postres / Frutas (`L32`):** Añadidos `--preset berry_pop` y `--preset inteligente_dulce` en `color_grade.py` para no amarillear cremas blancas ni apagar tonos rubí de frutas.

---

## Histórico de Episodios Producidos

### Auditoría Real de Facebook Reels — 14 Episodios (`P016`–`P029`, `2026-12-04` -> `v1.3.0`)
- **Métricas reales en Facebook Reels (corte `2026-12-04`):**
  - **Ganadores virales (`50K–75K+`):** `P024` Maíz Pira Caramelizado (**`75K↑`** y subiendo seguidores), `P021` Bistec Costra Maillard (**`63K`**), `P027` Chicharrón Crocante (**`61K↑`**), `P020` Arroz Blanco Graneado (**`50K`**).
  - **Tracción media / arranque prometedor:** `P017` Pechuga de Pollo (`3.6K`), `P028` Patacones (`3.5K↑`, arrancó `3×` más fuerte que el promedio `~1K`).
  - **Techo bajo (`0.8K–1.5K`):** `P019` Chilaquiles (`1.5K`), `P023` Hamburguesa (`1.5K`), `P022` Carbonara (`1.3K`), `P025` Buñuelos (`1.2K`), `P018` Cheesecake (`1.1K`), `P023` Volcán Chocolate (`833`), `P016` Papas Fritas (`811`), `P029` Arroz con Pollo (`228`, recién publicado).
- **Hallazgos estructurales confirmados con datos:**
  1. **Cadencia sagrada `3-1 -> 1-1` (`L33`):** `P024` (`75K`), `P027` (`61K`) y el arranque de `P028` (`3.5K↑`) comparten exactamente `3` clips de caricatura (`S01–S03`) $\rightarrow$ narrador/comida real en el **4º plano (`S04`)** $\rightarrow$ alternancia `1 a 1` hasta `S10` ASMR. Los episodios que rompieron esa cadencia (`P018`, `P022`, `P023`, `P016`, `P017`, `P019`) se frenaron en `0.8K–3.6K`.
  2. **Tres piezas juntas obligatorias para romper `100K`:** Cadencia `3-1 -> 1-1` + storytelling de **`1` villano + `1` truco contraintuitivo compartible en 1 frase** (no recetario de 8 ingredientes como `P029`) + producto de **despensa diaria pan-latina** con **Portada `100K` reconocible en `0.2–0.5 s`** (`Encuadre A` 80–85 % rostro boca abierta como Maíz `75K` o `Encuadre B` tenedor/espátula + lágrimas como Carne `63K`/Chicharrón `61K`/Arroz `50K`).
  3. **Fatiga de molde y retención media:** Bajar de `~59 s` a **`48–53 s`** (turbo `38–46 s`), sembrar **Bucle Abierto (*Open Loop*) al final de `S03`**, rotar **4 dinámicas narrativas** y añadir rótulo superior **`HOOK_BANNER` (`0.0–2.5 s`)** para audiencia en MUTE de Facebook.
- **Acciones promovidas a skill y scripts (`v1.3.0`):**
  - `[x] Creado references/ESTRATEGIA_FACEBOOK_100K_500K.md con la auditoría completa y el Banco de Propuestas 100K–500K (Top 6 + 2 en reserva + plan P030–P033)`
  - `[x] Actualizados SKILL.md, NARRATIVA_Y_PROMPTS_3D.md, PACKAGING_Y_PUBLICACION.md y plantillas con reglas L33–L36`
  - `[x] Promovido a scripts/ (v1.3.0): soporte nativo HOOK_BANNER mute (0.0–2.5 s) en build_hyperframes.py y ASSEMBLE_TEMPLATE.py`

### Episodio `P029` — Arroz con Pollo Colombiano Sueltico y Jugoso (2026-12-03)
- **Métricas técnicas:** Estimado `59.00 s` → Final **`59.57 s`** (`59.550 s` en timeline, `1080×1920`, `30.0 fps`, `131.2 MB`, **`-14.53 LUFS / -0.95 dBTP`**, `LRA 1.80 LU`, `15` cortes con *jump-cuts* `S04a/b/c` y `S08a/b`, `149` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `91` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:01.00` (`S01`, Don Muslito hervido gris reseco hundido en mazacote blanco con tenedor) y **`00:44.88`** (`S10`, cuchara brillante levantando arroz con pollo dorado humeante con granos sueltos cayendo antes de `"mira"` en `44.96 s`; alternativa `00:49.45`).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - **2º récord consecutivo `13/13` fotos de escena aprobadas al primer intento (`P028` + `P029`):** Cero regeneraciones ni ediciones conversacionales; casting 100 % nuevo (`Don Muslito` + `Don Pimentón`) con anatomía exacta `4` dedos/`3` deditos verificada por *zoom-crop* `L20`, candado `L17` Estado C dorado-achiote impecable (`S09`–`S12`) y botella roja de salsa de tomate 100 % lisa sin etiquetas/texto en `S12`.
  - **12/12 clips en `Omni 1.2 Flash` limpios y en orden exacto:** Cero cuadros negros (`blackdetect`), cero palabras omitidas (solo ajuste mínimo `"quedo"` → `"quedó"` en `S01` detectado al escuchar directo `.calibration/wavs/`), y excelente ejecución del **Twist Arquetipo 3 (Sabotaje Humano)** con `PFFFT-SQUIRT!` de kétchup cayendo desde el `25 %` superior en `S12`.
- **Ajustes en ensamblaje / calibración:**
  - La nueva alerta automática **`⚠️TAIL` (`v1.2.2`)** en `analyze_episode.py` detectó de inmediato `S03` (`margen = 60 ms`, `"caldo dorado"` terminando en `4.94 s`); se aplicó `tpad=stop_mode=clone:stop_duration=0.18` + `apad=pad_dur=0.18` en `graded/S03` (`5.100 s` en timeline), protegiendo `"dorado"` a volumen pleno en el master final. En `S12` (`margen = 18 ms`) se conservó intencionalmente el corte abrupto en el clímax de `"¡NOOO!"` para bucle explosivo directo a `S01`.
  - *Jump-cuts* exactos en pausas vocales limpias + *punch-in* sobre cambios visuales: `S04` (`1.240 s` tras `"muslitos"` con *punch-in* en `1.790 s` sobre el caldo de hierbas + `3.340 s` exacto sobre el colador de oro líquido) y `S08` (`2.100 s` tras `"inglesa"` con *punch-in* en `2.458 s` sobre el caldero de arroz).
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Compartidos en Facebook Reels:
- **Acción de mejora para la skill:**
  - `[x] Nada por cambiar (alerta ⚠️TAIL v1.2.2 y casting fresco + L17 validados al 100 % en P029)`

### Episodio `P028` — Patacones Ultra Crocantes con Secreto de Agua con Ajo (2026-12-02)
- **Métricas técnicas:** Estimado `59.00 s` → Final **`59.47 s`** (`59.450 s` en timeline, `1080×1920`, `30.0 fps`, `117.8 MB`, **`-14.62 LUFS / -0.98 dBTP`**, `LRA 2.00 LU`, `15` cortes con *jump-cuts* `S04a/b/c` y `S08a/b`, `151` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `92` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:01.05` (`S01`, Don Patacón agrietado bajo pataconera con migas cayendo en el aire) y **`00:45.20`** (ventana ASMR limpia `1.32 s` en `S10` antes de `"oye"` en `45.94 s`: manos partiendo patacón dorado con esquirlas en el aire justo sobre el hogao humeante y suero costeño).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - **Récord histórico en storyboard (`13/13` fotos de escena aprobadas al primer intento):** Cero regeneraciones ni ediciones conversacionales; anatomía `4` dedos/`3` deditos y candado `L17` Estado C (`S09`–`S12`) impecables desde la primera generación.
  - Al descargar los clips de Flow, los archivos de `S03–S06` llegaron con prefijos invertidos (`S03↔S06` y `S04↔S05`); la auditoría directa de audio + hojas de contacto lo detectó antes de ensamblar y se renombraron limpiamente en `assets_flow/`, `originals_raw/` y `graded/`.
  - Nuevo **Twist Arquetipo 2 (Autocanibalismo cómico)** en `S12` (Don Ajo pegando mordisco *CRAAACK* de `1.02 s` a un patacón con hogao frente a Don Patacón gritando), refrescando por completo los cierres previos.
- **Ajustes en ensamblaje / calibración:**
  - En `S03`, Omni simplificó *"primera fritura suave"* a *"y fritura suave para ablandarlo"*; la transcripción directa sobre `.calibration/wavs/` evitó subtítulos fantasma.
  - En `S07`, la última sílaba (`"aceite caliente"`) llegaba hasta `4.94 s` (`dur - last_speech_s = 0.06 s < 80 ms`), repitiendo el hallazgo de `P027 S02`; se aplicó `tpad=stop_mode=clone` + `apad` de `180 ms` en `graded/S07` (`5.100 s` en timeline) y se **promovió la alerta automática `⚠️TAIL` (`< 80 ms`) a `analyze_episode.py` (`v1.2.2`)**.
  - *Jump-cuts* exactos sobre cortes visuales y pausas vocales limpias: `S04` (`1.580 s` / `3.200 s` con *punch-in* en los cortes reales `1.625 s` y `3.292 s`) y `S08` (`2.500 s` exacto en medio de pausa vocal de `520 ms`).
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Compartidos en Facebook Reels:
- **Acción de mejora para la skill:**
  - `[x] Promovido a scripts/ (v1.2.2): detección automática de margen final < 80 ms (`needs_tail_pad` / `⚠️TAIL`) en analyze_episode.py`

### Episodio `P027` — Chicharrón Carnudo Ultra Crocante (2026-12-01)
- **Métricas técnicas:** Estimado `59.00 s` → Final **`58.60 s`** (`58.580 s` en timeline, `1080×1920`, `30.0 fps`, `126.5 MB`, **`-14.61 LUFS / -1.13 dBTP`**, `LRA 1.50 LU`, `15` cortes con *jump-cuts* `S04a/b/c` y `S08a/b`, `166` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `104` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:00.70` (`S01`, Don Chicharrón gomoso gritando con tenedor en la sartén) y **`00:45.19`** (ventana ASMR limpia en `S10` antes de `"escucha"` en `45.345 s`: chicharrón partido revelando carne jugosa humeante y esquirlas doradas en el aire).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - Storyboard muy limpio (`18/18` fotos aprobadas con solo `2` ediciones conversacionales rápidas detectadas por *zoom-crop* `L20` y grilla de subtítulos `1470 px`): en `S05` se subió el encuadre para despejar la boca de Don Limón, se volteó el tocino *cuero abajo* y se giró el dedo hacia la jarra de agua; en `S10` se eliminó una mano trasera fusionada dejando una sola mano anatómica empuñando el cuchillo transversal.
  - En `Omni 1.2 Flash`, los `12/12` clips salieron exactos palabra por palabra al guion, con cero cuadros negros (`blackdetect`), corte de escena exacto en `S04` (`1.625 s`, `3.292 s`) y `S08` (`2.375 s`), y un *CRACK* ASMR atronador de `1.35 s` en `S10`.
  - Nuevo **Twist Arquetipo 1 (Duelo con 2º personaje)** en `S12` (Don Limón saltando y exprimiéndose sobre la corteza dorada de Don Chicharrón, hablando solo Don Chicharrón para *lip-sync* limpio), rompiendo exitosamente el patrón repetido de "mano cayendo desde arriba" de `P024`/`P025`.
- **Ajustes en ensamblaje / calibración:**
  - **Hallazgo clave de cierre de pista en HyperFrames:** HyperFrames aplica un *fade-out* automático de `~50 ms` al final de cada `<video>`. En `S02`, la última sílaba (`-a` de `"estufa"`) terminaba justo en el último milisegundo (`4.78–4.84 s`) sin silencio final, por lo que el primer render recortó la `-a`. Se resolvió añadiendo `180 ms` de respiro (`tpad=stop_mode=clone` + `apad`) a `graded/S02` y dando `4.980 s` a `S02` en `assemble.py`, dejando `"estufa"` a volumen pleno (`-13 dB`) verificado directamente por audio.
  - `S04` se dividió en `1.625 s` (corte visual + pausa vocal `320 ms`) y `2.800 s` (pausa vocal `120 ms`), aplicando `cam_move` punch-in justo a los `0.49 s` de `S04c` (`3.292 s`) sobre el cambio visual a la piel sin riesgo de click en audio AAC.
  - Se conservaron íntegros los `12` clips (`media_start = 0.00`) para respetar recortes del usuario, el toque de corteza de `S09` (`0.0–0.34 s`), el *CRACK* de `S10` (`0.0–1.35 s`) y el chorro de limón de `S12` (`0.0–0.54 s`).
  - Se usó verificación directa de audio + análisis F0 (autocorrelación `85–340 Hz`) para distinguir *foley* sordo (crujido/chorro) de vocales habladas y alinear los `166` subtítulos con precisión de fotograma.
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Compartidos en Facebook Reels:
- **Acción de mejora para la skill:**
  - `[x] Vigilar en P028: si un clip termina hablando a < 80 ms del final (`dur - last_speech_s < 0.08`), añadir `tpad + apad` de 150–180 ms antes de ensamblar (candidato a promover a `prepare_audio.py`/`analyze_episode.py` si se repite en P028)`

### Episodio `P025` — Buñuelos Navideños Crujientes (2026-11-26)
- **Métricas técnicas:** Estimado `59.00 s` → Final **`57.43 s`** (`57.416 s` en timeline, `1080×1920`, `30.0 fps`, `114.6 MB`, **`-14.57 LUFS / -0.99 dBTP`**, `LRA 1.90 LU`, `15` cortes con *jump-cuts* `S04a/b/c` y `S08a/b`, `160` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `97` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:00.7` (`S01`, Don Buñuelo reventado gritando) y `00:43.3` (`S10`, dedos partiendo buñuelo dorado con miga aireada y vapor antes de `"escucha"` en `43.64 s`).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - El primer intento de `S01_END` generó un brazo sobrante en el borde izquierdo y mutó los pies en manos (`L20`); se corrigió con edición conversacional y luego se regeneró el par `S01`/`S01_END` con corteza tostada/reventada de mayor impacto, logrando `2` brazos simétricos y cero extremidades extra.
  - En `S07`, Omni condensó el texto a *"¡Quieta esa espumaza al entrar! Por pura física se voltean solos"*; la transcripción directa sobre `.calibration/wavs/` evitó subtítulos fantasma.
  - Los *jump-cuts* de `S04` (`2.42 s`, `3.30 s`) y `S08` (`2.50 s`) coincidieron exactamente tanto con cambios visuales de plano (`scene > 0.25`) como con pausas vocales (`> 100 ms`).
  - Estética navideña controlada (`ANCHOR_01` con *bokeh* dorado suave al fondo sin luces rojas/verdes contaminando la comida ni textos alucinados) y candado `L17` perfecto desde `S09`.
- **Ajustes en ensamblaje / calibración:**
  - `S10` y `S12` mantuvieron `media_start = 0.00` para conservar íntegro el *CRUNCH* ASMR (`0.00–0.94 s`) y la mano descendiendo por los buñuelos (`0.00–0.66 s`).
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Comentarios destacados:
- **Acción de mejora para la skill:**
  - `[x] Nada por cambiar (patrón de bokeh dorado sutil validado para episodios navideños sin contaminar etalonaje)`

### Episodio `P019` — Chilaquiles que NUNCA se Aguadan (2026-11-13)
- **Métricas técnicas:** Estimado `46.50 s` → Final **`58.95 s`** (`1080×1920`, `30 fps`, `130.5 MB`, **`-14.42 LUFS / -1.03 dBTP`**, `LRA 2.50`, `143` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` bloqueantes).
- **Portadas extraídas:** `00:01.0` (`S01`, totopo aguado en cuchara) y `00:42.5` (`S09`, tenedor quebrando el totopo crujiente con esquirlas en el aire).
- **Qué validamos e incorporamos:**
  1. **Duración de habla natural dictada por Flow:** El usuario ajustó milisegundos en cada clip para que el habla no se cortara. La tabla de `assemble.py` se sincronizó automáticamente con las duraciones reales.
  2. **Eliminación de pantalla negra al final:** Se calibró el corte exacto de `S11` a los `4.928s` (`58.95s` de línea de tiempo total) justo cuando termina el grito antes de que el clip de Flow se apague, eliminando el silencio y el cuadro negro final.
  3. **Sincronización palabra por palabra exacta en debate y remate (`S10` y `S11`):** Se calibraron los 16 picos vocales de `S10` (*"pregunta seria para abrir debate hoy..."*) y los 11 picos de `S11` (*"¡momento! ¿y ese huevo estrellado gigante de dónde salió?..."*) asegurando perfecta sincronía con los labios y movimientos.
  4. **Voz ganadora de la Pechuga (`P017`) replicada:** Voz masculina latina rápida, directa y sarcástica, con foley puro y cero música de fondo.
  5. **Doble personaje cómico (`Totopo vs. Don Tomatillo`):** Gran interacción en `S06` con la salsa verde hirviendo y actitud de chef tradicional.
  6. **Prueba de fuego ASMR (`S09`):** 0.9s iniciales de silencio vocal para escuchar el crujido atronador del tenedor quebrando la esquinita antes de la frase triunfal.

### Episodio `P024` — Maíz Pira Caramelizado de Cine (2026-11-17)
- **Métricas técnicas:** Estimado `59.00–62.00 s` → Final **`57.97 s`** (`57.955 s` en timeline, `1080×1920`, `30.0 fps`, `112.1 MB`, **`-14.49 LUFS / -0.95 dBTP`**, `LRA 2.00 LU`, `15` cortes con jump-cuts `S04a/b/c` y `S08a/b`, `168` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `116` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:01.0` (`S01`, Don Crispeto tiznado en la olla) y `00:44.2` (`S10`, dedos separando crispeta con esquirlas en el aire previo a `"escucha"` en `45.12 s`).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - El `S10` inicial (`7ac0b298`) partía bien la crispeta en dos mitades pero generó una voz distinta; al regenerar `S10` (`fca496a6`), la voz quedó perfecta (`F0 ~164.9 Hz`) con *CRACK* ASMR más largo (`0.1–1.2 s`), pero la mano izquierda desaparecía a `0.75 s` dejando la crispeta pegada. Al tratarse de voz en off sin boca en cuadro, se resolvió multiplexando el video limpio de `7ac0b298` con el audio corregido de `fca496a6` antes de pasar `prepare_audio.py` y `color_grade.py`.
  - En `S05` y `S07` (primer `0.0–1.0 s`), los personajes reacomodaron su posición hacia el borde/detrás de la cacerola; en `S07` la voz inicia en `0.18 s`, por lo que se conservó íntegro.
- **Ajustes en ensamblaje / calibración:**
  - Jump-cuts `S04a/b/c` (`1.04 s` y `3.00 s`) y `S08a/b` (`2.39 s`) ubicados exactamente dentro de pausas naturales (`> 140 ms`) para no cortar voz.
  - `S10` y `S12` mantuvieron `media_start = 0.00` (en lugar del `suggested_media_start` automático) para conservar completo el *CRACK* ASMR inicial de `S10` y la mano descendiendo al balde en `S12`.
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Comentarios destacados:
- **Acción de mejora para la skill:**
  - `[x] Nada por cambiar (mux video+audio cuando una toma ASMR VO falla solo en voz/imagen entre dos generaciones del mismo frame)`

### Episodio `P023` — Volcán de Chocolate para Impresionar (2026-11-16)
- **Métricas técnicas:** Estimado `64.00 s` → Final **`63.23 s`** (`63.209 s` línea de tiempo, `1080×1920`, `30.0 fps`, `129.0 MB`, **`-15.17 LUFS / -1.54 dBTP`**, `LRA 2.30 LU`, `171` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` bloqueantes).
- **Portadas verificadas sin subtítulo:** `00:00.6` (`S01`, Don Volcán ladrillo gritando; en `00:01.0` ya entraba la palabra `"tienes"`) y `00:44.3` (`S10`, cuchara partiendo corteza + río de lava tibia en la ventana ASMR previa a `"escucha"` en `44.53s`).
- **Qué validamos e incorporamos:**
  1. **Enfoque "Misión: Impresionar en Casa" (Pareja / Mamá):** Añadir tensión cómica social desde `S01` (*"¿la tienes en la sala esperando postre de lujo y le sacas este ladrillo?"*) conecta toda la receta con un cierre térmico hilarante en `S13` (*"¡corre que me derrito antes de la mesa!"*).
  2. **Revisión por *zoom-crop* en `L20` (`ffmpeg`):** Ante dudas de dedos en fondo complejo (`S06`, `S11`–`S13`), recortar con `ffmpeg` a resolución nativa evita falsos positivos por sombras o pedir ediciones innecesarias que borren dedos correctos.
  3. **Convención de nombres `SXX_...` (`media_utils.py`):** Los archivos descargados como `s01vid_...` no hacen match con `^s(\d+)(?:[_.-]|$)`; normalizar a `S01_vid_...` conserva los metadatos de recorte en el nombre y garantiza detección limpia.
  4. **Preservación de recortes del usuario + `berry_pop`:** Mantener `media_start=0.00` sobre clips pre-recortados (`t0.1-4.8`) y usar `--preset inteligente_dulce --golden-from 9` dejó el blanco marfil de Doña Vainilla limpio y el chocolate fundido con brillo profundo.

### Episodio `P022` — Pasta Carbonara Real Sin Crema (2026-11-15)
- **Métricas técnicas:** Estimado `56.00–62.00 s` → Final **`57.93 s`** (`57.914 s` en timeline, `1080×1920`, `30.0 fps`, `123.8 MB`, **`-14.52 LUFS / -0.98 dBTP`**, `LRA 1.90 LU`, `164` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `105` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:03.93` (`S01`, brazos arriba gritando), `00:00.0` (`S01` macro) y `00:43.8` (`S10`, ventana ASMR previa al subtítulo).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - `13/13` fotos del storyboard aprobadas en el primer intento usando silueta compacta de nido cilíndrico para `Don Espagueti` (cero deformaciones en dedos ni caras en fideos sueltos) y candado `L17` (`Frame S08 + Frame S06` en `S09`, `Frame S10 + Frame S09` en `S11`).
  - Los clips descargados de Flow llegaron con prefijo `SXXVID_` / `sXXvid_` (`_t0.1-5` etc.), lo cual no coincidía con `SHOT_PATTERN = ^s(\d+)(?:v(\d+))?(?:[_.-]|$)` en `media_utils.py`, haciendo que `color_grade.py` aplicara `pixar` en lugar de `pale_pop`/`golden_pop`. Se normalizaron a `S01_`..`S12_` en `assets_flow/` y se re-ejecutó `color_grade.py --preset inteligente --golden-from 8` (candidato a promover a `media_utils.py` si vuelve a repetirse el sufijo `VID_`).
- **Ajustes en ensamblaje / calibración:**
  - Se conservaron íntegros los 12 clips ya sincronizados por el usuario (`media_start = 0.00`, cero `blackdetect`), ajustando `cam_moves` de `S07` (`1.80 s -> 1.60 s`) para eliminar un `overlapping_gsap_tweens` en `Lint`.
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Comentarios destacados:
- **Acción de mejora para la skill:**
  - `[ ] Nada por cambiar` / `[x] Soportar prefijo SXXVID_ en SHOT_PATTERN de media_utils.py si se repite en P023 (promovido en v1.2.1)`

### Episodio `P023` — Hamburguesa Gruesa Ultra Jugosa 80/20 (2026-11-17)
- **Métricas técnicas:** Estimado `56.00–62.00 s` → Final **`59.37 s`** (`59.355 s` en timeline, `1080×1920`, `30.0 fps`, `137.6 MB`, **`-14.59 LUFS / -0.96 dBTP`**, `LRA 2.20 LU`, `157` subtítulos word-by-word, `hyperframes check`: `0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`, `89` avisos `line_unread` esperados en `Craft`) | Portadas limpias verificadas: `00:00.0` / `00:00.85` (`S01` aplastado por espátula) y `00:45.1` / `00:45.4` (`S10` cuchillo cortando burger con ventana ASMR `1.18 s`).
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - `13/13` fotos aprobadas al primer intento (incluyendo capa de cheddar fundido sobre Don Medallón desde `S09` con candado `L17`).
  - En `S02` el primer borrador dejó `1.48 s` mudos al inicio empujando el huevo y omitió la primera frase; se corrigió con **edición conversacional** en Flow forzando diálogo inmediato desde `0.05 s`, logrando `first_speech_s = 0.10 s` en el clip definitivo.
  - Al repetirse el sufijo `SXXVID_` / `sXXvid_` en los 12 clips descargados, se promovió el soporte nativo `(?:vid)?` en `media_utils.py` (`v1.2.1`).
- **Ajustes en ensamblaje / calibración:**
  - `12` clips íntegros (`media_start = 0.00`, cero `blackdetect`), etalonaje `--preset inteligente --golden-from 6` (`pale_pop` en `S01–S05` y `golden_pop` en `S06–S12`), dips solo en cambios de estación (`S02`, `S05`, `S09`).
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Comentarios destacados:
- **Acción de mejora para la skill:**
  - `[x] Promovido a scripts/ (v1.2.1): soporte nativo SXXVID_ en media_utils.py`

---

## Plantilla de Retrospectiva para Próximos Episodios (`Copiar en cada cierre`)

```markdown
### Episodio `P0XX` — [Título] ([YYYY-MM-DD])
- **Métricas técnicas:** Estimado `[XX.XX] s` → Final `[XX.XX] s` | `[XX.X] MB` | `[XX.XX] LUFS / [X.XX] dBTP` | Portadas: `00:01.0` y `00:[XX.X]`
- **Fricciones en Google Flow (`Nano Banana Pro` / `Omni 1.2 Flash`):**
  - Qué planos pidieron más intentos o edición conversacional y por qué:
- **Ajustes en ensamblaje / calibración:**
  - ¿Hubo algún cambio necesario en `--golden-from`, `cam_moves`, subtítulos o audio?
- **Analíticas post-publicación (llenar a los 3–7 días):**
  - `% Viewed`: `XX%` | `Viewed vs. Swiped Away`: `XX%` | Guardados/Comentarios destacados:
- **Acción de mejora para la skill:**
  - `[ ] Nada por cambiar` / `[ ] Actualizar prompt o regla en references/` / `[ ] Promover a scripts/ (v1.X.0)`
```
