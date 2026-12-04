# Guía Maestra de Generación en Google Flow — Episodio `P023`: Hamburguesa Gruesa Ultra Jugosa 80/20 (¡Deja de Exprimirla!) 🍔🧀🔥

- **Fecha:** 2026-11-17
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P023_hamburguesa_jugosa/`
- **Duración objetivo:** **`56.00 – 62.00 segundos`** (`12` clips en Flow $\rightarrow$ `1080×1920` a `30 fps` · cero música de fondo)
- **Perfil Vocal:**
  - **Don Medallón (Protagonista + Narrador VO):** Voz masculina latina ágil, expresiva, pícara y carismática (`energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice`, estilo `P017`/`P019`/`P022`).
  - **Don Cheddar (2º Personaje):** Voz masculina más grave, teatral, presumida y burlona (`distinctive deep smug theatrical Latin American Spanish male voice`) para contraste inmediato con Don Medallón.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 6 --stats` (`pale_pop` en `S01–S05` para mantener limpio el desastre gris reseco y la carne cruda 80/20 sin amarillear, y `golden_pop` desde la costra Maillard oscura + cheddar naranja fundido + pan brioche dorado en `S06–S12`).

---

## 1. Biblia del Episodio, Ciencia Real y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real de la hamburguesa (100 % distinto al bistec `P021`):**
   - **El error real (`S01`):** Usar carne muy magra o amasarla con huevo y pan rallado (volviéndola albóndiga cauchosa), salarla por dentro, no hacerle el hoyuelo central para que no se infle en pelota, y **aplastarla con la espátula en la plancha** exprimiéndole todo el jugo.
   - **Los 4 secretos reales paso a paso (cero gags reciclados):**
     1. **Carne molida 80/20** (20 % grasa real) formada suavemente **sin amasar** y **cero huevo/pan rallado**.
     2. **Salar solo por fuera** justo antes de tocar la plancha (la sal por dentro disuelve proteínas y la vuelve cauchosa como salchicha).
     3. **El truco del hoyuelo con el pulgar** en el centro del medallón crudo para que al encogerse quede completamente plano y no como pelota abombada.
     4. **Plancha de hierro bien caliente + PROHIBIDO aplastarla después de sellar** + **baño de vapor bajo tapa (`30 s` con gotitas de agua)** para fundir el queso cheddar como manto brillante + **pan brioche tostado en mantequilla**.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Medallón"**
   - Un **medallón grueso, gordito y redondo de carne molida fresca 80/20** (textura granulada de carne molida roja rubí con vetas y puntitos blancos naturales de grasa — muy distinto al bistec plano de `P021`), con **ojos gigantes color miel-avellana con *catchlights* brillantes**, **cejas gruesas súper expresivas**, boca grande elástica con dientes superiores y lengua, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Inflado en cúpula como **pelota gris pálida reseca**, aplastado hacia abajo por una espátula metálica mientras se le escapa el jugo.
     - **Estado B (`S02`, `S04`):** Medallón grueso crudo fresco 80/20 rojo rubí con grasa blanca marmoleada (y en `S04` con un simpático hoyuelo redondo en la parte superior).
     - **Estado C (`S06`, `S07`, `S09`, `S11`, `S12`):** Costra **Maillard café oscura caramelizada y crujiente**, brillando jugosa por fuera (y desde `S09` coronado con manto derretido de cheddar naranja brillante sobre sus hombros/cabeza).
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Don Cheddar"**
   - Una **lámina gruesa y satinada de queso cheddar naranja-ámbar intenso**, con postura presumida y teatral, ojos grandes expresivos con *catchlights*, cejas gruesas color naranja oscuro, sonrisa burlona, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35`:**
   - **~35 % Protagonista sufriendo/viviendo la acción:** `S01` (exprimido por la espátula en la plancha), `S04` (pulgar haciéndole el hoyuelo en el centro + lluvia de sal por fuera), `S06` (Estado C sellándose con costra Maillard), `S11` (Estado C en `3/4` lanzando pregunta debate).
   - **~30 % *Food Porn* puro sin personaje (Voz en Off):** `S03` (formando suavemente el medallón 80/20 sin amasar), `S05` (sellado en plancha caliente sin aplastar + volteo limpio), `S08` (destapando el vapor + cheddar fundido + pan brioche dorado en mantequilla), `S10` (Clímax ASMR: cuchillo partiendo en dos la hamburguesa armada revelando el río de jugo).
   - **~35 % Dúo/duelo con 2º Personaje:** `S02` (Don Medallón + Don Cheddar rechazando huevo y pan rallado), `S07` (Don Cheddar saltando al vapor bajo tapa sobre Don Medallón), `S09` (Don Medallón con capa de cheddar fundido junto a la hamburguesa armada), `S12` (Twist final de sabotaje "para el video").
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` hereda `ANCHOR_01` para congelar exactamente la misma cocina, luz y albahaca/hierbas.
   - `S03`, `S05`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y llevan comida 100 % inanimada sin caras.
   - **DESDE `S07` EN ADELANTE (Estado C Maillard), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** `S07` encadena **`Frame S06` + `CHARACTER_ANCHOR_2`**, `S09` encadena **`Frame S08` + `Frame S06`**, `S11` encadena **`Frame S10` + `Frame S09`**, y `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`**.
