# Guía Maestra de Generación en Google Flow — Episodio `P029`: Arroz con Pollo Colombiano Sueltico y Jugoso (¡Cero Masudo, Cero Pollo Seco, Puro Sabor de Fiesta!) 🍗🍚🔥

- **Fecha:** 2026-12-02
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario — Clásicos Tradicionales*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P029_arroz_con_pollo_colombiano/`
- **Duración objetivo:** **`~59.00 segundos`** *(`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con jump-cuts `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Máxima Viralidad Colombiana / Pan-Latina + Guardados + Guerra Sana en Comentarios):** **Trauma Real de Cocina + 4 Secretos de Arroz con Pollo de Fiesta + Doble Debate Cultural (`¿Con salsa de tomate encima o crimen?` + `¿Papas fritas o tajada madura?`) + Twist de Sabotaje Humano (Arquetipo 3: Botella de Salsa de Tomate).** Ataca los 2 fracasos universales del arroz con pollo casero (*pollo seco como cartón* y *arroz masudo/pálido sin sabor*) enseñando la técnica real: **pollo con hueso sellado y cocido con aromáticos para sacar caldo dorado propio**, **sofrito criollo con pimentón rojo, cebolla y achiote/color nacarando el arroz ahí mismo**, **cocción medida en caldo caliente sin revolver**, y el **truco de fiesta de desmechar el pollo en caliente e hidratarlo con guiso, caldo y salsa inglesa antes de integrarlo al final con arveja y zanahoria al punto**.
- **Perfiles Vocales:**
  - **Don Muslito (Protagonista + Narrador VO):** Voz masculina joven, enérgica, carismática, ágil y súper expresiva (`energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice`, 70 % español latino universal / 30 % sabor paisa entendible en todo LATAM).
  - **Don Pimentón (2º Personaje — Jefe Apasionado del Sofrito):** Voz masculina madura, cálida, rasposa, picante y apasionada (`bold warm raspy passionate mature Latin American Spanish male voice`) para máximo contraste vocal en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` *(aplica `pale_pop` en `S01–S07` para mantener limpio el contraste crudo/desastre, el tono natural del pollo crudo y el rojo vibrante de Don Pimentón sin amarillearlos, y activa `golden_pop` desde `S08–S12` para encender el arroz amarillo-dorado brillante, las hebras jugosas de pollo, el rojo del pimentón y el verde esmeralda de las arvejas).*

---

