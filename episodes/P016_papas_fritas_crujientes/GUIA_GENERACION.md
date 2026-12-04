# Guía Maestra de Generación en Google Flow — Episodio `P016`: Papas Fritas que NUNCA se Aguadan 🍟🔥

- **Fecha:** 2026-11-10
- **Formato:** **Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** configurables en pasos de 1 s, probados primero en borrador `360p/720p` -> edición conversacional si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P016_papas_fritas_crujientes/`
- **Duración final objetivo:** **`44.00 segundos`** (`12` planos · `1080×1920` a `30 fps`)

---

## 1. Estrategia Anti-Copia y Reglas de Continuidad

1. **Un solo cuerpo protagonista (3 estados de textura):** A diferencia de improvisar cambios de forma, nuestro personaje siempre es un **bastón grueso rectangular de papa (`chunky steak-cut`)** con el mismo rostro 3D estilo Pixar:
   - **Estado A (`S01`):** Cocido pálido, húmedo, aceitoso y **doblado flácido a la mitad**.
   - **Estado B (`S02–S07`):** Papa cruda firme color crema-amarillo mate, recta y enérgica.
   - **Estado C (`S08–S12`):** Papa frita dorada ámbar con costra crujiente burbujeada y firme (hasta el twist de `S12`).
2. **Protocolo de Continuidad (`ANCHOR` vs. `L17`) con Omni 1.2 Flash:**
   - Adjunta **`CHARACTER_ANCHOR`** en **`[+]`** en todo plano donde aparezca el personaje, junto con el ancla de estación (**`🟢 ANCHOR_01/02/03`**) al abrir estación limpia o el **fotograma previo (`🔗 S(N-1)`)** al continuar sobre la misma comida/escena.
   - En `S10` (la Prueba de Fuego), adjunta **`🔗 Frame S01`** para lograr un **callback visual exacto** (mismo plato, mesa y encuadre del segundo `0.0`).
3. **Flujo óptimo para Gemini Omni 1.2 Flash (ahorro + consistencia de voz):**
   - **Duración por plano:** Selecciona **`4 s` o `5 s`** por clip (según la duración del plano en tabla). Como Omni 1.2 Flash admite de `3 s` a `15 s` en pasos de `1 s`, cada frase de **6 a 11 palabras** entra completa sin cortarse.
   - **Draft -> Ajuste Conversacional -> Upscale `1080p`:** Genera primero en borrador (`360p`/`720p`). Si una voz cambia de tono o un dedo/utensilio sale raro, usa la **edición conversacional** de Omni 1.2 Flash en lugar de empezar de cero; cuando el lip-sync y la voz queden perfectos, haz **upscale a `1080p`**.
   - **Audio limpio:** Pide siempre `no background music, dry close voice + crisp kitchen foley only`.
   - **Cero texto alucinado:** Pide `plain unmarked surfaces, no text, no watermarks` para evitar textos basura en tablas o botellas.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Bastón de Papa" (Estado B Base — Escala Grande/Chonky)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm kitchen counter background, character filling 65% of the vertical frame height. A single chunky thick steak-cut anthropomorphic raw French fry stick (substantial wide rectangular baton shape, creamy-yellow raw potato texture with subtle starchy matte skin), Pixar-style 3D photorealistic rendering. Huge expressive glossy hazel-brown eyes with bright circular catchlights, thick expressive dark brown eyebrows, large lively mouth with neat white upper teeth, short potato-colored arms ending in 4 fingers per hand, and short sturdy legs with 3 rounded toes. Standing upright close to the camera, warm natural morning side light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Nogal Lisa (Sin Texto)
```text
Vertical 9:16, tight medium close-up of a sunlit rustic kitchen workstation. A thick, completely plain smooth dark walnut wooden cutting board (no engraved text, no logos) resting on a warm wooden counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred green potted herbs and warm tiled backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Fuego — Olla con Aceite sobre Flama Azul
```text
Vertical 9:16, tight medium close-up shot of a heavy matte dark-enamel Dutch oven pot filled with clean golden frying oil sitting over a stainless steel gas burner with a subtle electric-blue gas flame ring underneath. Same sunlit warm wooden kitchen background with blurred window light from the left, 50mm f/2.0 lens, shallow depth of field, photorealistic, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Prueba — Primer Plano de Plato Blanco (Callback `S01` = `S10`)
```text
Vertical 9:16, tight close-up eye-level shot focused closely on the top edge of a matte warm-white ceramic plate resting on a warm rustic wooden table (camera close enough that the plate edge fills only the bottom third, leaving large blurred golden sunlit kitchen background above). Soft golden morning window light from the left, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, empty plate, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`44.00 s` totales)

