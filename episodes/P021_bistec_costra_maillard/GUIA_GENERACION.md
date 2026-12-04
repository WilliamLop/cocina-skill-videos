# Guía Maestra de Generación en Google Flow — Episodio `P021`: Corte / Bistec Jugoso con Costra Maillard (¡Deja de Hervir tu Carne!) 🥩🔥

- **Fecha:** 2026-11-14
- **Skill / Formato:** **Personajes Cocina 3D · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–6 s** con `Frames`, borrador `720p` -> edición conversacional si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P021_bistec_costra_maillard/`
- **Duración objetivo:** **`56.00 – 64.00 segundos`** (`11` clips en Flow -> `13` cortes en línea de tiempo con *jump-cuts* `S05a/S05b/S05c` · `1080×1920` a `30 fps` · cero música de fondo)
- **Perfil Vocal:**
  - **Don Corte (Protagonista + Narrador VO):** Voz masculina latina ágil, carismática y directa de chef (`energetic, charismatic young adult Latin American Spanish male voice`, estilo `P017`/`P019`/`P020`).
  - **Doña Mantequilla (2º Personaje):** Voz femenina pícara, coqueta y segura (`playful, warm sassy Latin American Spanish female voice`) para contraste inmediato en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 6 --stats` (`pale_pop` en `S01–S05` para no amarillear el desastre gris/crudo, y `golden_pop` cálido desde el sellado Maillard y *butter basting* en `S06–S11`).

---

## 1. Biblia del Episodio y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y ciencia real de la carne roja:**
   - **El error real (`S01`):** Amontonar la carne fría en una sartén tibia y pincharla con tenedor. La temperatura cae, la carne suelta agua y se **hierve en un charco gris pálido** sin costra ni sabor.
   - **La física real (cero gags reciclados):** Nada de toallitas ni "calcetines" ni agua con sal. Aquí la ciencia es: **1)** temperatura ambiente + sal gruesa justo antes de la sartén (o con antelación), **2)** sartén de hierro fundido humeante + espacio libre entre piezas + **pinzas (jamás tenedor)**, **3)** reacción Maillard real (`> 180 °C`), **4)** ***butter basting*** (baño de mantequilla espumosa con ajo aplastado y romero), **5)** reposo y **corte a contrapelo** perpendicular a las fibras.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Corte"**
   - Un corte grueso de ribeye/churrasco antropomórfico con marmoleo blanco natural, borde dorado de grasa lateral, ojos grandes color avellana brillante con *catchlights*, cejas gruesas expresivas, boca viva con dientes blancos superiores, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - Evolución física: **Estado A** (`S01`: pálido, grisáceo, flácido y empapado en caldo turbio) $\rightarrow$ **Estado B** (`S02–S03`: rojo rubí crudo firme con marmoleo limpio) $\rightarrow$ **Estado C** (`S06–S11`: costra Maillard café caoba caramelizada, brillante con mantequilla y hierbas).
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Doña Mantequilla"**
   - Un bloque robusto y coqueto de mantequilla dorada cremosa, con brillo satinado cálido, ojos expresivos con pestañas definidas, sonrisa pícara, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35`:**
   - **~35 % Protagonista en acción:** `S01` (ahogado en caldo gris), `S03` (saltando/temblando ante el humo de la sartén de hierro), `S06` (sellándose con costra Maillard y rugiendo de placer térmico), `S10` (Estado C reposando triunfante y jugoso).
   - **~30 % *Food Porn* puro sin personaje (Voz en Off + *Jump-Cuts*):** `S04` (lluvia macro de sal gruesa y pimienta recién molida sobre carne cruda + gota de aceite), `S05` (clip rico dividido en *jump-cuts* `S05a/S05b/S05c`: ajo aplastado con cuchillo + ramita de romero + sartén de hierro echando humo), `S09` (Clímax ASMR: cuchillo afilado rebanando a contrapelo revelando interior rosado jugoso).
   - **~35 % Duelo/diálogo con 2º Personaje:** `S02` (diagnóstico en tabla con Doña Mantequilla), `S07` (el *butter basting* épico con Doña Mantequilla espumando con ajo y romero), `S08` (debate del término medio en rejilla de reposo), `S11` (Twist final Arquetipo 3: sabotaje humano con tenedor/kétchup).
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` hereda `ANCHOR_01` para congelar exactamente la misma cocina y luz.
   - `S04`, `S05` y `S09` (planos *Food Porn*) **NO adjuntan `CHARACTER_ANCHOR`**, solo estación/frame previo y comida inanimada sin caras.
   - **DESDE `S07` EN ADELANTE (Estado C caramelizado), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** encadenar siempre **`Frame S06`** / **`Frame S08`** / **`Frame S09`** / **`Frame S10`** para que la costra Maillard no revierta a carne cruda roja.
