# Guía Maestra de Generación en Google Flow — Episodio `P028`: Patacones Ultra Crocantes con Secreto de Agua con Ajo (¡Cero Migas, Cero Grasa, Puro CRUNCH!) 🍌🧄🔥

- **Fecha:** 2026-12-01
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario — Clásicos Tradicionales*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P028_patacones_crujientes_ajo/`
- **Duración objetivo:** **`~59.00 segundos`** *(`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con jump-cuts `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Máxima Viralidad Pan-Latina + Guardados + Guerra Sana en Comentarios):** **Trauma Real de Cocina + Giro Secreto de Restaurante (`Agua con Ajo y Sal`) + Doble Debate Continental (`¿Patacones o Tostones?` + `¿Hogao, Suero o Guacamole?`) + Twist de Autocanibalismo Cómico (Arquetipo 2).** Ataca los 2 fracasos universales del patacón (*desbaratarse en migas al aplastar* y *quedar chorreando aceite como esponja*) enseñando los 4 pasos profesionales exactos: **plátano 100 % verde en trozos gruesos**, **1ª fritura suave a fuego medio-bajo (`150–160 °C`) hasta ablandar como mantequilla**, **aplastar EN CALIENTE sin grietas**, y el **baño relámpago de `2` segundos en agua con ajo y sal (sacudiendo bien el exceso) antes de la 2ª fritura bien caliente (`180–185 °C`)**.
- **Perfiles Vocales:**
  - **Don Patacón (Protagonista + Narrador VO):** Voz masculina latina ágil, cálida, pícara y súper expresiva (`energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice`, 70 % español latino universal / 30 % sabor paisa entendible en todo LATAM).
  - **Don Ajo (2º Personaje — Chef Secreto Sabio y Pícaro):** Voz masculina madura, rasposa, ágil, cómplice y picante (`bold witty raspy mature Latin American Spanish male voice`) para máximo contraste vocal en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` *(aplica `pale_pop` en `S01–S07` para conservar limpios el verde vibrante del plátano, el marfil/lila natural de Don Ajo, el agua cristalina con ajo y el tono pálido del plátano crudo sin amarillearlos, y `golden_pop` desde `S08–S12` para encender el dorado ámbar crujiente de los patacones recién fritos y el rojo brillante del hogao).*

---