## 1. Biblia del Episodio, Ciencia Culinaria y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del Arroz con Pollo Colombiano (cero gags reciclados de `P017`, `P020` ni `P028`):**
   - **El error real (`S01`–`S02`):** Hervir pechuga sin hueso en agua sola de la llave (sin sellar ni aromáticos), cocinar el arroz blanco sin sofrito y revolverlo mientras seca. Resultado: **pollo gris, fibroso y seco como cartón** enterrado en un **mazacote de arroz blanco pálido y pegajoso**.
   - **La receta educativa real paso a paso (`5–6` porciones — alta tasa de *Guardados*):**
     1. **Pollo con hueso + Caldo Dorado Propio (`S03`, `S04a/b/c`):** Sellar `700 g` de **contramuslos/muslos de pollo con hueso** en el caldero con `1` cda de aceite y cocinar `20–25 min` en `1.1 L` de agua con `1` rama de cebolla larga (`45 g`), `2` dientes de ajo machacados (`8 g`), tallos de cilantro fresco (`15 g`), `1` hoja de laurel y `8 g` de sal. Colar y reservar **`3.5` tazas (`875 ml`) de caldo dorado bien caliente** (¡jamás cocinar el arroz en agua sola!).
     2. **Sofrito Criollo con Achiote + Nacarado del Arroz (`S05`, `S06`):** En el mismo caldero con `2` cdas (`30 ml`) de aceite, sofreír `1` cebolla cabezona picada (`120 g`), `1` pimentón rojo en cubitos (`130 g`), `3` dientes de ajo picados (`12 g`), `1` cdita (`4 g`) de achiote/color (o paprika + ½ cdita cúrcuma) y ½ cdita (`2 g`) de comino molido. **Reservar `3` cdas del sofrito.** Agregar `2` tazas (`400 g`) de arroz grano largo lavado y escurrido y **tostar/nacarar `2` minutos en el guiso** para sellar el almidón y teñir cada grano de sabor.
     3. **Cocción Medida Sin Revolver (`S06`, `S07`):** Verter `3.5` tazas (`875 ml`) del **caldo dorado caliente**, rectificar sal, dejar hervir destapado hasta que el caldo baje al nivel del arroz (cráteres de vapor), bajar a fuego mínimo y tapar `15–18 min` **sin revolver**.
     4. **Truco de Fiesta: Pollo Hidratado + Verduras Vivas (`S07`, `S08a/b`):** Desmechar el pollo **en caliente** en hebras gruesas jugosas y mezclarlo con las **`3` cdas de sofrito reservado**, `4` cdas (`60 ml`) de caldo caliente y `1` cda (`15 ml`) de salsa inglesa/negra. Integrar suavemente al arroz ya cocido junto con `100 g` de arveja verde y `100 g` de zanahoria en cubitos precocidas al dente (sin aplastar el grano), tapar `5 min` con el fuego apagado y cerrar con cilantro fresco picado.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Muslito"**
   - **Diseño anti-deformación de alta expresividad:** Un **muslito/contramuslo corto, compacto y regordete de pollo crudo fresco con piel** (*plump, stout, compact upright fresh raw skin-on chicken drumstick*) estilo Pixar: cuerpo carnoso gordito en forma de pera suave, piel fresca limpia color durazno-rosado pálido natural, y una **pequeña puntica corta y limpia de huesito blanco asomando arriba en la coronilla** como remate natural inconfundible (**silueta compacta sólida, CERO plumas, CERO sangre, CERO piel colgante, CERO ropa ni sombreros**). **Ojos enormes color ámbar-avellana con *catchlights* luminosos**, **cejas gruesas marrón-miel súper expresivas**, boca ancha elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas robustas (`3` deditos redondeados/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** **Pollo hervido pálido, grisáceo-beige, arrugado, seco y fibroso** (*parched pale grayish-beige dry boiled chicken drumstick*), hundido hasta la cintura en un mazacote pegajoso de arroz blanco pálido sin color, gritando en terror cómico.
     - **Estado B (`S02`, `S03`, `S05`, `S07`):** Muslito fresco, limpio, carnoso y suave color rosado-durazno natural crudo, lleno de vida y expresión.
     - **Estado C (`S09`, `S11`, `S12`):** **Muslito obra maestra dorado-ámbar achiotado y ultra jugoso** (*glossy golden-amber achiote-braised juicy chicken drumstick*), reluciente con barniz dorado del sofrito, pintitas finas de cilantro y especias, vapor aromático suave (**CERO piel cruda pálida, CERO aspecto gris reseco**).
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Don Pimentón"**
   - Un **pimentón rojo dulce criollo entero, gordito, compacto y ultra brillante** (*plump, chunky, glossy vibrant crimson-red bell pepper*) estilo Pixar: lóbulos rojos carnosos y lustrosos con un pequeño tallo verde esmeralda fresco recortado en la coronilla (**silueta redonda compacta perfecta, CERO manchas, CERO sombreros ni ropa**). **Ojos expresivos café oscuro con *catchlights* brillantes**, **cejas pobladas verde-oliva oscuro arqueadas con pasión y picardía de jefe del sofrito**, sonrisa confiada con dientes blancos superiores, **estrictamente `2` brazos rojo brillante (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~59 s`):**
   - **~34 % (`20 s`) Don Muslito físico:** `S01` (hundido gris y seco en el arroz blanco masudo), `S03` (truco del pollo con hueso + cebolla larga, ajo y cilantro para el caldo dorado), `S09` (Estado C dorado-achiote jugoso sobre el arroz amarillo sueltico), `S11` (Estado C `3/4` lanzando el doble debate: `¿con salsa de tomate encima o crimen?` + `¿papas fritas o tajada?`).
   - **~32 % (`19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: sellar muslitos en el caldero + hervor aromático con cebolla larga y cilantro + colar caldo dorado brillante), `S06` (sofrito rojo-dorado nacarando el arroz + vertido humeante de caldo caliente sin revolver), `S08` (`S08a/b`: bañar pollo desmechado caliente con guiso y salsa inglesa + integrar con arvejas verde esmeralda, zanahoria y arroz dorado sueltico), `S10` (Clímax ASMR `0.7 s` silencio: cuchara levantando arroz con pollo dorado humeante y dejándolo caer grano a grano ultra suelto).
   - **~34 % (`20 s`) Dúo Don Muslito + Don Pimentón:** `S02` (diagnóstico del agua sola frente al plato desastre pálido), `S05` (el alma del sofrito criollo con achiote tostando el arroz ahí mismo), `S07` (el truco de fiesta del pollo desmechado caliente hidratado con guiso y caldo), `S12` (**Twist Arquetipo 3 — Sabotaje Humano:** Baja una botella roja lisa de salsa de tomate / kétchup desde el `25 %` superior lanzando el primer chorrito rojo en zig-zag sobre el plato perfecto mientras Don Muslito grita en pánico y Don Pimentón se lleva las manos a la cara + corte en bucle directo a `S01`).
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar exactamente la misma cocina tradicional colombiana soleada (`4500K`, ventana atrás-izquierda, fondo atemporal).
   - `S04`, `S06`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C dorado jugoso), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:**
     - `S09` encadena **`Frame S08` + `Frame S07`** (arroz con pollo dorado vibrante con arvejas/zanahoria/pimentón y tono achiotado jugoso de `S08` + identidad facial exacta y anatomía de Don Muslito de `S07`).
     - `S10` adjunta solo **`Frame S08`** (100 % inanimado para la caída ASMR grano a grano).
     - `S11` encadena **`Frame S09` + `Frame S10`** (Estado C dorado jugoso de Don Muslito en `3/4` + textura real del arroz sueltico de `S10` + papas fritas y tajadas maduras, preservando `25 %` de headroom).
     - `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`** (Estado C de Don Muslito + fuente festiva de `S11` + Don Pimentón a la derecha + mano descendiendo desde el `25 %` superior con botella roja lisa de salsa de tomate aplicando Regla `L07`).
