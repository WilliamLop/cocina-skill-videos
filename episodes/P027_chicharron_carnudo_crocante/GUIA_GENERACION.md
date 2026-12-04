# Guía Maestra de Generación en Google Flow — Episodio `P027`: Chicharrón Carnudo Ultra Crocante (¡Cero Aceite Extra, Cero Salpicaduras, Puro CRUNCH!) 🥓🍋🔥

- **Fecha:** 2026-11-28
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario — Clásicos Tradicionales*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P027_chicharron_carnudo_crocante/`
- **Duración objetivo:** **`~59.00 segundos`** *(`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con jump-cuts `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Máxima Viralidad en Facebook Reels + Guardados + Comentarios):** **Trauma Real de Cocina + Truco Científico Revelación + Twist de Duelo (Arquetipo 1).** Ataca los 2 dolores universales del chicharrón (*aceite saltando como metralla* y *cuero gomoso rompe-muelas*) enseñando los 4 pasos exactos: **cortes transversales sin romper la piel**, **sal en la carne + pizca de bicarbonato solo en el cuero seco**, **arranque con AGUA sin aceite extra (piel abajo)** y **fritura controlada en su propia manteca hasta soplar en galleta dorada**.
- **Perfiles Vocales:**
  - **Don Chicharrón (Protagonista + Narrador VO):** Voz masculina latina ágil, cálida, pícara y súper expresiva (`energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice`, 70 % español latino universal / 30 % sabor paisa).
  - **Don Limón (2º Personaje — Crítico Ácido y Canchero):** Voz masculina rasposa, rápida, ácida, sarcástica y segura (`sharp sarcastic witty raspy Latin American Spanish male voice`) para máximo contraste en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` *(aplica `pale_pop` en `S01–S07` para mantener limpios el tocino crudo rosado/blanco, el agua cristalina y el verde lima vibrante de Don Limón sin amarillearlos, y `golden_pop` desde `S08–S12` para encender el ámbar dorado de las burbujas crocantes y la carne sellada).*

---