## 1. Biblia del Episodio, Ciencia Culinaria y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del Patacón / Tostón (cero gags reciclados):**
   - **El error real (`S01`–`S02`):** Meter los trozos de plátano verde en **aceite hirviendo desde la primera fritura** o dejarlos enfriar antes de aplastar. El fuego demasiado alto arrebata y quema el exterior mientras el almidón interior queda **crudo y tizoso** $\rightarrow$ al bajar la pataconera se **desbarata en migas**; o si se fríe tibio al final sin sellado, absorbe grasa y queda **grasoso, pálido y aguado**.
   - **La receta educativa real paso a paso (`12` patacones / `3–4` porciones — alta tasa de *Guardados*):**
     1. **Selección y corte grueso (`S03`–`S04a`):** `2` plátanos machos **100 % verdes y firmes** (`~680 g` con cáscara / `480 g` pelados; si está pintón tiene azúcares que ablandan y queman). Pelar y cortar en **trozos gruesos de `3.5–4 cm`**.
     2. **1ª Fritura suave — Ablandado (`S03`, `S04b/c`):** Freír en `600 ml` de aceite vegetal a **fuego medio-bajo (`150–160 °C`) durante `6–7 min`**. No se busca dorar, sino gelatinizar suavemente el almidón hasta que un tenedor entre **suave como mantequilla**.
     3. **Aplastar EN CALIENTE (`S05`–`S06`):** Retirar y aplastar **de inmediato mientras siguen calientes** (en pataconera de madera o tabla plana con lámina antiadherente) hasta formar discos parejos de **`4–5 mm`** sin grietas. Si se enfrían, el almidón se rigidiza y se parten en pedazos.
     4. **El Truco de Restaurante: Baño Relámpago de `2` s en Agua con Ajo y Sal + 2ª Fritura Caliente (`S07`–`S08a/b`):** Sumergir cada disco **`2` segundos** en un tazón con `250 ml` de agua fría + `3` dientes de ajo machacados (`12 g`) + `8 g` (`1.5` cditas) de sal, **sacudir muy bien el exceso de líquido** (clave de seguridad y textura) y llevar directo a **aceite bien caliente (`180–185 °C`) por `2–3 min`** hasta quedar dorado ámbar ultra crocante. Escurrir sobre rejilla y cerrar con `3 g` de sal marina en escamas.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Patacón"**
   - **Diseño anti-deformación de alta expresividad:** Un **medallón/trozo grueso, compacto y cilíndrico de plátano verde pelado** (*thick chunky peeled raw green plantain medallion*) estilo Pixar: pulpa firme cremosa amarillo-verdoso pálido con la sutil marca ovalada natural de semillas al centro del torso, bordes cilíndricos limpios y sólidos (**CERO cáscaras colgando ni partes sueltas**). **Ojos enormes color avellana-ámbar con *catchlights* luminosos**, **cejas gruesas marrón-oliva súper expresivas**, boca ancha elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Aplastado a medias bajo una pataconera de madera, **agrietado profundamente en los bordes con migas pálidas crudas desprendiéndose** y manchas oscuras grasosas brillando en sus mejillas, gritando en terror cómico.
     - **Estado B (`S02`, `S03`, `S05`, `S07`):** Trozo grueso limpio y firme de plátano verde pelado, suave y parejo, cero grietas.
     - **Estado C (`S09`, `S11`, `S12`):** **Patacón obra maestra**: cuerpo transformado en un **disco dorado ámbar ligeramente más ancho, firme y con bordes rizados/ondulados ultra crocantes** (*crispy blistered golden-amber fried patacón disc*), seco al tacto, con diminutos cristalitos de sal marina brillando en su borde y aroma humeante (cero palidez cruda, cero aceite chorreando).
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Don Ajo"**
   - Una **cabeza entera robusta, gordita y compacta de ajo criollo fresco** estilo Pixar: piel satinada blanco marfil con elegantes vetas verticales lavanda-lila suaves marcando sus dientes y un pequeño tallito corto recortado en la coronilla (**silueta redonda compacta, CERO cascarillas sueltas flotando, CERO sombreros ni ropa**). **Ojos expresivos café oscuro con *catchlights***, **cejas pobladas gris-marrón arqueadas con picardía de chef tradicional veterano**, sonrisa cómplice segura con dientes blancos superiores, **estrictamente `2` brazos marfil (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~59 s`):**
   - **~34 % (`20 s`) Don Patacón físico:** `S01` (atrapado agrietándose en migas bajo la pataconera + brillo grasoso), `S03` (truco del plátano 100 % verde + corte grueso + fuego bajito), `S09` (Estado C disco dorado ultra crocante dándose golpecitos secos *TOK-TOK*), `S11` (Estado C `3/4` lanzando el doble debate continental: `¿patacones o tostones?` + `¿hogao, suero o guacamole?`).
   - **~32 % (`19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: corte en trozos gruesos de `4 cm` + 1ª fritura suave en burbujas finas + prueba del tenedor entrando como mantequilla), `S06` (pataconera aplastando en caliente hasta disco parejo sin una grieta), `S08` (`S08a/b`: baño relámpago en agua de ajo + sacudida + 2ª fritura dorándose crujiente + escurrido en rejilla con lluvia de sal marina), `S10` (Clímax ASMR `0.7 s` silencio: manos reales partiendo el patacón dorado en dos con un *CRAAACK* atronador y esquirlas volando junto al hogao humeante).
   - **~34 % (`20 s`) Dúo Don Patacón + Don Ajo:** `S02` (diagnóstico del fuego alto frente al patacón fallido desbaratado y aceitoso), `S05` (urgencia cómica frente a la pataconera: ¡aplastar EN CALIENTE!), `S07` (el giro viral frente al tazón de agua con ajo machacado y sal + sartén caliente atrás), `S12` (**Twist Arquetipo 2 — Autocanibalismo / Mordisco Cómico:** Don Ajo le pone hogao rojo brillante a un patacón inanimado del plato y le pega tremendo mordisco *CRAAACK* en la cara de Don Patacón + corte en bucle directo a `S01`, 100 % fresco y distinto a `P024`–`P027`).
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar exactamente la misma cocina tradicional soleada (`4500K`, ventana izquierda, fondo atemporal sin adornos estacionales).
   - `S04`, `S06`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C dorado crocante), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:**
     - `S09` encadena **`Frame S08` + `Frame S07`** (textura dorada ámbar ultra crocante con bordes ondulados y rejilla/tabla de `S08` + identidad facial exacta y anatomía de Don Patacón de `S07`).
     - `S10` adjunta solo **`Frame S08`** (100 % inanimado para el *CRAAACK* ASMR macro).
     - `S11` encadena **`Frame S09` + `Frame S10`** (Estado C dorado de Don Patacón en `3/4` + textura real partida y cuencos de hogao/suero de `S10`).
     - `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`** (Estado C de Don Patacón en la tabla festiva de `S11` + Don Ajo mordiendo felizmente un patacón inanimado con hogao).