6. **Checklist de Storyboard (`N/N` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `4` anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01`, `ANCHOR_02`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes; cero caras en carnes secundarias o hamburguesas armadas; cero textos en tapas, botes o tablas.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; en `S11` y `S12` dejar `25 %` de aire superior para la entrada de las manos humanas en `S12`.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Don Medallón" (Estado B Base — Carne Molida 80/20 Fresca)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit modern rustic kitchen counter background, character filling 56-60% of the vertical frame height. A single plump, thick, round anthropomorphic raw 80/20 ground beef burger patty standing upright on edge (distinct coarse ground-beef texture with deep ruby-red lean beef and creamy white fat speckles, completely clean and uncooked), Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy honey-hazel eyes with bright circular catchlights, thick expressive dark eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue, short beef-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera with vivid Pixar personality, warm natural morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Cheddar" (Lámina de Queso Cheddar Presumido)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar exactamente la misma cocina e iluminación)*
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background, character filling 50-55% of the vertical frame height. A single thick, glossy, vibrant orange-amber square slice/slab of aged cheddar cheese standing upright (smooth satin dairy surface, crisp square corners, slightly pliable), Pixar-style 3D photorealistic rendering. Big expressive warm amber-brown eyes with bright circular catchlights, thick expressive deep-orange eyebrows, cheeky smug confident grin, short cheddar-toned arms ending strictly in 4 fingers per hand with one hand on hip, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Madera Gruesa Limpia
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic kitchen workstation. A thick, completely plain smooth warm walnut and oak butcher block cutting board (no engraved text, no logos, no grooves) resting on a dark honed stone counter in the lower foreground. Soft golden morning window light coming from the back-left with softly blurred green potted herbs and warm brick/tile kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Cocción — Plancha / Sartén Pesada de Hierro Fundido sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a heavy matte-black seasoned cast-iron flat griddle skillet resting on a modern gas stove burner with a low-medium blue gas flame ring underneath. The flat cast-iron cooking surface is clean, empty, and faintly glistening with heat. Keep the exact same sunlit warm kitchen background, window light from back-left, blurred green herbs, and warm brick backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty griddle, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`~56–60 s` · `12` clips en Flow)

| Plano | Tipo Visual (`35/30/35`) | Clip Flow | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor latino expresivo) |
|---|---|---|---|---|---|
| **`S01`** | Físico · Hook Desastre | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"¡PARA YA! ¡Me estás EXPRIMIENDO todo el jugo con esa espátula! ¡Parezco pelota de goma!"* |
| **`S02`** | Dúo · Cero Albóndiga | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"¿Huevo y pan rallado? ¡Soy hamburguesa, no albóndiga! ¡Y la carne va ochenta veinte!"* |
| **`S03`** | **Food Porn VO #1** | `5 s` | `Start = S03` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | *"Carne molida ochenta veinte, sin amasar duro y jamás le pongas sal por dentro."* |
| **`S04`** | Físico · Truco del Hoyuelo | `5 s` | `Start = S04` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | *"Ojo al truco: un hoyuelo en el centro para no inflarme, y sal solo por fuera."* |
| **`S05`** | **Food Porn VO #2** | `5 s` | `Start = S05` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | *"Plancha bien caliente, sella tres minutos sin tocar... ¡y prohibido aplastarme después!"* |
| **`S06`** | Físico · Estado C Maillard | `5 s` | `Start = S06` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"¡Mira esa costra caramelizada! Así todo el jugo se queda atrapado aquí adentro."* |
| **`S07`** | Dúo · Cheddar al Vapor | `5 s` | `Start = S07` · `End = VACÍO` | `Frame S06` + `CHARACTER_ANCHOR_2` *(L17!)* | *"¡Mi turno, rey! Unas gotitas de agua y tapa treinta segundos para fundirme perfecto."* |
| **`S08`** | **Food Porn VO #3** | `4 s` | `Start = S08` · `End = VACÍO` | `Frame S07` *(SIN personaje)* | *"Vapor mágico, cheddar fundido como manto y pan brioche bien tostado en mantequilla."* |
| **`S09`** | Dúo · Estado C Monumental | `5 s` | `Start = S09` · `End = VACÍO` | `Frame S08` + `Frame S06` *(L17!)* | *"¡Qué belleza de altura! Cero pelota gris, esto sí es hamburguesa de verdad."* |
| **`S10`** | **Clímax ASMR (`0.6s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | `Frame S08` + `ANCHOR_01` *(SIN personaje)* | *(0.0–0.6s ASMR cuchillo + jugo)* *"Escucha ese pan... y mira cómo corre el jugo sin apretarla."* |
| **`S11`** | Físico · Estado C `3/4` + Debate | `5 s` | `Start = S11` · `End = VACÍO` | `Frame S10` + `Frame S09` *(L17!)* | *"Dígame la verdad ahora: ¿hamburguesa gruesa jugosa o smash delgadita crujiente?"* |
| **`S12`** | Twist · Aplastar "Para el Video" | `5 s` | `Start = S12` · `End = VACÍO` | `Frame S11` + `CHARACTER_ANCHOR_2` | *"¡Epa, quietas esas manos! ¡NO LA APLASTES PARA EL VIDEO! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`[IMG]` y `[VID]`)

---

### `S01` — Hook de Desastre: Medallón Inflado Gris Exprimido por la Espátula
*Duración clip en Flow:* **`5 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16 dramatic macro shot inside the black cast-iron skillet from ANCHOR_02 on the stove. In the center, Don Medallón (keeping the exact eyes and face from CHARACTER_ANCHOR, now in State A: puffed up into a bloated, dull pale-gray, dry, overcooked rubber-ball dome shape with zero brown sear) is being forcefully pressed straight down from above by a heavy stainless-steel turner spatula, squeezing a steaming puddle of gray meat juices violently out onto the hot iron around his feet. Don Medallón has huge teary panicked eyes, eyebrows shot high in agony, mouth stretched wide screaming, and both beef arms pushing desperately upward against the pressing spatula blade. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), NO faces on background items, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro 9:16, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same bloated dull gray Don Medallón character being crushed downward by the stainless-steel spatula inside the steaming skillet from S01. Move the camera dramatically closer into an intense tight extreme close-up focused squarely on Don Medallón's panicked screaming face squished slightly under the spatula edge: huge wide-open mouth mid-shout showing teeth and tongue, teary eyes wide in sheer terror, steam and gray juice droplets around his cheeks, 2 beef arms pushing upward in the immediate foreground (strictly 2 arms, 4 fingers each). Photorealistic, no text.
  ```

- **`[VID S01]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Medallón's squished screaming face under the spatula and zooming out rapidly with subtle camera shake from 0.0s to 0.8s to reveal the full bloated gray patty losing its juices onto the hot skillet. Anchor lock: Don Medallón stays bloated, dull pale-gray, and dry-looking (NO Maillard sear). Action: IMMEDIATELY at 0.0s Don Medallón screams at full blast pushing desperately against the heavy metal spatula pressing down on him as gray juices hiss out onto the pan. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic young adult Latin American Spanish male voice screaming in comedic agony with tight lip-sync: "¡PARA YA! ¡Me estás EXPRIMIENDO todo el jugo con esa espátula! ¡Parezco pelota de goma!" Audio: explosive panicked shout from frame 0 + loud watery steam hiss ("TSSSHHH") as juice escapes, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` — Dúo Diagnóstico: ¡No Soy Albóndiga! (Don Medallón + Don Cheddar)
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S02]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium close-up on the clean walnut and oak cutting board from ANCHOR_01. On the left filling 45% of frame, Don Medallón (CHARACTER_ANCHOR, healthy uncooked ruby-red 80/20 ground beef patty) stands indignantly pushing away a cracked raw egg and a small ceramic bowl of dry breadcrumbs sitting near the left edge. On the right filling 42% of frame, Don Cheddar (CHARACTER_ANCHOR_2, bright orange cheddar slice) stands with arms crossed and one eyebrow raised in smug disbelief. Warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, NO faces on egg, photorealistic, no text.
  ```

- **`[VID S02]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S02` aprobada · `End` = VACÍO):**
  ```text
  Camera: lively slight handheld push-in toward Don Medallón and Don Cheddar on the wooden cutting board. Anchor lock: both characters keep their exact clean uncooked forms and positions on left and right, zero faces on the egg. Action: Don Medallón dramatically shoves the raw egg and breadcrumb bowl aside with intense comedic outrage while flexing proudly; Don Cheddar shakes his head smugly in agreement. Voice starts at 0.15s: energetic charismatic young adult Latin American Spanish male voice (Don Medallón) with crisp lip-sync: "¿Huevo y pan rallado? ¡Soy hamburguesa, no albóndiga! ¡Y la carne va ochenta veinte!" Audio: subtle ceramic bowl slide across wood and crisp kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` — Food Porn VO #1: Carne 80/20 Formada Suavemente (Cero Sal por Dentro)
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras *(Voz en Off — SIN personaje)*

- **📎 Paso 1 — `[IMG S03]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, extreme commercial food photography close-up on the walnut cutting board from ANCHOR_01. Two human chef hands gently cup and shape a thick, plump round patty of fresh coarse-ground 80/20 beef with clearly visible ruby-red muscle and creamy white fat marbling (completely inanimate raw meat, strictly NO face, NO eyes, NO arms, NO legs), keeping it loosely packed and airy without overworking or kneading. Beside it on the board sits a pinch bowl of flaky sea salt pushed slightly back untouched. Warm sunlit kitchen lighting, 85mm f/2.8 macro lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S03]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S03` aprobada · `End` = VACÍO):**
  ```text
  Camera: smooth luxurious macro close-up tracking the chef's hands gently shaping the thick 80/20 ground beef patty without squeezing or kneading it hard, highlighting the rich marbled fat flecks. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Carne molida ochenta veinte, sin amasar duro y jamás le pongas sal por dentro." Audio: soft tactile raw beef shaping sound and quiet sunlit kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` — Físico: El Truco del Hoyuelo con el Pulgar + Sal por Fuera