6. **Checklist de Storyboard (`N/N` fotos aprobadas ANTES de animar `1` solo video en `Omni 1.2 Flash`):**
   - [ ] `4` anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01`, `ANCHOR_02`) + `12` fotos (`S01`, `S01_END`, `S02`..`S11`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos; cero caras en trozos de carne secundarios.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; en `S11` dejar aire para la mano humana entrando desde arriba/lado.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Don Corte" (Estado B Base — Crudo Marmoleado)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit rustic kitchen counter background, character filling 55-60% of the vertical frame height. A single chunky anthropomorphic thick-cut beef ribeye steak (deep ruby-red raw beef texture with rich creamy white marbling and natural fat cap, completely clean and uncooked), Pixar-style 3D photorealistic rendering. Huge expressive glossy dark hazel eyes with bright circular catchlights, thick expressive dark eyebrows, lively confident mouth with neat white upper teeth and pink tongue, short beef-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm natural morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Doña Mantequilla"
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background, character filling 50-55% of the vertical frame height. A single anthropomorphic glossy rectangular stick-chunk of rich golden cultured butter (creamy pale-gold satin texture, slightly soft sheen on edges), Pixar-style 3D photorealistic rendering. Big expressive warm amber-brown eyes with subtle feminine eyelashes and playful arched eyebrows, sassy confident smile, short butter-toned arms ending strictly in 4 fingers per hand with one hand on hip, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla Gruesa de Carnicero Limpia
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic kitchen workstation. A thick, completely plain smooth end-grain walnut and oak butcher block cutting board (no engraved text, no logos, no juice grooves) resting on a dark slate counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred fresh potted rosemary and warm brick/tile kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Cocción — Sartén de Hierro Fundido sobre Estufa de Gas
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a heavy matte-black seasoned cast-iron skillet resting on a modern gas stove burner with an active blue flame ring underneath. The interior cooking surface of the cast-iron skillet is completely clean, empty, and faintly glistening with heat. Keep the exact same sunlit warm kitchen background, window light from back-left, blurred rosemary plant, and backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty skillet, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`~56–62 s` · `11` clips en Flow -> `13` cortes)

| Plano | Tipo Visual (`35/30/35`) | Clip Flow | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor cotidiano) |
|---|---|---|---|---|---|
| **`S01`** | Físico · Hook Desastre | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"¡SÁCAME DE AQUÍ! ¡Me estás HIRVIENDO en agua gris! ¡Parezco carne de hospital!"* |
| **`S02`** | Dúo · Diagnóstico | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"¡Con razón quedas chicloso, mi rey! Sartén fría y carne amontonada es sopa triste."* |
| **`S03`** | Físico · Temp. Ambiente | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | *"Media hora afuera de la nevera y jamás me pinches con tenedor, ¡usa pinzas!"* |
| **`S04`** | **Food Porn VO** | `4 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | *"Sal gruesa sin miedo, pimienta recién molida y solo un hilo de aceite neutro."* |
| **`S05`** | **Food Porn VO (`S05a/b/c`)** | `5 s` | `Start = S05` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | *"Hierro echando humo, diente de ajo aplastado y romero fresco esperando el golpe."* |
| **`S06`** | Físico · Sellado Maillard | `5 s` | `Start = S06` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"¡AHÍ ESTÁ! Ciento noventa grados, sin moverme dos minutos... ¡siente esa costra!"* |
| **`S07`** | Dúo · *Butter Basting* | `6 s` | `Start = S07` · `End = VACÍO` | `Frame S06` + `CHARACTER_ANCHOR_2` *(L17!)* | *"¡Ahora entro yo, papi! Baño de mantequilla espumosa con ajo y romero sin parar."* |
| **`S08`** | Dúo · Reposo en Rejilla | `5 s` | `Start = S08` · `End = VACÍO` | `Frame S07` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"Cinco minutos quietecito en tabla antes de cortar, o pierdes todo el jugo."* |
| **`S09`** | **Clímax ASMR (`0.6s` silencio)** | `5 s` | `Start = S09` · `End = VACÍO` | `Frame S08` *(SIN personaje)* | *(0.0–0.6s ASMR cuchillo + jugo)* *"Escucha esa costra... y se corta SIEMPRE a contrapelo."* |
| **`S10`** | Físico · Estado C + Debate | `5 s` | `Start = S10` · `End = VACÍO` | `Frame S09` + `Frame S08` *(L17!)* | *"¡Mírame ese rosado perfecto! ¿Término medio jugoso o suela bien cocida?"* |
| **`S11`** | Twist · Sabotaje Humano | `5 s` | `Start = S11` · `End = VACÍO` | `Frame S10` + `CHARACTER_ANCHOR_2` | *"¿Qué haces con esa salsa de tomate? ¡NI SE TE OCURRA ECHARME KÉTCHUP! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`[IMG]` y `[VID]`)