6. **Checklist de Storyboard (`18/18` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes (revisar con *zoom-crop* `L20` especialmente `S01_END`, `S05`, `S07` y `S12`); cero fusión de extremidades en dúos; cero caras en muslos, granos de arroz, pimentones picados ni verduras secundarias.
   - [ ] Cero textos, marcas ni etiquetas en el caldero, la jarra, la botella de salsa inglesa (`S07`) y especialmente la **botella roja de salsa de tomate (`S12`)**.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; **`25 %` de aire superior** en `S11` y `S12`; rostro en **`3/4` hacia cámara** en `S11`; **`0.7 s` de ASMR puro** al inicio de `S10` (portada #2 limpia sin texto).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `ANCHOR_01`: Estación Principal — Tabla Gruesa de Nogal en Cocina Tradicional Soleada
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic Colombian home kitchen workstation. A thick, completely plain smooth dark walnut wood cutting board (no engraved text, no logos, no juice grooves) resting on a honed dark charcoal stone counter filling the lower foreground. Soft golden morning window light coming from the back-left (4500K) casting clean warm rim highlights, with softly blurred green potted fresh cilantro and warm matte cream-tile backsplash far out of focus behind. 50mm f/2.0 lens, shallow creamy depth of field, photorealistic, empty clean board, no hands, no food, no text, no watermark.
```

### `ANCHOR_02`: Estación de Fuego — Caldero Tradicional Hondo sobre Estufa de Gas
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a wide, deep, heavy traditional Colombian cast-aluminum caldero pot (clean matte brushed satin-silver heavy-bottom pot with two sturdy side handles, completely smooth plain unbranded metal, NO text, NO logos) resting on a modern gas stove burner with a gentle blue ring flame underneath. The interior bottom is clean and lightly glistening with a thin sheen of cooking oil. Keep the exact same warm sunlit rustic kitchen background, morning window light from back-left (4500K), blurred green potted herbs, and warm matte cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean caldero pot, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Servicio — Fuente Artesanal de Cerámica Crema sobre Tabla de Nogal
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot on the dark walnut cutting board from ANCHOR_01 featuring a clean, wide, shallow rustic warm-cream stoneware ceramic serving platter resting centered on the wood (completely plain smooth unbranded ceramic, NO patterns, NO text, NO logos). Keep the exact same warm sunlit kitchen lighting (4500K), window light from back-left, blurred green herbs, and warm cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean platter, no hands, no food, no text.
```

### `CHARACTER_ANCHOR`: Protagonista "Don Muslito" (Estado Base B — Muslito de Pollo Fresco Limpio)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar luz y fondo exactos)*
```text
Vertical 9:16 tight full-body hero portrait on the softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 58-62% of the vertical frame height. A single plump, stout, compact upright fresh raw skin-on chicken drumstick with a cozy rounded pear-shaped meaty lower body, smooth clean natural pale peach-pink raw poultry skin, and a tiny neat short clean white bone knob peeking slightly at the very top crown like a small natural tuft (solid compact silhouette, ZERO feathers, ZERO blood, ZERO loose skin flaps, NO hats, NO clothes), Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy amber-hazel eyes with bright circular catchlights, thick expressive warm-brown eyebrows, wide elastic charismatic mouth with neat white upper teeth and pink tongue, short pale peach-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Pimentón" (Pimentón Rojo Criollo Jefe del Sofrito)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 48-52% of the vertical frame height. A single plump, chunky, compact upright whole fresh crimson-red sweet bell pepper with firm glossy radiant ruby-red sculpted lobes and a neat short trimmed fresh emerald-green stem on top (solid compact silhouette, ZERO blemishes, NO hats, NO clothes, NO accessories), Pixar-style 3D photorealistic rendering. Expressive dark warm-brown eyes with bright circular catchlights, thick passionate arched dark-olive eyebrows of a bold witty Colombian chef, confident mischievous grin with neat white upper teeth, short glossy crimson-red arms ending strictly in 4 fingers per hand (one hand resting confidently on hip), and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with vibrant chef charisma, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

---

## 3. Mapa Cronométrico de Producción (`~59 s` · `12` clips Flow $\rightarrow$ `15` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor paisa pan-latino) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Muslito físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_01` *(y `S01` $\rightarrow$ `S01_END`)* | **Muslito:** *"¡AAAH! ¿Por qué te quedo seco como cartón... en este arroz masudo y pálido?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Muslito + Pimentón** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Pimentón:** *"¡Pues claro! Hierves el pollo en agua sola y cocinas el arroz sin guiso."* |
| **`S03`** | `S03` (`~5.0 s`) | Don Muslito físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Muslito:** *"Ojo pues: pollo con hueso, cebolla, ajo y cilantro... ¡para sacar caldo dorado!"* |
| **`S04`** | `S04a/b/c` (`~1.6 s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Muslito (VO):** *"Sellas los muslitos, / hierves con aromáticos veinte minutos / y cuelas oro líquido."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo Sofrito Achiote** | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Pimentón:** *"¡Ponga cuidado! Sofrito de cebolla, pimentón, achiote... y tuestas el arroz ahí mismo."* |
| **`S06`** | `S06` (`~4.0 s`) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S06` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Muslito (VO):** *"Cada grano bebe color... caldo caliente y cero revolver."* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo · Truco de Fiesta** | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Pimentón:** *"¡Truco de fiesta! Desmecha el pollo caliente con guiso y caldo... ¡jamás reseco!"* |
| **`S08`** | `S08a/b` (`~2.4 s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Muslito (VO):** *"Pollo jugoso con salsa inglesa... / mezclas con arveja, zanahoria y arroz sueltico."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Muslito **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Muslito:** *"¡Mírame este brillo dorado! Grano sueltico, pollo jugoso y aroma de domingo."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR grano cayendo suelto + vapor)* **Muslito (VO):** *"Mira cómo cae grano por grano... ¡puro sabor, cero mazacote!"* |
| **`S11`** | `S11` (`~5.0 s`) | Don Muslito **Estado C `3/4` · Debate** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S09` + `Frame S10`** *(L17!)* | **Muslito:** *"Debate serio hoy: ¿con salsa de tomate encima o crimen? ¿Papas fritas o tajada?"* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo · Twist Salsa de Tomate (Arquetipo 3)** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `CHARACTER_ANCHOR_2`** *(L17 + L07!)* | *(0.0–0.4 s PFFFT-SQUIRT chorro kétchup)* **Muslito:** *"¡EY, QUIETO! ¡Baja esa salsa de tomate que me tapas el guiso! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **18 fotos** (`5` anclas + `13` fotos de escena) antes de animar `1` solo clip. En `Omni 1.2 Flash`, prueba primero en `720p`, usa edición conversacional si falla *lip-sync* o dedos, y haz *upscale* final a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK DE DESASTRE: ¡Seco Como Cartón en Arroz Masudo y Pálido!
*Guion:* 14 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, dramatic comedic medium macro shot on the dark walnut cutting board from ANCHOR_01 showing a plain white ceramic bowl filled with an unappealing, dense, gummy clumpy lump of pale overcooked mushy white rice stuck together like wet glue (zero golden color, zero herbs, strictly inanimate sticky pale rice paste, NO faces on rice). Trapped waist-deep in the center of the sticky pale rice mound, Don Muslito (keeping the exact facial identity, huge amber-hazel eyes, warm-brown eyebrows, and tiny white top bone knob from CHARACTER_ANCHOR, now in State A: pale dull grayish-beige parched dry boiled chicken drumstick with dry chalky fibrous wrinkled surface looking totally flavorless and dry) flails both arms frantically upward trying to pull free, mouth wide open mid-scream in comedic horror as a shiny stainless-steel fork lifts sticky starchy strings of pale mush beside him. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot — lower legs tucked into the mush), NO faces on background food. Keep face and action cleanly above y = 1420 px. Warm 4500K morning window light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same pale dull grayish-beige dry boiled State A Don Muslito character trapped in the sticky pale mushy white rice bowl with the metal fork from S01 in the exact same lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Muslito's panicked screaming face: huge mouth wide open mid-shout showing neat white upper teeth and pink tongue, huge glossy amber-hazel eyes bulging in comedic horror straight into the camera lens, dry parched dull grayish boiled chicken texture on his cheeks and tiny white top bone knob visible above, and strictly 2 arms flailing frantically upward at the side edges of the frame (strictly 2 arms ONLY, NO extra limbs, faceless sticky pale rice mush behind). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Muslito's screaming face (S01_END) and whipping back rapidly with energetic shake from 0.0s to 0.8s to reveal him trapped waist-deep in the sticky pale clumpy mushy white rice bowl beside the stainless fork on the walnut board (S01). Anchor lock: Don Muslito stays pale dull grayish-beige dry boiled State A (NEVER glossy golden-amber cooked chicken). Action: IMMEDIATELY at 0.0s Don Muslito is screaming at full volume, thrashing both arms frantically trying to break loose as sticky starchy rice globs pull stubbornly around his waist. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy with tight lip-sync: "¡AAAH! ¿Por qué te quedo seco como cartón... en este arroz masudo y pálido?!" Audio: explosive urgent shout from frame 0 + wet sticky gummy paste suction squelch and metal fork clink foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Diagnóstico: Don Pimentón Regaña por el Agua Sola y Cero Guiso
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut cutting board from ANCHOR_01. Centered slightly back between the two characters sits a plain white ceramic plate holding a sad ruined lump of clumpy pale mushy white rice topped with a dry pale-gray boiled shredded chicken scrap (100% inanimate failed food, NO faces). On the left foreground filling 44% of frame height, Don Muslito (CHARACTER_ANCHOR, clean fresh raw pale peach-pink chicken drumstick with tiny neat top bone knob) hunches his shoulders nervously hugging his cheeks in guilty embarrassment. On the right foreground filling 43% of frame height (clearly separated with zero overlapping limbs), Don Pimentón (CHARACTER_ANCHOR_2, plump glossy vibrant crimson-red bell pepper with fresh green top stem and passionate arched chef eyebrows) leans forward lecturing firmly with one hand on his hip and the other pointing sharply down at the pale ruined plate. Warm 4500K kitchen with blurred green cilantro from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in framing lecturing Don Pimentón and guilty Don Muslito flanking the white plate with the sad pale mushy rice and dry gray chicken. Anchor lock: Don Pimentón stays glossy vibrant crimson-red bell pepper; Don Muslito stays clean fresh raw pale peach-pink chicken drumstick; exact 2 arms and 2 legs per character without merging. Action: Don Pimentón wags his accusing red finger crisply tapping the plate rim on "agua sola" and gesturing emphatically with both hands in chef disbelief on "sin guiso" while Don Muslito winces guiltily shrugging his shoulders. Voice starts at 0.15s: bold warm raspy passionate mature Latin American Spanish male voice (Don Pimentón) with crisp lip-sync: "¡Pues claro! Hierves el pollo en agua sola y cocinas el arroz sin guiso." Audio: light crisp ceramic plate rim tap on walnut board and warm quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: Pollo con Hueso y Aromáticos para Sacar Caldo Dorado Propio
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, lively medium close-up on the dark walnut cutting board from ANCHOR_01. Arranged neatly across the front board are two fresh raw skin-on bone-in chicken thighs resting beside crisp green Colombian scallions (cebolla larga), three plump unpeeled garlic cloves, a bright bundle of fresh green cilantro stems, and one whole green bay leaf (strictly 100% inanimate fresh ingredients, NO faces, NO eyes). Standing proudly right behind the fresh ingredients, Don Muslito (CHARACTER_ANCHOR, clean fresh raw pale peach-pink chicken drumstick with tiny neat white top bone knob) leans forward with huge sparkling amber-hazel eyes and a charismatic confident teaching grin, pointing neatly to the bone-in chicken thighs with one hand while gesturing toward the fresh green scallions and cilantro with his other hand. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), keep face cleanly above y = 1420 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth energetic push-in toward Don Muslito teaching proudly behind the fresh bone-in chicken thighs, green scallions, garlic, and cilantro on the walnut board. Anchor lock: Don Muslito keeps clean fresh raw pale peach-pink chicken drumstick body and exact 2 arms (4 fingers) and 2 legs (3 toes). Action: Don Muslito points crisply to the bone-in thighs on "pollo con hueso", sweeps his hand briskly over the scallions, garlic, and cilantro on "cebolla, ajo y cilantro", and lifts both palms triumphantly on "¡para sacar caldo dorado!". Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Muslito) with crisp lip-sync: "Ojo pues: pollo con hueso, cebolla, ajo y cilantro... ¡para sacar caldo dorado!" Audio: crisp fresh green scallion rustle on walnut wood and warm quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1: Sellar, Hervir con Aromáticos y Colar Oro Líquido (SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-crisp commercial food photography macro looking down at a 45-degree angle into the heavy brushed-aluminum Colombian caldero pot from ANCHOR_02 on the gas stove (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real stainless-steel kitchen tongs lower two fresh bone-in chicken drumsticks/thighs into shimmering hot golden oil sizzling with lively tiny bubbles along the pot bottom, while chopped green scallion stalks, crushed garlic cloves, and fresh cilantro sprigs wait neatly beside the stove slightly out of focus. Warm 4500K morning side window light catching sizzling oil mist and steam, 50mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic high-end culinary B-roll structured in 3 sharp visual beats inside 5s for jump-cutting: (0.0-1.6s) gleaming stainless tongs pressing bone-in chicken thighs onto the hot caldero bottom from ANCHOR_02 with lively golden searing sizzle; (1.6-3.3s) macro into the simmering caldero filled with golden aromatic chicken broth gently bubbling around green scallions, garlic, bay leaf, and cilantro stems with rich fragrant steam rising; (3.3-5.0s) a fine stainless mesh strainer pouring a gleaming crystal-rich stream of steaming deep golden-amber homemade chicken broth into a plain clear glass measuring pitcher. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice speaking briskly with clean micro-pauses between beats: "Sellas los muslitos, hierves con aromáticos veinte minutos y cuelas oro líquido." Audio: loud crisp chicken searing sizzle ("TSSSSS!"), soft steady aromatic broth simmer bubbles, and rich steaming golden broth pouring into glass pitcher foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~5.0 s`) — Dúo en el Caldero: ¡Sofrito Criollo con Achiote y Tuesta el Arroz Ahí Mismo!
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, energetic comedic two-shot on the dark counter right in front of the traditional aluminum caldero pot from ANCHOR_02 on the stove behind. Inside the open caldero visible in upper-middle frame, a rich glossy vibrant orange-red Colombian sofrito of finely diced white onion, diced bright red bell pepper, garlic, and golden-red achiote oil is sizzling appetizingly beside a plain small ceramic bowl of clean raw white rice sitting nearby on the counter (100% inanimate food, NO faces on diced peppers or rice). On the front-left filling 42% of frame height, Don Muslito (CHARACTER_ANCHOR, clean fresh raw pale peach-pink chicken drumstick) leans eagerly wide-eyed sniffing the rising fragrant sofrito steam; on the front-right filling 44% of frame height (clearly separated with zero overlapping limbs), Don Pimentón (CHARACTER_ANCHOR_2, plump glossy crimson-red bell pepper) strikes a bold commanding chef stance pointing sharply back toward the sizzling orange-red achiote sofrito with one hand and pointing down toward the raw rice bowl with his other hand. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy medium close-up pushing gently toward commanding Don Pimentón and amazed Don Muslito in front of the sizzling orange-red achiote sofrito inside the caldero. Anchor lock: Don Pimentón stays glossy vibrant crimson-red bell pepper; Don Muslito stays clean fresh raw pale peach-pink chicken drumstick; exact 2 arms and 2 legs per character without merging. Action: Don Pimentón raises one warning finger sharply on "¡Ponga cuidado!", ticks off the sofrito ingredients passionately pointing back at the steaming orange-red caldero on "cebolla, pimentón, achiote", and sweeps his hand boldly from the rice bowl into the caldero on "tuestas el arroz ahí mismo" while Don Muslito nods eagerly breathing in the aroma. Voice starts at 0.15s: bold warm raspy passionate mature Latin American Spanish male voice (Don Pimentón) with crisp lip-sync: "¡Ponga cuidado! Sofrito de cebolla, pimentón, achiote... y tuestas el arroz ahí mismo." Audio: warm lively sofrito onion-and-pepper sizzle in the caldero behind and crisp kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~4.0 s`) — Food Porn VO #2: Nacarado de Color, Caldo Caliente y Cero Revolver (SIN Personaje)
*Guion:* 9 palabras *(Regla `L07` del vertido inicial — respiración holgada en `4 s`)*

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-satisfying commercial food photography close-up angled down into the traditional Colombian caldero pot from ANCHOR_02 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Filling the pot bottom, long-grain rice kernels are freshly toasted and coated gleaming bright golden-orange in the glossy achiote, diced red bell pepper, and onion sofrito, with a plain smooth wooden spoon resting along one rim. Positioned cleanly in the upper-right frame, real human hands tilt a plain clear glass pitcher of steaming golden homemade chicken broth with the very first glistening golden liquid stream emerging cleanly from the spout right above the sizzling orange-gold rice. Warm 4500K morning side backlight catching rising steam wisps, 50mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: hypnotic tactile food-porn macro tracking the tilted glass pitcher pouring hot steaming golden homemade chicken broth straight onto the gleaming orange-gold achiote-toasted rice inside the caldero from ANCHOR_02. Action: the steaming golden broth hits the sizzling toasted grains erupting in an immediate fragrant plume of rising white steam and lively even simmer bubbles as the grains settle smoothly underwater completely undisturbed (ZERO stirring after pouring, wooden spoon lifted away cleanly). Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Cada grano bebe color... caldo caliente y cero revolver." Audio: explosive fragrant hot-broth-on-toasted-rice steam hiss ("TSZZZZZZ!") settling into warm gentle even bubbling simmer foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Dúo · EL TRUCO DE FIESTA: ¡Pollo Caliente Hidratado con Guiso y Caldo!
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, lively comedic two-shot on the dark walnut cutting board from ANCHOR_01. Centered right in front of the characters stands a gleaming plain clear glass bowl filled with thick tender steaming shredded cooked chicken strands glistening with rich orange-red reserved sofrito spooned on top, flanked closely by a tiny plain white bowl of golden chicken broth and a sleek completely plain dark-amber glass bottle (Worcestershire sauce, ZERO labels, ZERO text) behind. On the front-right filling 43% of frame height (clearly separated with zero overlapping limbs), Don Pimentón (CHARACTER_ANCHOR_2, plump glossy crimson-red bell pepper) beams with triumphant chef pride, gesturing grandly toward the juicy sofrito-bathed shredded chicken bowl with one hand and raising one confident index finger ("party secret!") with the other; on the front-left filling 44% of frame height, Don Muslito (CHARACTER_ANCHOR, clean fresh raw pale peach-pink chicken drumstick keeping exact facial identity, amber-hazel eyes, and tiny top bone knob) stares wide-eyed with jaw dropped in hilariously amazed delight at the juicy glistening chicken bowl. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy warm push-in framing proud Don Pimentón revealing the steaming bowl of shredded chicken coated in glossy red-orange sofrito beside amazed Don Muslito on the walnut board. Anchor lock: Don Pimentón stays glossy vibrant crimson-red bell pepper; Don Muslito keeps exact facial identity and clean fresh raw drumstick body; exact 2 arms and 2 legs per character without merging. Action: Don Pimentón raises his confident chef finger proudly on "¡Truco de fiesta!", gestures warmly over the steaming juicy shredded chicken bowl and broth on "con guiso y caldo", and waves a triumphant dismissive palm on "¡jamás reseco!" while Don Muslito's eyes sparkle wide with joy. Voice starts at 0.15s: bold warm raspy passionate mature Latin American Spanish male voice (Don Pimentón) with crisp lip-sync: "¡Truco de fiesta! Desmecha el pollo caliente con guiso y caldo... ¡jamás reseco!" Audio: soft gentle steaming bowl warmth and subtle ceramic spoon clink on glass bowl rim, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Pollo Jugoso, Arveja, Zanahoria y Arroz Sueltico (`Estado C`, SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py` · desde aquí entra `golden_pop`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing commercial food porn macro shot angled down into the traditional Colombian aluminum caldero pot from ANCHOR_02 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Filling the caldero is magnificent freshly cooked Colombian Arroz con Pollo: radiant sunny golden-yellow long-grain rice completely loose, fluffy, and separate grain-by-grain, generously tossed with glossy tender golden-amber shredded chicken strands coated in rich sofrito, vibrant jewel-like emerald-green peas, bright orange diced carrots, glistening ruby-red bell pepper flecks, and a fresh scatter of chopped bright green cilantro, with a clean smooth wooden spoon lifting a fluffy steaming scoop gently from the side as aromatic hot steam wisps rise in warm 4500K morning backlight. ZERO mushiness, ZERO clumps, vibrant golden-red-green feast colors, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: mouthwatering high-end culinary B-roll in 2 sharp visual beats inside 5s for jump-cutting: (0.0-2.5s) crisp macro of real human hands tossing steaming tender shredded chicken in a bowl with a glossy spoonful of rich orange-red sofrito, a splash of golden broth, and a few dark glistening dashes of Worcestershire sauce until every strand shines ultra-juicy; (2.5-5.0s) looking down into the caldero from ANCHOR_02 as the juicy glazed shredded chicken, bright emerald-green peas, and sweet diced carrots are folded gently with a wooden spoon into the radiant fluffy separate golden-yellow rice with fragrant steam curling upward and fresh chopped cilantro sprinkled on top. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice with a crisp pause at 2.4s: "Pollo jugoso con salsa inglesa... mezclas con arveja, zanahoria y arroz sueltico." Audio: soft glossy juicy chicken tossing and dark sauce splash, followed by delicate wooden spoon gently fluffing loose steaming rice grains inside the caldero foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Muslito `Estado C` Dorado Achiotado y Jugoso (`L17`)
*Guion:* 12 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo rosado-pálido. Adjuntar **`Frame S08` + `Frame S07`** (el arroz con pollo dorado brillante con arvejas, zanahoria y tono achiotado jugoso de `S08` + la identidad facial exacta y anatomía de Don Muslito de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up on the warm-cream stoneware serving platter resting on the dark walnut board, generously mounded with the exact steaming radiant golden-yellow loose Colombian Arroz con Pollo studded with juicy shredded chicken, emerald-green peas, bright orange carrot cubes, red bell pepper flecks, and fresh green cilantro from Frame S08 (100% inanimate surrounding rice and toppings, NO faces on background food). Standing proudly in the hero foreground atop the edge of the steaming platter, Don Muslito (keeping strictly the exact facial identity, huge sparkling amber-hazel eyes, expressive warm-brown eyebrows, wide charismatic grin, tiny neat white top bone knob, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now 100% transformed into State C matching the rich cooked colors of Frame S08: a magnificent, glossy, deeply juicy golden-amber achiote-braised chicken drumstick gleaming with warm golden sofrito glaze and tiny specks of herbs and spices — ZERO raw pale pink poultry skin, ZERO dry dull gray boiled look) strikes a proud radiant hero pose resting one hand on his hip and gesturing smoothly toward the fluffy loose golden grains at his feet with a dazzling proud smile. Warm 4500K morning rim light catching gentle steam wisps, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth radiant hero push-in admiring Don Muslito in his gleaming State C golden-amber achiote-glazed juicy chicken form atop the steaming platter of colorful loose Colombian Arroz con Pollo. Anchor lock: Don Muslito keeps his exact glossy juicy golden-amber cooked State C surface matching Frame S08 (NEVER reverting to raw pale peach-pink State B or dry gray State A). Action: Don Muslito puffs his gleaming golden chest out proudly admiring his glistening sheen on "¡Mírame este brillo dorado!", gestures proudly down toward the loose colorful rice grains on "Grano sueltico, pollo jugoso", and takes a blissful delighted sniff of the rising steam on "aroma de domingo" with a beaming smile. Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Muslito) with crisp lip-sync: "¡Mírame este brillo dorado! Grano sueltico, pollo jugoso y aroma de domingo." Audio: soft delicate steaming platter warmth and gentle aromatic rice rustle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): ¡Grano por Grano Ultra Sueltico y Humeante! (SIN Personaje)
*Guion:* 11 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí · Regla `L21`)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate extreme macro food porn close-up over the steaming platter of Colombian Arroz con Pollo from Frame S08 (strictly 100% real inanimate food, NO character, NO face, NO eyes, NO limbs anywhere). In razor-sharp center foreground, a real human hand holds a gleaming stainless-steel serving spoon lifted gracefully just above the steaming colorful platter, heaped with radiant sunny golden-yellow completely separate rice grains, glistening juicy amber shredded chicken strands, bright emerald-green peas, diced sweet orange carrots, red bell pepper cubes, and fresh chopped cilantro, poised tilted slightly so individual loose golden grains are just beginning to cascade cleanly downward back onto the mound with zero clumping while luminous wisps of fragrant hot steam curl through golden 4500K morning sunbeams. 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: razor-sharp stationary macro close-up holding crisp focus on the gleaming stainless-steel serving spoon slowly tilting above the steaming platter of Colombian Arroz con Pollo. Action: from 0.0s to 0.7s, ZERO voice—the spoon tilts smoothly and the fluffy golden-yellow rice grains, juicy tender shredded chicken strands, emerald peas, and diced red peppers tumble effortlessly grain-by-grain like sparkling warm confetti in silky aromatic steam with ZERO clumping or stickiness, releasing crystal-clear delicate loose-grain tumbling and warm steam ASMR. At 0.7s the proud narrator voice enters smoothly as the spoon scoops another lush steaming bite. Voice starts at 0.7s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Mira cómo cae grano por grano... ¡puro sabor, cero mazacote!" Audio: 0.0s to 0.7s delicate lush ASMR sound of fluffy loose rice grains cascading grain-by-grain onto ceramic platter with gentle warm steam whoosh in total vocal silence, then dry clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Estado C `3/4` + Doble Debate Colombiano (`L17`, `L21/L22`)
*Guion:* 14 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior vacío** (vital para que baje la botella de salsa de tomate limpia en `S12`), adjuntar **`Frame S09` + `Frame S10`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S09` + `Frame S10`):**
  ```text
  Vertical 9:16, vibrant joyful Colombian Sunday feast medium close-up on the dark walnut counter from Frame S09 (preserve generous 25% empty warm blurred kitchen headroom across the top of the frame). Centered across the middle-right sits the warm-cream stoneware platter heaped with the exact steaming radiant loose golden Colombian Arroz con Pollo with juicy shredded chicken, emerald peas, orange carrots, and red bell pepper from Frame S10, flanked neatly beside it by two small plain rustic ceramic side dishes: one holding crispy golden-brown French fries (papas a la francesa) and the other holding glossy caramelized sweet fried plantain slices (tajadas de plátano maduro) — strictly 100% inanimate surrounding food and dishes, NO faces, NO eyes, NO text. Standing proudly in the front-left foreground in a clear 3/4 view facing camera, Don Muslito (strictly State C glossy juicy golden-amber achiote-braised chicken drumstick from Frame S09, NEVER raw pale pink chicken) leans playfully toward the viewer raising one curious eyebrow and pointing straight into the lens in a fun culinary debate challenge. Strictly 2 arms (4 fingers), 2 legs (3 toes), keep face cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Muslito in clear 3/4 view directly addressing the viewer beside the steaming platter of golden Colombian Arroz con Pollo flanked by crispy French fries and caramelized sweet plantain slices. Anchor lock: Don Muslito keeps his exact State C glossy juicy golden-amber cooked chicken drumstick body; preserve clean top 25% empty headroom. Action: Don Muslito leans playfully forward pointing straight into the lens raising an amused eyebrow on "¿con salsa de tomate encima o crimen?", then gestures briskly toward the side dishes of crispy fries and sweet plantains on "¿Papas fritas o tajada?". Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Muslito) with crisp lip-sync: "Debate serio hoy: ¿con salsa de tomate encima o crimen? ¿Papas fritas o tajada?" Audio: subtle warm stoneware platter ambience and soft steam whisper, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Twist Final (Arquetipo 3): ¡Sabotaje de la Salsa de Tomate Desde Arriba! + Corte en Bucle (`L17`, `L07`)