| Plano | Tiempo final | Duración | Transición entrada | Adjuntar en `[+]` | Estado Personaje | Guion literal (Voz masculina latina ágil) |
|---|---:|---:|---|---|---|---|
| **`S01`** | `0.00 – 4.20 s` | `4.20 s` | Inicio directo | `CHARACTER_ANCHOR` + `ANCHOR_03` + `S01_END` | Estado A (pálido flácido) | *"¡AAAHHH! ¡PARA! ¡PAREZCO CALCETÍN MOJADO! ¿POR QUÉ SIEMPRE ME DEJAS ASÍ?!"* |
| **`S02`** | `4.20 – 8.00 s` | `3.80 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo recto) | *"¿Quieres que suene como vidrio? Primero córtame del mismo grosor."* |
| **`S03`** | `8.00 – 12.00 s` | `4.00 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo) | *"¡AAAH, ESTÁ HELADAAAA! ¡Échale vinagre y adiós almidón pegajoso!"* |
| **`S04`** | `12.00 – 15.50 s` | `3.50 s` | Corte seco + Zoom `1.12x` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (toalla) | *"¡Sécame bien! ¿O te pones los tenis sin secarte, campeón?"* |
| **`S05`** | `15.50 – 19.40 s` | `3.90 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_02` | Estado B (crudo) | *"¡QUIETOOOO! ¡El aceite no va hirviendo! Primera ronda a ciento cuarenta."* |
| **`S06`** | `19.40 – 23.40 s` | `4.00 s` | Corte seco (Macro POV) | `CHARACTER_ANCHOR` + `Frame S05` | Estado B/C pálido | *"¿Ves esas burbujas? Es el agua saliendo para no quedar chiclosa."* |
| **`S07`** | `23.40 – 26.80 s` | `3.40 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B/C pálido | *"¡Quita esa servilleta! El vapor suda y me ablanda toda."* |
| **`S08`** | `26.80 – 30.50 s` | `3.70 s` | Corte seco | `CHARACTER_ANCHOR` + `ANCHOR_02` | Estado C (dorándose) | *"¡Ahora sí, ciento noventa grados! Treinta segundos y sello mi costra."* |
| **`S09`** | `30.50 – 33.80 s` | `3.30 s` | Corte seco | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado C (dorado) | *"Sal apenas salgo del aceite. ¡Mira qué color, papá!"* |
| **`S10`** | `33.80 – 37.60 s` | `3.80 s` | Dip-to-Black `0.14 s` | `Imagen S09` (dorado) + `Frame S01` | Estado C (rígido acero) | *(CRUNCH)* *"¿Escuchaste eso? ¡Ni con martillo me doblas!"* |
| **`S11`** | `37.60 – 41.00 s` | `3.40 s` | Corte seco + Zoom `1.08x` | `Frame S10` | Estado C (orgulloso) | *"Ahora sí dime: ¿la cátsup va encima o aparte, valiente?"* |
| **`S12`** | `41.00 – 44.00 s` | `3.00 s` | Corte seco (Loop a `S01`) | `Frame S11` | Estado C -> doblado | *"¡Encima NOOOO, me vuelvo a aguadaaar—!"* |

---

## 4. Prompts Exactos Plano por Plano (`Nano Banana Pro` -> `Omni 1.2 Flash`)

> **Instrucción para cada plano:**
> 1. En `Create Image -> Nano Banana Pro (9:16)`, adjunta en **`[+]`** los archivos indicados y pega **`[IMG]`**.
> 2. Con la imagen generada como **Start Frame** (y opcionalmente `CHARACTER_ANCHOR` como referencia), abre **Gemini Omni 1.2 Flash**, selecciona **`5 s`** (o `4 s` en los de `3.0–3.5 s`), genera en borrador (`360p/720p`) pegando **`[VID]`**, corrige conversacionalmente si algo falla y haz **upscale a `1080p`**. Descarga como `SXX.mp4` en `assets_flow/`.

---

### `S01` (`0.00 – 4.20 s`) — HOOK EXPLOSIVO: Grito + Push-In + Sacudida en Arco
- **📎 ADJUNTAR EN `[+]` (Nano Banana Pro):**
  1. Para el **Start Frame** (`S01`): ya tienes tu imagen aprobada en arco doblado.
  2. Para el **End Frame** (`S01_END` — crea movimiento de cámara 3D real sin permitir que se enderece): adjunta **`S01` aprobada** en `[+]` y genera este cuadro final más cercano y agitado:
- **`[IMG S01_END]` (Nano Banana Pro, 9:16, adjuntando `S01` aprobada):**
  ```text
  Keep the exact same curved soggy limp pale French fry character gripped by horizontal stainless steel tongs in a downward U-bend, same sunlit kitchen and white plate from S01. Move the camera noticeably closer into an intense tight hero close-up focused on the character's drooping head and face (tongs lifted slightly higher and tilted up to the right, well above the plate), with the character screaming wildly in panic: mouth wide open in a loud shout, panicked raised eyebrows, arms waving slightly outward, STILL completely bent in the exact same limp downward U-curve (strictly 2 arms, 2 legs, NO straightening upright, plain faceless fries blurred below). Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01` — grito abierto desde el frame `0` + zoom-out revelación):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on the character's screaming wide-open face and zooming out smoothly while shaking slightly from 0.0s to 0.8s to reveal the tongs and plate below. Anchor lock: the pale greasy fry character MUST stay bent in its limp 90-degree downward arched U-curve from start to end without ever straightening upright. Action: IMMEDIATELY at 0.0s the fry character starts screaming mid-shout with arms waving frantically as the tongs jerk and shake it upward and sideways above the plate, making its limp rubbery body wobble violently while its legs kick weakly. Voice starts IMMEDIATELY at 0.0s at full explosive volume: high-energy explosive panicked young adult Latin American Spanish male voice screaming loudly in pure comedic fury and tight lip-sync: "¡AAAHHH! ¡PARA! ¡PAREZCO CALCETÍN MOJADO! ¿POR QUÉ SIEMPRE ME DEJAS ASÍ?!" Audio: loud high-energy panicked scream from frame 0 + crisp metallic tong shake + wet rubbery flop sound, NO silence at start, NO background music, NO subtitles, NO text. STRICTLY DO NOT straighten the body upright, DO NOT drop onto the plate, DO NOT add extra limbs or background faces.
  ```

---

### `S02` (`4.20 – 8.00 s`) — Diagnóstico del Corte Parejo (Regla `L06`: Papa entera bajo cuchillo elevado)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up on the plain walnut cutting board from ANCHOR_01 (no engraved text). Filling 50-55% of the vertical frame in the right foreground, the chunky raw firm upright potato fry character from CHARACTER_ANCHOR stands close to camera with determined eyebrows, pointing toward the center-left where two faceless human hands hold a sharp chef's knife suspended 2cm in the air directly above a large thick whole raw potato slab ready to slice down cleanly, next to a messy pile of uneven potato chunks on the far left and a few neat uniform fry batons in front (plain inanimate potatoes with NO faces, NO eyes, NO limbs). Warm side window light (4500K), 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S02` aprobada):**
  ```text
  Camera: subtle lively handheld kitchen camera breathing with a smooth progressive push-in toward the cutting area and the character's angry face. Anchor lock: the chunky raw potato fry character stays standing firmly on the right side of the dark walnut board, ONLY moving its upper torso slightly, wagging its pointing right index finger toward the cutting area while keeping its left hand resting on its hip. Action: on the left side of the board, the faceless human hands smoothly bring the chef's knife straight down twice in clean rhythmic chops to slice the whole raw potato slab into neat uniform fry batons, keeping fingers well clear of the blade. Voice starts at 0.2s: same consistent energetic young adult Latin American Spanish male voice, confident playful tone, tight lip-sync speaking: "¿Quieres que suene como vidrio? Primero córtame del mismo grosor." Audio: crisp rhythmic wooden cutting-board knife chops and dry room tone only. STRICTLY DO NOT move the character off the board, DO NOT deform or merge the knife into hands, DO NOT add extra limbs or fingers, NO faces on cut potatoes, NO text on board, NO music, NO subtitles.
  ```