## 1. Biblia del Episodio, Ciencia Culinaria y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del Chicharrón Carnudo (cero gags reciclados):**
   - **El error real (`S01`–`S02`):** Tirar el tocino frío y húmedo directo en una sartén llena de aceite hirviendo. El agua superficial choca con el aceite formando una **balacera de salpicaduras**, mientras el calor brusco arrebata la carne por fuera y deja el cuero **elástico, gomoso como caucho o duro rompe-muelas**.
   - **La receta educativa real paso a paso (800 g de tocino barriguero / panceta carnuda con piel):**
     1. **Cortes en acordeón sin romper el cuero (`S03`–`S04a`):** Cortar transversalmente cada `2 cm` atravesando la carne y la grasa, **deteniéndose justo antes de la piel** (sin partir el cuero).
     2. **Sal + secreto alcalino en la piel (`S04b`–`S04c`):** Frotar `10 g` de sal fina en la carne y solo **`2 g` (`1/2` cdita rasa) de bicarbonato de sodio + pizca de sal sobre el cuero bien seco** (el pH alcalino desnaturaliza el colágeno de la piel para que explote en burbujas tipo galleta).
     3. **Arranque con AGUA — cero aceite extra (`S05`–`S06`):** En olla o sartén honda limpia, acomodar el tocino con el **cuero hacia abajo** y agregar **`240 ml` (`1` taza) de agua limpia** hasta cubrir apenas la mitad de la pieza, a fuego medio-alto. El agua cocina tierna la carne y derrite limpiamente la grasa sin salpicar.
     4. **Fritura en su propia grasa + soplado final (`S07`–`S08a/b`):** Al evaporarse por completo el agua, bajar a fuego medio para que se fría parejo en **su propia manteca limpia**, girando con pinzas hasta que el cuero **reviente en burbujas doradas crocantes** (*chicharrón soplado*). Escurrir `3–5 min` sobre rejilla metálica (jamás tapado) para conservar el *CRUNCH* de cristal.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Chicharrón"**
   - **Diseño anti-deformación de alta expresividad:** Una porción robusta, gruesa y compacta de tocino barriguero crudo (*pork belly* / panceta carnuda) estilo Pixar con **3 capas horizontales muy limpias**: carne rosada fresca abajo (con 2 discretas muescas laterales limpias, sin pedazos colgando), capa blanca cremosa de grasa al centro y **coronilla superior lisa de cuero crudo crema-rosado** (silueta rectangular-redondeada sólida y compacta). **Ojos enormes color avellana-ámbar con *catchlights* luminosos**, **cejas gruesas marrón oscuro súper expresivas**, boca ancha elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Pálido-grisáceo y **chicludo/gomoso**, cubierto de salpicaduras brillantes de aceite hirviendo mientras un tenedor metálico rebota contra su cuero elástico gritando en pánico cómico.
     - **Estado B (`S02`, `S03`, `S05`, `S07`):** Tocino barriguero crudo limpio, rosado fresco, grasa blanca firme y cuero crema liso.
     - **Estado C (`S09`, `S11`, `S12`):** **Chicharrón obra maestra**: base de carne sellada **dorada-caoba jugosa**, banda de grasa fundente ámbar y **corona superior 100 % soplada en burbujas doradas ultra crocantes** (*puffed blistered golden-amber crackling skin*), seco al tacto y humeante.
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Don Limón"**
   - Una **mitad robusta y jugosa de limón tahití verde brillante** estilo Pixar (media esfera compacta: cáscara verde esmeralda saturada detrás/arriba y gajos translúcidos verde-lima brillantes al frente, cero accesorios ni sombreros), **ojos color ámbar oscuro con *catchlights***, **cejas verde oscuro arqueadas con actitud ácida, burlona y canchera**, sonrisa pícara con dientes blancos superiores, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~59 s`):**
   - **~34 % (`20 s`) Don Chicharrón físico:** `S01` (atrapado en aceite salpicando + tenedor rebotando en su cuero gomoso), `S03` (truco de los cortes en cuadros sin romper el cuero), `S09` (Estado C armadura dorada de burbujas), `S11` (Estado C `3/4` lanzando doble debate tradicional).
   - **~32 % (`19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: cortes transversales hasta la grasa + lluvia de sal en carne + frotado de bicarbonato en la piel), `S06` (agua hirviendo suave derritiendo grasa propia sin salpicar), `S08` (`S08a/b`: cuero soplando en burbujas doradas + pinzas pasando a rejilla con vapor), `S10` (Clímax ASMR `0.7 s` silencio: cuchillo quebrando la corteza burbujeada con *CRACK* estruendoso).
   - **~34 % (`20 s`) Dúo Don Chicharrón + Don Limón:** `S02` (diagnóstico de la "balacera" por aceite hirviendo), `S05` (frenando la botella de aceite para arrancar con agua y piel abajo), `S07` (controlando el fuego cuando se seca el agua), `S12` (**Twist Arquetipo 1 — Duelo con 2º personaje:** Don Limón saltando a exprimir jugo sobre el cuero crocante de Don Chicharrón + corte en bucle a `S01`, rompiendo el molde de "mano cayendo desde arriba").
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar la misma cocina tradicional soleada (`4500K`, luz natural por ventana izquierda, fondo atemporal sin adornos estacionales).
   - `S04`, `S06`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C dorado crocante), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:**
     - `S09` encadena **`Frame S08` + `Frame S07`** (corteza soplada dorada y rejilla/tabla de `S08` + identidad facial y anatomía exacta de Don Chicharrón de `S07`).
     - `S10` adjunta solo **`Frame S08`** (100 % inanimado para el *CRACK* ASMR macro).
     - `S11` encadena **`Frame S09` + `Frame S10`** (Estado C dorado de Don Chicharrón en `3/4` + textura real quebrada de `S10`).
     - `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`** (Estado C de Don Chicharrón en la tabla de `S11` + Don Limón exprimiéndose encima).
