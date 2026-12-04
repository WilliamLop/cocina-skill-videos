# Guía Maestra de Generación en Google Flow — Episodio `P025`: Buñuelos Navideños Crujientes por Fuera y Aireados por Dentro (¡Sin Explotar en el Aceite!) 🎄🧀🔥

- **Fecha:** 2026-11-18
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario — Especial Navidad*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P025_bunuelos_navidenos_crujientes/`
- **Duración objetivo:** **`~59.00 segundos`** *(`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con jump-cuts `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Alta Retención + Educación Real):** **Misión Novena en Casa + Física Real del Buñuelo + Twist Familiar.** Enseña paso a paso la proporción exacta (`1:1` queso costeño seco molido y mezcla de almidón de yuca + fécula), el boleo suave sin grietas, la calibración con *bolita testigo* (`10 s` en aceite tibio `~160–165 °C`) y por qué **jamás se revuelven al inicio** para que giren solos.
- **Perfiles Vocales:**
  - **Don Buñuelo (Protagonista + Narrador VO):** Voz masculina latina ágil, cálida, pícara y muy expresiva (`energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice`, 70 % español latino universal / 30 % sabor paisa).
  - **Don Queso Costeño (2º Personaje — Tío Exigente y Gruñón de Novena):** Voz masculina madura, rasposa, seca y regañona (`gruff raspy opinionated older Latin American Spanish uncle male voice`) para máximo contraste en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` *(aplica `pale_pop` en `S01–S07` para mantener blanca y apetitosa la masa cruda con queso sin amarillearla, y `golden_pop` desde `S08–S12` para encender la corteza dorada ámbar de los buñuelos recién fritos).*

---

## 1. Biblia del Episodio, Ciencia Culinaria y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del Buñuelo Colombiano (cero gags reciclados):**
   - **El error real (`S01`–`S02`):** Usar queso húmedo/blando en lugar de queso costeño seco bien molido, apretar la masa al bolear dejando grietas, o echar los buñuelos en aceite hirviendo (`>175 °C`). El aceite demasiado caliente sella la corteza al instante mientras el vapor interno queda atrapado $\rightarrow$ **el buñuelo explota como volcán**, salpica la cocina y queda crudo o duro como piedra.
   - **La receta educativa paso a paso (clara, visual y replicable):**
     1. **Proporción exacta 1:1 (`S03`–`S04`):** `250 g` de queso costeño seco finamente rallado/molido + `250 g` de mezcla seca (mitad fécula de maíz + mitad almidón de yuca) + `1` huevo + `1 cda` azúcar + `1 cdita` polvo de hornear + chorritos de leche fría hasta formar masa suave que **no se agriete**.
     2. **Boleo suave sin apretar (`S04c`):** Esferas lisas y sin grietas; si quedan fisuras, entra aceite o estallan.
     3. **Calibración con bolita testigo (`S05`–`S06`):** Aceite abundante en olla honda a fuego medio-bajo (`~160–165 °C`). Echar **1 bolita pequeña testigo**: debe subir a la superficie en **10–12 segundos** rodeada de burbujas finas. Si sube en 2 segundos, el aceite está muy caliente.
     4. **Cero espumadera al inicio (`S07`–`S08`):** Deslizar con cuidado y **no moverlos**: por física de aire y temperatura, los buñuelos **se voltean solos** y doran parejo en tono ámbar dorado en `6–8 minutos`. Escurrir sobre papel absorbente.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Buñuelo"**
   - **Diseño anti-deformación de alta expresividad:** Una esfera compacta y robusta de masa cruda de buñuelo estilo Pixar (masa blanca-crema suave con finísima textura granulada de queso blanco rallado, sin grietas ni piezas sueltas flotantes), **ojos grandes color miel-ámbar con *catchlights* luminosos**, **cejas gruesas marrón cálido ultra expresivas**, boca ancha muy elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Agrietado y medio reventado por el aceite hirviendo, con manchas oscuras tostadas de salpicadura y expresión de terror cómico.
     - **Estado B (`S02`, `S03`, `S05`, `S07`):** Esfera lisa, limpia, blanca-crema de masa cruda perfecta.
     - **Estado C (`S09`, `S11`, `S12`):** Transformado en **buñuelo navideño perfecto**: corteza esférica **dorada ámbar con micro-burbujas crocantes** (*blistered golden-amber crust*) brillante, seca al tacto y humeante por dentro.
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Don Queso Costeño"**
   - Un **bloque compacto y anguloso de queso blanco costeño artesanal** (superficie mate ligeramente granulada y firme de queso prensado, color blanco marfil limpio), **cejas pobladas gris-crema fruncidas de tío exigente**, ojos café expresivos, bigote corto opcional hecho del mismo relieve blanco o cejas muy marcadas (cero accesorios de tela ni sombreros que muten), boca gruñona muy expresiva, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~59 s`):**
   - **~34 % (`20 s`) Don Buñuelo sufriendo/viviendo la acción:** `S01` (reventado en el aceite caliente), `S03` (regla 1:1 en el mesón), `S09` (Estado C dorado perfecto), `S11` (Estado C `3/4` lanzando pregunta debate de novena).
   - **~32 % (`19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: rallar queso + mezclar polvos/huevo/leche + bolear esferas lisas), `S06` (bolita testigo subiendo en `10 s` en aceite tibio), `S08` (`S08a/b`: buñuelos girando solos en aceite + sacando a papel absorbente), `S10` (Clímax ASMR: dedos partiendo buñuelo crocante con *CRUNCH* y vapor).
   - **~34 % (`20 s`) Dúo Don Buñuelo + Don Queso Costeño:** `S02` (diagnóstico del queso aguado + aceite hirviendo), `S05` (calibrando la olla frente a la bolita testigo), `S07` (frenando la espumadera antes de tiempo), `S12` (twist navideño de la novena + corte en bucle).