---

### `S01` — Hook de Desastre: Carne Gris Hervida en Su Propio Jugo
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16 macro shot inside a pale, weakly warmed skillet on the stove from ANCHOR_02, crowded with dull, unappetizing gray-boiled meat pieces swimming in a shallow puddle of murky gray liquid and white foam (zero brown crust, zero sear). In the center, Don Corte (keeping the exact eyes and face from CHARACTER_ANCHOR, now in State A: pale gray, limp, soggy, boiled-looking raw-gray surface) is half-submerged in the gray puddle with slender beef arms raised in panic, screaming with wide-open mouth and teary eyes. A metal fork stabs near its edge, letting gray steam rise weakly. Strictly 2 arms (4 fingers), 2 legs (3 toes), NO faces on background meat chunks. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro 9:16, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same pale gray boiled Don Corte character trapped in the murky gray puddle inside the skillet from S01. Move the camera noticeably closer into an intense tight macro hero close-up focused directly on Don Corte's panicked screaming face: mouth open wider in an urgent shout, raised panicked eyebrows, droplets of gray cooking liquid on its cheeks, 2 arms flailing desperately in foreground (strictly 2 arms, faceless boiled meat pieces behind). Photorealistic, no text.
  ```

- **`[VID S01]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on Don Corte's panicked screaming face and zooming out smoothly while shaking slightly from 0.0s to 0.8s to reveal the murky gray puddle of boiled meat in the cold skillet. Anchor lock: Don Corte stays pale gray, soggy, and trapped in the boiling liquid without browning. Action: IMMEDIATELY at 0.0s Don Corte starts screaming mid-shout with both arms flailing desperately in the gray liquid. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic, charismatic young adult Latin American Spanish male voice screaming in comedic horror with tight lip-sync: "¡SÁCAME DE AQUÍ! ¡Me estás HIRVIENDO en agua gris! ¡Parezco carne de hospital!" Audio: explosive panicked shout from frame 0 + dull watery simmering bubble foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` — Diagnóstico Cómico: Don Corte y Doña Mantequilla en la Tabla
*Duración clip en Flow:* **`5 s`** | *Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S02]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium close-up on the clean walnut butcher block from ANCHOR_01. On the left filling 45% of frame, Don Corte (CHARACTER_ANCHOR, healthy uncooked ruby-red marbled steak) stands looking sheepish with hands behind back. On the right filling 45% of frame, Doña Mantequilla (CHARACTER_ANCHOR_2, golden butter block) stands firmly with one hand on hip and the other pointing a sassy finger at Don Corte, wearing an amused, teasing grin. Warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S02]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S02` aprobada · `End` = VACÍO):**
  ```text
  Camera: subtle handheld kitchen camera with a gentle push-in toward Doña Mantequilla and Don Corte on the butcher block. Anchor lock: both characters keep their exact positions and clean uncooked forms. Action: Doña Mantequilla wags her butter finger sassily while delivering the culinary roast with comedic flair; Don Corte nods guiltily. Voice starts at 0.15s: playful, warm sassy Latin American Spanish female voice with tight lip-sync speaking: "¡Con razón quedas chicloso, mi rey! Sartén fría y carne amontonada es sopa triste." Audio: quiet kitchen room tone and soft wooden counter presence, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` — Paso 1: Temperatura Ambiente y Regla de las Pinzas
*Duración clip en Flow:* **`5 s`** | *Guion:* 15 palabras

- **📎 Paso 1 — `[IMG S03]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium close-up on the wooden butcher block from ANCHOR_01. Don Corte (CHARACTER_ANCHOR, deep ruby-red marbled steak) stands confidently in 3/4 view near the center-right, holding one arm up in a bold stop gesture while stainless-steel kitchen tongs hover cleanly beside him on the left, and a dangerous metal dinner fork is crossed out visually by Don Corte pushing it away with his other hand. Warm morning light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, strictly 2 arms (4 fingers), 2 legs (3 toes), no text.
  ```

- **`[VID S03]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S03` aprobada · `End` = VACÍO):**
  ```text
  Camera: crisp slight push-in framing Don Corte and the stainless-steel tongs. Anchor lock: Don Corte remains firm and deep ruby-red raw marbled steak. Action: Don Corte dramatically shoves the metal fork out of frame and points proudly at the stainless kitchen tongs with intense conviction. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, sharp instructional cadence: "Media hora afuera de la nevera y jamás me pinches con tenedor, ¡usa pinzas!" Audio: crisp metallic tong clack ("CLACK-CLACK") and quiet room tone, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` — Food Porn VO #1: Lluvia de Sal Gruesa, Pimienta y Aceite
*Duración clip en Flow:* **`4 s`** | *Guion:* 14 palabras *(Voz en Off)*

- **📎 Paso 1 — `[IMG S04]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, extreme macro commercial food photography shot on the wooden butcher block from ANCHOR_01. A thick raw marbled beef ribeye steak (completely inanimate food, strictly NO face, NO eyes, NO arms, NO legs) rests flat on the board. A chef's hand from above generously showers coarse flaky sea salt crystals and freshly cracked black pepper onto the rich ruby-red meat surface, with salt crystals sparkling mid-air. Warm natural backlight (4500K), 85mm f/2.8 macro lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S04]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S04` aprobada · `End` = VACÍO):**
  ```text
  Camera: dynamic slow-motion macro push-in across the raw marbled steak surface as coarse salt and cracked black pepper rain down dramatically, followed by a thin glistening ribbon of neutral cooking oil drizzling over the seasoned meat. Strictly NO character face on the meat. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Sal gruesa sin miedo, pimienta recién molida y solo un hilo de aceite neutro." Audio: crisp rhythmic peppermill crunch, salt crystals pattering on meat, and subtle oil drizzle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` — Food Porn VO #2 (`Jump-Cuts S05a/b/c`): Hierro Humeante, Ajo y Romero
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras *(Voz en Off — se dividirá en 3 jump-cuts en `assemble.py`)*