---

### `S03` (`8.00 – 12.00 s`) — Baño Helado + Vinagre (Chiste del Almidón)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut counter from ANCHOR_01. In the right foreground filling 50% of frame height, the chunky raw potato fry character leans close to the lens dipping one toe cautiously into a clear glass bowl filled with crystal-clear icy water, ice cubes, and plain inanimate raw potato strips (NO faces on the strips), while a faceless human hand pours a splash of clear vinegar from an unlabeled clear glass bottle (no text). Shocked wide eyes, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S03` aprobada):**
  ```text
  Camera: subtle organic handheld camera tilting slightly toward the splashing ice water first, then smoothly pushing in slightly closer to the shivering fry character's shocked face. Anchor lock: the clear glass bowl, ice cubes, submerged potato strips, and clear glass bottle held from the upper-left stay in their same positions on the counter. Action: the human hand tilts the bottle slightly to pour a realistic clear stream of vinegar splashing gently onto the icy water surface while ice cubes bob softly; perched on the right rim of the bowl, the raw potato fry character shivers violently from head to toe with chattering teeth and wide shocked eyes as its dipped toe feels the freezing water. Voice starts immediately at 0.1s at high comedic energy: same consistent young adult Latin American Spanish male voice, loud frantic shivering shriek turning into energetic comedic tone, tight lip-sync speaking: "¡AAAH, ESTÁ HELADAAAA! ¡Échale vinagre y adiós almidón pegajoso!" Audio: crisp clear liquid splash and clinking ice cubes foley only. STRICTLY DO NOT drop the character into the bowl, DO NOT grow a third arm or extra legs, NO faces on submerged fries, NO labels or text on bottle, NO music, NO subtitles.
  ```

