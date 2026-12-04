# Guía Maestra de Generación en Google Flow — Episodio `P024`: Maíz Pira Caramelizado de Cine (¡Sin Caramelo Quemado ni Muelas Rotas!) 🍿🍯🎬

- **Fecha:** 2026-11-16
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P024_maiz_pira_caramelizado/`
- **Duración objetivo:** **`~59.00 – 62.00 segundos`** *(`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con jump-cuts `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Alta Retención):** **Misión Cine en Casa + Secreto Químico Real + Twist de los Trailers.** El espectador aprende los 3 trucos que separan un desastre negro pegajoso de la crispeta acaramelada aérea y crocante de cine, rematando con el gag universal de acabarse el balde antes de que empiece la película.
- **Perfiles Vocales:**
  - **Don Crispeto (Protagonista + Narrador VO):** Voz masculina latina ágil, pícara, cálida y súper expresiva (`energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice`, 70 % español latino universal / 30 % sabor paisa).
  - **Doña Caramelo (2º Personaje — Diva Perfeccionista del Punto Exacto):** Voz femenina latina dramática, exigente, coqueta y picante (`expressive sassy fiery diva Latin American Spanish female voice`) para máximo contraste en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` *(aplica `pale_pop` en `S01–S07` para conservar limpias las crispetas blancas esponjosas sin amarillearlas ni ensuciar el desastre inicial, y `golden_pop` desde `S08–S12` para encender el brillo cristalino ámbar dorado del caramelo).*

---