*Guion:* 13 palabras *(cierre explosivo distinto a `P027` y `P028`: `0.0–0.4 s` sonido cómico `PFFFT-SQUIRT!` de botella de kétchup lanzando el primer chorro rojo brillante en zig-zag + grito de Don Muslito cortando directo a `S01` sin silencio final)*
> ⚠️ **Regla `L17` + `L07`:** Adjuntar **`Frame S11` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*. La botella roja de salsa de tomate entra limpia por el **`25 %` superior** y debe ser **100 % lisa sin etiquetas, sin logos ni texto**, ya inclinada con la primera gotita roja asomando en la boquilla (`L07`). **Solo habla Don Muslito** para *lip-sync* 100 % limpio mientras Don Pimentón se horroriza en silencio.

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, hilarious explosive comedy climax keeping the exact steaming warm-cream stoneware platter of radiant golden Colombian Arroz con Pollo flanked by the small dishes of crispy French fries and caramelized sweet plantain slices on the dark walnut counter from Frame S11. Descending dramatically into the open top 25% headroom right above the steaming rice platter, a real human hand grips and tilts upside-down a completely plain smooth glossy red plastic ketchup squeeze bottle (100% unbranded solid smooth red squeeze bottle, ZERO labels, ZERO logos, ZERO text) with its pointed nozzle aimed straight down at the golden rice and the very first shiny thick crimson drop of ketchup emerging right at the nozzle tip ready to squirt. On the front-left of the platter (42% frame height), Don Muslito (strictly State C glossy juicy golden-amber achiote-braised chicken drumstick from Frame S11) looks sharply upward toward the descending ketchup bottle in wide-eyed horrified comedic panic, throwing both arms frantically up in the air trying to stop it, mouth wide open mid-scream. Standing right beside him on the front-right (42% frame height, clearly separated with zero overlapping limbs), Don Pimentón (from CHARACTER_ANCHOR_2, plump glossy crimson-red bell pepper) gasps silently in sheer culinary shock with wide panicked eyes and both red hands pressed flat against his cheeks staring up at the ketchup bottle. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming onto panicked Don Muslito and horrified Don Pimentón beneath the descending unbranded red ketchup bottle over the golden Arroz con Pollo platter, cutting abruptly mid-scream with ZERO silence at the end for an instant seamless loop back to S01. Anchor lock: Don Muslito stays State C glossy juicy golden-amber chicken drumstick; Don Pimentón stays glossy crimson-red bell pepper; bottle stays 100% plain unbranded solid red with ZERO text; exact 2 arms and 2 legs per character without merging. Action: from 0.0s to 0.4s the human hand squeezes the red bottle shooting a dramatic playful zig-zag ribbon of shiny thick red ketchup downward toward the golden steaming rice; at 0.35s Don Muslito waves both arms wildly upward shouting in hilarious outraged panic while Don Pimentón clutches his cheeks shaking his head in silent culinary horror until the final frame cuts sharply mid-shout. Voice starts at 0.35s (ONLY Don Muslito speaks for razor-sharp lip-sync): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy: "¡EY, QUIETO! ¡Baja esa salsa de tomate que me tapas el guiso! ¡NOOO!" Audio: 0.0s to 0.4s loud unmistakable comedic plastic ketchup squeeze-bottle squirt ("PFFFT-SQUIRT!") followed immediately by explosive comic shouting ending abruptly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje y Validación (`personajes-cocina-3d`)