5. **Candado Crítico de Continuidad (`L17` + Estado C + Estética Navideña Limpia):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar la misma cocina cálida `4500K`.
   - **Control estético navideño:** Luces cálidas doradas en *bokeh* muy suave al fondo + ramita discreta de pino/canela desenfocada en la esquina lejana; **cero luces rojas/verdes tiñendo la comida**, **cero textos navideños** alucinados.
   - `S04`, `S06`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C dorado), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` blanco crudo:**
     - `S09` encadena **`Frame S08` + `Frame S07`** (buñuelos dorados escurriendo de `S08` + identidad facial/anatomía de Don Buñuelo de `S07`).
     - `S11` encadena **`Frame S09` + `Frame S10`** (Estado C dorado de Don Buñuelo + miga/corteza real de `S10`).
     - `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`**.
6. **Checklist de Storyboard (`18/18` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes; cero fusión de extremidades en dúos; cero caras en buñuelos o quesos secundarios.
   - [ ] Cero textos, logos ni etiquetas en ollas, platos navideños o envases.
   - [ ] Tercio inferior (`top > 1420 px`) despejado para subtítulos; **`25 %` de aire superior** en `S11` y `S12`; rostro en **`3/4` hacia cámara** en `S11`; **`0.7 s` de ASMR puro** al inicio de `S10` (portada #2 limpia).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `ANCHOR_01`: Estación Principal — Cocina Cálida con Acento Navideño Sutil
```text
Vertical 9:16, tight medium close-up of a sunlit warm rustic kitchen workstation. A completely plain smooth dark walnut wood and honed stone counter surface (no engraved text, no logos, no grooves) filling the lower foreground. Warm golden morning window light coming from the back-left (4500K) casting clean rim highlights, with a softly blurred deep background featuring subtle warm golden fairy bokeh lights out of focus and a tiny natural green pine sprig with whole cinnamon sticks far out of focus on the back edge (strictly NO bright red or green color cast on the counter). 50mm f/2.0 lens, shallow creamy depth of field, photorealistic, empty clean surface, no hands, no food, no text, no watermark.
```

### `ANCHOR_02`: Estación de Fritura — Olla Honda con Aceite Limpio sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a deep, wide, clean brushed stainless-steel stockpot filled halfway with clear shimmering golden vegetable frying oil resting on a modern gas stove burner (low gentle flame, calm clean oil surface). Keep the exact same warm sunlit kitchen background, golden fairy bokeh far out of focus, window light from back-left, and clean counter aesthetics from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty oil surface, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Escurrido y Servicio Navideño — Bandeja / Plato Blanco Limpio
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot on the dark walnut counter from ANCHOR_01 featuring a clean matte cream-white ceramic serving platter lined with a crisp clean sheet of paper towel (or plain rustic ceramic plate, completely plain smooth surface, no text, no patterns). Keep the exact same warm kitchen lighting and distant out-of-focus warm golden bokeh from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty plate, no hands, no food, no text.
```