---

### `S04` (`12.00 – 15.50 s`) — El Secado Mortal
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + **`ANCHOR_01`** *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut cutting board and kitchen background from ANCHOR_01 (no glass bowl, no knife). Standing large in the left foreground filling 55% of the frame height, the chunky raw fry character wears a tiny white cotton towel draped loosely over its shoulders like after a shower, hands on hips glaring sarcastically right into the camera lens. Behind/right on a clean white cotton kitchen towel spread over the walnut board, faceless human hands press white paper towels firmly onto plain inanimate wet potato strips (NO faces, NO eyes, NO arms on the strips). 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, Start Frame = `S04` aprobada):**
  ```text
  Camera: slow confident dramatic push-in gliding closer toward the sarcastic glaring fry character's face for comedic emphasis. Anchor lock: the white cotton towel stays draped neatly over the character's shoulders, both feet stay planted firmly on the wooden table, and both hands start on its hips. Action: the large raw fry character leans slightly toward the camera raising one sarcastic eyebrow and pointing briefly with its right index finger while glaring cheekily; behind it on the white towel, the human hands gently press and pat the paper towels up and down twice over the wet potato strips to blot moisture. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, sharp sarcastic cheeky tone, tight lip-sync speaking: "¡Sécame bien! ¿O te pones los tenis sin secarte, campeón?" Audio: crisp soft paper towel patting and cloth rustle only. STRICTLY DO NOT remove the shoulder towel, DO NOT drop or duplicate hands/fingers, NO faces on background strips, NO music, NO text, NO subtitles.
  ```

