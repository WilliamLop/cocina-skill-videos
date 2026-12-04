# Guía Maestra de Generación en Google Flow — Episodio `P023`: Volcán de Chocolate para Impresionar (¡Sin Hacer el Oso!) 🍫🌋🍨

- **Fecha:** 2026-11-15
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P023_volcan_chocolate_lava/`
- **Duración objetivo:** **`~62.00 – 65.00 segundos`** *(`13` clips en Flow $\rightarrow$ **`17` cortes** en línea de tiempo con jump-cuts `S04a/b/c`, `S05a/b`, `S08a/b` · `1080×1920` a `30 fps` · voz seca + Foley puro, cero BGM en Flow)*
- **Enfoque Narrativo (Alta Retención):** **Misión Comedia: Impresionar en Casa (Pareja / Mamá / Invitados).** El espectador no solo se queda por la receta, sino por la tensión cómica de salvar el postre de "lujo" antes de sacarlo a la mesa.
- **Perfiles Vocales:**
  - **Don Volcán (Protagonista + Narrador VO):** Voz masculina latina joven, cálida, pícara y súper expresiva (`warm charismatic energetic young adult Colombian Paisa / Pan-Latin Spanish male voice`).
  - **Doña Vainilla (2º Personaje — Coach Implacable y Diva):** Voz femenina latina elegante, sarcástica, coqueta y exigente (`expressive, sassy, witty diva Latin American Spanish female voice`) que dirige el rescate culinario.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente_dulce --golden-from 9 --stats` *(aplica `pale_pop` en `S01–S08` para mantener limpio el desastre seco, la preparación y el blanco puro de Doña Vainilla; y **`berry_pop`** desde `S09` para hacer brillar el chocolate caoba-oscuro fundido sin amarillear el helado blanco).*

---