## 1. Biblia del Episodio, Expresividad Extrema y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del Maíz Pira Caramelizado (cero gags reciclados):**
   - **El error real (`S01`–`S02`):** Echar azúcar y maíz pira crudos juntos en la misma olla desde el minuto cero (o revolver el caramelo con cuchara). El azúcar se carboniza amarga y humeante mientras quedan granos duros sin reventar (*"cucos"*) clavados en una masa negra rompe-muelas.
   - **La ciencia real paso a paso (clara, visual y replicable):**
     1. **Los 3 granos testigo (`S03`–`S04`):** Aceite tibio + solo **3 granos** para calibrar la temperatura exacta; cuando explotan los 3, entra el resto del maíz, se agita con tapa puesta y revientan todos parejos.
     2. **Caramelo quieto sin cuchara (`S05`–`S06`):** En olla limpia, azúcar + chorrito de agua a fuego medio **sin meter jamás la cuchara** (solo girar la olla suave por el asa) para evitar cristalización arenosa, hasta llegar a tono **ámbar dorado brillante**.
     3. **El secreto químico de cine (`S07`):** Fuego apagado + **mantequilla + pizca de bicarbonato de sodio** $\rightarrow$ reacción espumosa aérea que cubre cada crispeta parejo y la deja **liviana y crocante como vidrio fino**, jamás piedra pegajosa.
     4. **Secado suelto (`S08`):** Bañar rápido y extender sobre papel pergamino durante 5 minutos para que endurezca en armadura vítrea crujiente.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Crispeto"**
   - **Diseño anti-deformación de alta expresividad:** Una crispeta (palomita de maíz) robusta y compacta estilo Pixar de cuerpo redondeado esponjoso blanco-crema con un pequeño doblez tostado dorado-miel en la base inferior (silueta sólida sin lóbulos flotantes para evitar mutaciones), **ojos enormes color miel-ámbar con *catchlights* luminosos**, **cejas gruesas marrón oscuro ultra móviles**, boca ancha muy elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Tiznado con hollín negro, enredado en hilos pegajosos de azúcar quemada marrón oscuro y rodeado de granos duros sin reventar.
     - **Estado B (`S02`, `S03`, `S05`, `S07`):** Crispeta esponjosa blanco-crema limpia y sana.
     - **Estado C (`S09`, `S11`, `S12`):** Recubierto en una **armadura translúcida hiper-brillante de caramelo ámbar dorado** como laca de vidrio crujiente (cero partes quemadas ni pegote sucio).
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Doña Caramelo"**
   - Una **gota robusta y satinada de caramelo ámbar dorado translúcido**, gordita, brillante y elegante, con **ojos color bronce-avellana con pestañas femeninas definidas y *catchlights***, cejas arqueadas de diva temperamental, boca expresiva con dientes blancos superiores, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~59 s`):**
   - **~34 % (`20 s`) Don Crispeto sufriendo/viviendo la acción:** `S01` (atrapado en el carbón pegajoso), `S03` (vigilando los 3 granos testigo), `S09` (Estado C joya de caramelo), `S11` (Estado C `3/4` lanzando pregunta debate).
   - **~32 % (`19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: explosión de 3 granos + lluvia de maíz + erupción blanca), `S06` (burbujeo pasando a ámbar dorado girando la olla), `S08` (`S08a/b`: cascada de espuma de caramelo + extendido en papel pergamino), `S10` (Clímax ASMR: dedos partiendo crispeta brillante con *CRACK* vítreo).
   - **~34 % (`20 s`) Dúo Don Crispeto + Doña Caramelo:** `S02` (diagnóstico frente al error de maíz + azúcar juntos), `S05` (frenando la cuchara sobre el azúcar y agua), `S07` (el truco mágico de mantequilla + bicarbonato), `S12` (twist del balde de cine y la mano devorándolo en los trailers).
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar exactamente la misma cocina soleada (`4500K`, ventana izquierda, hierbas verdes desenfocadas).
   - `S04`, `S06`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C caramelizado), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` blanco crudo:**
     - `S09` encadena **`Frame S08` + `Frame S07`** (papel pergamino y baño ámbar de `S08` + rostro/anatomía de Don Crispeto de `S07`).
     - `S11` encadena **`Frame S09` + `Frame S10`** (Estado C de Don Crispeto + textura vítrea partida de `S10`).
     - `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`**.
6. **Checklist de Storyboard (`18/18` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos por personaje; cero fusión de extremidades en dúos; cero caras en crispetas o granos secundarios.
   - [ ] Cero textos, logos o rayas con letras alucinadas en ollas, bowls o el balde de cine (`S11`–`S12`).
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; **`25 %` de aire superior** en `S11` y `S12`; rostro en **`3/4` hacia cámara** en `S11`; **`0.7 s` de ASMR puro** al inicio de `S10` (portada #2 limpia).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `ANCHOR_01`: Estación Principal — Encimera de Nogal y Piedra Oscura
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic kitchen workstation. A completely plain smooth warm walnut wood and dark honed stone counter surface (no engraved text, no logos, no grooves) filling the lower foreground. Soft golden morning window light coming from the back-left casting warm rim highlights, with softly blurred green potted herbs and warm cream-tile kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean surface, no hands, no food, no text.
```

### `ANCHOR_02`: Estación 1 (Maíz) — Olla Honda de Acero Inoxidable sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a deep, wide, clean brushed stainless-steel stockpot resting on a modern gas stove burner (flame currently OFF, clean metallic interior). Keep the exact same sunlit warm kitchen background, morning window light from back-left, blurred green herbs, and warm cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean pot, no hands, no food, no text.
```

### `ANCHOR_03`: Estación 2 (Caramelo) — Cacerola Ancha Limpia sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a clean medium-wide brushed stainless-steel saucepan resting on the modern gas stove burner (clean dry metallic bottom, subtle warm stove glow). Keep the exact same sunlit warm kitchen background, morning window light from back-left, blurred green herbs, and warm cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean saucepan, no hands, no food, no text.
```