---

### `S05` (`15.50 – 19.40 s`) — Secreto #1: Primera Fritura Tibia (`140 °C`)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_02` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up of the dark Dutch oven pot rim with clean warm oil over a low blue gas flame from ANCHOR_02. Plain pale inanimate potato fries (NO faces) simmer gently in tiny lazy bubbles inside the oil. Standing large in the foreground counter edge beside the pot rim (filling 50% of frame height), the chunky raw fry character raises both hands close to camera in an urgent "STOP" gesture toward a faceless human hand near the stove knob. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S05` aprobada):**
  ```text
  Camera: subtle energetic handheld motion with a slight horizontal pan/drift shifting attention slightly between the simmering pot, the human hand on the stove knob, and the bossy character's warning face. Anchor lock: the fry character's two feet stay planted firmly on the wooden counter edge on the left, and the black Dutch oven pot stays steady over the low blue gas flame. Action: the raw fry character waves both raised 4-finger hands urgently in a stop warning while the faceless human hand on the bottom-right stove knob pauses and pulls slightly back away from the knob; inside the pot, the oil simmers VERY gently with small slow lazy bubbles (not violent boiling). Voice starts immediately at 0.1s with strong urgent shouting energy: same consistent young adult Latin American Spanish male voice, loud panicked-bossy chef shout turning into firm instruction, tight lip-sync speaking: "¡QUIETOOOO! ¡El aceite no va hirviendo! Primera ronda a ciento cuarenta." Audio: soft gentle low simmering oil whisper only (NO loud roaring fry sound). STRICTLY DO NOT turn up the blue flame, DO NOT make oil violently splash, DO NOT let character step onto hot metal stove, NO faces on fries in oil, NO text, NO music, NO subtitles.
  ```

---