- **📎 Paso 1 — `[IMG S05]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, dramatic high-contrast culinary close-up inside the seasoned black cast-iron skillet from ANCHOR_02 over an active blue gas flame. Wisps of thin white smoke curl upward from the intensely hot oiled iron surface. Beside the skillet edge on a small board wait two whole peeled garlic cloves crushed flat with a chef's knife and two vibrant fresh rosemary sprigs (inanimate ingredients, strictly NO faces, NO eyes, NO limbs). 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S05]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S05` aprobada · `End` = VACÍO):**
  ```text
  Camera: fast kinetic culinary action shot with 3 distinct crisp beats inside the 5s clip for clean jump-cutting: (0.0-1.7s) tight shot of wisps of smoke rising off the blazing hot cast-iron skillet with shimmering oil; (1.7-3.3s) chef's knife blade firmly crushing a garlic clove on the board; (3.3-5.0s) fresh green rosemary sprigs dropping beside the smoking skillet. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Hierro echando humo, diente de ajo aplastado y romero fresco esperando el golpe." Audio: intense hot iron heat hiss, crisp knife crush thump on garlic, and fragrant herb drop, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` — El Sellado Maillard: Rugido Térmico y Costra Caoba
*Duración clip en Flow:* **`5 s`** | *Guion:* 12 palabras