## 1. Biblia del Episodio, Arco de Retención y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Hook de Tensión Social + Física Real del Coulant (cero gags reciclados):**
   - **El conflicto cómico (`S01`):** Tienes visita especial esperando un "postre de restaurante" en la sala, pero sacas del horno un **volcán seco, pálido y agrietado como ladrillo** que no bota ni una gota de lava al meter la cuchara.
   - **La ciencia real que salva la noche:**
     1. Fundir **chocolate negro 70 % + mantequilla** a **baño María suave** (cero microondas quemado).
     2. Batir huevo + yema + azúcar, sumar el chocolate tibio y **apenas una pizca de harina**.
     3. **Truco de restaurante (`S05`):** Engrasar el molde con mantequilla y **espolvorear con CACAO en polvo, jamás harina blanca** (sale negro sedoso, cero manchas grises).
     4. **Reloj sagrado (`S06`–`S07`):** Horno bien caliente (`200 °C`) por **`10` minutos exactos** (bordes firmes, centro tembloroso) + **`1` minuto de reposo** antes de voltear para que no colapse frente a la visita.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Volcán"**
   - **Diseño mágico y anti-deformación:** Coulant/volcán de chocolate oscuro cilíndrico-cónico gordito estilo Pixar, textura de bizcocho cacao aterciopelado con un **pequeño borde de cráter en la coronilla** con sutil brillo satinado de ganache. **Ojos enormes color miel-ámbar con *catchlights* luminosos**, cejas gruesas de chocolate ultra expresivas, boca amplia muy elástica con dientes blancos superiores y lengua rosada, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Seco, opaco, polvoriento, pálido-café y agrietado como ladrillo viejo.
     - **Estado B (`S03`, `S07`):** Bizcocho cacao sano / recién horneado en molde descansando tibio.
     - **Estado C (`S09`, `S11–S13`):** Desmoldado perfecto, **corteza negro-cacao sedosa** sin manchas blancas, ligero toque mágico de nieve de azúcar pulverizada en los bordes del cráter y lava tibia brillando.
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Doña Vainilla"**
   - Una **bola perfecta de helado artesanal de vainilla** color **marfil-crema puro** (cero tinte amarillo) salpicada de puntitos negros reales de vaina de vainilla como pecas mágicas y sutil halo frío aterciopelado. Ojos expresivos azul-avellana con pestañas definidas y *catchlights*, cejas arqueadas de diva, sonrisa picante, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35` (`~64 s`):**
   - **~31 % (`~20 s`) Don Volcán físico:** `S01` (pánico por la visita + ladrillo seco), `S03` (vigilando el baño María), `S07` (frenando las manos nerviosas del cocinero para esperar 1 minuto), `S09` (Estado C posando como galán cinco estrellas).
   - **~30 % (`~19 s`) *Food Porn* puro sin personaje (VO + *Jump-Cuts*):** `S04` (`S04a/b/c`: huevo batido, cascada de chocolate tibio y pizca de harina), `S05` (`S05a/b`: truco del cacao en el molde), `S08` (`S08a/b`: desmoldado perfecto + lluvia mágica de azúcar pulverizada), `S10` (Clímax ASMR: cuchara rompiendo corteza + río espeso de lava tibia).
   - **~39 % (`~25 s`) Dúo Don Volcán + Doña Vainilla:** `S02` (Doña Vainilla en modo "coach de emergencia"), `S06` (tensión del reloj frente al horno encendido), `S11` (llegada de gala al plato), `S12` (pregunta debate: *¿impresiona más a tu pareja o a tu mamá?*), `S13` (twist térmico: corriendo a la mesa antes de derretirse).
5. **Candado Crítico de Continuidad (`L17` + Estado C `berry_pop`):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar la misma cocina soleada (`4500K`, ventana izquierda, hierbas desenfocadas).
   - Planos *Food Porn* (`S04`, `S05`, `S08`, `S10`) **NO** adjuntan personajes y toda comida secundaria es 100 % inanimada (`NO faces, NO eyes, NO limbs`).
   - **DESDE `S09` EN ADELANTE (Estado C desmoldado), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** `S09` encadena **`Frame S08` + `Frame S07`**, `S11` encadena **`Frame S10` + `Frame S09` + `CHARACTER_ANCHOR_2`**, `S12` encadena **`Frame S11` + `Frame S01`** (callback al plato inicial), y `S13` encadena **`Frame S12`**.
6. **Checklist de Storyboard (`19/19` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`) + `14` fotos (`S01`, `S01_END`, `S02`..`S13`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos; cero fusión de rasgos en dúos; cero caras en migas, huevos o porciones extra.
   - [ ] Cero textos o números alucinados en relojes, hornos, bowls, platos o cucharas.
   - [ ] Tercio inferior (`top > 1420 px`) despejado para subtítulos; **`25 %` de aire superior** en `S12` y `S13`; rostro en **`3/4` hacia cámara** en `S12`; **`0.7 s` de ASMR puro** al inicio de `S10`.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Don Volcán" (Coulant de Chocolate Expresivo)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit modern kitchen counter background, character filling 60% of the vertical frame height. A single chunky, stout upright molten chocolate lava cake (coulant) character with rich dark cocoa sponge texture, velvety matte-satin cocoa crust, and a slightly sunken volcanic crater rim on top of its head with subtle glossy dark chocolate sheen, Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy honey-amber eyes with bright circular catchlights, thick expressive dark-chocolate eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue showing big charismatic personality, short cocoa-brown arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm 4500K natural morning side window light, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Doña Vainilla" (Bola de Helado Diva & Coach)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar exactamente la misma iluminación de cocina; generar `ANCHOR_01` primero)*
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background from ANCHOR_01, character filling 46% of the vertical frame height. A single plump, round, velvety-smooth scoop of real vanilla bean ice cream character (pure creamy ivory-white texture speckled with tiny authentic black vanilla bean seeds, cold frosty sheen, NO yellow tint), Pixar-style 3D photorealistic rendering. Huge expressive bright hazel-blue eyes with feminine eyelashes and bright circular catchlights, dramatically arched sassy eyebrows, expressive playful pouty smile with neat upper teeth, short ivory-cream arms ending strictly in 4 fingers per hand with one hand on hip, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright with charming confident diva attitude, warm 4500K side window light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Encimera de Mármol Oscuro y Nogal
```text
Vertical 9:16, tight medium close-up of a sunlit modern pastry kitchen workstation. A thick, completely plain smooth dark walnut and honed charcoal marble surface (no engraved text, no logos, no grooves) filling the lower foreground. Soft golden morning window light coming from the back-left casting magical warm rim highlights, with softly blurred potted fresh mint herbs and warm cream-beige kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean surface, no hands, no food, no text.
```