*Duración clip en Flow:* **`5 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S04]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, charming comedic medium close-up on the walnut cutting board from ANCHOR_01. Don Medallón (CHARACTER_ANCHOR, healthy raw ruby-red 80/20 ground beef patty, keeping his exact expressive face and catchlights) stands upright facing camera while a human thumb from above presses a neat, shallow round thumbprint dimple right into the top-center crest of his meaty head/forehead (above his eyebrows, keeping face completely clear), while coarse flaky sea salt crystals shower lightly over his outer surface. Don Medallón has wide comical ticklish-relieved eyes and a big cheeky grin pointing upward at the dimple. Warm sunlit morning light, strictly 2 arms (4 fingers), 2 legs (3 toes), 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S04]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S04` aprobada · `End` = VACÍO):**
  ```text
  Camera: crisp slight punch-in framing Don Medallón as the human thumb gently presses the shallow dimple into his top center and coarse salt rains lightly onto his outer surface. Anchor lock: Don Medallón stays raw 80/20 marbled beef with the neat dimple on top. Action: Don Medallón giggles slightly at the thumb press, points proudly up at his dimple, and shakes happily as flaky salt sprinkles on his shoulders. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, smart conspiratorial tip tone: "Ojo al truco: un hoyuelo en el centro para no inflarme, y sal solo por fuera." Audio: soft tactile meat dimple press and crisp salt crystal sprinkle ("SHHHK-PAT"), NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` — Food Porn VO #2: Sellado Maillard en Plancha Caliente (Prohibido Aplastar)