### `S06` (`19.40 – 23.40 s`) — PLANO DIFERENCIADOR: Macro Científico "Por Dentro"
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `Frame S05` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, extreme macro close-up right at the rim of the dark pot filled with gently shimmering oil from Frame S05. Close-up of plain pale inanimate par-cooked potato fries (NO faces) releasing crisp streams of fine micro-bubbles escaping upward through golden oil. Filling the lower-right foreground close to camera, the chunky fry character leans in with huge fascinated eyes pointing directly at the rising bubbles. Shallow depth of field, warm specular highlights, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S06` aprobada):**
  ```text
  Camera: smooth cinematic macro orbital glide pushing slowly along the shimmering oil rim, creating rich 3D parallax between the fascinated fry character in foreground and the bubbling fries inside the pot. Action: delicate steady streams of tiny crystal-clear micro-bubbles rise continuously off the submerged pale fries through the golden oil; peeking from the lower-right rim, the fry character points excitedly at the rising bubbles with huge fascinated eyes and lively lip-sync. Voice starts at 0.2s: same consistent young adult Latin American Spanish male voice, fascinated enthusiastic tone, speaking clearly: "¿Ves esas burbujas? Es el agua saliendo para no quedar chiclosa." Audio: crisp close-up gentle bubbling micro-simmer ASMR sound only. STRICTLY DO NOT submerge the character's face into the oil, DO NOT morph the pointing hand into extra fingers, NO faces on fries inside the pot, NO music, NO text, NO subtitles.
  ```

---

### `S07` (`23.40 – 26.80 s`) — Error #1 en Casa: Servilleta vs. Rejilla
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up on the walnut counter from ANCHOR_01. A shiny stainless steel wire cooling rack over a tray holds plain inanimate pale par-fried potato sticks (NO faces) emitting warm steam. Filling 55% of the right foreground close to camera, the chunky slightly par-cooked pale fry character shoves away a crumpled white paper napkin held by a faceless human hand entering from the left, eyebrows furrowed indignantly. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, Start Frame = `S07` aprobada):**
  ```text
  Camera: slight energetic handheld push-in moving gently closer toward the shoved napkin and indignant character. Anchor lock: the wire cooling rack and steaming par-fried potatoes stay resting flat on the tray, and the character's two feet stay planted firmly on the wood table. Action: the fry character pushes the crumpled white paper napkin back toward the left with its right hand while gesturing firmly with its left hand, glaring indignantly; the human hand pulls the paper napkin back slightly to the left as faint warm steam curls softly upward through the potatoes. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, exasperated warning tone, tight lip-sync speaking: "¡Quita esa servilleta! El vapor suda y me ablanda toda." Audio: crisp dry paper napkin crinkle and subtle wire rack tap only. STRICTLY DO NOT drop the napkin onto the fries, DO NOT cover the character's face with the napkin, NO extra fingers or arms, NO faces on fries on the rack, NO music, NO text, NO subtitles.
  ```

---

### `S08` (`26.80 – 30.50 s`) — Secreto #2: Segundo Golpe a `190 °C`
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_02` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight medium close-up of the dark Dutch oven pot from ANCHOR_02 now with strong blue flames underneath and furiously bubbling hot oil. A faceless human hand lowers a wire skimmer basket full of plain inanimate fries (NO faces) turning crispy golden brown in the roaring oil. Standing large in the foreground edge beside the pot (filling 50% of frame height), our chunky fry character now glows deep crispy golden-amber, raising both eyebrows thrilled at camera/pot. Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S08` aprobada):**
  ```text
  Camera: dynamic energetic handheld camera with a slight punch-in surge toward the pot and golden character as the basket plunges into the oil. Anchor lock: the deep crispy golden-amber fry character stands firmly on the wooden counter foreground-left, maintaining its exact golden fried crust color and texture throughout. Action: the faceless human hand lowers the wire skimmer basket smoothly a few centimeters down into the roaring hot oil, triggering a sudden vigorous burst of lively golden deep-frying bubbles and rich steam rising from the pot; the golden character pumps both tiny clenched fists upward joyfully with wide thrilled eyes. Voice starts at 0.2s: same consistent young adult Latin American Spanish male voice, hyped triumphant tone, tight lip-sync speaking: "¡Ahora sí, ciento noventa grados! Treinta segundos y sello mi costra." Audio: loud crisp vigorous deep-frying sizzle and oil bubble roar underneath clean dry voice. STRICTLY DO NOT turn the character pale again, DO NOT pass the basket through the solid pot rim, NO faces on fries in the basket, NO music, NO text, NO subtitles.
  ```

---

### `S09` (`30.50 – 33.80 s`) — Salado al Instante en Bowl
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01` *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight close-up shot on the sunlit counter from ANCHOR_01. A brushed stainless steel bowl rim fills the bottom half piled with crispy golden-brown inanimate French fries (NO faces on background fries). Faceless human fingers above sprinkle fine white salt crystals catching golden sunlight. Rising large in the center foreground (filling 55% of frame height), our chunky golden-crispy fry character poses heroically with hands on hips and a radiant smile. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, Start Frame = `S09` aprobada):**
  ```text
  Camera: smooth glamorous slow upward hero tilt / gentle pull-back from the golden bowl fries up to the smiling golden character bathed in falling salt crystals. Anchor lock: the golden character stays perched proudly in the exact center of the crispy golden fries in the stainless bowl, keeping its deep crispy golden-amber texture, both hands firmly on its hips, smiling radiantly. Action: the human fingers at the top gently rub together sprinkling a sparkling shower of fine white salt crystals falling gracefully through the warm sunlight onto the fries while subtle wisps of hot steam drift upward and the bowl gives one tiny crisp settle. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, charismatic proud tone, tight lip-sync speaking: "Sal apenas salgo del aceite. ¡Mira qué color, papá!" Audio: delicate crisp salt patter and faint dry crispy fry rattle inside the metal bowl only. STRICTLY DO NOT turn the character pale/raw, DO NOT bury or sink the character's face, NO faces on bowl fries, NO extra arms, NO music, NO text, NO subtitles.
  ```