- **📎 Paso 1 — `[IMG S06]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic tight close-up looking into the blazing hot black cast-iron skillet from ANCHOR_02. Stainless-steel tongs have just flipped Don Corte (keeping the exact face and eyes from CHARACTER_ANCHOR, now transforming into State C: deep mahogany-brown caramelized Maillard seared crust, crispy seared fat edge, zero gray mush) standing/leaning proudly inside the wide open hot skillet with plenty of empty pan space around him so moisture evaporates instantly. Golden oil bubbles dance around his base with fragrant white sear smoke rising. Expressive ecstatic grin with raised triumphant brows, strictly 2 arms (4 fingers), 2 legs (3 toes), no faces on other items. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S06]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S06` aprobada · `End` = VACÍO):**
  ```text
  Camera: punchy close-up shaking slightly with the intense thermal energy of the sear inside the cast-iron skillet. Anchor lock: Don Corte keeps his deep caramelized mahogany Maillard crust and stays surrounded by dry sizzling oil (NO murky water). Action: Don Corte flexes joyfully in the sizzling hot skillet as golden sear bubbles pop vigorously around him and fragrant smoke billows upward. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, ecstatic triumphant tone: "¡AHÍ ESTÁ! Ciento noventa grados, sin moverme dos minutos... ¡siente esa costra!" Audio: loud, glorious, continuous high-heat steak sear sizzle ("TSSZZZZZZZZZ") with crisp oil pops, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` — El Baño de Mantequilla Espumosa (*Butter Basting*) con Doña Mantequilla
*Duración clip en Flow:* **`6 s`** | *Guion:* 13 palabras
> ⚠️ **Regla L17:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Adjuntar `Frame S06` (costra Maillard) + `CHARACTER_ANCHOR_2`.