*Duración clip en Flow:* **`5 s`** | *Guion:* 12 palabras *(Voz en Off — SIN personaje)*

- **📎 Paso 1 — `[IMG S05]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, dramatic high-contrast commercial macro food photography inside the heavy matte-black cast-iron skillet from ANCHOR_02 over an active blue gas flame. A thick, flat, inanimate 80/20 burger patty (strictly NO face, NO eyes, NO limbs) with a deep mahogany-brown caramelized Maillard crust and crisp edges sizzles vigorously in golden rendered beef fat with wisps of savory smoke rising. Hovering cleanly in the upper-right is a stainless-steel spatula sliding gently underneath just to flip it cleanly once — NOT pressing down. 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S05]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S05` aprobada · `End` = VACÍO):**
  ```text
  Camera: punchy dynamic culinary B-roll macro tracking the thick burger patty sizzling furiously on the cast-iron skillet, then the stainless-steel spatula sliding cleanly under to flip it over revealing a dark caramelized Maillard crust without ever pressing down on top. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Plancha bien caliente, sella tres minutos sin tocar... ¡y prohibido aplastarme después!" Audio: loud glorious high-heat burger sear sizzle ("TSSZZZZZZ") and crisp metallic spatula flip, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` — Físico: Don Medallón Transformado en `Estado C` (Costra Maillard Jugosa)
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S06]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, glorious hero medium close-up inside the sizzling cast-iron skillet from ANCHOR_02. Don Medallón (keeping the exact facial identity, huge glossy honey-hazel eyes with catchlights, and thick eyebrows from CHARACTER_ANCHOR, now fully transformed into State C: deep mahogany-brown caramelized crispy Maillard seared crust speckled with cracked black pepper and glistening natural beef juices — completely flat and plump, zero gray rubber look) stands proudly in the center of the sizzling skillet, flexing one arm and patting his chest with a beaming triumphant grin as savory sear bubbles dance around his feet. Strictly 2 arms (4 fingers), 2 legs (3 toes), NO faces on other items. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S06]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S06` aprobada · `End` = VACÍO):**
  ```text
  Camera: smooth heroic push-in admiring Don Medallón's newly seared dark Maillard crust inside the sizzling skillet. Anchor lock: Don Medallón keeps his deep mahogany caramelized crust and glossy juiciness (zero reversion to raw red or gray). Action: Don Medallón taps his crispy seared chest proudly with huge ecstatic eyes and radiates savory steam. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, pure ecstatic pride: "¡Mira esa costra caramelizada! Así todo el jugo se queda atrapado aquí adentro." Audio: rich continuous juicy skillet sear sizzle and joyful chest pat, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` — Dúo: El Baño de Vapor con Don Cheddar (`Transición Crítica L17`)
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras
> ⚠️ **Regla L17 CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Adjuntar **`Frame S06` + `CHARACTER_ANCHOR_2`**.