6. **Checklist de Storyboard (`18/18` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes (revisar con *zoom-crop* `L20` especialmente `S01_END`, `S05` y `S12`); cero fusión de extremidades en dúos; cero caras en plátanos, ajos o patacones secundarios.
   - [ ] Cero textos, logos ni marcas grabadas en la pataconera de madera, tabla, cuencos o botellas.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; **`25 %` de aire superior** en `S11` y `S12`; rostro en **`3/4` hacia cámara** en `S11`; **`0.7 s` de ASMR puro** al inicio de `S10` (portada #2 limpia sin texto).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `ANCHOR_01`: Estación Principal — Tabla Gruesa de Nogal en Cocina Tradicional Soleada
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic Latin home kitchen workstation. A thick, completely plain smooth dark walnut wood cutting board (no engraved text, no logos, no juice grooves) resting on a honed dark charcoal stone counter filling the lower foreground. Soft golden morning window light coming from the back-left (4500K) casting clean warm rim highlights, with softly blurred green potted kitchen herbs and warm matte cream-tile backsplash far out of focus behind. 50mm f/2.0 lens, shallow creamy depth of field, photorealistic, empty clean board, no hands, no food, no text, no watermark.
```

### `ANCHOR_02`: Estación de Fritura — Sartén Honda / Caldero de Hierro con Aceite Limpio sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a wide, deep, heavy matte-black seasoned cast-iron deep skillet / Dutch oven pot filled one-third deep with clean shimmering pale-golden vegetable frying oil resting on a modern gas stove burner (low calm gentle heat, smooth clean oil surface). Keep the exact same warm sunlit rustic kitchen background, morning window light from back-left (4500K), blurred green potted herbs, and warm matte cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean oil pan, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Escurrido y Servicio — Rejilla Metálica y Tabla de Servir
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot on the dark walnut counter from ANCHOR_01 featuring a clean plain warm wooden serving platter beside a sleek stainless-steel wire cooling rack resting over a simple dark baking tray (completely plain smooth surfaces, no text, no logos). Keep the exact same warm sunlit kitchen lighting (4500K), window light from back-left, blurred green herbs, and warm cream-tile backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean rack and platter, no hands, no food, no text.
```

### `CHARACTER_ANCHOR`: Protagonista "Don Patacón" (Estado Base Trozo Grueso de Plátano Verde Pelado)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar luz y fondo exactos)*
```text
Vertical 9:16 tight full-body hero portrait on the softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 58-62% of the vertical frame height. A single chunky, stout upright thick-cut cylindrical medallion of fresh peeled raw green plantain (smooth matte pale creamy yellow-green starchy plantain flesh with subtle authentic pale natural seed-core grain across the front center, clean smooth cylindrical top and bottom edges, compact solid silhouette with ZERO loose peel strips and NO accessories), Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy hazel-amber eyes with bright circular catchlights, thick expressive dark-olive-brown eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue showing lively charismatic personality, short pale creamy-plantain arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Ajo" (Cabeza de Ajo Criollo Sabio y Pícaro)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen background from ANCHOR_01, character filling 48-52% of the vertical frame height. A single plump, stout, compact whole fresh Latin garlic bulb (smooth glossy papery ivory-white outer skin with subtle dusty lavender-purple vertical lobe creases and a short neat trimmed stubby stem tip on top, solid compact silhouette with ZERO loose flaking papery bits and NO hats or clothes), Pixar-style 3D photorealistic rendering. Expressive dark warm-brown eyes with bright circular catchlights, thick mischievous arched warm-brown eyebrows of a witty seasoned traditional chef, clever confident smirk with neat white upper teeth, short ivory-white arms ending strictly in 4 fingers per hand (one hand resting confidently on hip), and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with bold streetwise chef charisma, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

---

## 3. Mapa Cronométrico de Producción (`~59 s` · `12` clips Flow $\rightarrow$ `15` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor paisa pan-latino) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Patacón físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_01` *(y `S01` $\rightarrow$ `S01_END`)* | **Patacón:** *"¡AAAH! ¿Me aplastas y me desbarato en migas... o te quedo chorreando aceite?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Patacón + Ajo** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Ajo:** *"¡Pues claro! Lo fríes a fuego alto: se quema afuera y queda crudo adentro."* |
| **`S03`** | `S03` (`~5.0 s`) | Don Patacón físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Patacón:** *"Ojo pues: plátano bien verde, trozos gruesos y primera fritura suave para ablandarlo."* |
| **`S04`** | `S04a/b/c` (`~1.6 s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Patacón (VO):** *"Trozos gruesos parejos, / aceite suave seis minutos / y el tenedor entra como mantequilla."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo Pataconera** | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Ajo:** *"¡Ponga cuidado! Aplástalos EN CALIENTE de una; si se enfrían, se parten todos."* |
| **`S06`** | `S06` (`~4.0 s`) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S06` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Patacón (VO):** *"Presión firme y pareja: disco delgadito sin una sola grieta."* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo · Giro Agua con Ajo** | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Ajo:** *"¡Truco secreto! Dos segundos en agua con ajo y sal, sacudes y ¡aceite caliente!"* |
| **`S08`** | `S08a/b` (`~2.4 s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_03` *(SIN personaje)* | **Patacón (VO):** *"Ese baño sella y burbujea al instante... / salen doraditos con lluvia de sal."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Patacón **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Patacón:** *"¡Mírame esta belleza dorada! Parejito, cero grasa en los dedos y suena a tostada."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR CRAAACK partiendo patacón)* **Patacón (VO):** *"Oye cómo cruje ese borde... ¡puro oro crocante, cero grasa!"* |
| **`S11`** | `S11` (`~5.0 s`) | Don Patacón **Estado C `3/4` · Debate** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S09` + `Frame S10`** *(L17!)* | **Patacón:** *"Debate serio hoy: ¿patacones o tostones... y con hogao, suero costeño o guacamole?"* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo · Twist Mordisco Hogao (Arquetipo 2)** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `CHARACTER_ANCHOR_2`** *(L17!)* | *(0.0–0.4 s CRAAACK mordisco Don Ajo)* **Patacón:** *"¡EY, DON AJO! ¡¿Te estás comiendo a mi primo con hogao?! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **18 fotos** (`5` anclas + `13` fotos de escena) antes de animar `1` solo clip. En `Omni 1.2 Flash`, prueba primero en `720p`, usa edición conversacional si falla *lip-sync* o dedos, y haz *upscale* final a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK DE DESASTRE: ¡Desbaratado en Migas y Chorreando Aceite!
*Guion:* 13 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, dramatic comedic medium macro shot on the dark walnut cutting board from ANCHOR_01, in the middle of a disastrous failed patacón smash: an open plain natural wooden pataconera press (completely smooth plain wood, NO engraved text, NO logos) is hovering slightly pressed down from above-right over a messy crumbled plantain disaster, with broken dry chalky pale raw plantain crumbles scattered around and glossy dark greasy oil smudges pooling on the board (strictly inanimate broken crumbles, NO faces, NO eyes, NO limbs). Trapped in comedic panic in the center foreground, Don Patacón (keeping the exact facial identity, huge hazel-amber eyes, and olive-brown eyebrows from CHARACTER_ANCHOR, now in State A: deeply cracked splitting dry chalky pale raw outer edges flaking tiny crumbs with shiny messy oil drops glistening on his cheeks and scorched brown spots on his rim, horrified wide-eyed expression) throws both arms upward pushing frantically against the descending wooden press lid, mouth wide open mid-scream. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot). Keep face and action cleanly above y = 1420 px. Warm 4500K morning window light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same cracked, crumbling, greasy-spotted State A Don Patacón character, hovering wooden pataconera lid, and walnut board disaster from S01 in the exact same lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Patacón's panicked screaming face: huge mouth wide open mid-shout showing white upper teeth and pink tongue, huge glossy hazel-amber eyes bulging in comedic terror straight into the camera lens, deep dry cracks along his pale rim and shiny oil droplets glinting on his cheek, and strictly 2 arms pushing frantically upward at the lower/side frame edges (strictly 2 arms ONLY, NO extra limbs, faceless scattered plantain crumbs behind). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Patacón's screaming face (S01_END) and whipping back rapidly with energetic shake from 0.0s to 0.8s to reveal him panicked under the heavy wooden pataconera press cracking apart on the greasy walnut board (S01). Anchor lock: Don Patacón stays cracked pale-chalky greasy-spotted State A (NEVER golden crispy fried patacón). Action: IMMEDIATELY at 0.0s Don Patacón is screaming at full volume, pushing wildly upward with both arms as the wooden press presses down slightly causing tiny dry pale plantain crumbs to flake off his cracked edges and shiny oil drops to shimmer on the board. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy with tight lip-sync: "¡AAAH! ¿Me aplastas y me desbarato en migas... o te quedo chorreando aceite?!" Audio: explosive urgent shout from frame 0 + dry snapping crumble cracks and wooden press creak foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Diagnóstico: Don Ajo Señala el Error del Fuego Alto
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut cutting board from ANCHOR_01. On the left filling 44% of frame height, Don Patacón (CHARACTER_ANCHOR, clean smooth thick peeled raw green plantain medallion) hunches his shoulders nervously hugging his cheeks in guilty embarrassment. On the right filling 42% of frame height, Don Ajo (CHARACTER_ANCHOR_2, plump ivory-white garlic bulb with subtle lavender creases and mischievous chef eyebrows) leans forward lecturing him with one hand on his hip and the other pointing sharply down at a plain white ceramic plate between them holding a sad ruined patacón broken into dry burnt-edged chalky greasy fragments (strictly inanimate broken food, NO faces). Warm 4500K kitchen with blurred green herbs from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in framing Don Ajo and Don Patacón flanking the white plate with the crumbled greasy failed patacón. Anchor lock: Don Ajo stays plump ivory-lavender garlic bulb; Don Patacón stays clean smooth raw green plantain medallion; exact 2 arms and 2 legs per character without merging. Action: Don Ajo lectures Don Patacón briskly, tapping the plate rim with his pointing finger on "fuego alto" and contrasting outside-vs-inside with expressive hand gestures while Don Patacón grimaces guiltily. Voice starts at 0.15s: bold witty raspy mature Latin American Spanish male voice (Don Ajo) with crisp lip-sync: "¡Pues claro! Lo fríes a fuego alto: se quema afuera y queda crudo adentro." Audio: light crisp ceramic plate tap on walnut board and quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: Plátano 100 % Verde, Trozos Gruesos y Primera Fritura Suave
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, lively medium close-up on the dark walnut butcher board from ANCHOR_01. Resting neatly across the foreground board is one whole firm deep emerald-green unripe green plantain (100% vibrant dark green skin, ZERO yellow or black spots) alongside four freshly cut thick 4-centimeter peeled raw green plantain cylinders lined up neatly (strictly inanimate plantains, NO faces, NO eyes). Standing proudly right behind the fresh plantain chunks, Don Patacón (CHARACTER_ANCHOR, clean thick peeled raw green plantain medallion) leans forward with huge sparkling hazel-amber eyes and a confident charismatic teaching grin, tapping the firm deep-green whole plantain with one hand while showing the thick chunk height between thumb and index finger with his other hand. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), keep face cleanly above y = 1420 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth energetic push-in toward Don Patacón teaching proudly beside the deep-green unripe plantain and thick peeled plantain chunks on the walnut board. Anchor lock: Don Patacón keeps clean raw green plantain medallion texture and exact 2 arms (4 fingers) and 2 legs (3 toes). Action: Don Patacón taps the vibrant green plantain emphatically on "plátano bien verde", measures a thick chunk proudly in the air on "trozos gruesos", and sweeps his palm gently downward on "primera fritura suave para ablandarlo". Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Patacón) with crisp lip-sync: "Ojo pues: plátano bien verde, trozos gruesos y primera fritura suave para ablandarlo." Audio: firm hollow tap on fresh green plantain skin and warm quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1: Corte Grueso, Fritura Suave y Prueba del Tenedor (SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py` · Regla `L06`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16 ultra-crisp commercial food photography macro on the dark walnut cutting board from ANCHOR_01 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real human chef hands hold a gleaming stainless-steel chef's knife suspended cleanly 2 centimeters above a whole peeled pale creamy-green firm unripe plantain resting straight on the walnut board ready to slice thick 4-centimeter cylindrical chunks, with one fresh deep-green unpeeled plantain blurred slightly behind. Warm 4500K side window light highlighting crisp starchy texture, 50mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic crisp culinary B-roll structured in 3 sharp visual beats inside 5s for jump-cutting: (0.0-1.6s) gleaming chef's knife cleanly slicing the whole peeled green plantain into thick even 4cm cylindrical medallions on the walnut board; (1.6-3.3s) macro into the cast-iron skillet from ANCHOR_02 with thick plantain chunks gently poaching/frying in calm medium-low oil surrounded by tiny delicate steady shimmering bubbles (ZERO dark burning, soft pale-gold softening); (3.3-5.0s) a stainless fork gently poking a softened warm pale-yellow plantain chunk as the tines glide effortlessly inside like soft butter. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice speaking briskly with clean micro-pauses between beats: "Trozos gruesos parejos, aceite suave seis minutos y el tenedor entra como mantequilla." Audio: crisp rhythmic chef knife blade cuts on walnut wood, soft calm oil bubble purr, and delicate tender fork poke foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~5.0 s`) — Dúo en la Tabla: ¡Aplástalos EN CALIENTE Antes de Que Endurezcan!
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, energetic comedic two-shot on the dark walnut cutting board from ANCHOR_01. Centered slightly back on the board sits an open clean plain natural-wood Colombian pataconera press lined with a crisp square of clear food wrap, holding one freshly pre-fried steaming soft pale-golden plantain chunk right in the center ready to press (strictly inanimate chunk, completely plain smooth wooden press with ZERO engraved text or logos). On the left foreground filling 42% of frame height, Don Patacón (CHARACTER_ANCHOR, clean thick raw green plantain medallion) looks wide-eyed leaning eagerly toward the steaming pataconera; on the right foreground filling 44% of frame height, Don Ajo (CHARACTER_ANCHOR_2, plump ivory-lavender garlic bulb) points urgently at the steaming chunk with his right hand while slapping his left palm downward in an authoritative "press it right now while hot!" gesture with intense chef eyebrows. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy medium close-up pushing gently toward Don Ajo giving urgent culinary orders beside the open wooden pataconera holding the steaming soft pale-golden plantain chunk. Anchor lock: Don Ajo stays plump ivory-lavender garlic bulb; Don Patacón stays clean thick raw green plantain medallion; exact 2 arms and 2 legs per character without merging. Action: Don Ajo raises one warning finger sharply on "¡Ponga cuidado!", presses both palms downward decisively on "Aplástalos EN CALIENTE de una", and waves his hands dramatically mimicking snapping in half on "se parten todos" while Don Patacón nods rapidly watching the steam rise. Voice starts at 0.15s: bold witty raspy mature Latin American Spanish male voice (Don Ajo) with crisp lip-sync: "¡Ponga cuidado! Aplástalos EN CALIENTE de una; si se enfrían, se parten todos." Audio: soft warm steam hiss and crisp wooden pataconera hinge tap on walnut board, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~4.0 s`) — Food Porn VO #2: Aplastado Perfecto Sin Una Sola Grieta (SIN Personaje)
*Guion:* 10 palabras

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-satisfying commercial food photography close-up on the dark walnut board from ANCHOR_01 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real human hands fold the clear parchment/wrap sheet over a steaming softened pale-golden pre-fried plantain chunk sitting on the plain smooth wooden pataconera base, holding the hinged wooden top paddle poised cleanly just above it ready to press firmly downward (completely plain smooth hardwood press, NO engraved text, NO logos). Warm 4500K morning side backlight catching delicate steam wisps, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: hypnotic tactile food-porn macro tracking real human hands lowering the plain wooden pataconera lid smoothly and pressing firmly down on the steaming softened plantain chunk, then lifting the wooden lid and peeling back the clear sheet to reveal a super clean, smooth, even 4mm-thick round pale-golden pressed patacón disc with tidy intact edges and ZERO broken cracks or crumbs. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Presión firme y pareja: disco delgadito sin una sola grieta." Audio: deeply satisfying soft wooden press squeeze-thump, gentle parchment rustle, and warm kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Dúo · EL GIRO VIRAL: ¡Dos Segundos en Agua con Ajo y Sal!
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, lively comedic two-shot on the counter right beside the deep black cast-iron skillet with clean shimmering hot oil from ANCHOR_02 in the upper-back middle. Centered right in front of the characters stands a gleaming plain clear glass bowl filled with crystal-clear water infused with rustic crushed fresh garlic cloves and glistening sea salt crystals visible inside (completely plain glass, NO text, NO faces on garlic cloves inside the water). On the front-right filling 43% of frame height, Don Ajo (CHARACTER_ANCHOR_2, plump ivory-lavender garlic bulb) beams with triumphant chef pride, gesturing grandly with one hand toward the garlic-salt water bowl and raising two fingers ("2 seconds!") with the other; on the front-left filling 44% of frame height, Don Patacón (CHARACTER_ANCHOR, clean thick raw green plantain medallion keeping exact facial identity and eyes) stares wide-eyed with jaw dropped in hilariously amazed disbelief at the bowl of garlic water. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy warm push-in framing proud Don Ajo revealing the clear bowl of crushed garlic-salt water beside wide-eyed Don Patacón with the shimmering cast-iron oil skillet behind. Anchor lock: Don Ajo stays plump ivory-lavender garlic bulb; Don Patacón keeps exact facial identity and raw plantain body; exact 2 arms and 2 legs per character without merging. Action: Don Ajo flashes two fingers proudly on "Dos segundos en agua con ajo y sal", flicks both hands briskly shaking off imaginary drops on "sacudes", and points boldly back toward the shimmering hot skillet on "¡aceite caliente!" while Don Patacón's eyebrows shoot up in awe. Voice starts at 0.15s: bold witty raspy mature Latin American Spanish male voice (Don Ajo) with crisp lip-sync: "¡Truco secreto! Dos segundos en agua con ajo y sal, sacudes y ¡aceite caliente!" Audio: bright crystalline glass-bowl water chime-ripple and distant gentle hot-oil shimmer, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Baño Relámpago, Burbujeo Dorado y Sal Marina (`Estado C`, SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_03` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing commercial food porn macro shot on the dark walnut counter from ANCHOR_03 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Gleaming stainless-steel kitchen tongs lift a magnificent, freshly fried, crisp golden-amber Colombian patacón disc with delicate wavy toasted edges and dry blistered crunchy texture onto the stainless wire cooling rack over the wooden platter from ANCHOR_03 (joining two other gleaming golden-amber inanimate patacones resting cleanly on the rack), while delicate hot steam wisps rise and sparkling coarse white sea salt flakes begin falling gently onto the golden crust in warm 4500K morning backlight. Zero oil puddles, ultra-crispy golden tostada texture, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: mouthwatering high-end culinary B-roll in 2 sharp visual beats inside 5s for jump-cutting: (0.0-2.5s) crisp macro of stainless tongs briefly dipping a flat pressed plantain disc into clear garlic-salt water, shaking off excess moisture cleanly, and lowering it into shimmering hot oil where lively golden-amber bubbles immediately seal and crisp the edges into radiant deep gold; (2.5-5.0s) stainless tongs lifting the dry, crisp golden-amber wavy-edged patacones cleanly onto the stainless wire cooling rack from ANCHOR_03 as fingertips sprinkle sparkling white sea salt flakes over them with warm aromatic steam rising. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice with a crisp pause at 2.4s: "Ese baño sella y burbujea al instante... salen doraditos con lluvia de sal." Audio: quick water dip-shake into lively joyful crisp frying sizzle ("TSSSSS!"), followed by crisp metallic wire-rack set-down clink and sparkling coarse salt sprinkle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Patacón `Estado C` Dorado Ultra Crocante (`L17`)
*Guion:* 14 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo verde-pálido. Adjuntar **`Frame S08` + `Frame S07`** (la textura dorada ámbar ultra crocante con bordes ondulados y rejilla/tabla de `S08` + la identidad facial exacta y anatomía de Don Patacón de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up on the clean wooden serving platter and stainless wire rack from Frame S08, resting beside two freshly fried inanimate golden-amber crispy patacones (strictly NO faces on surrounding patacones). Standing proudly in the hero foreground, Don Patacón (keeping strictly the exact facial identity, huge sparkling hazel-amber eyes, thick expressive dark-brown eyebrows, wide charismatic grin, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now 100% transformed into State C matching the exact cooked patacones from Frame S08: a radiant, crisp, slightly wider flattened golden-amber fried patacón disc body with authentic wavy crispy toasted ridges, dry micro-blistered golden crunch texture, and tiny sparkling sea salt crystals on his shoulder rim — ZERO raw green plantain flesh, ZERO soggy grease puddles, ZERO chalky cracks) strikes a triumphant proud hero pose tapping his crispy golden edge lightly with two fingers and flashing a dazzling beaming smile. Warm 4500K morning rim light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth radiant hero push-in admiring Don Patacón in his crispy State C golden-amber fried patacón armor on the wooden serving platter. Anchor lock: Don Patacón keeps his exact dry crispy golden-amber wavy-edged patacón body from Frame S08 (NEVER reverting to raw pale green plantain State B or cracked State A). Action: Don Patacón puffs his chest out proudly, flashes his clean dry fingertips showing zero grease on "cero grasa en los dedos", and gives two brisk hollow dry taps against his golden toasted rim on "suena a tostada" with a beaming charismatic grin. Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Patacón) with crisp lip-sync: "¡Mírame esta belleza dorada! Parejito, cero grasa en los dedos y suena a tostada." Audio: crisp dry hollow tostada-like finger tap ("TOK-TOK-CRACK!") and warm steam whisper, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): ¡El Crujido de Oro Sin Una Gota de Grasa! (SIN Personaje)
*Guion:* 10 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí · Regla `L21`)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate extreme macro food porn close-up over the wooden serving platter from Frame S08 (strictly 100% real inanimate food, NO character, NO face, NO eyes, NO limbs anywhere). In razor-sharp center foreground, two clean real human hands hold a large, thick, freshly fried ultra-crispy golden-amber Colombian patacón disc dusted with tiny sea salt crystals right in front of the lens, thumbs poised cleanly on the center ready to snap it straight in half—while softly out of focus right below on the platter sit a small rustic ceramic bowl of glossy steaming red Colombian hogao (sautéed tomato and green scallion sauce) and a tiny white bowl of creamy suero costeño. Warm 4500K morning sunbeams catching the crispy golden wavy crust and wisps of steam, 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: razor-sharp stationary macro close-up holding crisp focus on the two real human hands snapping the thick golden-amber crispy patacón cleanly in half in center frame above the platter with hogao and suero costeño. Action: from 0.0s to 0.7s, ZERO voice—the hands snap the crisp golden patacón straight down the middle in real time, sending tiny golden crispy shards popping gently into the air and revealing dry golden crispy exterior edges with tender steaming plantain heart inside in an earth-shaking crystal-clear ASMR CRACK. At 0.7s the proud narrator voice enters smoothly as the hands dip one crisp half slightly toward the glossy red hogao. Voice starts at 0.7s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice: "Oye cómo cruje ese borde... ¡puro oro crocante, cero grasa!" Audio: 0.0s to 0.7s thunderous ultra-crisp glass-like fried patacón snap ASMR CRUNCH ("CRAAACK-CRUNCH!") in total vocal silence, then dry clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Estado C `3/4` + Doble Debate Continental (`L17`, `L21/L22`)
*Guion:* 13 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior**, adjuntar **`Frame S09` + `Frame S10`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S09` + `Frame S10`):**
  ```text
  Vertical 9:16, vibrant joyful traditional Latin feast medium close-up on the wooden serving platter from Frame S09 (preserve generous 25% empty warm kitchen headroom above). Arranged appetizingly across the middle-right platter sit freshly fried inanimate crispy golden-amber patacones surrounding three small rustic plain ceramic dipping bowls holding glossy red Colombian hogao with green scallions, thick creamy white suero costeño, and bright vibrant chunky green guacamole (100% inanimate surrounding food and bowls, NO faces, NO eyes, NO text). Standing proudly in the front-left foreground in a clear 3/4 view facing camera, Don Patacón (strictly State C crisp golden-amber wavy-edged fried patacón disc from Frame S09, NEVER raw green plantain) leans playfully toward the viewer raising one curious eyebrow and pointing straight into the lens in a fun debate challenge. Strictly 2 arms (4 fingers), 2 legs (3 toes), keep face cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Patacón in clear 3/4 view directly addressing the viewer on the wooden serving platter flanked by inanimate golden patacones and the three bowls of hogao, suero costeño, and guacamole. Anchor lock: Don Patacón keeps his exact State C crisp golden-amber wavy-edged fried patacón body; preserve top 25% headroom. Action: Don Patacón leans playfully forward pointing straight into the lens on "¿patacones o tostones...", then gestures smoothly ticking off the three bowls with lively expressive eyebrows delivering the topping debate. Voice starts at 0.15s: consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Patacón) with crisp lip-sync: "Debate serio hoy: ¿patacones o tostones... y con hogao, suero costeño o guacamole?" Audio: subtle crisp patacón clink on wooden platter and quiet warm kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Twist Final (Arquetipo 2): ¡Don Ajo Se Come al Primo con Hogao! + Corte en Bucle (`L17`)