Una vez aprobadas **`18 / 18` fotos** (`5` anclas + `13` fotos de escena) y descargados los clips `S01.mp4`..`S12.mp4` en `projects/P029_arroz_con_pollo_colombiano/assets_flow/`:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P029_arroz_con_pollo_colombiano

# 2. Etalonaje inteligente: pale_pop en S01-S07 (crudo natural + Don Pimentón rojo vivo) y golden_pop desde S08 (arroz dorado + arveja/zanahoria + Estado C)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P029_arroz_con_pollo_colombiano --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz), alerta automática ⚠️TAIL (< 80 ms) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P029_arroz_con_pollo_colombiano

# 4. Completar assemble.py (SHOTS incl. jump-cuts S04a/b/c y S08a/b + CAPTIONS) -> check -> render
python3 projects/P029_arroz_con_pollo_colombiano/assemble.py
npx hyperframes check projects/P029_arroz_con_pollo_colombiano
npx hyperframes render projects/P029_arroz_con_pollo_colombiano --quality delivery --output projects/P029_arroz_con_pollo_colombiano/renders/P029_arroz_con_pollo_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 ASMR)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P029_arroz_con_pollo_colombiano/renders/P029_arroz_con_pollo_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P029_arroz_con_pollo_colombiano/renders/P029_arroz_con_pollo_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P029_arroz_con_pollo_colombiano/renders/P029_arroz_con_pollo_final.mp4 --at 00:XX.X
```