- **📎 Paso 1 — `[IMG S07]` (Nano Banana Pro 9:16, adjuntar `Frame S06` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, energetic comedic two-shot inside the sizzling cast-iron skillet from Frame S06. Standing firmly in the skillet center, Don Medallón (strictly keeping his dark mahogany caramelized Maillard crust and face from Frame S06) smiles excitedly upward as Don Cheddar (CHARACTER_ANCHOR_2, bright orange cheddar slice) perches playfully right on top/beside his upper edge with arms spread in theatrical glory, beginning to soften slightly at his bottom corners from the heat. From the upper-left, a chef's hand drips a few drops of water onto the hot skillet rim creating a burst of white steam while lowering a clear glass dome lid from above. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, NO text. 85mm f/2.0 lens, photorealistic.
  ```

- **`[VID S07]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S07` aprobada · `End` = VACÍO):**
  ```text
  Camera: snappy lively close-up as white steam bursts up from the water drops on the hot iron and the clear glass dome lid lowers toward Don Cheddar and Don Medallón. Anchor lock: Don Medallón keeps his dark seared Maillard crust from Frame S06 without reverting to raw. Action: Don Cheddar strikes a theatrical diva pose perched proudly on Don Medallón as steam swirls up around them and the lid starts covering the pan. Voice starts at 0.15s: distinctive deep, smug, theatrical Latin American Spanish male voice (Don Cheddar) with tight lip-sync: "¡Mi turno, rey! Unas gotitas de agua y tapa treinta segundos para fundirme perfecto." Audio: bright water-drop steam sizzle burst ("PSSSHHH") on hot iron and soft glass lid clink, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` — Food Porn VO #3: Cheddar Fundido como Manto + Pan Brioche Tostado
*Duración clip en Flow:* **`4 s`** | *Guion:* 12 palabras *(Voz en Off — SIN personaje)*

- **📎 Paso 1 — `[IMG S08]` (Nano Banana Pro 9:16, adjuntar `Frame S07` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing commercial macro food photography inside the cast-iron skillet from Frame S07 as a hand lifts the clear glass lid releasing a dramatic swirl of fragrant steam (strictly inanimate food, NO faces, NO eyes, NO limbs anywhere). Below sits a thick, dark Maillard-crusted 80/20 burger patty blanketed completely in a glossy, silky waterfall of bubbling melted bright-orange cheddar cheese draping smoothly down its sides. Right beside it on the skillet edge rests a cut golden brioche burger bun toasting face-down in foaming butter to crisp golden-amber perfection. 85mm f/2.8 macro lens, photorealistic, no text.
  ```

- **`[VID S08]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S08` aprobada · `End` = VACÍO):**
  ```text
  Camera: luxurious smooth culinary B-roll tracking the lid lifting to reveal wispy steam and the velvety melted orange cheddar cascading over the seared burger patty, gliding slightly toward the golden butter-toasted brioche bun beside it. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Vapor mágico, cheddar fundido como manto y pan brioche bien tostado en mantequilla." Audio: rich steam release whoosh, bubbling melted cheese simmer, and crisp toasted brioche crunch, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` — Estado C Glorioso: Don Medallón con Corona de Cheddar Junto a la Burger Armada