---

### `S10` (`33.80 – 37.60 s`) — LA PRUEBA DE FUEGO (Callback Exacto `S01`)
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S09`** + **`Frame S01` aprobada** *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, exact same tight hero close-up framing (85mm lens), lighting, blurred wooden kitchen background, and white ceramic plate in the bottom third from Frame S01. On the plate sit plain crispy golden-brown inanimate fries (NO faces). Filling 65% of the frame width right across the center foreground, stainless steel tongs entering horizontally from the right grip ONLY the legs/right end of our oversized chunky fry character—now with the rich deep crispy golden-amber fried crust texture and proud face from S09—and unlike S01's limp arch, its rectangular body holds completely straight, flat, and rock-solid horizontal like a stiff steel bar pointing left without bending a single millimeter! Smiling smugly straight at the camera with its 2 arms crossed cleanly (strictly 2 arms, 2 legs, NO extra limbs). From the top-left, a faceless human hand holds the back edge of a shiny stainless butter knife poised 2cm above its golden crispy surface ready to scrape. Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, Start Frame = `S10` aprobada):**
  ```text
  Camera: subtle cinematic push-in glide closely tracking the knife blade scraping across the crispy crust during the first 0.6s, then easing gently back slightly as the proud fry character addresses camera. Anchor lock: the oversized golden crispy fry character MUST remain 100% rigid, flat, straight, and horizontal like an unbending steel beam held firmly at the right end by the stationary stainless steel tongs—ZERO drooping, ZERO bending, ZERO standing vertical. Action: during the first 0.6 seconds (vocal silence), the human hand smoothly slides the flat back edge of the stainless butter knife left-to-right across the character's crunchy top crust making tiny golden crumbs flake off without leaving a dent or bending the character a single millimeter; at 0.7s the knife lifts slightly away as the smug sideways character blinks, raises an eyebrow proudly, and speaks cleanly with its sideways mouth articulating naturally without distorting its face. Voice starts at 0.7s: same consistent young adult Latin American Spanish male voice, triumphant smug tone, tight lip-sync speaking: "¿Escuchaste eso? ¡Ni con martillo me doblas!" Audio: 0.0–0.6s ULTRA-CRISP loud ASMR knife-scraping crunchy crust sound alone, then dry confident voice. STRICTLY DO NOT bend or droop the body, DO NOT slice through or break the fry, DO NOT rotate or stand the fry upright, DO NOT distort the sideways face, NO faces on plate fries, NO music, NO text, NO subtitles.
  ```

---

### `S11` (`37.60 – 41.00 s`) — Falso Final + Pregunta de Guerra en Comentarios
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S10`** + **`Imagen aprobada S09`** *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, tight hero close-up keeping the exact same sunlit blurred kitchen background and white ceramic plate in the bottom third from S10 (NO tongs, NO knife). Standing upright proudly in the center on the plate (filling 55% of frame height, leaving 20% clean blurred headroom above its head so a bottle can enter in the next shot), our deep crispy golden-amber fry character from S09/S10 stands straight and confident with a playful challenging grin, pointing its index finger straight toward the camera while resting its other hand on its hip (strictly 2 arms, 2 legs, 4 fingers). Plain crispy golden-brown inanimate fries sit on the plate beside a small empty white ceramic dipping dish on the right (NO faces on background fries). 85mm f/1.8 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, Start Frame = `S11` aprobada):**
  ```text
  Camera: smooth confident comedic push-in gliding closer toward the character's pointing finger and teasing grin for the final question. Anchor lock: character stands upright and steady on the white ceramic plate beside the empty small white ceramic dipping dish on the right, keeping its deep crispy golden-amber texture and left hand resting on its hip. Action: the character leans subtly forward toward the lens, nodding playfully and wagging its pointing right index finger squarely at the viewer as it delivers its cheeky question with crisp lip-sync. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, playful challenging conversational tone: "Ahora sí dime: ¿la cátsup va encima o aparte, valiente?" Audio: clean quiet cozy kitchen room tone and dry crisp voice only. STRICTLY DO NOT let any bottle or hand enter from above yet, DO NOT turn pale, NO extra fingers on pointing hand, NO faces on background fries, NO music, NO text, NO subtitles.
  ```