### `CHARACTER_ANCHOR`: Protagonista "Don Crispeto" (Estado Base Blanco Esponjoso)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar exactamente luz y cocina de fondo)*
```text
Vertical 9:16 tight full-body hero portrait on the softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 58-62% of the vertical frame height. A single chunky, stout anthropomorphic popped popcorn puff character with fluffy velvety warm-white popped corn lobes forming a compact rounded body and a tiny golden-tan toasted hull tuck at the lower base, Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy honey-amber eyes with bright circular catchlights, thick expressive dark-brown eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue showing lively charismatic personality, short warm-cream arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K morning side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Doña Caramelo" (Gota Diva de Caramelo Ámbar)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background from ANCHOR_01, character filling 46-50% of the vertical frame height. A single plump, round, glossy anthropomorphic droplet-swirl of rich translucent golden-amber liquid caramel (smooth satin glassy sheen, warm glowing amber highlights, NO wrapper, NO jar), Pixar-style 3D photorealistic rendering. Huge expressive warm bronze-brown eyes with bright circular catchlights and feminine eyelashes, dramatically arched dark-amber eyebrows, sassy fiery expressive mouth with neat white upper teeth, short golden-amber arms ending strictly in 4 fingers per hand with one hand on hip, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with confident diva attitude, warm 4500K side window light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

---

## 3. Mapa Cronométrico de Producción (`~59 s` · `12` clips Flow $\rightarrow$ `15` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor paisa pan-latino) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Crispeto físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` *(y `S01` $\rightarrow$ `S01_END`)* | **Crispeto:** *"¡NOOO! ¿Pagas fortuna en el cine porque en casa te sale CARBÓN rompe-muelas?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Crispeto + Caramelo** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Caramelo:** *"¡Obvio, genio! Si metes azúcar y maíz juntos desde cero, ¡me quemas antes de reventar!"* |
| **`S03`** | `S03` (`~5.0 s`) | Don Crispeto físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_02` | **Crispeto:** *"Vea pues: aceite tibio y tres granos testigo. ¡Cuando estallen los tres, ahí sí vamos!"* |
| **`S04`** | `S04a/b/c` (`~1.6 s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Crispeto (VO):** *"Entra todo el maíz, / agitas con tapa puesta / y ¡BOOM!, ni un grano duro."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo frente a Cacerola** | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_03` | **Caramelo:** *"¡QUIETA ESA CUCHARA! Azúcar con chorrito de agua, ¡cero revolver o me vuelvo arena!"* |
| **`S06`** | `S06` (`~4.0 s`) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S06` · `End = VACÍO` | `ANCHOR_03` *(SIN personaje)* | **Crispeto (VO):** *"Solo giras la olla suave hasta que tome este tono ámbar dorado brillante."* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo · Secreto del Cine** | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_03` | **Caramelo:** *"Fuego fuera, mantequilla y pizca de bicarbonato: ¡espuma aérea que jamás parte muelas!"* |
| **`S08`** | `S08a/b` (`~2.4 s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Crispeto (VO):** *"Bañas rápido, / extiendes en papel pergamino y dejas enfriar cinco minutos para que cristalice."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Crispeto **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Crispeto:** *"¡Mírame este brillo de película! Parezco joya de caramelo y cero pegote en los dedos."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR CRACK vítreo)* **Crispeto (VO):** *"Escucha ese vidrio... ¡crujiente por fuera, nube por dentro, pura magia en casa!"* |
| **`S11`** | `S11` (`~5.0 s`) | Don Crispeto **Estado C `3/4` · Debate** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S09` + `Frame S10`** *(L17!)* | **Crispeto:** *"Confiesa sin pena: ¿en el cine eres equipo caramelo dulce o mantequilla con sal?"* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo · Twist Trailers + Loop** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `CHARACTER_ANCHOR_2`** *(L17!)* | **Crispeto:** *"¡EPA, QUIETO! ¡¿Ya te las estás comiendo y ni han terminado los trailers?! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **18 fotos** (`5` anclas + `13` fotos de escenas) antes de animar `1` solo clip. En `Omni 1.2 Flash`, prueba primero en `720p`, usa edición conversacional si falla *lip-sync* o dedos, y haz *upscale* final a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK DE DESASTRE: ¡Carbón Rompe-Muelas en la Olla!
*Guion:* 14 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic medium macro shot looking slightly down into the deep brushed stainless-steel stockpot from ANCHOR_02, cluttered with a tragic burnt caramelized popcorn disaster: blackened smoking bitter sugar clumps, sticky messy dark-brown burnt tar threads, and hard unpopped orange kernels stuck everywhere (strictly inanimate surrounding popcorn and kernels, NO faces, NO eyes, NO limbs on them). Trapped in the center, Don Crispeto (keeping the exact facial identity and eyes from CHARACTER_ANCHOR, now in State A: smudged with black burnt soot, tangled in sticky dark-brown sugar threads, panicked horrified expression) raises both cream arms in sheer comedic horror, mouth wide open mid-scream, eyebrows shot high up. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot). Keep face and action cleanly above y = 1420 px. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same soot-smudged, sticky-tangled Don Crispeto character trapped inside the burnt pot disaster from S01 in the exact same lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Crispeto's panicked screaming face: huge mouth wide open mid-shout showing teeth and tongue, huge glossy honey-amber eyes bulging in comedic terror directly at the viewer, dark burnt caramel smudge on his cheek, and 2 cream arms flailing desperately in the lower foreground edges (strictly 2 arms, faceless burnt popcorn behind). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Crispeto's screaming face and zooming out rapidly with energetic camera shake from 0.0s to 0.8s to reveal him stuck inside the burnt sticky pot disaster with unpopped hard kernels around him. Anchor lock: Don Crispeto stays smudged with black soot and sticky dark burnt sugar threads (ZERO glossy amber coating). Action: IMMEDIATELY at 0.0s Don Crispeto is screaming at full volume, yanking both arms wildly to pull free from sticky burnt sugar strings. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy with tight lip-sync: "¡NOOO! ¿Pagas fortuna en el cine porque en casa te sale CARBÓN rompe-muelas?!" Audio: explosive urgent shout from frame 0 + sticky burnt sugar crackle and faint smoke hiss foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Diagnóstico: Doña Caramelo Señala el Error Mortal
*Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut and stone counter from ANCHOR_01. On the left filling 44% of frame height, Don Crispeto (CHARACTER_ANCHOR, clean healthy fluffy white popcorn body) shrugs nervously holding his cheeks in embarrassment. On the right filling 43% of frame height, Doña Caramelo (CHARACTER_ANCHOR_2, glossy translucent golden-amber caramel drop) leans forward scolding him dramatically with one hand on her hip and the other pointing sharply down at a small clear glass bowl sitting between them filled with a messy raw mix of dry yellow popcorn kernels dumped directly into raw white granulated sugar (the common mistake; strictly inanimate kernels and sugar, NO faces). Warm sunlit kitchen background from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep faces above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in framing Doña Caramelo and Don Crispeto flanking the glass bowl of raw kernels mixed with white sugar. Anchor lock: Doña Caramelo stays glossy golden-amber; Don Crispeto stays clean fluffy white; exact 2 arms and 2 legs per character without merging. Action: Doña Caramelo scolds Don Crispeto sharply, shaking her finger in exasperation and pointing down at the raw sugar-and-kernel bowl in disgust while Don Crispeto winces apologetically. Voice starts at 0.15s: expressive sassy fiery diva Latin American Spanish female voice (Doña Caramelo) with crisp lip-sync: "¡Obvio, genio! Si metes azúcar y maíz juntos desde cero, ¡me quemas antes de reventar!" Audio: crisp glass bowl tap on walnut wood and quiet sunlit kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: El Truco de los 3 Granos Testigo
*Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, lively close-up right beside the clean stainless-steel stockpot from ANCHOR_02 on the gas stove. Looking into the shimmering pot, a thin glossy layer of warm golden cooking oil holds exactly three bright golden-orange raw popcorn kernels sitting cleanly spaced in the center surrounded by tiny gentle heat ripples (strictly inanimate kernels, NO faces). Standing on the counter edge on the left side of the pot, Don Crispeto (CHARACTER_ANCHOR, clean fluffy white popcorn) leans eagerly over the pot rim holding up exactly 3 fingers on one hand (showing "three") with huge sparkling eyes and a mischievous teaching grin, pointing with his other hand down at the 3 test kernels. Keep 2 arms (4 fingers each), 2 legs (3 toes each), faces above y = 1420 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth energetic push-in beside Don Crispeto pointing proudly at the 3 golden kernels heating in oil inside the pot. Anchor lock: Don Crispeto keeps clean fluffy white popcorn body and exact 2 arms (4 fingers) and 2 legs (3 toes); strictly 3 inanimate kernels in oil. Action: Don Crispeto holds up three fingers proudly on "tres granos testigo", leans in attentively watching the shimmering oil, and raises both eyebrows excitedly ready for them to pop. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Crispeto) with crisp lip-sync: "Vea pues: aceite tibio y tres granos testigo. ¡Cuando estallen los tres, ahí sí vamos!" Audio: gentle warm oil shimmer sizzle inside stainless pot, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1: ¡BOOM de Crispetas! (SIN Personaje)
*Guion:* 14 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16 ultra-crisp commercial food photography macro shot looking down into the stainless-steel stockpot from ANCHOR_02 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Glistening golden-yellow raw popcorn kernels sit in warm shimmering oil as three freshly popped snowy-white fluffy popcorn puffs burst cleanly upward in mid-air motion right in the center, with warm morning sunbeams catching delicate steam wisps. 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no hands, no text.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic high-energy culinary B-roll structured in 3 distinct visual beats inside 5s for sharp jump-cutting: (0.0-1.7s) tight macro of the 3 test kernels exploding into fluffy white puffs inside the hot oiled pot; (1.7-3.4s) real human hands pouring a golden cascade of raw popcorn kernels into the pot and placing a clear glass lid while gently shaking the pot side-to-side; (3.4-5.0s) explosive vigorous eruption of snowy-white fluffy popcorn puffs popping rapidly to fill the stainless pot cleanly (ZERO burnt spots, ZERO faces). Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice speaking briskly: "Entra todo el maíz, agitas con tapa puesta y ¡BOOM!, ni un grano duro." Audio: crisp kernel pour into stainless steel followed by rhythmic explosive POP-POP-POP popping cascade and lid rattle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~5.0 s`) — Dúo frente a Cacerola: ¡Quieta Esa Cuchara!
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, intense comedic two-shot on the counter right beside the clean stainless-steel saucepan from ANCHOR_03. Inside the saucepan, white granulated sugar and a splash of clear water are gently bubbling into clear molten syrup over a medium blue gas flame. Reaching down from the upper-right edge, a real human hand holds a plain wooden spoon about to stir the bubbling syrup. Standing on the counter in front of the saucepan, Doña Caramelo (CHARACTER_ANCHOR_2, right) throws both arms up in dramatic alarm blocking the wooden spoon in a fierce "STOP!" gesture, while Don Crispeto (CHARACTER_ANCHOR, left) gasps hiding his eyes in suspense. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep faces above y = 1400 px, warm sunlit kitchen from ANCHOR_03, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy medium close-up pushing in as the human hand with the wooden spoon stops mid-air above the bubbling sugar saucepan. Anchor lock: Doña Caramelo stays glossy golden-amber; Don Crispeto stays clean fluffy white; exact 2 arms and 2 legs per character. Action: Doña Caramelo leaps slightly forward waving both hands frantically to freeze the wooden spoon before it touches the bubbling syrup, pointing fiercely at the saucepan with sassy diva fury while Don Crispeto nods nervously. Voice starts at 0.15s: expressive sassy fiery diva Latin American Spanish female voice (Doña Caramelo) with tight lip-sync: "¡QUIETA ESA CUCHARA! Azúcar con chorrito de agua, ¡cero revolver o me vuelvo arena!" Audio: gentle bubbling sugar syrup simmer and sharp wood-spoon stop whoosh, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~4.0 s`) — Food Porn VO #2: El Punto Ámbar Dorado (SIN Personaje)
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_03` — SIN personaje):**
  ```text
  Vertical 9:16, mesmerizing commercial food porn close-up of the stainless-steel saucepan from ANCHOR_03 on the stove (strictly NO characters, NO faces, NO eyes, NO limbs, NO wooden spoon anywhere). A real human hand grips the stainless saucepan handle tilting and swirling the pan gently in a smooth circular motion, showing crystal-clear sugar syrup transforming seamlessly into rich, luminous, jewel-like golden-amber liquid caramel bubbling softly like liquid amber glass in warm morning sunlight. 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: hypnotic tight macro tracking the human hand swirling the saucepan gently by its handle as the liquid sugar deepens smoothly from pale gold to rich luminous amber caramel with velvety glossy bubbles (NO spoon touching the caramel). Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Solo giras la olla suave hasta que tome este tono ámbar dorado brillante." Audio: soft warm syrupy caramel bubble simmer ("BLUB-BLUB") and subtle metal pan slide, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Dúo · El Secreto Químico del Cine (Mantequilla + Bicarbonato)
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, magical comedic two-shot right beside the stainless-steel saucepan from ANCHOR_03 (gas burner flame now completely OFF). Inside the saucepan, the rich golden-amber caramel is foaming upward into a gorgeous, velvety, airy honey-gold mousse as a cube of golden butter and a delicate white pinch of baking soda melt into it (strictly inanimate caramel foam). On the left, Don Crispeto (CHARACTER_ANCHOR, clean fluffy white popcorn) leans forward wide-eyed with jaw dropped in total amazement; on the right, Doña Caramelo (CHARACTER_ANCHOR_2) stands triumphantly with hands on hips and a radiant proud diva grin. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without limb merging, faces above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: vibrant medium close-up pushing gently toward the saucepan as the amber caramel foams smoothly into airy golden silk while Doña Caramelo and Don Crispeto react beside it. Anchor lock: Doña Caramelo stays glossy golden-amber; Don Crispeto stays clean fluffy white; exact 2 arms and 2 legs per character. Action: Doña Caramelo gestures proudly toward the foaming airy caramel with expressive arched brows and triumphant confidence while Don Crispeto claps his cream hands in pure wonder. Voice starts at 0.15s: expressive sassy fiery diva Latin American Spanish female voice (Doña Caramelo) with crisp lip-sync: "Fuego fuera, mantequilla y pizca de bicarbonato: ¡espuma aérea que jamás parte muelas!" Audio: warm gentle effervescent baking-soda fizz ("FZZZZ") in silky caramel, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Baño Sedoso y Secado en Pergamino (SIN Personaje)
*Guion:* 14 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, mouth-watering commercial food porn macro shot on the walnut counter from ANCHOR_01 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Center frame sits a clean sheet of crisp unbleached parchment paper laid over a sleek baking tray on the walnut counter, covered with freshly coated, jewel-like glossy golden-amber caramelized popcorn puffs glistening in warm morning sunlight, while just behind/above a silicone spatula finishes folding airy golden caramel foam over fluffy white popcorn in a glass bowl. Hyper-glossy translucent amber glass coating, zero burnt spots, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: satisfying high-end culinary B-roll in 2 crisp visual beats inside 5s for jump-cutting: (0.0-2.5s) luscious close-up of warm airy golden-amber caramel foam cascading over snowy-white popcorn in a glass bowl and folding fast with a silicone spatula until evenly glazed; (2.5-5.0s) clean macro of glossy golden-amber caramelized popcorn tumbling and spreading evenly across crisp parchment paper to cool and harden into individual glassy nuggets. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Bañas rápido, extiendes en papel pergamino y dejas enfriar cinco minutos para que cristalice." Audio: silky warm caramel fold squish followed by crisp parchment paper rustle and light sugary scatter ("SHHH-CLATTER"), NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Crispeto `Estado C` Joya de Película (`L17`)
*Guion:* 15 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` blanco crudo. Adjuntar **`Frame S08` + `Frame S07`** (el recubrimiento vítreo dorado ámbar de `S08` + identidad facial y anatomía de Don Crispeto de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up standing on the crisp parchment paper over the walnut counter from Frame S08 surrounded by a few scattered inanimate jewel-like amber caramelized popcorn pieces (strictly NO faces on surrounding popcorn). Don Crispeto (keeping strictly the exact facial identity, huge sparkling honey-amber eyes, thick eyebrows, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now completely transformed into State C matching the exact glossy translucent golden-amber caramelized shell from Frame S08: radiant mirror-gloss amber sugar-glass coat with crisp golden highlights, ZERO soot, ZERO pale matte spots, ZERO messy drips) strikes a confident movie-star pose with one hand proudly gesturing down his shining caramelized chest and a dazzling beaming grin. Warm golden morning backlight, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth radiant hero push-in admiring Don Crispeto in his gleaming State C golden-amber caramelized glass shell on the parchment paper. Anchor lock: Don Crispeto keeps his exact mirror-gloss translucent amber caramelized coating from Frame S08 (NEVER reverting to pale matte white State B or burnt State A). Action: Don Crispeto spins slightly showcasing his shimmering golden-amber sheen, taps his own crispy caramel chest proudly with a crisp glassy tap, and flashes a charismatic wink-ready grin. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Crispeto) with crisp lip-sync: "¡Mírame este brillo de película! Parezco joya de caramelo y cero pegote en los dedos." Audio: crisp light glassy caramel shell tap ("TINK-TINK") and subtle parchment rustle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): El *CRACK* Vítreo (SIN Personaje)
*Guion:* 13 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate extreme macro food porn close-up over the parchment paper and walnut counter from Frame S08 (strictly 100% real inanimate food, NO character, NO face, NO eyes, NO limbs anywhere). In the sharp center foreground, real human fingertips pinch and snap open one hyper-glossy golden-amber caramelized popcorn nugget cleanly in half, revealing the dramatic contrast between the thin translucent glassy amber caramel shell and the airy snowy-white crunchy interior with tiny golden sugar shards catching bright morning sunlight. 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: razor-sharp stationary macro close-up holding crisp focus on the caramelized popcorn nugget between the fingertips. Action: from 0.0s to 0.7s, ZERO voice—real human fingertips cleanly snap the glossy golden-amber caramelized popcorn in half in crisp real time, unleashing a loud crystal-clear glassy snap with tiny sparkling sugar dust flying slightly in sunlight. At 0.7s the proud narrator voice enters briskly. Voice starts at 0.7s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Escucha ese vidrio... ¡crujiente por fuera, nube por dentro, pura magia en casa!" Audio: 0.0s to 0.7s ultra-crisp glassy sugar-shell ASMR CRACK ("CRACK-SNAP!") in total vocal silence, then dry clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Estado C `3/4` + Pregunta Debate de Comentarios (`L17`, `L21/L22`)
*Guion:* 14 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior**, adjuntar **`Frame S09` + `Frame S10`** *(PROHIBIDO `CHARACTER_ANCHOR` blanco crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S09` + `Frame S10`):**
  ```text
  Vertical 9:16, vibrant joyful hero medium close-up on the sunlit walnut counter (preserve generous 25% empty sunlit kitchen headroom above). Centered in the lower-middle sits a classic open red-and-white vertical striped cinema popcorn bucket (completely plain clean stripes, strictly NO text, NO logos, NO labels) overflowing with glossy golden-amber caramelized popcorn (100% inanimate surrounding popcorn, NO faces). Standing proudly on top/front-left of the golden popcorn mound in a clear 3/4 view facing camera, Don Crispeto (strictly State C from Frame S09 and matching glossy amber shell from Frame S10: mirror-gloss golden-amber caramel coat, NEVER matte white) leans toward the viewer raising one playful eyebrow and pointing straight at camera in a fun challenge. Strictly 2 arms (4 fingers), 2 legs (3 toes), keep face above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Crispeto in clear 3/4 view directly addressing the viewer atop the red-and-white striped cinema bucket overflowing with caramelized popcorn. Anchor lock: Don Crispeto keeps his exact glossy golden-amber State C coat; zero text on bucket. Action: Don Crispeto leans forward playfully pointing directly into camera while delivering the debate question with lively expressive eyebrows and rhythmic hand gestures. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Crispeto) with crisp lip-sync: "Confiesa sin pena: ¿en el cine eres equipo caramelo dulce o mantequilla con sal?" Audio: light crisp caramelized popcorn settle rustle in bucket and quiet sunlit ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Twist Final: ¡El Sabotaje de los Trailers! + Corte en Bucle (`L17`)