### `CHARACTER_ANCHOR`: Protagonista "Don Buñuelo" (Estado Base Masa Blanca Cruda)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar luz y fondo exactos)*
```text
Vertical 9:16 tight full-body hero portrait on the softly blurred warm kitchen background from ANCHOR_01, character filling 58-62% of the vertical frame height. A single chunky, stout spherical anthropomorphic raw Colombian buñuelo dough ball (smooth compact round sphere of creamy off-white cornstarch-and-cheese dough with fine authentic grainy white cheese speckles, ZERO cracks, ZERO holes), Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy warm-amber eyes with bright circular catchlights, thick expressive warm-brown eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue showing lively charismatic personality, short creamy-dough arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Queso Costeño" (Tío Gruñón Exigente)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm kitchen background from ANCHOR_01, character filling 50-54% of the vertical frame height. A single sturdy rectangular-rounded anthropomorphic block of dry crumbly white Colombian queso costeño (firm matte ivory-white pressed fresh cheese texture with natural subtle crumbly edges, NO wrapper, NO labels), Pixar-style 3D photorealistic rendering. Expressive deep brown eyes with bright circular catchlights, thick stern bushy cream-white eyebrows furrowed like an opinionated perfectionist uncle, grumpy comedic expressive mouth with neat white upper teeth, short ivory-white arms ending strictly in 4 fingers per hand (one hand on hip), and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with strict culinary authority, warm 4500K side window light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

---

## 3. Mapa Cronométrico de Producción (`~59 s` · `12` clips Flow $\rightarrow$ `15` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor paisa pan-latino) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Buñuelo físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` *(y `S01` $\rightarrow$ `S01_END`)* | **Buñuelo:** *"¡NOOO! ¿Exploto en el aceite cada diciembre y te dejo la cocina vuelta un desastre?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Buñuelo + Queso** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Queso:** *"¡Pues claro! Metes queso aguado con aceite hirviendo y ¡BOOM!, ¡bomba en plena novena!"* |
| **`S03`** | `S03` (`~5.0 s`) | Don Buñuelo físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Buñuelo:** *"Ojo pues a la regla de oro: partes iguales de queso seco y almidones."* |
| **`S04`** | `S04a/b/c` (`~1.6 s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Buñuelo (VO):** *"Queso costeño molido, / fécula, yuca, huevo, leche fría / y boleas suave sin grietas."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo frente a Olla** | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Queso:** *"¡Epa! Antes de echarnos, tira una bolita testigo: si sube en diez segundos, ¡entra!"* |
| **`S06`** | `S06` (`~4.0 s`) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S06` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | **Buñuelo (VO):** *"Si sube en dos segundos, apaga el fuego: ¡aceite tibio a ciento sesenta!"* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo · Cero Espumadera** | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | **Queso:** *"¡QUIETA ESA ESPUMADERA! No los toques al entrar: ¡por pura física se voltean solos!"* |
| **`S08`** | `S08a/b` (`~2.4 s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_02` / `ANCHOR_03` *(SIN personaje)* | **Buñuelo (VO):** *"Mira cómo giran solitos, / suben doraditos parejos y pasan directo a papel absorbente."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Buñuelo **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Buñuelo:** *"¡Mírame esta pinta de diciembre! Redondito, dorado parejo y cero aceitoso al tacto."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR CRUNCH + vapor)* **Buñuelo (VO):** *"Escucha esa corteza... ¡crujiente por fuera, nube de queso por dentro!"* |
| **`S11`** | `S11` (`~5.0 s`) | Don Buñuelo **Estado C `3/4` · Debate** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S09` + `Frame S10`** *(L17!)* | **Buñuelo:** *"Confiesa sin pena: en la novena ¿el buñuelo va con natilla, chocolate o solito?"* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo · Twist Novena + Loop** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `CHARACTER_ANCHOR_2`** *(L17!)* | **Buñuelo:** *"¡EPA, QUIETO! ¡¿Ni hemos rezado la novena y ya te estás acabando el plato?! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **18 fotos** (`5` anclas + `13` fotos de escenas) antes de animar `1` solo clip. En `Omni 1.2 Flash`, prueba primero en `720p`, usa edición conversacional si falla *lip-sync* o dedos, y haz *upscale* final a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK DE DESASTRE: ¡Bomba de Buñuelo en Aceite Hirviendo!
*Guion:* 14 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic medium macro shot looking slightly down into the deep stainless-steel stockpot from ANCHOR_02 on the stove, in the middle of a chaotic exploded buñuelo frying disaster: splattered oil droplets on the steel rim, burst cracked brown dough chunks and deflated burnt lumps floating in overheated bubbling oil (strictly inanimate surrounding dough chunks, NO faces, NO eyes, NO limbs on them). Perched panicked on the pot rim/center disaster, Don Buñuelo (keeping the exact facial identity and eyes from CHARACTER_ANCHOR, now in State A: rough cracked dough splits with dark scorched oil splatters on his round body, terrified horrified expression) throws both cream arms up in wild panic, mouth wide open mid-scream, eyebrows shot sky-high. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot). Keep face and action cleanly above y = 1420 px. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same cracked, oil-splattered Don Buñuelo character and boiling pot disaster from S01 in the exact same lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Buñuelo's panicked screaming face: huge mouth wide open mid-shout showing teeth and tongue, huge glossy amber eyes bulging in comedic terror straight into the camera lens, tiny oil splatters glinting on his cheek, and 2 cream arms flailing frantically at the lower frame edges (strictly 2 arms, faceless burst dough behind). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Buñuelo's screaming face (S01_END) and whipping back rapidly with energetic shake from 0.0s to 0.8s to reveal him panicked amid the splattering exploded buñuelo pot disaster (S01). Anchor lock: Don Buñuelo stays cracked white-tan raw burst dough with oil splatters (NEVER smooth golden cooked crust). Action: IMMEDIATELY at 0.0s Don Buñuelo is screaming at full volume, waving both arms wildly as oil pops below. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice shouting in outraged comedy with tight lip-sync: "¡NOOO! ¿Exploto en el aceite cada diciembre y te dejo la cocina vuelta un desastre?!" Audio: explosive urgent shout from frame 0 + aggressive hot oil pop-splatter foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Diagnóstico: Don Queso Costeño Señala el Error Mortal
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut and stone counter from ANCHOR_01. On the left filling 44% of frame height, Don Buñuelo (CHARACTER_ANCHOR, clean smooth raw off-white dough sphere) shrinks his shoulders guiltily holding his cheeks in nervous embarrassment. On the right filling 43% of frame height, Don Queso Costeño (CHARACTER_ANCHOR_2, sturdy white pressed cheese block with bushy furrowed eyebrows) leans forward scolding him with one hand on his hip and the other pointing sharply down at a clear glass bowl between them containing wet soggy shredded cheese dumped into lumpy runny batter (the wrong mix; strictly inanimate batter, NO faces). Warm 4500K kitchen with distant golden bokeh from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep faces above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in framing Don Queso Costeño and Don Buñuelo flanking the glass bowl of wrong soggy cheese batter. Anchor lock: Don Queso Costeño stays sturdy matte white cheese block; Don Buñuelo stays clean raw off-white dough ball; exact 2 arms and 2 legs per character without merging. Action: Don Queso Costeño lectures Don Buñuelo sharply, jabbing his finger toward the wet bowl and throwing both hands wide on "¡BOOM!" while Don Buñuelo flinches guiltily. Voice starts at 0.15s: gruff raspy opinionated older Latin American Spanish uncle male voice (Don Queso Costeño) with crisp lip-sync: "¡Pues claro! Metes queso aguado con aceite hirviendo y ¡BOOM!, ¡bomba en plena novena!" Audio: crisp ceramic/glass bowl tap on walnut wood and quiet kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: La Regla de Oro `1 : 1`
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, lively medium close-up on the walnut counter from ANCHOR_01. Sitting neatly side-by-side on the counter in front are two matching clear glass prep bowls in exact equal proportion: one filled with finely grated dry snowy-white queso costeño and the other filled with silky white cornstarch and cassava starch powder (strictly inanimate bowls and ingredients, NO faces, NO labels). Standing proudly behind/between the bowls, Don Buñuelo (CHARACTER_ANCHOR, clean smooth raw off-white dough sphere) leans forward with huge sparkling amber eyes and a confident teaching grin, gesturing cleanly with both hands toward the two equal bowls as if balancing a scale. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), keep face above y = 1420 px, warm 4500K morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth energetic push-in toward Don Buñuelo gesturing evenly over the two matching prep bowls of grated dry white cheese and starch. Anchor lock: Don Buñuelo keeps clean smooth raw off-white dough sphere and exact 2 arms (4 fingers) and 2 legs (3 toes). Action: Don Buñuelo points rhythmically with his left hand to the grated cheese bowl and right hand to the starch bowl on "partes iguales", raising both eyebrows knowingly at camera. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Buñuelo) with crisp lip-sync: "Ojo pues a la regla de oro: partes iguales de queso seco y almidones." Audio: subtle glass bowl set-down clink on walnut counter, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1: Mezcla y Boleo Sin Grietas (SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16 ultra-crisp commercial food photography macro on the walnut counter from ANCHOR_01 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real human chef hands gently roll a smooth, velvety, crack-free off-white buñuelo dough ball between clean palms over a dark slate board holding a tidy row of smooth round raw dough spheres beside a stainless bowl of finely grated white cheese and cornstarch. Warm 4500K side window light highlighting rich dough texture, 50mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic crisp culinary B-roll structured in 3 sharp visual beats inside 5s for jump-cutting: (0.0-1.7s) macro of real hands sifting finely grated dry white queso costeño into snowy cornstarch and cassava starch; (1.7-3.4s) hands cracking one fresh egg and pouring a splash of cold milk, folding gently into a cohesive smooth off-white dough without harsh kneading; (3.4-5.0s) clean palms lightly rolling a perfectly smooth seamless crack-free raw dough ball. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice speaking briskly: "Queso costeño molido, fécula, yuca, huevo, leche fría y boleas suave sin grietas." Audio: crisp dry cheese rustle, fresh egg crack, soft milk splash, and gentle tactile palm-rolling dough foley, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~5.0 s`) — Dúo frente a Olla: El Truco de la Bolita Testigo
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, lively comedic two-shot on the counter right beside the deep stainless-steel stockpot filled with clean shimmering golden oil from ANCHOR_02. Inside the calm warm oil sits ONE tiny round raw off-white dough test ball gently rising halfway with delicate micro-bubbles (strictly inanimate tiny dough ball, NO face). On the right edge of the pot, Don Queso Costeño (CHARACTER_ANCHOR_2) points urgently with one finger at the tiny test ball holding up an imaginary stopwatch gesture; on the left, Don Buñuelo (CHARACTER_ANCHOR, raw off-white sphere) peers over the pot rim wide-eyed in suspense. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character without merging, faces above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy medium close-up pushing gently toward Don Queso Costeño and Don Buñuelo watching the tiny dough test ball rise calmly inside the shimmering warm oil. Anchor lock: Don Queso Costeño stays matte white cheese block; Don Buñuelo stays clean raw off-white sphere; exact 2 arms and 2 legs per character. Action: Don Queso Costeño holds up one finger sternly ("¡Epa!"), points down into the shimmering pot, and gives a decisive thumbs-up nod while Don Buñuelo watches attentively. Voice starts at 0.15s: gruff raspy opinionated older Latin American Spanish uncle male voice (Don Queso Costeño) with tight lip-sync: "¡Epa! Antes de echarnos, tira una bolita testigo: si sube en diez segundos, ¡entra!" Audio: soft gentle warm oil shimmer ("shhh") inside stainless pot, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~4.0 s`) — Food Porn VO #2: Calibración Exacta a 160 °C (SIN Personaje)
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, mesmerizing commercial food photography macro looking at a 45-degree angle into the deep stainless-steel stockpot of clear shimmering golden frying oil from ANCHOR_02 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). Real human fingers gently drop one small smooth raw dough test ball into the warm golden oil as a delicate ring of fine tiny pearl-like bubbles lifts it smoothly toward the surface—calm, controlled medium-warm heat, zero violent splattering, zero smoke. Warm 4500K morning backlight, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: clean hypnotic macro tracking the tiny raw dough test ball gliding gracefully upward through clear warm golden oil surrounded by fine champagne-like gentle micro-bubbles (calm controlled 160C heat, NO violent boiling, NO character faces). Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Si sube en dos segundos, apaga el fuego: ¡aceite tibio a ciento sesenta!" Audio: gentle delicate sparkling micro-bubble oil fizz, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Dúo frente a Olla: ¡Quieta Esa Espumadera! (Se Voltean Solos)
*Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, intense hilarious comedic two-shot right beside the stainless-steel stockpot from ANCHOR_02. Inside the warm bubbling golden oil, several smooth round inanimate buñuelo dough spheres are puffing up and beginning to turn pale honey-gold (strictly inanimate dough balls, NO faces). Reaching down from the upper-right frame edge, a real human hand holds a stainless-steel slotted skimmer spoon about to poke and flip them. Standing on the counter front-edge, Don Queso Costeño (CHARACTER_ANCHOR_2, right) throws both arms up in dramatic outrage blocking the slotted spoon in a fierce "STOP!" gesture, while Don Buñuelo (CHARACTER_ANCHOR, left, raw off-white sphere) gasps covering his mouth in alarm. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep faces above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy comedic close-up pushing in as the human hand with the stainless slotted spoon freezes mid-air above the bubbling oil pot. Anchor lock: Don Queso Costeño stays matte white cheese block; Don Buñuelo stays raw off-white sphere; exact 2 arms and 2 legs per character. Action: Don Queso Costeño jumps slightly waving both hands frantically to halt the slotted spoon before it touches the buñuelos, pointing excitedly at the self-rolling spheres in the oil while Don Buñuelo nods furiously. Voice starts at 0.15s: gruff raspy opinionated older Latin American Spanish uncle male voice (Don Queso Costeño) with crisp lip-sync: "¡QUIETA ESA ESPUMADERA! No los toques al entrar: ¡por pura física se voltean solos!" Audio: crisp stainless spoon stop whoosh and lively steady golden oil frying sizzle, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Giro Mágico y Escurrido Dorado (`Estado C`, SIN Personaje)
*Guion:* 14 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_03` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing commercial food porn macro shot on the walnut counter from ANCHOR_03 (strictly 100% real inanimate food, NO characters, NO faces, NO eyes, NO limbs anywhere). A stainless-steel slotted skimmer spoon lifts freshly fried, perfectly round, blistered golden-amber Colombian buñuelos dripping zero excess oil onto the clean ceramic serving platter lined with crisp white paper towel from ANCHOR_03, with delicate wisps of hot steam rising into warm golden 4500K morning light. Crispy bubbly golden-amber crust texture, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: satisfying high-end culinary B-roll in 2 crisp visual beats inside 5s for jump-cutting: (0.0-2.5s) hypnotic overhead macro inside the stainless pot watching plump golden-amber buñuelos gently rotate and bob all by themselves in clean bubbling oil until evenly golden; (2.5-5.0s) slotted steel skimmer lifting crisp golden-amber round buñuelos out of the oil and setting them gently onto the paper-towel-lined ceramic platter from ANCHOR_03 with light steam rising. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Mira cómo giran solitos, suben doraditos parejos y pasan directo a papel absorbente." Audio: steady warm crispy oil fry sizzle followed by crisp hollow golden-crust clink onto paper towel, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Buñuelo `Estado C` Dorado de Diciembre (`L17`)
*Guion:* 15 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` blanco crudo. Adjuntar **`Frame S08` + `Frame S07`** (la corteza dorada ámbar crocante de `S08` + identidad facial y anatomía de Don Buñuelo de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up on the clean white ceramic platter over the walnut counter from Frame S08, resting beside two freshly fried inanimate golden-amber buñuelos (strictly NO faces on surrounding buñuelos). In the hero foreground, Don Buñuelo (keeping strictly the exact facial identity, huge sparkling amber eyes, thick eyebrows, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now completely transformed into State C matching the exact crisp golden-amber blistered fried crust from Frame S08: rich warm golden-amber crispy dough shell with delicate airy micro-blisters and gentle steam wisps, ZERO pale raw dough, ZERO oil grease, ZERO burnt spots) strikes a proud charismatic hero pose brushing one fingertip lightly across his dry crisp chest with a dazzling beaming grin. Warm 4500K morning rim light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth radiant hero push-in admiring Don Buñuelo in his crispy State C golden-amber fried crust on the ceramic platter. Anchor lock: Don Buñuelo keeps his exact golden-amber blistered crust from Frame S08 (NEVER reverting to pale white raw dough State B or cracked State A). Action: Don Buñuelo puffs out his chest proudly, gives a light crisp tap on his dry golden crust with his fingers, and flashes a joyful December grin. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Buñuelo) with crisp lip-sync: "¡Mírame esta pinta de diciembre! Redondito, dorado parejo y cero aceitoso al tacto." Audio: crisp dry hollow pastry crust tap ("TINK-TINK") and gentle warm steam whisper, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): *CRUNCH* y Miga Aireada (SIN Personaje)
*Guion:* 13 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate extreme macro food porn close-up over the ceramic platter and walnut counter from Frame S08 (strictly 100% real inanimate food, NO character, NO face, NO eyes, NO limbs anywhere). In razor-sharp center foreground, real human fingertips break open one freshly fried, crisp golden-amber buñuelo cleanly in half toward the camera, revealing a thin shatteringly crisp golden crust and a fluffy, airy, steaming honeycomb snowy-white cheese-and-starch interior crumb catching bright golden morning sunbeams. 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: razor-sharp stationary macro close-up holding crisp focus on the buñuelo breaking open between the human fingertips. Action: from 0.0s to 0.7s, ZERO voice—real human fingertips press and crack open the crisp golden-amber buñuelo cleanly in half in real time, unleashing a loud crystal-clear crispy crust CRUNCH and a lush plume of warm aromatic steam rising from the airy white honeycomb cheese interior. At 0.7s the proud narrator voice enters smoothly. Voice starts at 0.7s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice: "Escucha esa corteza... ¡crujiente por fuera, nube de queso por dentro!" Audio: 0.0s to 0.7s ultra-crisp hollow golden crust ASMR CRUNCH ("CRACK-CRUNCH!") in total vocal silence, then dry clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Estado C `3/4` + Pregunta Debate de Novena (`L17`, `L21/L22`)
*Guion:* 15 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior**, adjuntar **`Frame S09` + `Frame S10`** *(PROHIBIDO `CHARACTER_ANCHOR` blanco crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S09` + `Frame S10`):**
  ```text
  Vertical 9:16, vibrant joyful festive medium close-up on the warm walnut counter (preserve generous 25% empty kitchen headroom above). Centered in the lower-middle sits the clean white ceramic platter from Frame S09 overflowing with a generous warm mound of freshly fried golden-amber Colombian buñuelos (100% inanimate surrounding buñuelos, NO faces, NO text on platter). Standing proudly atop the front-left of the golden buñuelo pile in a clear 3/4 view facing camera, Don Buñuelo (strictly State C golden-amber blistered crispy crust from Frame S09, NEVER raw white dough) leans toward the viewer raising one playful eyebrow and pointing straight at camera in a fun debate challenge. Subtle out-of-focus warm golden fairy lights far behind, strictly 2 arms (4 fingers), 2 legs (3 toes), keep face above y = 1400 px, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Buñuelo in clear 3/4 view directly addressing the viewer atop the ceramic platter of golden buñuelos. Anchor lock: Don Buñuelo keeps his exact golden-amber State C crispy crust; zero text on platter; preserve top 25% headroom. Action: Don Buñuelo leans playfully forward pointing straight into the lens while delivering the Christmas debate question with lively expressive eyebrows and rhythmic hand gestures. Voice starts at 0.15s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Buñuelo) with crisp lip-sync: "Confiesa sin pena: en la novena ¿el buñuelo va con natilla, chocolate o solito?" Audio: light crispy buñuelo settle rustle on ceramic platter and quiet warm kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Twist Final: ¡El Robo Antes de la Novena! + Corte en Bucle (`L17`)
*Guion:* 14 palabras *(cierra con el robo familiar antes de rezar la novena y corta directo hacia `S01` sin silencio final)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S11` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` blanco crudo)*. Mantener **`25 %` de aire superior**.

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, hilarious dramatic comedy climax keeping the exact white ceramic platter overflowing with golden-amber buñuelos on the sunlit walnut counter from Frame S11, leaving generous 25% empty headroom above. Perched atop the golden buñuelo pile side-by-side, Don Buñuelo (strictly State C crispy golden-amber crust from Frame S11) and Don Queso Costeño (from CHARACTER_ANCHOR_2, matte white cheese block) look straight upward in sheer wide-eyed comic panic with mouths open screaming as a real human hand swoops down from the top edge of the frame snatching two warm inanimate golden buñuelos right off the platter. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, zero faces on surrounding buñuelos, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming slightly onto Don Buñuelo and Don Queso Costeño as the giant human hand swoops down from the top frame snatching two golden buñuelos off the platter, cutting abruptly mid-scream with ZERO silence at the end for a seamless loop back to S01. Anchor lock: Don Buñuelo stays State C crispy golden-amber crust; Don Queso Costeño stays matte white cheese block; exact 2 arms and 2 legs per character. Action: as the human hand snatches buñuelos from above, both Don Buñuelo and Don Queso Costeño flail their arms upward in hilarious outrage shouting at the sneaky eater until the final frame cuts sharply mid-shout. Voice starts at 0.10s: consistent energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice (Don Buñuelo) shouting in outraged comedy with crisp lip-sync: "¡EPA, QUIETO! ¡¿Ni hemos rezado la novena y ya te estás acabando el plato?! ¡NOOO!" Audio: crisp golden-crust grab crunch ("CRUNCH-RUSTLE") and explosive comic shouting ending abruptly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje y Validación (`personajes-cocina-3d`)

Una vez aprobadas **`18 / 18` fotos** (`5` anclas + `13` fotos de escena) y descargados los clips `S01.mp4`..`S12.mp4` en `projects/P025_bunuelos_navidenos_crujientes/assets_flow/`:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P025_bunuelos_navidenos_crujientes

# 2. Etalonaje inteligente: pale_pop en S01-S07 (masa blanca limpia) y golden_pop desde S08 (dorado crocante)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P025_bunuelos_navidenos_crujientes --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P025_bunuelos_navidenos_crujientes

# 4. Completar assemble.py (SHOTS incl. jump-cuts S04a/b/c y S08a/b + CAPTIONS) -> check -> render
python3 projects/P025_bunuelos_navidenos_crujientes/assemble.py
npx hyperframes check projects/P025_bunuelos_navidenos_crujientes
npx hyperframes render projects/P025_bunuelos_navidenos_crujientes --quality delivery --output projects/P025_bunuelos_navidenos_crujientes/renders/P025_bunuelos_navidenos_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 ASMR CRUNCH)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P025_bunuelos_navidenos_crujientes/renders/P025_bunuelos_navidenos_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P025_bunuelos_navidenos_crujientes/renders/P025_bunuelos_navidenos_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P025_bunuelos_navidenos_crujientes/renders/P025_bunuelos_navidenos_final.mp4 --at 00:XX.X
```