6. **Checklist de Storyboard (`18/18` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes (revisar con lupa `S01_END` para cero brazos sobrantes); cero fusión de extremidades en dúos; cero caras en trozos de tocino, arepa o patacón secundarios.
   - [ ] Cero textos, logos ni etiquetas en botellas, tazones, sartenes o tablas.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; **`25 %` de aire superior** en `S11` y `S12`; rostro en **`3/4` hacia cámara** en `S11`; **`0.7 s` de ASMR puro** al inicio de `S10` (portada #2 limpia sin texto).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `ANCHOR_01`: Estación Principal — Tabla Gruesa de Nogal en Cocina Tradicional Cálida
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic Latin home kitchen workstation. A thick, completely plain smooth dark walnut wood cutting board (no engraved text, no logos, no juice grooves) resting on a honed dark charcoal stone counter filling the lower foreground. Soft golden morning window light coming from the back-left (4500K) casting clean warm rim highlights, with softly blurred green potted kitchen herbs and warm matte cream-tile backsplash far out of focus behind. 50mm f/2.0 lens, shallow creamy depth of field, photorealistic, empty clean board, no hands, no food, no text, no watermark.
```

### `ANCHOR_02`: Estación de Cocción — Sartén Honda / Cazuela de Hierro sobre Estufa de Gas
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a wide, deep, heavy matte-black seasoned cast-iron deep skillet / Dutch oven pot resting on a modern gas stove burner (clean empty dark interior, flame currently low/off). Keep the exact same warm sunlit rustic kitchen background, morning window light from back-left (4500K), blurred green potted herbs, and warm matte cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean deep pan, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Escurrido y Servicio — Rejilla Metálica y Tabla de Servir
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot on the dark walnut counter from ANCHOR_01 featuring a clean plain warm wooden serving board beside a sleek stainless-steel wire cooling rack resting over a simple dark baking tray (completely plain smooth surfaces, no text, no logos). Keep the exact same warm sunlit kitchen lighting (4500K), window light from back-left, blurred green herbs, and warm cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean rack and board, no hands, no food, no text.
```

### `CHARACTER_ANCHOR`: Protagonista "Don Chicharrón" (Estado Base Tocino Crudo 3 Capas)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar luz y fondo exactos)*
```text
Vertical 9:16 tight full-body hero portrait on the softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 58-62% of the vertical frame height. A single chunky, stout upright rectangular-rounded anthropomorphic piece of raw meaty Colombian pork belly (tocino barriguero) showing three super clean distinct horizontal layers from bottom to top: fresh rosy-pink raw pork meat lower body (with two neat subtle score lines along the lower edges, compact solid silhouette with ZERO loose hanging bits), creamy-white firm fat layer across the middle, and a smooth pale cream-pink raw pork skin crown on top, Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy hazel-amber eyes with bright circular catchlights, thick expressive dark-brown eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue showing lively charismatic personality, short warm pink-beige arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Limón" (Mitad de Limón Tahití Sarcástico)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 46-50% of the vertical frame height. A single plump, compact anthropomorphic fresh green Tahiti lime half (smooth glossy vibrant emerald-green citrus peel forming a rounded dome back and top, glistening translucent bright lime-green juicy pulp segments on the front torso, solid compact shape with ZERO floating drops and NO accessories), Pixar-style 3D photorealistic rendering. Expressive dark-amber eyes with bright circular catchlights, sharp mischievous arched dark-green eyebrows, witty sarcastic cocky smirk with neat white upper teeth, short vibrant lime-green arms ending strictly in 4 fingers per hand (one hand resting confidently on hip), and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with bold streetwise attitude, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

---

## 3. Mapa Cronométrico de Producción (`~59 s` · `12` clips Flow $\rightarrow$ `15` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor paisa pan-latino) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Chicharrón físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` *(y `S01` $\rightarrow$ `S01_END`)* | **Chicharrón:** *"¡AUCH! ¿El aceite te salta como metralla y mi cuero queda duro como caucho?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Chicharrón + Limón** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Limón:** *"¡Pues claro, campeón! Lo tiras frío en aceite hirviendo y ¡PUM!, ¡balacera en la estufa!"* |
| **`S03`** | `S03` (`~5.0 s`) | Don Chicharrón físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Chicharrón:** *"Vea pues el truco real: cortas la carne en cuadros, ¡sin romper jamás el cuero!"* |
| **`S04`** | `S04a/b/c` (`~1.6 s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Chicharrón (VO):** *"Cortes firmes hasta la grasa, / sal en la carne / y bicarbonato solo sobre la piel."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo frente a Sartén** | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Limón:** *"¡Guarda ese aceite, hermano! Aquí arrancamos con AGUA y cuero abajo: ¡cero salpicaduras!"* |
| **`S06`** | `S06` (`~4.0 s`) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S06` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Chicharrón (VO):** *"El agua cocina tierno por dentro y derrite nuestra propia grasa limpia."* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo · Grasa Propia** | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Limón:** *"Apenas se seca el agua, bajas el fuego y dejas que reviente en galleta dorada."* |
| **`S08`** | `S08a/b` (`~2.4 s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_03` *(SIN personaje)* | **Chicharrón (VO):** *"Mira ese cuero soplando en burbujas... / dorado parejo y directo a rejilla a reposar."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Chicharrón **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Chicharrón:** *"¡Mírame esta armadura de oro! Carne jugosita abajo y puro cristal crujiente arriba."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR CRACK cuchillo en cuero)* **Chicharrón (VO):** *"Escucha ese trueno... ¡ni el vecino se salva de oír este crujido!"* |
| **`S11`** | `S11` (`~5.0 s`) | Don Chicharrón **Estado C `3/4` · Debate** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S09` + `Frame S10`** *(L17!)* | **Chicharrón:** *"A ver, debate serio: ¿chicharrón con arepa o patacón... y limón SÍ o NO?"* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo · Twist Limón (Arquetipo 1)** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `CHARACTER_ANCHOR_2`** *(L17!)* | **Chicharrón:** *"¡EY, FRENA, LIMÓN! ¡¿Me vas a mojar el cuero antes del primer mordisco?! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **18 fotos** (`5` anclas + `13` fotos de escena) antes de animar `1` solo clip. En `Omni 1.2 Flash`, prueba primero en `720p`, usa edición conversacional si falla *lip-sync* o dedos, y haz *upscale* final a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK DE DESASTRE: ¡Balacera de Aceite y Cuero de Caucho!
*Guion:* 14 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic medium macro shot looking slightly down into the deep black cast-iron skillet from ANCHOR_02 on the stove, in the middle of a chaotic pork belly frying disaster: tiny violent hot oil droplets popping and splattering around the iron rim, dull pale grayish rubbery burnt-spotted inanimate pork belly chunks sitting in overheated oil (strictly inanimate surrounding chunks, NO faces, NO eyes, NO limbs). Perched panicked in the foreground center of the skillet disaster, Don Chicharrón (keeping the exact facial identity and eyes from CHARACTER_ANCHOR, now in State A: dull pale gray-beige tough rubbery chewy skin with shiny oil splatters glinting on his cheeks and scorched spots on his base, terrified horrified expression) throws both arms up in wild panic, mouth wide open mid-scream, while a stainless-steel fork held from the upper-right frame pokes and awkwardly bounces/dents against his tough rubbery un-puffed skin crown. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot). Keep face and action cleanly above y = 1420 px. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same dull gray-beige rubbery oil-splattered Don Chicharrón character and violent splattering cast-iron skillet disaster from S01 in the exact same lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Chicharrón's panicked screaming face: huge mouth wide open mid-shout showing teeth and tongue, huge glossy hazel-amber eyes bulging in comedic terror straight into the camera lens, shiny hot oil droplets glinting on his cheek, and strictly 2 arms flailing frantically at the lower frame edges (strictly 2 arms ONLY, NO extra limbs, faceless splattering skillet behind). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Chicharrón's screaming face (S01_END) and whipping back rapidly with energetic shake from 0.0s to 0.8s to reveal him panicked amid the splattering hot-oil skillet disaster with the stainless fork bouncing off his tough rubbery gray skin (S01). Anchor lock: Don Chicharrón stays dull pale gray-beige rubbery State A with oil splatters (NEVER golden puffed crispy crust). Action: IMMEDIATELY at 0.0s Don Chicharrón is screaming at full volume, waving both arms wildly as tiny oil droplets pop around the skillet and the fork bounces uselessly off his chewy skin. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy with tight lip-sync: "¡AUCH! ¿El aceite te salta como metralla y mi cuero queda duro como caucho?!" Audio: explosive urgent shout from frame 0 + aggressive hot oil pop-splatter foley and rubbery fork tap, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Diagnóstico: Don Limón Señala la Balacera de la Estufa
*Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut cutting board from ANCHOR_01. On the left filling 44% of frame height, Don Chicharrón (CHARACTER_ANCHOR, clean raw 3-layer rosy meat, white fat, pale skin crown) shrinks his shoulders guiltily holding his cheeks in nervous embarrassment. On the right filling 42% of frame height, Don Limón (CHARACTER_ANCHOR_2, vibrant green Tahiti lime half with mischievous dark-green eyebrows) leans forward scolding him with one hand on his hip and the other pointing sharply down at a plain white ceramic plate between them holding a sad rubbery pale-gray burnt-edged fried pork strip (the failed disaster; strictly inanimate food, NO faces). Warm 4500K kitchen with blurred green herbs from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in framing Don Limón and Don Chicharrón flanking the white plate with the failed rubbery pork strip. Anchor lock: Don Limón stays vibrant green Tahiti lime half; Don Chicharrón stays clean raw 3-layer pork belly; exact 2 arms and 2 legs per character without merging. Action: Don Limón lectures Don Chicharrón sarcastically, jabbing his finger toward the failed rubbery pork and throwing both hands wide on "¡PUM!" while Don Chicharrón winces guiltily. Voice starts at 0.15s: sharp sarcastic witty raspy Latin American Spanish male voice (Don Limón) with crisp lip-sync: "¡Pues claro, campeón! Lo tiras frío en aceite hirviendo y ¡PUM!, ¡balacera en la estufa!" Audio: crisp ceramic plate tap on walnut board and quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: Cortes en Cuadros Sin Romper Jamás el Cuero
*Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, lively medium close-up on the dark walnut butcher board from ANCHOR_01. Resting neatly on the foreground board is a real thick raw pork belly strip placed skin-side down with clean deep crosswise accordion cuts slicing through the rosy meat and white fat while keeping the bottom skin layer 100% intact and uncut, alongside two tiny clear glass pinch bowls holding fine white salt and snowy baking soda (strictly inanimate pork and bowls, NO faces, NO labels). Standing proudly behind/beside the scored strip, Don Chicharrón (CHARACTER_ANCHOR, clean raw 3-layer pork belly) leans forward with huge sparkling hazel-amber eyes and a confident teaching grin, pointing with one hand at the clean meat cuts and holding one warning finger up near his smooth skin crown. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), keep face above y = 1420 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth energetic push-in toward Don Chicharrón gesturing enthusiastically over the cleanly scored raw pork belly strip on the walnut board. Anchor lock: Don Chicharrón keeps clean raw 3-layer pork belly texture and exact 2 arms (4 fingers) and 2 legs (3 toes). Action: Don Chicharrón gestures slicing neatly in the air with one hand on "cortas la carne en cuadros", then taps his smooth skin crown firmly shaking his head on "sin romper jamás el cuero". Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Chicharrón) with crisp lip-sync: "Vea pues el truco real: cortas la carne en cuadros, ¡sin romper jamás el cuero!" Audio: subtle wooden board tap and quiet warm kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1: Cortes, Sal y Secreto del Bicarbonato (SIN Personaje)
*Guion:* 15 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py` · Regla `L06`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16 ultra-crisp commercial food photography macro on the dark walnut cutting board from ANCHOR_01 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real human chef hands hold a gleaming stainless-steel chef's knife suspended cleanly 2 centimeters above a fresh thick raw pork belly strip placed skin-side down ready for firm crosswise scoring, beside tiny plain glass pinch bowls of coarse sea salt and fine white baking soda. Warm 4500K side window light highlighting fresh glossy rosy meat and creamy white fat layers, 50mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic crisp culinary B-roll structured in 3 sharp visual beats inside 5s for jump-cutting: (0.0-1.7s) sharp stainless knife making firm deep crosswise cuts every 2cm through raw rosy pork meat and white fat stopping right before the intact bottom skin; (1.7-3.4s) clean fingertips sprinkling coarse sea salt generously into the meat cuts; (3.4-5.0s) pork belly flipped skin-side up and dry fingertips gently rubbing a fine snowy pinch of baking soda evenly across the dry pale pork skin. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice speaking briskly: "Cortes firmes hasta la grasa, sal en la carne y bicarbonato solo sobre la piel." Audio: crisp rhythmic chef knife blade cuts on walnut wood, sparkling coarse salt sprinkle, and subtle dry powder rub on skin foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~5.0 s`) — Dúo frente a Sartén: ¡Guarda Ese Aceite! Arranque con Agua
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, lively comedic two-shot on the counter right beside the deep black cast-iron skillet from ANCHOR_02 on the stove. Inside the clean dry skillet rests one thick inanimate raw scored pork belly strip positioned skin-side down (strictly inanimate pork, NO face). Entering from the upper-left edge is a real human hand tilting a plain clear glass bottle of yellow cooking oil (NO label, NO text) about to pour in, while on the right edge beside the pan stands a plain clear glass measuring cup filled with crystal-clear water (NO text). In the foreground right, Don Limón (CHARACTER_ANCHOR_2, vibrant green lime half) throws his left palm up in a firm authoritative "STOP" blocking the oil bottle while pointing eagerly with his right hand at the glass of water; on the foreground left, Don Chicharrón (CHARACTER_ANCHOR, clean raw 3-layer pork belly) looks wide-eyed nodding in amazement. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy medium close-up pushing gently toward Don Limón halting the human hand holding the clear oil bottle above the deep cast-iron skillet. Anchor lock: Don Limón stays vibrant green Tahiti lime half; Don Chicharrón stays clean raw 3-layer pork belly; exact 2 arms and 2 legs per character. Action: the oil bottle pulls back out of frame as Don Limón waves it off firmly, pointing emphatically toward the clear cup of water and down at the skin-side-down pork in the pan while Don Chicharrón nods approvingly. Voice starts at 0.15s: sharp sarcastic witty raspy Latin American Spanish male voice (Don Limón) with tight lip-sync: "¡Guarda ese aceite, hermano! Aquí arrancamos con AGUA y cuero abajo: ¡cero salpicaduras!" Audio: quick glass bottle pull-away whoosh and crisp cast-iron pot resonance, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~4.0 s`) — Food Porn VO #2: Cocción en Agua que Derrite Su Propia Grasa (SIN Personaje)
*Guion:* 12 palabras *(Regla `L07`: jarra inclinada con primer chorro cristalino ya entrando)*

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, mesmerizing commercial food photography macro looking at a 45-degree angle into the deep black cast-iron skillet from ANCHOR_02 on the gas stove (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Two thick raw accordion-scored pork belly strips sit neatly skin-side down inside the dark pan as a tilted clear glass measuring cup already pours a glistening crystal-clear stream of water halfway up their sides, creating calm gentle simmering steam and tiny pearly bubbles with ZERO violent splattering. Warm 4500K morning backlight, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: clean hypnotic macro tracking the crystal-clear water finishing its pour and simmering calmly around the scored pork belly strips in the deep cast-iron skillet, gently tenderizing the meat and rendering glistening translucent natural pork fat as soft white steam rises (calm controlled simmer, ZERO violent splattering, strictly NO character faces). Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "El agua cocina tierno por dentro y derrite nuestra propia grasa limpia." Audio: crisp refreshing water pour transitioning into a soft soothing gentle simmer bubble, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Dúo frente a Sartén: Agua Seca + Fuego Medio = Galleta Dorada
*Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, lively warm comedic two-shot right beside the deep black cast-iron skillet from ANCHOR_02 on the stove. Inside the pan all water has completely evaporated—now clean shimmering pale-golden rendered pork fat sizzles steadily around inanimate accordion-scored pork strips beginning to brown nicely along the edges (strictly inanimate pork, NO faces, calm steady golden frying bubbles, zero chaos). Standing on the left front edge, Don Chicharrón (CHARACTER_ANCHOR, clean raw-to-warm pork belly silhouette keeping exact facial identity and eyes) peers eagerly over the skillet rim with sparkling eyes; on the right front edge, Don Limón (CHARACTER_ANCHOR_2, vibrant green lime half) lowers both palms smoothly downward in a calm "turn down the heat" culinary maestro gesture with a confident smirk. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy warm medium close-up pushing in on Don Limón coaching Don Chicharrón beside the deep cast-iron skillet simmering steadily in clean rendered golden fat. Anchor lock: Don Limón stays vibrant green Tahiti lime half; Don Chicharrón keeps his exact facial identity and 2 arms/2 legs per character without merging. Action: Don Limón smoothly lowers both hands palm-down on "bajas el fuego", then snaps his fingers upward excitedly on "reviente en galleta dorada" while Don Chicharrón watches the sizzling pan mesmerized. Voice starts at 0.15s: sharp sarcastic witty raspy Latin American Spanish male voice (Don Limón) with crisp lip-sync: "Apenas se seca el agua, bajas el fuego y dejas que reviente en galleta dorada." Audio: steady warm golden pork-fat frying sizzle ("tsssss") inside heavy cast iron, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Burbujas Sopladas y Escurrido en Rejilla (`Estado C`, SIN Personaje)
*Guion:* 15 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_03` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing commercial food porn macro shot on the walnut counter from ANCHOR_03 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Gleaming stainless-steel kitchen tongs lift a thick, glorious, freshly fried accordion-scored Colombian chicharrón strip with rich mahogany seared juicy meat and a dramatically puffed, blistered golden-amber crackling skin crown onto the stainless wire cooling rack over the walnut board from ANCHOR_03, with delicate wisps of hot aromatic steam rising into golden 4500K morning backlight. Ultra-crispy bubbly golden-amber pork crackling texture, zero excess oil puddles, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: mouthwatering high-end culinary B-roll in 2 crisp visual beats inside 5s for jump-cutting: (0.0-2.5s) hypnotic macro inside the clean rendered fat watching the pork skin puff and blister rapidly into crispy bubbly golden-amber crackling; (2.5-5.0s) stainless tongs lifting the golden puffed blistered chicharrón strips cleanly out of the pan and resting them neatly onto the stainless wire cooling rack from ANCHOR_03 with warm steam rising. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Mira ese cuero soplando en burbujas... dorado parejo y directo a rejilla a reposar." Audio: rapid joyful crackling blister pop-sizzle followed by a crisp metallic wire-rack set-down clink ("CLINK-CRUNCH"), NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Chicharrón `Estado C` Armadura de Oro (`L17`)
*Guion:* 13 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo rosado. Adjuntar **`Frame S08` + `Frame S07`** (la corteza soplada en burbujas doradas y rejilla/tabla de `S08` + la identidad facial y anatomía de Don Chicharrón de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up on the clean walnut serving board and cooling rack from Frame S08, resting beside two freshly fried inanimate golden puffed Colombian chicharrón strips (strictly NO faces on surrounding strips). In the hero foreground, Don Chicharrón (keeping strictly the exact facial identity, huge sparkling hazel-amber eyes, thick eyebrows, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now 100% transformed into State C matching the exact cooked pork from Frame S08: rich golden-mahogany seared juicy meat lower body, glossy melted amber fat middle band, and a magnificent puffed, blistered golden-amber crispy crackling skin crown on top, ZERO raw pink meat, ZERO pale rubbery gray skin, ZERO oil puddles) strikes a proud charismatic hero pose tapping his dry bubbly golden top crust lightly with one fingertip and flashing a dazzling triumphant grin. Warm 4500K morning rim light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth radiant hero push-in admiring Don Chicharrón in his crispy State C puffed golden-amber crackling armor on the wooden board. Anchor lock: Don Chicharrón keeps his exact mahogany seared meat and blistered puffed golden-amber crackling crown from Frame S08 (NEVER reverting to raw pink meat State B or dull gray rubbery State A). Action: Don Chicharrón puffs out his chest proudly, gives two light crisp taps on his bubbly golden crackling crown with his fingers, and flashes a beaming charismatic grin. Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Chicharrón) with crisp lip-sync: "¡Mírame esta armadura de oro! Carne jugosita abajo y puro cristal crujiente arriba." Audio: crisp dry hollow crackling tap ("TOK-TOK-CRACK") and gentle warm steam whisper, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): ¡Trueno de Corteza Crocante! (SIN Personaje)
*Guion:* 12 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí · Regla `L06` + `L21`)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate extreme macro food porn close-up over the dark walnut serving board from Frame S08 (strictly 100% real inanimate food, NO character, NO face, NO eyes, NO limbs anywhere). In razor-sharp center foreground, a gleaming sharp stainless chef's knife blade held by real human hands rests poised cleanly on top of the puffed, blistered golden-amber crackling crust of one thick freshly fried chicharrón strip, ready to slice straight downward—showcasing the thick golden bubbly honeycomb crust on top and succulent glistening mahogany tender pork meat underneath catching warm 4500K sunbeams. 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: razor-sharp stationary macro close-up holding crisp focus on the chef's knife slicing cleanly down through the thick blistered golden chicharrón strip. Action: from 0.0s to 0.7s, ZERO voice—the sharp knife presses straight down shattering the puffed golden-amber crackling crust cleanly in half in real time, sending tiny crispy golden shards popping into the air and revealing super tender, juicy, glistening steaming pork meat inside with an earth-shaking crystal-clear ASMR CRUNCH. At 0.7s the proud narrator voice enters smoothly. Voice starts at 0.7s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Escucha ese trueno... ¡ni el vecino se salva de oír este crujido!" Audio: 0.0s to 0.7s thunderous ultra-crisp glass-like pork crackling ASMR CRUNCH ("CRAAACK-CRUNCH!") in total vocal silence, then dry clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Estado C `3/4` + Doble Debate Tradicional (`L17`, `L21/L22`)
*Guion:* 14 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior**, adjuntar **`Frame S09` + `Frame S10`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S09` + `Frame S10`):**
  ```text
  Vertical 9:16, vibrant joyful traditional Latin feast medium close-up on the dark walnut serving board from Frame S09 (preserve generous 25% empty kitchen headroom above). Arranged appetizingly on the lower-middle board sit freshly sliced inanimate golden puffed chicharrón pieces alongside one small toasted golden Colombian white arepa and one crisp golden fried patacón resting softly slightly out of focus behind (100% inanimate surrounding food, NO faces, NO eyes, NO text on board). Standing proudly in the front-left foreground in a clear 3/4 view facing camera, Don Chicharrón (strictly State C puffed blistered golden-amber crackling crown + seared mahogany juicy meat from Frame S09, NEVER raw pink meat) leans playfully toward the viewer raising one curious eyebrow and pointing straight into the lens in a fun debate challenge. Strictly 2 arms (4 fingers), 2 legs (3 toes), keep face cleanly above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Chicharrón in clear 3/4 view directly addressing the viewer on the walnut serving board flanked by inanimate chicharrón pieces, arepa, and patacón. Anchor lock: Don Chicharrón keeps his exact State C puffed golden-amber crackling crown and seared mahogany meat; preserve top 25% headroom. Action: Don Chicharrón leans playfully forward pointing straight into the lens while ticking options on his fingers with lively expressive eyebrows delivering the classic debate question. Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Chicharrón) with crisp lip-sync: "A ver, debate serio: ¿chicharrón con arepa o patacón... y limón SÍ o NO?" Audio: subtle crisp crackling settle on walnut board and quiet warm kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Twist Final (Arquetipo 1): ¡El Ataque de Don Limón! + Corte en Bucle (`L17`)