*Duración clip en Flow:* **`5 s`** | *Guion:* 12 palabras
> ⚠️ **Regla L17 CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Adjuntar **`Frame S08` + `Frame S06`**.

- **📎 Paso 1 — `[IMG S09]` (Nano Banana Pro 9:16, adjuntar `Frame S08` + `Frame S06`):**
  ```text
  Vertical 9:16, bright joyful medium shot on the walnut cutting board from ANCHOR_01. On the left sits a monumental, freshly assembled gourmet burger (completely inanimate food, NO face on the burger): golden toasted brioche buns, crisp green lettuce, juicy red tomato slice, pickles, and the thick dark Maillard patty blanketed in melted orange cheddar from Frame S08. Standing proudly on the right facing 3/4 toward camera, Don Medallón (strictly keeping his dark seared Maillard crust and expressive face from Frame S06, now wearing a glorious glossy melted orange cheddar cape/blanket draped neatly across the top of his head and shoulders like a royal cape without covering his eyes) beams ecstatically flexing both arms. Strictly 2 arms (4 fingers), 2 legs (3 toes), 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S09]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S09` aprobada · `End` = VACÍO):**
  ```text
  Camera: proud hero punch-in framing Don Medallón wearing his melted cheddar cape next to the towering gourmet burger on the walnut board. Anchor lock: Don Medallón keeps his dark Maillard crust and melted orange cheddar cape (NO reversion to raw meat); assembled burger on left has NO faces. Action: Don Medallón sweeps one arm proudly toward the towering burger and beams ecstatically at the camera. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, beaming pride: "¡Qué belleza de altura! Cero pelota gris, esto sí es hamburguesa de verdad." Audio: warm sunlit kitchen ambience and subtle crispy bun presence, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` — Clímax ASMR (`0.6 s` Silencio): El Corte a la Mitad Revelando el Río de Jugo
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras + `0.6 s` ASMR puro al inicio