---

### `S12` (`41.00 – 44.00 s`) — TWIST FINAL + Loop Directo a `S01`
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S11`** *(ya tienes la foto aprobada)*
- **`[IMG]`:** *(ya aprobada)*
  ```text
  Vertical 9:16, exact same tight close-up framing, lighting, white plate, plain fries, and small white ceramic dipping dish on the right from S11 (clean air with NO floating crumbs). Directly at the top headroom above the golden fry character's head, the pointed nozzle of a plain classic red plastic ketchup squeeze bottle (completely plain red plastic, NO label, NO text) held upside-down by a faceless human hand enters from the top edge, with a single glossy red ketchup drop forming at the nozzle tip ready to squirt straight down onto the character's head. The giant golden fry character looks straight up at the bottle in pure wide-eyed terror with mouth wide open in a scream and both little arms raised in panic (strictly 2 arms, 2 legs). Photorealistic, 85mm lens, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, Start Frame = `S12` aprobada):**
  ```text
  Camera: subtle dramatic handheld tremble on impact with a slight quick downward tilt tracking the character collapsing under the ketchup stream. Anchor lock: same framing, plate, ramekin, and upside-down plain red bottle entering from top center. Action: IMMEDIATELY at 0.1s the human hand squeezes the red bottle, shooting a thick glossy stream of bright red ketchup straight down onto the top of the golden fry character's head and face; as the red ketchup coats its top half (0.6s–3.9s), the previously stiff character loses all strength, trembles, and folds/flops heavily forward and downward toward the plate like limp wet rubber with frantic wide-eyed horror and raised arms, cut mid-collapse. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice escalating into a hilarious panicked cut-off scream: "¡Encima NOOOO, me vuelvo a aguadaaar—!" Audio: wet thick ketchup squirt/splat sound layered under panicked scream, NO background music, NO text, NO subtitles. STRICTLY DO NOT shoot white liquid or miss the character's head, DO NOT add tongs, DO NOT add faces to plate fries, NO extra arms, NO music, NO text.
  ```

---

## 5. Flujo de Ensamblaje en tu Mac (`Google Flow` -> `HyperFrames`)

1. Guarda los 12 clips descargados en `projects/P016_papas_fritas_crujientes/assets_flow/` nombrados `S01.mp4` ... `S12.mp4`.
2. Normaliza picos sin recodificar video (respalda crudos en `originals_raw/`):
   ```bash
   python3 scripts/process_clips.py --project projects/P016_papas_fritas_crujientes
   ```
3. Revisa en cada clip el segundo exacto donde el personaje **empieza a hablar** y ajusta `media_start` en `assemble.py` si algún clip empieza en `0.05 s` vs `0.35 s` (para no comerte la primera sílaba ni dejar silencio muerto).
4. Ensambla y renderiza en HyperFrames:
   ```bash
   python3 projects/P016_papas_fritas_crujientes/assemble.py
   npx hyperframes check projects/P016_papas_fritas_crujientes
   npx hyperframes render projects/P016_papas_fritas_crujientes --quality delivery --output projects/P016_papas_fritas_crujientes/renders/P016_papas_fritas_final.mp4
   ```
5. **Subtítulos capa superior:** Una vez tengas los clips reales ensamblados, activa `ENABLE_CAPTIONS = True` en `assemble.py` tras ajustar los timestamps palabra por palabra al habla real de Veo (o añade los subtítulos automáticos de 1 palabra blanca `#FFFFFF` con contorno negro sobre el render final).