- **📎 Paso 1 — `[IMG S07]` (Nano Banana Pro 9:16, adjuntar `Frame S06` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, ultra-appetizing culinary close-up inside the tilted cast-iron skillet from Frame S06. On the upper-left side of the skillet, Don Corte (keeping strictly the deep caramelized mahogany Maillard crust and face from Frame S06) leans back happily as a shiny stainless-steel basting spoon scoops rich foaming golden-brown melted butter over his crust. Right beside him in the pool of foaming butter, crushed garlic cloves and rosemary sprigs sizzle while Doña Mantequilla (CHARACTER_ANCHOR_2, melting slightly at her lower feet into golden foaming butter bubbles) beams triumphantly with arms outstretched. Rich amber golden-hour culinary lighting, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (Omni 1.2 Flash, `6 s`, `Frames`: `Start = S07` aprobada · `End` = VACÍO):**
  ```text
  Camera: luxurious slight slow-motion tilt-in watching the stainless-steel spoon cascade foaming amber butter repeatedly over Don Corte's dark Maillard crust. Anchor lock: Don Corte keeps his caramelized dark brown crust from Frame S06 without reverting to raw red. Action: Doña Mantequilla laughs proudly while swirling in the foaming rosemary-garlic butter bath as the spoon bathes Don Corte's crust. Voice starts at 0.15s: playful, warm sassy Latin American Spanish female voice (Doña Mantequilla): "¡Ahora entro yo, papi! Baño de mantequilla espumosa con ajo y romero sin parar." Audio: rich bubbly butter foaming sizzle and rhythmic metallic spoon basting splash, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` — El Reposo Sagrado: Nivelando los Jugos en Tabla
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras
> ⚠️ **Regla L17:** Adjuntar `Frame S07` + `ANCHOR_01` (cero `CHARACTER_ANCHOR` crudo).

- **📎 Paso 1 — `[IMG S08]` (Nano Banana Pro 9:16, adjuntar `Frame S07` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium shot on the walnut butcher block from ANCHOR_01. Resting on a sleek stainless cooling wire rack over the wooden board, Don Corte (strictly keeping the caramelized glossy Maillard crust and aromatic rosemary/butter sheen from Frame S07) sits relaxed with eyes half-closed in peaceful recovery, wiping his brow calmly as gentle wisps of warm steam rise. Standing beside the wire rack on the right, Doña Mantequilla (from Frame S07) taps an analog kitchen timer gently while holding a finger to her lips ("shh") toward the camera. Warm morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S08]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S08` aprobada · `End` = VACÍO):**
  ```text
  Camera: steady gentle push-in toward Doña Mantequilla and the resting Don Corte on the wire rack. Anchor lock: Don Corte keeps his dark seared Maillard crust and rosemary butter gloss. Action: Doña Mantequilla taps the analog timer and holds a knowing finger to her lips while Don Corte breathes deeply and relaxes. Voice starts at 0.15s: calm, wise, playful Latin American Spanish female voice (Doña Mantequilla): "Cinco minutos quietecito en tabla antes de cortar, o pierdes todo el jugo." Audio: subtle ticking mechanical timer and quiet warm kitchen room tone, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` — Clímax / Payoff ASMR: El Corte a Contrapelo (Centro Rosado Jugoso)
*Duración clip en Flow:* **`5 s`** | *Guion:* 10 palabras + 0.6 s ASMR puro al inicio

- **📎 Paso 1 — `[IMG S09]` (Nano Banana Pro 9:16, adjuntar `Frame S08` + `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, ultra high-detail commercial food photography macro shot on the walnut butcher block from ANCHOR_01. A razor-sharp chef's knife is mid-slice cutting clean across the grain of a thick, inanimate rested ribeye steak (strictly NO face, NO eyes, NO arms, NO legs on the steak) with the exact deep mahogany Maillard crust and rosemary butter gloss from Frame S08. The freshly cut cross-section reveals an edge-to-edge juicy, vibrant medium-rare rosy-pink interior glistening with natural meat juices pooling delicately on the walnut board. 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S09]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S09` aprobada · `End` = VACÍO):**
  ```text
  Camera: luxurious slow-motion macro close-up tracking the chef's knife slicing cleanly downward across the grain and gently tilting the freshly sliced steak open to reveal the juicy rosy medium-rare center. Action: from 0.0s to 0.6s the knife cleanly slices through the crispy Maillard crust with a crisp crust-crack sound and juicy glistening separation in COMPLETE vocal silence. At 0.6s the narrator voice enters ecstatic and proud. Voice starts at 0.6s: consistent energetic charismatic young adult Latin American Spanish male voice: "Escucha esa costra... y se corta SIEMPRE a contrapelo." Audio: 0.0s to 0.6s pure rich ASMR crisp crust slice ("KRRRK-SHHH") and moist meat juice release, then clear voice at 0.6s, NO background music, NO subtitles, NO text.
  ```

---

### `S10` — Estado C Triunfante + Pregunta Polarizante de Debate
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras
> ⚠️ **Regla L17:** Adjuntar `Frame S09` + `Frame S08` (PROHIBIDO `CHARACTER_ANCHOR` crudo).

- **📎 Paso 1 — `[IMG S10]` (Nano Banana Pro 9:16, adjuntar `Frame S09` + `Frame S08`):**
  ```text
  Vertical 9:16, joyful medium close-up on the walnut butcher block beside the beautifully sliced medium-rare juicy steak platter from Frame S09 (inanimate slices with rosy pink centers and glistening juice, NO faces on slices). In the foreground-right in 3/4 view facing camera, Don Corte (strictly State C from Frame S08: deep mahogany Maillard crust, glossy with rosemary butter) stands triumphantly flexing both arms proudly with circular catchlights in his happy eyes and a beaming confident grin. Warm cinematic golden light, 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S10]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S10` aprobada · `End` = VACÍO):**
  ```text
  Camera: lively slight punch-in toward Don Corte standing proudly in 3/4 view next to the sliced steak platter. Anchor lock: Don Corte keeps his dark caramelized Maillard crust and State C features without reverting to raw. Action: Don Corte points proudly at the juicy pink slices beside him and raises an eyebrow challengingly toward the viewer. Voice starts at 0.15s: proud, playful, challenging Latin American Spanish male voice (Don Corte): "¡Mírame ese rosado perfecto! ¿Término medio jugoso o suela bien cocida?" Audio: quiet warm kitchen ambience and faint juicy sizzle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S11` — Twist Final (Arquetipo 3: Sabotaje Humano con Kétchup) + Corte en Bucle
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S11]` (Nano Banana Pro 9:16, adjuntar `Frame S10` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, dramatic comedic beauty shot on the walnut butcher block from Frame S10 (keep 25% empty headroom at top). Next to the sliced steak platter, Don Corte (State C from Frame S10) and Doña Mantequilla (CHARACTER_ANCHOR_2) suddenly look upward in wide-eyed sheer terror, jaws dropped and hands gripping their heads. Entering menacingly from the top-right edge of the frame is a human hand holding an upside-down plain red plastic squeeze bottle (NO label, NO text, NO brand) poised with a thick red ketchup drop hanging off the nozzle ready to squirt onto the gourmet steak. Warm kitchen lighting, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S11` aprobada · `End` = VACÍO):**
  ```text
  Camera: sudden dramatic handheld whip-tilt upward toward the descending ketchup bottle and back to Don Corte and Doña Mantequilla screaming in pure comedic betrayal. Anchor lock: bottle has strictly NO text or logo; Don Corte keeps State C Maillard crust. Action: the human hand squeezes slightly as a red drop stretches downward; both characters recoil in horror covering their eyes and yelling at the top of their lungs until the final frame (ending abruptly mid-scream for seamless loop into S01). Voice starts at 0.15s: panicked, outraged Latin American Spanish male voice (Don Corte) screaming: "¿Qué haces con esa salsa de tomate? ¡NI SE TE OCURRA ECHARME KÉTCHUP! ¡NOOO!" Audio: bottle squeeze air puff ("PFFFT") and explosive final comedic scream with zero silence at end, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje (`personajes-cocina-3d`)

```bash
# 1. Respaldo en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P021_bistec_costra_maillard

# 2. Etalonaje inteligente: pale_pop en S01-S05 (crudo/agua gris) y golden_pop desde S06 (Maillard + mantequilla)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P021_bistec_costra_maillard --preset inteligente --golden-from 6 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P021_bistec_costra_maillard

# 4. Configurar assemble.py (incl. jump-cuts S05a/S05b/S05c sobre S05.mp4) -> validar -> renderizar
python3 projects/P021_bistec_costra_maillard/assemble.py
npx hyperframes check projects/P021_bistec_costra_maillard
npx hyperframes render projects/P021_bistec_costra_maillard --quality delivery --output projects/P021_bistec_costra_maillard/renders/P021_bistec_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P021_bistec_costra_maillard/renders/P021_bistec_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P021_bistec_costra_maillard/renders/P021_bistec_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P021_bistec_costra_maillard/renders/P021_bistec_final.mp4 --at 00:XX.X
```