- **📎 Paso 1 — `[IMG S10]` (Nano Banana Pro 9:16, adjuntar `Frame S08` + `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, ultra high-detail commercial food photography macro shot on the walnut cutting board from ANCHOR_01 (strictly inanimate food, NO faces, NO eyes, NO limbs anywhere). A serrated chef's bread knife has just sliced cleanly right down the middle of the towering toasted-brioche cheddar burger from Frame S08, gently tilting the two halves open toward camera to reveal a gorgeous edge-to-edge thick medium-juicy beef patty glistening with abundant natural meat juices pooling delicately onto the wood board, melted bright-orange cheddar oozing over the edges, crisp lettuce, and ripe tomato. Warm golden rim light, 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S10]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S10` aprobada · `End` = VACÍO):**
  ```text
  Camera: luxurious slow-motion macro close-up tracking the serrated knife finishing its crisp cut through the toasted brioche bun and pulling the two halves gently apart to reveal the glistening juicy center and oozing melted cheddar. Action: from 0.0s to 0.6s the knife crunches through the golden brioche crust and juicy meat juices glisten onto the board in COMPLETE vocal silence. At 0.6s the proud narrator voice enters smoothly. Voice starts at 0.6s: consistent energetic charismatic young adult Latin American Spanish male voice: "Escucha ese pan... y mira cómo corre el jugo sin apretarla." Audio: 0.0s to 0.6s pure crisp ASMR toasted brioche crunch ("KRRRK-CRUNCH") and rich juicy sizzle/drip, then clear voice at 0.6s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` — Estado C Triunfante (`3/4`) + Pregunta Polarizante de Debate
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras
> ⚠️ **Regla L17:** Adjuntar **`Frame S10` + `Frame S09`** (PROHIBIDO `CHARACTER_ANCHOR` crudo).

- **📎 Paso 1 — `[IMG S11]` (Nano Banana Pro 9:16, adjuntar `Frame S10` + `Frame S09`):**
  ```text
  Vertical 9:16, bright lively medium close-up on the walnut cutting board from Frame S10 beside the freshly halved ultra-juicy cheeseburger platter (inanimate halved burger on left, NO faces on halves). Standing proudly on the right in 3/4 view facing camera (preserve 25-30% empty headroom at top), Don Medallón (strictly State C from Frame S09: dark seared Maillard crust, melted orange cheddar cape draped across his top/shoulders, radiant catchlights in huge expressive eyes) leans slightly forward with one eyebrow raised mischievously and one finger pointing teasingly at the camera. Warm golden morning light, 85mm f/2.0 lens, strictly 2 arms (4 fingers), 2 legs (3 toes), photorealistic, no text.
  ```