*Guion:* 14 palabras *(cierra con el gag de cine y corta directo hacia `S01` sin silencio final)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S11` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` blanco crudo)*. Mantener **`25 %` de aire superior**.

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, hilarious dramatic comedy climax keeping the exact red-and-white striped cinema popcorn bucket (no text, no logos) overflowing with glossy amber caramelized popcorn on the sunlit counter from Frame S11, leaving generous 25% empty headroom above. Perched atop the popcorn mound side-by-side, Don Crispeto (strictly State C glossy golden-amber caramel coat from Frame S11) and Doña Caramelo (from CHARACTER_ANCHOR_2, glossy golden-amber droplet) look straight upward in sheer wide-eyed comic panic with mouths open screaming as a real human hand swoops down from the top edge of the frame grabbing a big handful of inanimate glossy caramel popcorn from the bucket. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, zero faces on surrounding popcorn, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming slightly onto Don Crispeto and Doña Caramelo as the giant human hand swoops down from the top frame grabbing a handful of caramelized popcorn out of the cinema bucket, cutting abruptly mid-scream with ZERO silence at the end for a seamless loop back to S01. Anchor lock: Don Crispeto stays State C glossy golden-amber caramel; Doña Caramelo stays glossy golden-amber; zero text on bucket. Action: as the human hand snatches popcorn from above, both Don Crispeto and Doña Caramelo flail their arms upward in hilarious outrage shouting at the viewer/eater until the final frame cuts sharply mid-shout. Voice starts at 0.10s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Crispeto) shouting in outraged comedy with crisp lip-sync: "¡EPA, QUIETO! ¡¿Ya te las estás comiendo y ni han terminado los trailers?! ¡NOOO!" Audio: crisp caramelized popcorn scoop crunch ("CRUNCH-RUSTLE") and explosive comic shouting ending abruptly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje y Validación (`personajes-cocina-3d`)