*Guion:* 14 palabras *(cierre fresco y propio del plato — cero mano cayendo desde arriba — cortando directo hacia `S01` sin silencio final)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S11` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*. Mantener **`25 %` de aire superior**. **Solo habla Don Chicharrón** para *lip-sync* 100 % limpio mientras Don Limón ejecuta la acción cómica.

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, hilarious explosive comedy climax keeping the exact warm walnut serving board with golden chicharrón pieces, inanimate arepa, and patacón from Frame S11, preserving generous 25% empty headroom above. On the front-left of the board, Don Chicharrón (strictly State C puffed blistered golden-amber crackling crown + seared mahogany meat from Frame S11) throws both arms urgently over his head trying to shield his crispy golden crust in wide-eyed comedic panic, mouth wide open mid-scream. Leaping playfully right beside and slightly higher on the right (45% frame height), Don Limón (from CHARACTER_ANCHOR_2, vibrant green Tahiti lime half) flashes a wicked mischievous triumphant grin while squeezing his own plump citrus sides tightly with both green hands, launching a sparkling mid-air mist and bright spray of fresh lime juice droplets arcing straight toward Don Chicharrón's crispy golden crown. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, zero faces on surrounding food, keep faces cleanly above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming onto Don Chicharrón and mischievous Don Limón on the walnut board, cutting abruptly mid-scream with ZERO silence at the end for an instant seamless loop back to S01. Anchor lock: Don Chicharrón stays State C puffed golden-amber crackling crust; Don Limón stays vibrant green Tahiti lime half; exact 2 arms and 2 legs per character without merging. Action: Don Limón leaps cheerfully squeezing his own green citrus belly so bright sparkling droplets of lime juice spritz down toward Don Chicharrón's crispy golden crown while Don Chicharrón frantically shields his crackling top shouting in hilarious outrage until the final frame cuts sharply mid-shout. Voice starts at 0.10s (ONLY Don Chicharrón speaks for razor-sharp lip-sync): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy: "¡EY, FRENA, LIMÓN! ¡¿Me vas a mojar el cuero antes del primer mordisco?! ¡NOOO!" Audio: bright sharp citrus juice spritz-squirt ("PSSSHH-SPLASH!") and explosive comic shouting ending abruptly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje y Validación (`personajes-cocina-3d`)

Una vez aprobadas **`18 / 18` fotos** (`5` anclas + `13` fotos de escena) y descargados los clips `S01.mp4`..`S12.mp4` en `projects/P027_chicharron_carnudo_crocante/assets_flow/`:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P027_chicharron_carnudo_crocante

# 2. Etalonaje inteligente: pale_pop en S01-S07 (carne cruda, agua y limón vivos) y golden_pop desde S08 (burbujas doradas crocantes)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P027_chicharron_carnudo_crocante --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P027_chicharron_carnudo_crocante

# 4. Completar assemble.py (SHOTS incl. jump-cuts S04a/b/c y S08a/b + CAPTIONS) -> check -> render
python3 projects/P027_chicharron_carnudo_crocante/assemble.py
npx hyperframes check projects/P027_chicharron_carnudo_crocante
npx hyperframes render projects/P027_chicharron_carnudo_crocante --quality delivery --output projects/P027_chicharron_carnudo_crocante/renders/P027_chicharron_crocante_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 ASMR CRACK)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P027_chicharron_carnudo_crocante/renders/P027_chicharron_crocante_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P027_chicharron_carnudo_crocante/renders/P027_chicharron_crocante_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P027_chicharron_carnudo_crocante/renders/P027_chicharron_crocante_final.mp4 --at 00:XX.X
```