- **`[VID S11]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S11` aprobada · `End` = VACÍO):**
  ```text
  Camera: crisp punch-in toward Don Medallón in 3/4 view beside the juicy halved cheeseburger. Anchor lock: Don Medallón keeps his dark Maillard crust and melted orange cheddar cape from Frame S09 without reverting to raw. Action: Don Medallón gestures toward the juicy burger halves and raises a challenging eyebrow directly at the viewer. Voice starts at 0.15s: proud, witty, provocative Latin American Spanish male voice (Don Medallón): "Dígame la verdad ahora: ¿hamburguesa gruesa jugosa o smash delgadita crujiente?" Audio: quiet warm kitchen ambience and faint juicy sizzle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` — Twist Final (Sabotaje Humano "Para el Video") + Corte en Bucle
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras

- **📎 Paso 1 — `[IMG S12]` (Nano Banana Pro 9:16, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, dramatic comedic beauty shot on the walnut cutting board from Frame S11 (preserve 25% empty headroom at top). Beside the juicy halved cheeseburger on the left, Don Medallón (State C Maillard crust + melted cheddar cape from Frame S11) and Don Cheddar (CHARACTER_ANCHOR_2, bright orange cheddar slice standing beside him on the right) both snap their heads upward in sheer cartoon horror, jaws dropped wide open and hands clutching their cheeks. Descending menacingly from the top-left edge right above the juicy burger is a pair of human hands poised flat downward ready to crush and squeeze the burger hard onto the board "for a social media squeeze shot." Warm kitchen lighting, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, photorealistic, no text.
  ```

- **`[VID S12]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S12` aprobada · `End` = VACÍO):**
  ```text
  Camera: sudden dramatic handheld whip-tilt upward toward the descending crushing hands and back down to Don Medallón and Don Cheddar screaming in pure comedic betrayal. Anchor lock: Don Medallón keeps his State C Maillard crust and cheddar cape; both characters stay expressive on the right. Action: the human hands press downward slightly toward the burger top as both characters recoil waving their arms frantically and yelling at maximum volume until the very last frame (ending abruptly mid-scream for seamless loop back into S01). Voice starts at 0.15s: panicked, outraged Latin American Spanish male voice (Don Medallón) screaming: "¡Epa, quietas esas manos! ¡NO LA APLASTES PARA EL VIDEO! ¡NOOO!" Audio: ominous downward hand whoosh and explosive final comedic scream with zero silence at the end, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje (`personajes-cocina-3d`)

Una vez aprobadas `100 %` de las fotos (`4` anclas + `13` planos) y descargados los clips `S01..S12.mp4` en `projects/P023_hamburguesa_jugosa/assets_flow/`:

```bash
# 1. Respaldo en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P023_hamburguesa_jugosa

# 2. Etalonaje inteligente: pale_pop en S01-S05 (desastre gris + crudo 80/20) y golden_pop desde S06 (Maillard + cheddar + brioche)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P023_hamburguesa_jugosa --preset inteligente --golden-from 6 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P023_hamburguesa_jugosa

# 4. Ajustar SHOTS y CAPTIONS en assemble.py -> generar -> check -> render
python3 projects/P023_hamburguesa_jugosa/assemble.py
npx hyperframes check projects/P023_hamburguesa_jugosa
npx hyperframes render projects/P023_hamburguesa_jugosa --quality delivery --output projects/P023_hamburguesa_jugosa/renders/P023_hamburguesa_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (S01 + clímax S10)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P023_hamburguesa_jugosa/renders/P023_hamburguesa_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P023_hamburguesa_jugosa/renders/P023_hamburguesa_final.mp4 --at 00:XX.X
```