*Guion:* 12 palabras *(cierre 100 % fresco y distinto a `P024`–`P027`: `0.0–0.4 s` mordisco ASMR de Don Ajo + grito de Don Patacón cortando directo hacia `S01` sin silencio final)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S11` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*. Mantener **`25 %` de aire superior**. **Solo habla Don Patacón** para *lip-sync* 100 % limpio mientras Don Ajo pega el mordisco cómico.

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, hilarious explosive comedy climax keeping the exact warm wooden serving platter with inanimate crispy golden patacones and the three small bowls of red hogao, white suero costeño, and green guacamole from Frame S11, preserving generous 25% empty kitchen headroom above. On the front-left of the platter (44% frame height), Don Patacón (strictly State C crisp golden-amber wavy-edged fried patacón disc from Frame S11) throws both arms wide up in the air in wide-eyed horrified comedic outrage, mouth wide open mid-scream staring over toward the right. Standing happily right beside him on the front-right (43% frame height, clearly separated with zero overlapping limbs), Don Ajo (from CHARACTER_ANCHOR_2, plump ivory-lavender garlic bulb) closes his eyes in pure bliss holding a small crisp inanimate golden patacón generously heaped with glossy red Colombian hogao up to his wide-open mouth, right in the middle of taking a giant triumphant bite (with one tiny playful dot of red hogao on his cheek; strictly inanimate bitten patacón, NO face on it). Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, keep faces cleanly above y = 1400 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming onto shocked Don Patacón and blissfully chomping Don Ajo on the wooden platter, cutting abruptly mid-scream with ZERO silence at the end for an instant seamless loop back to S01. Anchor lock: Don Patacón stays State C crisp golden-amber fried patacón disc; Don Ajo stays plump ivory-lavender garlic bulb; exact 2 arms and 2 legs per character without merging. Action: from 0.0s to 0.4s Don Ajo takes a huge ecstatic crunching bite straight into the inanimate hogao-topped golden patacón with tiny crispy crumbs flying and chews happily grinning; at 0.35s Don Patacón throws both arms wildly toward Don Ajo shouting in hilarious horrified outrage until the final frame cuts sharply mid-shout. Voice starts at 0.35s (ONLY Don Patacón speaks for razor-sharp lip-sync): consistent energetic charismatic expressive young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy: "¡EY, DON AJO! ¡¿Te estás comiendo a mi primo con hogao?! ¡NOOO!" Audio: 0.0s to 0.4s loud joyful ultra-crispy patacón bite ("CRAAACK-CHOMP!") followed immediately by explosive comic shouting ending abruptly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje y Validación (`personajes-cocina-3d`)

Una vez aprobadas **`18 / 18` fotos** (`5` anclas + `13` fotos de escena) y descargados los clips `S01.mp4`..`S12.mp4` en `projects/P028_patacones_crujientes_ajo/assets_flow/`:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P028_patacones_crujientes_ajo

# 2. Etalonaje inteligente: pale_pop en S01-S07 (plátano verde, Don Ajo marfil y agua cristalina) y golden_pop desde S08 (patacones dorados y hogao)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P028_patacones_crujientes_ajo --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P028_patacones_crujientes_ajo

# Nota de vigilancia post-P027: revisar si algún clip termina hablando a < 80 ms del final (`dur - last_speech_s < 0.08`)
# y, de ser así, añadir 150–180 ms de respiro (`tpad=stop_mode=clone` + `apad`) antes de renderizar.

# 4. Completar assemble.py (SHOTS incl. jump-cuts S04a/b/c y S08a/b + CAPTIONS) -> check -> render
python3 projects/P028_patacones_crujientes_ajo/assemble.py
npx hyperframes check projects/P028_patacones_crujientes_ajo
npx hyperframes render projects/P028_patacones_crujientes_ajo --quality delivery --output projects/P028_patacones_crujientes_ajo/renders/P028_patacones_crujientes_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 ASMR CRACK)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P028_patacones_crujientes_ajo/renders/P028_patacones_crujientes_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P028_patacones_crujientes_ajo/renders/P028_patacones_crujientes_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P028_patacones_crujientes_ajo/renders/P028_patacones_crujientes_final.mp4 --at 00:XX.X
```