Una vez aprobadas **`18 / 18` fotos** (`5` anclas + `13` fotos de escena) y descargados los clips `S01.mp4`..`S12.mp4` en `projects/P024_maiz_pira_caramelizado/assets_flow/` *(si Flow los descarga como `SXXVID_...`, normalizar el nombre a `S01_...mp4`..`S12_...mp4` antes de correr `color_grade.py`)*:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P024_maiz_pira_caramelizado

# 2. Etalonaje inteligente: pale_pop en S01-S07 (blanco limpio) y golden_pop desde S08 (ámbar brillante)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P024_maiz_pira_caramelizado --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P024_maiz_pira_caramelizado

# 4. Crear y editar assemble.py (SHOTS incl. jump-cuts S04a/b/c y S08a/b + CAPTIONS) -> check -> render
python3 projects/P024_maiz_pira_caramelizado/assemble.py
npx hyperframes check projects/P024_maiz_pira_caramelizado
npx hyperframes render projects/P024_maiz_pira_caramelizado --quality delivery --output projects/P024_maiz_pira_caramelizado/renders/P024_maiz_pira_caramelizado_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 ASMR CRACK)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P024_maiz_pira_caramelizado/renders/P024_maiz_pira_caramelizado_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P024_maiz_pira_caramelizado/renders/P024_maiz_pira_caramelizado_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P024_maiz_pira_caramelizado/renders/P024_maiz_pira_caramelizado_final.mp4 --at 00:XX.X
```