### `ANCHOR_02`: Estación Baño María — Bowl de Vidrio sobre Olla Suave
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a clean crystal-clear heatproof glass mixing bowl resting snugly over a sleek stainless-steel saucepan on a modern stove burner with gentle warm water beneath (subtle delicate steam wisps, NO boiling bubbles). Keep the exact same sunlit warm pastry kitchen background, morning window light from back-left, blurred mint herbs, and cream-beige backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty clean bowl, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Prueba — Plato Blanco en Primer Plano (Callback `S01` = `S08–S13`)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight close-up eye-level shot focused closely on a sleek matte warm-white ceramic dessert plate resting on the dark walnut surface from ANCHOR_01 (plate filling the lower third, leaving wide dreamy golden sunlit kitchen bokeh above). Soft magical morning window light from the left, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, completely empty white plate, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`~64 s` · `13` clips Flow $\rightarrow$ `17` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Duración Clip | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + comedia de misión) |
|---|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Don Volcán físico | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_03` *(y `S01` -> `S01_END`)* | **Volcán:** *"¡EY! ¿LA TIENES EN LA SALA ESPERANDO POSTRE DE LUJO Y LE SACAS ESTE LADRILLO?!"* |
| **`S02`** | `S02` (`~5.0 s`) | **Dúo Volcán + Vainilla** | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Vainilla:** *"Tranquilo, Romeo. En diez minutos la dejas sin palabras, ¡pero bota esa harina blanca!"* |
| **`S03`** | `S03` (`~5.0 s`) | Don Volcán físico | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_02` | **Volcán:** *"Ojo pues: chocolate setenta por ciento y mantequilla a baño María, ¡cero microondas quemado!"* |
| **`S04`** | `S04a/b/c` (`~1.6s` c/u) | **Food Porn VO #1** *(sin muñeco)* | `5 s` | `Start = S04` · `End = VACÍO` | `Frame S03` *(SIN personaje)* | **Volcán (VO):** *"Bates huevo con azúcar, / sumas ese chocolate tibio / y apenas una pizca de harina."* |
| **`S05`** | `S05a/b` (`~2.0s` c/u) | **Food Porn VO #2** *(sin muñeco)* | `4 s` | `Start = S05` · `End = VACÍO` | `ANCHOR_01` *(SIN personaje)* | **Volcán (VO):** *"Truco de restaurante: engrasa el molde con CACAO en polvo, ¡cero manchas!"* |
| **`S06`** | `S06` (`~5.0 s`) | **Dúo frente al Horno** | `5 s` | `Start = S06` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Vainilla:** *"Horno caliente diez minutos exactos: bordes firmes, ¡pero el centro temblando, galán!"* |
| **`S07`** | `S07` (`~5.0 s`) | Don Volcán físico | `5 s` | `Start = S07` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Volcán:** *"¡QUIETO AHÍ! Déjalo reposar un minuto afuera o se desbarata frente a ella."* |
| **`S08`** | `S08a/b` (`~2.4s` c/u) | **Food Porn VO #3 (`Estado C`)** | `5 s` | `Start = S08` · `End = VACÍO` | `ANCHOR_03` *(SIN personaje)* | **Volcán (VO):** *"Desmoldas suave sobre el plato / y tiras su nieve blanca de cinco estrellas."* |
| **`S09`** | `S09` (`~5.0 s`) | Don Volcán **Estado C** (`L17`) | `5 s` | `Start = S09` · `End = VACÍO` | **`Frame S08` + `Frame S07`** *(PROHIBIDO anchor crudo)* | **Volcán:** *"¡Mírame esa pinta, pues! Con esta elegancia hasta la suegra te aplaude hoy."* |
| **`S10`** | `S10` (`~5.0 s`) | **Clímax ASMR (`0.7 s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | **`Frame S08`** *(SIN personaje)* | *(0.0–0.7 s ASMR corte + cascada)* **Volcán (VO):** *"Escucha ese corte... ¡ahí es donde se queda muda mirando el plato!"* |
| **`S11`** | `S11` (`~5.0 s`) | **Dúo Estado C · Llegada Diva** | `5 s` | `Start = S11` · `End = VACÍO` | **`Frame S10` + `Frame S09` + `CHARACTER_ANCHOR_2`** | **Vainilla:** *"¡Y falto yo! Volcán tibio más vainilla helada: jaque mate garantizado, campeón."* |
| **`S12`** | `S12` (`~5.0 s`) | **Dúo Estado C `3/4` · Debate** | `5 s` | `Start = S12` · `End = VACÍO` | **`Frame S11` + `Frame S01`** *(Callback `S01`!)* | **Volcán:** *"Ahora confiesa sin pena: ¿este postre impresiona más a tu pareja o a tu mamá?"* |
| **`S13`** | `S13` (`~5.0 s`) | **Dúo · Twist Misión + Loop** | `5 s` | `Start = S13` · `End = VACÍO` | **`Frame S12`** | **Vainilla:** *"¡CORRE QUE ME DERRITO ANTES DE LA MESA!"* **Volcán:** *"¡NO TE DESMAYES, DIVA—!"* |

---

## 4. Prompts Exactos Plano por Plano (`Nano Banana Pro` $\rightarrow$ `Omni 1.2 Flash`)

> **Regla operativa (`L20`):** Genera y aprueba las **19 fotos** (`5` anclas + `14` fotos de escenas) antes de animar `1` solo video. En `Omni 1.2 Flash`, prueba en `720p`, corrige conversacionalmente si falla *lip-sync* o dedos, y haz *upscale* a `1080p`.

---

### `S01` (`~5.0 s`) — HOOK CÓMICO DE MISIÓN: ¡¿Le Vas a Servir Este Ladrillo?!
*Guion:* 15 palabras *(arranca gritando en el frame `0` con `Start = S01_END -> End = S01`)*

- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, tight hero medium close-up (50mm f/2.0 lens, shallow depth of field), keeping the warm sunlit kitchen and matte white ceramic dessert plate in the lower third from ANCHOR_03. Centered on the plate sits our chocolate lava cake character from CHARACTER_ANCHOR transformed into a tragic overbaked State A disaster: dry, pale-brown, dusty cracked sponge surface with an ugly collapsed lopsided top and dry broken sponge crumbs around its base (strictly inanimate crumbs, NO faces on crumbs). A shiny silver dessert spoon is jammed into his side revealing a completely dry cakey crumb interior with ZERO melted chocolate lava inside. Don Volcán leans forward glaring directly into camera in hilarious panicked disbelief—huge wide eyes, eyebrows shot up in shock, mouth wide open shouting toward the viewer/dining room, one hand pointing accusingly toward camera and the other gesturing wildly at the dry spoon jammed in his side (strictly 2 arms with 4 fingers per hand, 2 short legs with 3 toes per foot, NO extra limbs). Keep action framed cleanly above y = 1420 px. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same dry, dusty, cracked pale-brown overbaked Don Volcán character and silver dessert spoon edge from S01 in the exact same sunlit lighting. Move the camera dramatically closer into an intense extreme close-up focused squarely on Don Volcán's horrified shouting face: huge mouth wide open mid-shout showing teeth and tongue, huge glossy eyes bulging in comedic panic directly at the viewer, raised arched brows, dry crumbly cake texture on his cheeks, and 2 cocoa arms pointing/waving frantically in the lower edges (strictly 2 arms, no extra hands). Photorealistic, no text.
  ```

- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` $\cdot$ `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Volcán's panicked shouting face and zooming out rapidly with energetic camera shake from 0.0s to 0.8s to reveal him sitting dry and cracked on the white dessert plate with the spoon stuck in his dry cakey side. Anchor lock: Don Volcán stays dry, cracked, and overbaked with ZERO liquid lava anywhere. Action: IMMEDIATELY at 0.0s Don Volcán yells straight at the viewer in comedic alarm, gesturing sharply toward the off-screen living room and slapping at the dry spoon. Voice starts IMMEDIATELY at 0.0s at full energetic volume: warm charismatic energetic young adult Latin American Spanish male voice shouting in fast comedic panic with tight lip-sync: "¡EY! ¿LA TIENES EN LA SALA ESPERANDO POSTRE DE LUJO Y LE SACAS ESTE LADRILLO?!" Audio: explosive urgent comedic shout from frame 0 + dry crumbly cake tap and metallic spoon clink foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` (`~5.0 s`) — Dúo Coach de Emergencia: Doña Vainilla Toma el Mando
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S02]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, vibrant comedic two-shot on the dark walnut and marble counter from ANCHOR_01. On the left filling 44% of frame height, Don Volcán (CHARACTER_ANCHOR, healthy velvety cocoa cake body) looks stressed and hopeless holding both hands to his cheeks. On the right filling 43% of frame height, Doña Vainilla (CHARACTER_ANCHOR_2, pure ivory-white vanilla bean ice cream scoop, NO yellow tint) leans in confidently like a sassy date-night rescue coach with one hand on her hip and the other pointing sharply down at a small white porcelain ramekin sitting between them coated messily with ugly blotchy white flour dust inside. Warm sunlit kitchen background from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep faces above y = 1400 px, photorealistic, no text.
  ```

- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S02` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in toward Doña Vainilla and Don Volcán flanking the flour-dusted ramekin. Anchor lock: Doña Vainilla keeps pure ivory-white color with black vanilla specks; Don Volcán stays rich cocoa sponge; exact 2 arms and 2 legs per character. Action: Doña Vainilla flashes a confident knowing wink while waving a reassuring hand on "la dejas sin palabras", then points sternly down pushing the white-floured ramekin slightly aside in disgust while Don Volcán sighs in relief. Voice starts at 0.15s: expressive, sassy, playful diva Latin American Spanish female voice (Doña Vainilla) with crisp lip-sync: "Tranquilo, Romeo. En diez minutos la dejas sin palabras, ¡pero bota esa harina blanca!" Audio: crisp porcelain ramekin slide on wood and quiet sunlit kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` (`~5.0 s`) — Físico: Baño María Mágico (Chocolate 70% + Mantequilla)
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S03]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, magical warm close-up beside the crystal glass mixing bowl set over the warm water saucepan (baño María) from ANCHOR_02. Inside the glass bowl sit rich dark 70% chocolate chunks and glossy golden butter cubes beginning to melt together into shiny liquid dark silk with delicate glowing steam wisps catching golden morning sunlight (strictly inanimate chocolate and butter, NO faces). Standing eagerly on the counter right beside the glass bowl on the left, Don Volcán (CHARACTER_ANCHOR) leans in with wide sparkling eyes and an excited grin, pointing one hand proudly at the glossy melting chocolate while waving the other hand dismissively. Warm golden sunlit rim light, 85mm f/2.0 lens, strictly 2 arms (4 fingers), 2 legs (3 toes), photorealistic, no text.
  ```

- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S03` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth cinematic push-in toward the glass bowl of melting dark chocolate and Don Volcán beaming beside it. Anchor lock: Don Volcán keeps exact Pixar face and anatomy; chocolate chunks and butter melt smoothly inside the glass bowl with gentle steam. Action: Don Volcán gestures enthusiastically with expressive eyebrows toward the velvety melting chocolate in the double boiler and shakes his finger playfully in warning on "¡cero microondas quemado!". Voice starts at 0.15s: consistent warm charismatic energetic young adult Latin American Spanish male voice (Don Volcán) with crisp lip-sync: "Ojo pues: chocolate setenta por ciento y mantequilla a baño María, ¡cero microondas quemado!" Audio: gentle warm water simmer underneath glass bowl and subtle silky stir shimmer, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S04a` / `S04b` / `S04c`) — Food Porn VO #1 (SIN Personaje)
*Guion:* 14 palabras *(Voz en Off — se dividirá en 3 sub-cortes de ~1.6 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S04]` (`Nano Banana Pro 9:16`, adjuntar `Frame S03` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-luxurious commercial food photography macro shot inside the crystal glass bowl from Frame S03 on the sunlit marble counter (strictly NO characters, NO faces, NO eyes, NO limbs anywhere). Fresh rich golden egg yolks and crystal sugar sit whipped into a pale glossy ribbon inside the bowl as a human pastry chef hand tilts a spouted bowl pouring a lush, mirror-gloss ribbon of warm melted 70% dark chocolate right into the golden egg mixture, with a fine stainless sieve poised slightly above holding a tiny airy cloud of white flour. Magical golden morning backlight catching the glossy chocolate sheen, 85mm f/2.8 macro lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S04` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: kinetic high-end pastry B-roll structured in 3 distinct visual beats inside 5s for crisp jump-cutting: (0.0-1.7s) tight macro of a stainless whisk whipping golden egg yolks and sugar into a pale airy ribbon; (1.7-3.4s) luxurious silky ribbon of melted dark 70% chocolate cascading down in slow motion into the golden mixture; (3.4-5.0s) a fine dusting of sifted flour folding gently with a silicone spatula into a thick, glossy, mirror-smooth dark chocolate batter. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent warm charismatic energetic young adult Latin American Spanish male voice: "Bates huevo con azúcar, sumas ese chocolate tibio y apenas una pizca de harina." Audio: rhythmic brisk metal whisking ("WHISK-WHISK"), silky chocolate pour, and soft thick batter fold, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` (`~4.0 s` $\rightarrow$ *Jump-Cuts* `S05a` / `S05b`) — Food Porn VO #2: Truco de Restaurante con Cacao (SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~1.9 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S05]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, dramatic close-up commercial pastry photography on the dark walnut surface from ANCHOR_01 (strictly NO characters, NO faces, NO limbs). A clean white fluted porcelain ramekin sits center frame being brushed inside with gleaming melted butter by a silicone pastry brush, while a delicate cloud of rich dark Dutch-process cocoa powder begins tumbling from a small spoon to dust the buttered interior walls dark chocolate brown (ZERO white flour anywhere). Magical golden sunlit rays catching tiny floating cocoa dust particles in the air, 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S05]` (`Omni 1.2 Flash`, `4 s`, `Frames`: `Start = S05` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: crisp satisfying culinary B-roll in 2 rhythmic beats over 4s: (0.0-2.0s) tight macro of melted butter brushing cleanly around the white porcelain ramekin wall; (2.0-4.0s) human hand tapping and swirling dark cocoa powder inside the ramekin until every interior wall is evenly coated in rich velvety dark cocoa brown with cocoa dust floating in sunlight. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent warm charismatic energetic young adult Latin American Spanish male voice: "Truco de restaurante: engrasa el molde con CACAO en polvo, ¡cero manchas!" Audio: soft silicone brush glide and crisp porcelain ramekin tap ("TAP-TAP") shaking cocoa powder, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` (`~5.0 s`) — Dúo frente al Horno: ¡10 Minutos Exactos, Galán!
*Guion:* 12 palabras

- **📎 Paso 1 — `[IMG S06]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, magical warm medium close-up on the kitchen counter right in front of a sleek modern stainless-steel oven glass door glowing warmly with golden oven light inside (showing the plain dark cocoa-dusted ramekin baking inside with a rising chocolate cake dome — strictly NO text, NO digital numbers, NO logos on the oven). On the left, Don Volcán (CHARACTER_ANCHOR) wipes a tiny sweat drop watching the oven glow anxiously; on the right, Doña Vainilla (CHARACTER_ANCHOR_2, pure ivory-white ice cream with vanilla bean specks) holds up both hands showing a crisp confident "ten / stop" warning gesture with intense expressive eyes and sassy charisma. Warm golden oven backlight blending with morning window light from ANCHOR_01, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, photorealistic, no text.
  ```

- **`[VID S06]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S06` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: playful rhythmic push-in framing Doña Vainilla and Don Volcán watching the glowing oven glass behind them. Anchor lock: ZERO numbers or text on the oven; Doña Vainilla stays pure ivory-white; Don Volcán keeps rich cocoa texture. Action: Doña Vainilla leans toward camera delivering strict charming coaching with expressive arched eyebrows and crisp hand gestures while Don Volcán nods nervously looking back at the oven. Voice starts at 0.15s: expressive, sassy, playful diva Latin American Spanish female voice (Doña Vainilla) with crisp lip-sync: "Horno caliente diez minutos exactos: bordes firmes, ¡pero el centro temblando, galán!" Audio: soft warm oven fan hum and crisp mechanical kitchen timer tick-tick-DING ("TICK-TICK-DING"), NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — Físico: Frenar al Cocinero Nervioso (1 Minuto de Reposo)
*Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S07]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, intense comedic close-up on the dark walnut counter from ANCHOR_01. Sitting right in the foreground center is the freshly baked dark porcelain ramekin steaming gently, filled with a freshly baked molten chocolate cake featuring firm dark edges and a soft jiggly glossy center dome (NO white flour crust). Standing directly in front of the ramekin, Don Volcán (CHARACTER_ANCHOR, healthy velvety cocoa texture) throws both arms out wide in a heroic traffic-cop "STOP!" pose blocking two impatient approaching human chef hands wearing oven mitts that are reaching down to flip the hot ramekin immediately. Big urgent wide eyes, playful determined mouth, warm 4500K sunlit kitchen background, 85mm f/2.0 lens, strictly 2 arms (4 fingers), 2 legs (3 toes), photorealistic, no text.
  ```

- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S07` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: punchy comedic close-up pushing in as Don Volcán blocks the gloved human hands from flipping the steaming ramekin too early. Anchor lock: the baked cake inside the ramekin stays velvety dark cocoa with zero white flour spots; Don Volcán keeps exact 2 arms and 2 legs. Action: as the oven-mitted human hands rush down toward the hot ramekin, Don Volcán leaps forward throwing both hands up in a dramatic "STOP!" gesture, freezing the hands mid-air while pointing knowingly toward the dining room. Voice starts at 0.15s: consistent warm charismatic energetic young adult Latin American Spanish male voice (Don Volcán), urgent hilarious command: "¡QUIETO AHÍ! Déjalo reposar un minuto afuera o se desbarata frente a ella." Audio: soft warm steam hiss and gentle porcelain set-down clink, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` (`~5.0 s` $\rightarrow$ *Jump-Cuts* `S08a` / `S08b`) — Food Porn VO #3: Nacimiento del `Estado C` 5 Estrellas (SIN Personaje)
*Guion:* 13 palabras *(Voz en Off — se dividirá en 2 sub-cortes de ~2.4 s en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (`Nano Banana Pro 9:16`, adjuntar `ANCHOR_03` — SIN personaje):**
  ```text
  Vertical 9:16, breathtaking fine-dining commercial food photography shot on the matte white ceramic dessert plate from ANCHOR_03 (strictly inanimate dessert, NO character, NO face, NO eyes, NO limbs). A flawless, freshly unmolded dark chocolate molten lava cake (coulant) sits proudly center plate with a rich velvety deep-cocoa exterior completely free of any white flour blotches, gently steaming, while a fine stainless sieve suspended just above dusts a magical slow-motion snowfall of pure white powdered sugar catching warm golden morning sunbeams over its dark velvety dome. 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S08` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: dreamy luxurious slow-motion pastry B-roll in 2 magical visual beats inside 5s: (0.0-2.5s) smooth close-up as the white ramekin lifts cleanly off the freshly unmolded dark velvety chocolate lava cake revealing its flawless dark cocoa crust with ZERO white smudges; (2.5-5.0s) enchanting macro of delicate white powdered sugar snow falling softly in golden morning light onto the steaming dark cocoa cake dome. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent warm charismatic energetic young adult Latin American Spanish male voice: "Desmoldas suave sobre el plato y tiras su nieve blanca de cinco estrellas." Audio: soft satisfying ceramic unmold suction ("POP-SLIDE") and delicate airy sugar sifting shimmer, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` (`~5.0 s`) — Físico: Don Volcán `Estado C` en Modo Galán (`L17`)
*Guion:* 13 palabras
> ⚠️ **Regla `L17` CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Adjuntar **`Frame S08` + `Frame S07`** (la textura negra perfecta con nieve mágica de `S08` + identidad facial de Don Volcán de `S07`).

- **📎 Paso 1 — `[IMG S09]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` + `Frame S07`):**
  ```text
  Vertical 9:16, glorious radiant close-up standing on the matte white ceramic dessert plate from Frame S08. Don Volcán (keeping strictly the facial identity, huge sparkling honey-amber eyes, thick eyebrows, 2 arms with 4 fingers, and 2 legs with 3 toes from Frame S07, now transformed into the exact flawless State C dark velvety cocoa cake from Frame S08: rich deep-cocoa crust with ZERO cracks, ZERO dry pale areas, ZERO white flour blotches, delicate magical dusting of powdered sugar snow on his shoulders and glossy chocolate crater rim) stands striking a suave dashing pose with one hand adjusting his imaginary collar/crust and a huge charismatic wink-ready grin, radiating delicate warm steam wisps in golden morning backlight. 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S09]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S09` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: smooth majestic hero push-in admiring Don Volcán in his flawless State C freshly baked dark cocoa glory on the white plate. Anchor lock: Don Volcán keeps his velvety dark cocoa crust and delicate powdered sugar shimmer from Frame S08 (NEVER reverting to dry cracked State A). Action: Don Volcán brushes off his shoulder suavely like a movie star, strikes a proud charismatic pose, and gives a playful confident wink while delicate warm steam rises behind him. Voice starts at 0.15s: consistent warm charismatic energetic young adult Latin American Spanish male voice (Don Volcán), playful charismatic swagger: "¡Mírame esa pinta, pues! Con esta elegancia hasta la suegra te aplaude hoy." Audio: soft warm bakery shimmer and gentle playful finger-snap/crust tap, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` (`~5.0 s`) — Clímax ASMR (`0.7 s` Silencio): Ruptura de Corteza y Cascada de Lava
*Guion:* 13 palabras + `0.7 s` iniciales de ASMR puro *(portada #2 limpia aquí)*
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S08`** *(SIN personaje — comida 100 % fotorrealista inanimada)*.

- **📎 Paso 1 — `[IMG S10]` (`Nano Banana Pro 9:16`, adjuntar `Frame S08` — SIN personaje):**
  ```text
  Vertical 9:16, ultimate fine-dining food porn macro close-up on the matte white ceramic dessert plate from Frame S08 (strictly inanimate dessert, NO character, NO face, NO eyes, NO limbs). The shiny edge of a gleaming silver dessert spoon gently presses and cracks open the side of the flawless velvety dark cocoa lava cake dusted with delicate powdered sugar, unleashing an explosive, thick, mirror-gloss river of rich molten 70% dark chocolate lava oozing lushly onto the bright white plate with delicate warm steam rising through golden morning sunbeams. 85mm f/2.0 macro lens, shallow creamy bokeh, photorealistic, no text.
  ```

- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S10` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: breathtaking ultra-smooth slow-motion macro close-up tracking the silver spoon cracking the delicate crust and pulling back slightly as rich glossy molten dark chocolate lava surges slowly across the white plate. Action: from 0.0s to 0.7s the silver spoon pierces the cake crust producing a crisp delicate crack followed by thick silky molten chocolate lava flowing in COMPLETE vocal silence. At 0.7s the proud narrator voice enters smoothly. Voice starts at 0.7s: consistent warm charismatic energetic young adult Latin American Spanish male voice: "Escucha ese corte... ¡ahí es donde se queda muda mirando el plato!" Audio: 0.0s to 0.7s pure crisp ASMR delicate crust crack and thick warm liquid chocolate ooze ("CRACK-SHHLLLRP"), then clear voice at 0.7s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~5.0 s`) — Dúo Estado C: Entrada Triunfal de Doña Vainilla (`L17`)
*Guion:* 13 palabras
> ⚠️ **Regla `L17`:** Adjuntar **`Frame S10` + `Frame S09` + `CHARACTER_ANCHOR_2`** *(PROHIBIDO `CHARACTER_ANCHOR` crudo)*.

- **📎 Paso 1 — `[IMG S11]` (`Nano Banana Pro 9:16`, adjuntar `Frame S10` + `Frame S09` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, dazzling vibrant beauty shot on the matte white ceramic dessert plate from Frame S10 where the glossy dark molten chocolate lava pool gleams on the plate. Standing proudly on the left side of the plate, Don Volcán (strictly State C from Frame S09: deep velvety cocoa crust with powdered sugar shimmer, beaming smile, NEVER dry State A) welcomes Doña Vainilla (CHARACTER_ANCHOR_2, pure ivory-white vanilla bean ice cream scoop speckled with real black vanilla seeds, NO yellow tint) posing triumphantly like a Hollywood star on the right edge of the plate beside the dark lava pool with arms spread joyfully. Dramatic warm-cold visual contrast, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, keep 25% empty headroom above, photorealistic, no text.
  ```

- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S11` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: lively rhythmic push-in framing Doña Vainilla striking a glamorous star pose on the white plate beside Don Volcán and the glossy dark chocolate lava river. Anchor lock: Doña Vainilla keeps pure frosty ivory-white ice cream color with vanilla specks; Don Volcán keeps State C velvety dark cocoa texture from Frame S09. Action: Doña Vainilla flips one hand dramatically with sparkling eyes and sassy confidence pointing between the steaming chocolate lava and her own frosty scoop while Don Volcán grins admiringly. Voice starts at 0.15s: expressive, sassy, playful diva Latin American Spanish female voice (Doña Vainilla) with crisp lip-sync: "¡Y falto yo! Volcán tibio más vainilla helada: jaque mate garantizado, campeón." Audio: crisp cool scoop clink on ceramic plate and warm silky chocolate shimmer, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` (`~5.0 s`) — Estado C `3/4` + Pregunta Debate de Comentarios (`Callback S01` + `L17`)
*Guion:* 14 palabras
> ⚠️ **Regla `L17` + `L21/L22`:** Rostro en **`3/4` hacia cámara**, **`25 %` de aire superior**, adjuntar **`Frame S11` + `Frame S01`** (clava exactamente el plato blanco del segundo `0.0`).

- **📎 Paso 1 — `[IMG S12]` (`Nano Banana Pro 9:16`, adjuntar `Frame S11` + `Frame S01`):**
  ```text
  Vertical 9:16, crisp joyful hero medium close-up on the matte white ceramic dessert plate matching Frame S01 and Frame S11 (preserve 25% empty sunlit kitchen headroom above). Standing prominently on the left in a clear 3/4 view facing camera, Don Volcán (strictly State C from Frame S11: velvety dark cocoa cake with powdered sugar dust and rich glossy chocolate lava river pooling beside him on the plate, NEVER State A dry cracks) leans eagerly toward camera raising one playful eyebrow and pointing one finger straight at the viewer in a fun challenge. Beside him on the right edge of the plate, Doña Vainilla (pure ivory-white vanilla ice cream from Frame S11) crosses her arms smugly waiting for the viewer's verdict. 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, photorealistic, no text.
  ```

- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S12` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: snappy push-in focusing on Don Volcán in 3/4 view directly addressing the viewer next to Doña Vainilla and the glossy dark lava pool. Anchor lock: Don Volcán stays State C velvety dark cocoa with glossy lava; Doña Vainilla stays pure ivory-white. Action: Don Volcán leans forward grinning mischievously, pointing straight at camera while delivering the debate question, and Doña Vainilla nods playfully with a knowing eyebrow raise. Voice starts at 0.15s: consistent warm charismatic energetic young adult Latin American Spanish male voice (Don Volcán) with crisp lip-sync: "Ahora confiesa sin pena: ¿este postre impresiona más a tu pareja o a tu mamá?" Audio: warm quiet sunlit kitchen ambience and soft molten chocolate sheen, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S13` (`~5.0 s`) — Twist Final (Misión a la Mesa + Duelo Térmico) + Corte en Bucle
*Guion:* 13 palabras *(cierra la historia de la visita en la sala y corta directo hacia `S01`)*

- **📎 Paso 1 — `[IMG S13]` (`Nano Banana Pro 9:16`, adjuntar `Frame S12`):**
  ```text
  Vertical 9:16, hilarious dramatic comedy close-up on the white ceramic plate from Frame S12 as two human hands begin lifting the white plate from the sides to carry it toward the dining room (keep 25% empty headroom above). Don Volcán (State C steaming warm dark cocoa cake from Frame S12) leans in trying to keep everyone composed, while Doña Vainilla (ivory-white vanilla bean ice cream from Frame S12) suddenly begins melting comically from his warm cake heat and the plate movement: glossy white melted vanilla cream droplets running down her cheeks and swirling into the dark chocolate lava pool, eyes wide in red-carpet diva panic waving both arms wildly. Warm rising steam wisps between them, 85mm f/2.0 lens, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, photorealistic, no text.
  ```

- **`[VID S13]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S13` aprobada $\cdot$ `End` = VACÍO):**
  ```text
  Camera: chaotic rapid comedic handheld whip-push zooming onto Doña Vainilla melting comedically as the human hands lift the white plate to rush it toward the living room, ending abruptly mid-line with ZERO silence at the end for a snappy loop back to S01. Anchor lock: Don Volcán stays steaming State C dark cocoa; Doña Vainilla stays ivory-white melting visibly into glossy vanilla ribbons beside the dark lava. Action: (0.0-2.6s) as the plate lifts slightly and Don Volcán radiates warm steam, Doña Vainilla gasps in full diva panic waving both arms while glossy white cream drips down her face; (2.6-5.0s) Don Volcán tries to catch her laughing wildly until the final frame cuts mid-exclamation. Voiceover/Dialogue: (0.10-2.70s) Doña Vainilla (sassy panicked diva Latin American Spanish female voice): "¡CORRE QUE ME DERRITO ANTES DE LA MESA!" (2.70-4.90s) Don Volcán (hilarious frantic Latin American Spanish male voice): "¡NO TE DESMAYES, DIVA—!" Audio: quick porcelain plate lift clink, warm steam hiss, creamy melt drip, and fast dual comedy dialogue ending briskly with zero dead air, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje, Etalonaje Dulce y Packaging (`personajes-cocina-3d`)

Una vez aprobadas `100 %` de las **19 fotos** (`5` anclas + `14` planos) y descargados los clips `S01..S13.mp4` en `projects/P023_volcan_chocolate_lava/assets_flow/`:

```bash
# 1. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P023_volcan_chocolate_lava

# 2. Etalonaje inteligente dulce: pale_pop en S01-S08 y berry_pop desde S09 (chocolate profundo + vainilla blanca limpia)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P023_volcan_chocolate_lava --preset inteligente_dulce --golden-from 9 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P023_volcan_chocolate_lava

# 4. Ajustar SHOTS (incl. jump-cuts S04a/b/c, S05a/b, S08a/b) y CAPTIONS en assemble.py -> check -> render
python3 projects/P023_volcan_chocolate_lava/assemble.py
npx hyperframes check projects/P023_volcan_chocolate_lava
npx hyperframes render projects/P023_volcan_chocolate_lava --quality delivery --output projects/P023_volcan_chocolate_lava/renders/P023_volcan_chocolate_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10 cascada de lava)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P023_volcan_chocolate_lava/renders/P023_volcan_chocolate_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P023_volcan_chocolate_lava/renders/P023_volcan_chocolate_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P023_volcan_chocolate_lava/renders/P023_volcan_chocolate_final.mp4 --at 00:XX.X
```
