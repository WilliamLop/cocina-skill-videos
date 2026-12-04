# Guía Maestra de Generación en Google Flow — Episodio `P019`: Chilaquiles que NUNCA se Aguadan 🌽🔥

- **Fecha:** 2026-11-13
- **Formato:** **Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, probados primero en borrador `720p` -> edición conversacional si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P019_chilaquiles_crujientes/`
- **Duración final objetivo:** **`48.00 – 51.00 segundos`** (`11` planos · `1080×1920` a `30 fps` · Cero música de fondo)
- **Perfil Vocal Asignado:** **Voz masculina latina ágil, enérgica y sarcástica de chef** (la misma fórmula validada de la pechuga `P017`, sin BGM, voz seca al frente a `-14.5 LUFS` + foley crujiente puro).
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente` (`pale_pop` en crudo `S01–S03` y `golden_pop` automático desde fritura `S04–S11` con `--golden-from 4`).

---

## 1. Biblia del Episodio y Reglas de Oro (`L20`, `L29–L32`)

1. **Desastre Único del Plato (El "Totopo Papilla"):**
   - El dolor universal que todo el mundo odia al comer o hacer chilaquiles: el totopo se convierte en una **masa aguada, deshecha y fofa como papilla de bebé** por cometer los 3 errores clásicos (tortilla húmeda de comal, salsa aguada sin sofreír y hervir los totopos dentro de la sartén como si fuera caldo).
2. **Un Solo Cuerpo Protagonista (3 Estados de Textura — `CHARACTER_ANCHOR`):**
   - Un simpático **Totopo triangular de maíz artesanal** (`crispy golden triangular corn tortilla chip`) estilo Pixar 3D con ojos vivaces, cejas expresivas, boca elástica, **estrictamente `2` brazos (4 dedos) y `2` piernas (3 deditos)**:
     - **Estado A (`S01`):** Empapado en salsa verdosa, doblado hacia abajo como trapo mojado, blando y desmoronándose en una cuchara/tenedor sobre un plato de chilaquiles aguados.
     - **Estado B (`S02–S03`):** Triángulo de tortilla de maíz fresca oreada, opaca, firme y seca al tacto.
     - **Estado C (`S04–S11`):** Frito a la perfección en aceite a 180°C, dorado ámbar con pequeñas burbujas crujientes en la superficie, ultra rígido, bañado en salsa verde esmeralda brillante bien sofrita, con hilo de crema fresca, lluvia de queso cotija y plumitas de cebolla morada.
3. **Co-protagonista / 2º Personaje (`CHARACTER_ANCHOR_2`): "Don Tomatillo":**
   - Un **Tomatillo verde redondeado y tatemado** con pecas tostadas, cejas gruesas y personalidad de cocinero tradicional exigente (`cranky experienced Mexican tomatillo character`), que advierte sobre la salsa aguada y la manteca.
4. **Regla Visual `35 / 30 / 35`:**
   - **~35% Protagonista viviendo físicamente la receta:** Sufriendo el desastre, oreándose en la tabla, disfrutando el baño de salsa y presumiendo su crujido.
   - **~30% Food Porn VO + Jump-Cuts sin personaje:** Cortar tortillas con cuchillo de chef, burbujeo violento de fritura dorada en el sartén, comal con tomatillos y chiles tatemándose soltando humo aromático.
   - **~35% Interacción / Duelo con Don Tomatillo y Payoff final:** El secreto del sofrito y el montaje con crema y queso.
5. **Candado de Continuidad (`L17` Evolucionado — Estado C):**
   - `S02–S03` usan **`CHARACTER_ANCHOR`** (Estado B crudo/oreado).
   - **DESDE `S04` EN ADELANTE (`S04–S11`), PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** adjuntar siempre **`Frame S04` (dorado frito)** o frames transformados contiguos para mantener el color ámbar tostado y evitar regresiones a tortilla pálida.
6. **Checklist de Storyboard (`N/N` fotos aprobadas ANTES de animar):**
   - [ ] Exactamente `2` brazos (`4` dedos) y `2` piernas (`3` deditos) en Totopo y Don Tomatillo.
   - [ ] Comida secundaria sin caras (`plain inanimate tortilla chips, NO faces, NO limbs`).
   - [ ] Cero marcas, textos grabados en tablas o logos alucinados.
   - [ ] Zona inferior (`top > 1420 px`) despejada para subtítulos.
   - [ ] En `S09` (Prueba de Fuego ASMR): personaje mirando en **3/4 hacia cámara** + **`0.6 s` de silencio vocal inicial** para el *CRACK* atronador puro (y portada limpia sin texto).

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Totopo de Maíz" (Estado B Base — Crudo/Oreado)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit rustic Mexican kitchen counter background, character filling 60-65% of the vertical frame height. A single anthropomorphic thick artisanal golden-yellow corn tortilla chip (classic equilateral triangle shape with rounded corners, subtle rustic nixtamal corn texture with tiny natural specks, firm and dry, NOT soaked, NOT over-fried), Pixar-style 3D photorealistic rendering. Huge expressive glossy hazel eyes with bright circular catchlights, thick expressive eyebrows, lively mouth with neat white upper teeth and pink tongue, short tortilla-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Tomatillo"
```text
Vertical 9:16 tight full-body portrait on the same softly blurred warm sunlit rustic kitchen counter background, character filling 50-55% of the vertical frame height. A single anthropomorphic plump green Mexican husk tomato (tomatillo verde) with papery husk peeled back like a vintage chef collar and light charred toasted specks on its glossy emerald skin, Pixar-style 3D photorealistic rendering. Expressive determined brown eyes with thick bushy eyebrows, a comedic grumpy confident mouth, short green arms ending strictly in 4 fingers per hand, and short legs ending strictly in 3 rounded toes per foot. Standing upright with hands on hips, warm 4500K lighting, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Nogal y Azulejos Rústicos
```text
Vertical 9:16, tight medium close-up of a sunlit rustic Mexican kitchen workstation. A thick, completely plain smooth dark walnut wooden cutting board (no engraved text, no logos) resting on a warm wooden counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred terracotta bowls and warm earthy tiled backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Fuego — Sartén Profunda / Cazuela de Barro con Aceite Caliente
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a heavy matte black deep cast-iron skillet resting over a stainless steel gas burner with a subtle electric-blue gas flame underneath. Clear golden cooking oil fills 3cm of the bottom, shimmering with delicate convection heat ripples. Keep the exact same sunlit warm rustic kitchen background, window light from back-left, and warm tiled backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty oil, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Comal — Comal Caliente para Tatemar
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a traditional flat cast-iron comal or flat griddle resting over a gas burner. Keep the exact same rustic kitchen background, window light from back-left, and tiled backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty dry griddle, no hands, no food, no text.
```

### `ANCHOR_04`: Estación de Emplatado — Plato Hondo Rústico de Cerámica
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight close-up eye-level shot focused on a warm speckled earthenware ceramic shallow bowl resting on the rustic wooden table from ANCHOR_01. Soft golden morning window light from the left, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, empty bowl, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`49.50 s` totales)

| Plano | Tiempo final | Duración | Transición entrada | Adjuntar en `[+]` (`[IMG]`) | Estado Personaje | Guion literal (Voz masculina latina ágil y directa) |
|---|---:|---:|---|---|---|---|
| **`S01`** | `0.00 – 4.50 s` | `4.50 s` | Inicio directo | `CHARACTER_ANCHOR` + `ANCHOR_04` *(luego `S01` -> `S01_END`)* | Estado A (papilla aguada) | *"¡AAAH! ¡ME ESTOY DESHACIENDO! ¡PAREZCO PAPILLA DE BEBÉ! ¿POR QUÉ ME AHOGASTE ASÍ?!"* |
| **`S02`** | `4.50 – 8.00 s` | `3.50 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo en tabla) | *"¿Quieres chilaquiles crujientes? El error mortal es usar tortillas calientes recién salidas del comal."* |
| **`S03`** | `8.00 – 11.50 s` | `3.50 s` | Corte seco + Zoom `1.10x` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (oreándose) | *"Usa tortillas frías de ayer, córtalas en triángulos y déjalas orear media hora. Tortilla seca no absorbe grasa."* |
| **`S04`** | `11.50 – 15.50 s` | `4.00 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_02` | **Estado C (dorado frito)** | *"Al aceite a 180 grados hasta que suenen a cascabel. ¡Tienen que salir rígidos como escudo!"* |
| **`S05`** | `15.50 – 19.50 s` | `4.00 s` | Dip-to-Black `0.14 s` | `ANCHOR_03` *(Food Porn VO)* | Sin personaje *(Tatemado)* | *"Tatemamos tomatillo, serrano, ajo y cebolla. Cero agua en la licuadora: que el jugo del tomate haga la magia."* |
| **`S06`** | `19.50 – 23.50 s` | `4.00 s` | Corte seco (Duelo) | `Frame S04` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | Estado C + Don Tomatillo | *"¡Ojo! La salsa SE SOFRÍE con manteca hasta que espese y reduzca. ¡Salsa aguada es crimen!"* |
| **`S07`** | `23.50 – 27.50 s` | `4.00 s` | Corte seco + Push-in | `Frame S04` + `ANCHOR_02` | Estado C (baño) | *"Y el secreto sagrado: apagas el fuego y SOLO los bañas 20 segundos antes de servir. ¡Jamás los hiervas como sopa!"* |
| **`S08`** | `27.50 – 32.00 s` | `4.50 s` | Dip-to-Black `0.14 s` | `ANCHOR_04` *(Food Porn VO)* | Sin personaje *(Emplatado)* | *"Hilo de crema ácida bien espesa, lluvia de queso fresco desmoronado y plumitas de cebolla morada."* |
| **`S09`** | `32.00 – 37.00 s` | `5.00 s` | Dip-to-Black `0.14 s` | `Frame S04` + `ANCHOR_04` + `Frame S01` | Estado C (3/4 frente) | *(0.6s ASMR: ¡CRACK!)* *"¿Escuchaste ese crujido? Bañado en salsa hirviendo, ¡pero firme como roca!"* |
| **`S10`** | `37.00 – 42.00 s` | `5.00 s` | Corte seco + Zoom `1.08x` | `Frame S09` | Estado C (orgulloso) | *"Pregunta seria para abrir debate hoy: ¿chilaquiles verdes o rojos? ¿Y eres de totopo crujiente o suave?"* |
| **`S11`** | `42.00 – 46.50 s` | `4.50 s` | Corte seco (Loop a `S01`) | `Frame S10` | Estado C -> Aplastado | *"¡Momento! ¿Y ese huevo estrellado gigante de dónde sal— ¡AY NO, NO ME APLAST—!"* |

---

## 4. Prompts Exactos Plano por Plano (`Nano Banana Pro` -> `Omni 1.2 Flash`)

> **Instrucción operativa:**
> 1. Primero genera **todas las imágenes** en `Nano Banana Pro (9:16)` adjuntando en **`[+]`** los archivos indicados.
> 2. Una vez aprobadas todas las fotos (`N/N`), abre **Gemini Omni 1.2 Flash (`Video · Frames · 9:16 · 720p`)**:
>    - **`S01`:** Pon `Start = S01_END` y `End = S01` (`5 s`) para arrancar gritando desde el frame 0.
>    - **`S02–S11`:** Pon **solo `Start = SXX aprobada`** (`End` vacío), clips de `4 s` (`5 s` en `S09` y `S10`).
>    - Upscale a **`1080p`** y guarda como `S01.mp4` ... `S11.mp4` en `projects/P019_chilaquiles_crujientes/assets_flow/`.

---

### `S01` (`0.00 – 4.50 s`) — HOOK EXPLOSIVO: Totopo Papilla Aguada + Grito
- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro, 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_04`):**
  ```text
  Vertical 9:16, tight hero close-up portrait (85mm f/1.8 lens, shallow creamy bokeh), keeping the warm sunlit rustic kitchen lighting and earthenware ceramic bowl edge softly blurred in the bottom third from ANCHOR_04. Filling 60% of the center frame, a metal spoon entering from the right lifts ONE oversized anthropomorphic tortilla chip character keeping the exact huge eyes and eyebrows from CHARACTER_ANCHOR—now completely soggy, waterlogged, limp, and drooping like a wet rag over the spoon edges, covered in runny watery green salsa, pale and disintegrating into mush with wide panicked teary eyes, shouting with mouth wide open in comedic horror, 2 little soggy arms waving desperately, and 2 floppy soggy legs dangling below (strictly 2 arms, 2 legs, NO extra limbs). Below in the bowl lies a pool of runny soggy shapeless green chilaquiles mush (strictly NO faces, NO eyes on background food). Photorealistic, no text.
  ```
- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro, 9:16, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same completely soggy limp waterlogged green-coated tortilla chip character resting on the metal spoon, same sunlit rustic kitchen and ceramic bowl from S01. Move the camera noticeably closer into an intense tight hero close-up focused on the character's panicked screaming face, screaming frantically in comedic agony: mouth wide open even wider in a loud hoarse shout, panicked raised eyebrows, 2 little arms waving frantically, dripping runny green salsa (strictly 2 arms, 2 legs, faceless food mush in background). Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on the character's screaming wide-open soggy face and zooming out smoothly while shaking slightly from 0.0s to 0.8s to reveal the metal spoon and runny chilaquiles bowl below. Anchor lock: the soggy limp waterlogged tortilla chip character MUST keep its floppy drooping wet texture without turning crispy or rigid. Action: IMMEDIATELY at 0.0s the soggy chip character starts screaming mid-shout with both little arms waving frantically while the spoon wobbles slightly and drops of green salsa drip down. Voice starts IMMEDIATELY at 0.0s at full explosive volume: high-energy raspy panicked young adult Latin American Spanish male voice screaming loudly in comedic agony with tight lip-sync: "¡AAAH! ¡ME ESTOY DESHACIENDO! ¡PAREZCO PAPILLA DE BEBÉ! ¿POR QUÉ ME AHOGASTE ASÍ?!" Audio: loud explosive panicked hoarse scream from frame 0 + wet squishy dripping sauce foley, NO silence at start, NO background music, NO subtitles, NO text. STRICTLY DO NOT add extra limbs, NO faces on background food.
  ```

---

### `S02` (`4.50 – 8.00 s`) — El Error Mortal: Tortillas Calientes del Comal
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the plain dark walnut cutting board from ANCHOR_01. Filling 50-55% of the frame in the right foreground, the fresh dry golden corn tortilla chip character from CHARACTER_ANCHOR stands firmly with serious chef-like furrowed eyebrows, pointing with its right index finger toward the center-left where a faceless human hand holds a hot steaming soft round corn tortilla straight off a comal, with visible steam rising from it (plain inanimate round tortilla with NO faces, NO limbs). Warm morning side window light (4500K), 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S02` aprobada · `End` vacío):**
  ```text
  Camera: subtle lively handheld kitchen camera with a gentle push-in toward the pointing chip character's expressive face. Anchor lock: the tortilla chip character stays firmly planted on the right side of the dark walnut board, gesturing authoritatively with its pointing finger while shaking its head in disapproval. Action: the character speaks with animated comedic confidence while on the left the human hand sets down the steaming soft tortilla. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice (clear confident chef tone, NO rasp), tight lip-sync speaking: "¿Quieres chilaquiles crujientes? El error mortal es usar tortillas calientes recién salidas del comal." Audio: subtle room tone and soft thud of tortilla on wooden board only, NO music, NO text.
  ```

---

### `S03` (`8.00 – 11.50 s`) — Tortilla de Ayer + El Secreto del Oreo
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the sunlit dark walnut board from ANCHOR_01. In the left foreground filling 50% of frame height, the golden tortilla chip character leans proudly with arms crossed over its chest, smiling smugly. Next to it on the right side of the board, neat stacks of plain cold inanimate corn tortillas have been cleanly cut into crisp triangular wedges, spread out neatly in a single layer to air-dry in the golden window sunlight (strictly NO faces, NO eyes on cut tortilla triangles). 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S03` aprobada · `End` vacío):**
  ```text
  Camera: smooth slow push-in gliding slightly from the spread-out tortilla wedges toward the smiling chip character's proud face. Anchor lock: the stacks of dry triangular cut tortillas remain neatly arranged on the walnut board. Action: the tortilla chip character uncrosses its arms, gestures smoothly toward the cut triangles, and taps its chest proudly. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice, authoritative teaching tone, tight lip-sync speaking: "Usa tortillas frías de ayer, córtalas en triángulos y déjalas orear media hora. Tortilla seca no absorbe grasa." Audio: crisp dry rustle of tortilla chips and soft kitchen ambiance only, NO music, NO text.
  ```

---

### `S04` (`11.50 – 15.50 s`) — Fritura Maestra a 180°C (Nace el Estado C Dorado)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_02`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up shot focused closely on the deep black skillet with hot bubbling oil from ANCHOR_02. Filling 50% of the frame standing triumphantly on the wooden counter right beside the skillet rim, the tortilla chip character has transformed into ESTADO C: beautifully toasted deep golden-amber color with delicious crisp toasted corn bubbles on its surface, looking ultra sturdy and rigid like a champion shield, holding a tiny metal slotted spider strainer in one hand. In the bubbling golden oil inside the pan, plain inanimate triangular tortilla chips sizzle happily with energetic golden bubbles (strictly NO faces in the oil). 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S04` aprobada · `End` vacío):**
  ```text
  Camera: dynamic push-in with subtle handheld excitement toward the sizzling skillet and the triumphant golden chip character. Anchor lock: the golden toasted chip character keeps its crisp amber bubble texture and firm posture beside the skillet. Action: the tortilla chips sizzle and bubble vigorously in the hot oil while the golden chip character taps its rigid chest and raises the metal strainer enthusiastically. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice, hyped culinary excitement, tight lip-sync speaking: "Al aceite a 180 grados hasta que suenen a cascabel. ¡Tienen que salir rígidos como escudo!" Audio: loud crisp sizzling and frying oil bubbling foley + metallic strainer tap only, NO music, NO text.
  ```

---

### `S05` (`15.50 – 19.50 s`) — Food Porn VO: Tatemado + Licuado Sin Agua
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_03` *(Food Porn Puro — SIN personaje)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight macro close-up top-angle shot over the hot flat cast-iron griddle from ANCHOR_03. Six fresh plump green tomatillos, two serrano peppers, two unpeeled garlic cloves, and a thick white onion wedge sizzle on the hot iron, showing gorgeous black charred blistered spots (tatemado) with delicate aromatic white wisps of smoke rising. High-end culinary photography, 50mm f/1.8 lens, shallow depth of field, strictly NO faces, NO characters, NO eyes, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S05` aprobada · `End` vacío):**
  ```text
  Camera: intense dynamic macro panning across the blistered charred tomatillos and chiles on the sizzling comal, then quick whip-pan to an empty blender jar where charred ingredients fall in with zero added water. Action: metal tongs flip one charred blistered tomatillo showing smoky grill marks and blistered skin; steam rises gently. Voiceover starts at 0.15s: same consistent young adult Latin American Spanish male voice in off, crisp fast delivery: "Tatemamos tomatillo, serrano, ajo y cebolla. Cero agua en la licuadora: que el jugo del tomate haga la magia." Audio: loud sizzle of blistering vegetables on hot griddle + tongs clicking only, NO music, NO text.
  ```

---

### `S06` (`19.50 – 23.50 s`) — Duelo con Don Tomatillo: ¡La Salsa Se Sofríe!
- **📎 ADJUNTAR EN `[+]`:** `Frame S04` + `CHARACTER_ANCHOR_2` + `ANCHOR_02`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up shot on the rustic stove station from ANCHOR_02. In the skillet, thick rich emerald-green salsa simmers and bubbles vigorously with glossy fat droplets on the surface. On the left foreground, the golden toasted chip character (Estado C from Frame S04) points firmly into the pan. On the right, the grumpy husk tomato character Don Tomatillo (from CHARACTER_ANCHOR_2) stands with hands on hips, nodding vigorously in agreement beside the simmering sauce. Both characters looking lively, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S06` aprobada · `End` vacío):**
  ```text
  Camera: lively handheld camera framing the comedic duo beside the bubbling skillet. Anchor lock: both characters stay on their respective sides (golden chip on left, Don Tomatillo on right); the thick green salsa simmers richly without thinning out. Action: the golden chip gestures passionately toward the simmering pan, while Don Tomatillo wags an authoritative green finger and nods sternly. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice, punchy emphatic chef tone, tight lip-sync speaking: "¡Ojo! La salsa SE SOFRÍE con manteca hasta que espese y reduzca. ¡Salsa aguada es crimen!" Audio: rich thick simmering sauce bubbling foley and skillet warmth only, NO music, NO text.
  ```

---

### `S07` (`23.50 – 27.50 s`) — El Baño Sagrado de 20 Segundos (Fuego Apagado)
- **📎 ADJUNTAR EN `[+]`:** `Frame S04` + `ANCHOR_02`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight dramatic action close-up focused into the skillet with thick steaming emerald-green sauce. The golden toasted chip character (from Frame S04) stands bravely inside the edge of the skillet, while a faceless human hand gently pours a generous scoop of hot thick green salsa from a wooden spoon directly over its back, coating it in a glossy vibrant green glaze while the chip character flexes both sturdy little arms with an ecstatic smile, staying completely firm and rigid. Warm steam rising, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S07` aprobada · `End` vacío):**
  ```text
  Camera: smooth dynamic push-in gliding closer toward the golden chip character enjoying the glossy green sauce shower. Anchor lock: the chip character stays completely sturdy and triangular without softening or bending under the hot salsa coat. Action: the wooden spoon finishes drizzling the thick green sauce; the chip character flexes both arms proudly and beams at camera. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, intense insider tip delivery, tight lip-sync speaking: "Y el secreto sagrado: apagas el fuego y SOLO los bañas 20 segundos antes de servir. ¡Jamás los hiervas como sopa!" Audio: luscious thick sauce splashing and gentle steam sizzle only, NO music, NO text.
  ```

---

### `S08` (`27.50 – 32.00 s`) — Food Porn VO: Emplatado y Coronación
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_04` *(Food Porn Puro — SIN personaje)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight macro hero shot focused on the rustic earthenware ceramic bowl from ANCHOR_04. A generous mountain of crisp golden tortilla chips coated in thick glistening emerald-green salsa fills the bowl. A human hand from above drizzles a thin zigzag ribbon of thick white Mexican crema ácida across the top, followed by a delicate sprinkle of crumbly white cotija cheese and thin rings of fresh red onion and vibrant cilantro leaves. Commercial Food Porn lighting, 85mm f/2.0 lens, shallow depth of field, strictly NO faces, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S08` aprobada · `End` vacío):**
  ```text
  Camera: luxurious slow-motion downward push-in focused on the coronation of toppings over the steaming green chilaquiles bowl. Action: thick white crema drizzles smoothly in a neat zigzag across the glistening green chips, followed by crumbles of white queso cotija tumbling down and red onion rings landing gracefully. Voiceover starts at 0.15s: same consistent young adult Latin American Spanish male voice in off, appetizing mouth-watering cadence: "Hilo de crema ácida bien espesa, lluvia de queso fresco desmoronado y plumitas de cebolla morada." Audio: soft delicate drizzle foley and room tone only, NO music, NO text.
  ```

---

### `S09` (`32.00 – 37.00 s`) — PRUEBA DE FUEGO ASMR: ¡El Gran Crunch!
- **📎 ADJUNTAR EN `[+]`:** `Frame S04` + `ANCHOR_04` + `Frame S01` *(Callback al plato del inicio)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight hero close-up portrait (85mm f/1.8 lens, shallow creamy bokeh) on the rustic ceramic bowl from S01 and ANCHOR_04. Standing proudly in the center filling 60% of frame height, looking in 3/4 angle toward camera, the golden chip character (Estado C from Frame S04) is coated in vibrant emerald salsa with ribbons of white crema and cotija crumbles, looking completely triumphant and crispy. Stainless steel fork prongs press firmly onto its top edge, cleanly snapping a tiny crispy triangular corner off with crisp golden shards scattering, revealing its dry flaky rigid interior. 85mm f/1.8 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S09` aprobada · `End` vacío):**
  ```text
  Camera: intense steady close-up on the character's 3/4 face and the fork pressing down. Anchor lock: the character looks in 3/4 angle toward camera with huge proud eyes. Action: from 0.0s to 0.6s STRICT SILENCE FROM CHARACTER: the fork firmly snaps the crisp edge of the chip with a loud explosive resonant CRACK sound and visible crisp shards flying. At 0.6s the chip character winks cheekily and talks with triumphant energy. Voice starts at 0.70s: same consistent young adult Latin American Spanish male voice, triumphant boasting chef tone, tight lip-sync speaking: "¿Escuchaste ese crujido? Bañado en salsa hirviendo, ¡pero firme como roca!" Audio: loud hyper-crispy resonant CRACK crunch foley from 0.1s to 0.5s, voice enters at 0.7s, NO background music, NO text.
  ```

---

### `S10` (`37.00 – 42.00 s`) — Falso Final + Gatillo de Debate en Comentarios
- **📎 ADJUNTAR EN `[+]`:** `Frame S09`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the rustic kitchen counter. The crowned golden chip character from S09 (coated in green sauce, crema and cheese) stands upright, leaning casually against a small Mexican ceramic salsa boat, crossing its legs with a smug confident grin, pointing directly at the camera with both hands like asking an engaging question to the audience. Warm golden window lighting, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S10` aprobada · `End` vacío):**
  ```text
  Camera: subtle handheld push-in gliding smoothly toward the character's inquisitive charismatic face. Anchor lock: the character maintains its proud saucy look and charming stance. Action: the character points toward camera, gestures inquisitively with raised eyebrows, inviting the audience to debate. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, engaging community host tone, tight lip-sync speaking: "Pregunta seria para abrir debate hoy: ¿chilaquiles verdes o rojos? ¿Y eres de totopo crujiente o suave?" Audio: dry vocal clarity and subtle kitchen atmosphere only, NO music, NO text.
  ```

---

### `S11` (`42.00 – 46.50 s`) — TWIST FINAL: Ataque del Huevo Estrellado (Bucle a `S01`)
- **📎 ADJUNTAR EN `[+]`:** `Frame S10`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up keeping the exact setup and position from S10, with 25% empty headroom above the character's head. The confident golden chip character looks up with wide shocked panic eyes as a giant sunny-side-up fried egg with a huge wobbling liquid golden yolk and crispy lacy edges is held directly above it by a metal spatula, about to plop right on top of it. Comedic horror expression, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S11` aprobada · `End` vacío):**
  ```text
  Camera: quick punch-in upward tilt following the character's panicked gaze toward the descending fried egg above. Action: the character glances up in terror, raises both little arms to shield its head, and just as the hot fried egg begins to drop onto it, the video cuts abruptly on the shout. Voice starts at 0.10s: same consistent young adult Latin American Spanish male voice, frantic panicked comedic scream: "¡Momento! ¿Y ese huevo estrellado gigante de dónde sal— ¡AY NO, NO ME APLAST—!" Audio: comical startled gasp and rising panic scream abruptly cut off mid-word, NO music, NO text.
  ```

---

## 5. Protocolo de Producción y Ensamblaje en HyperFrames

```bash
# 1. Normalizar audios a -14.5 LUFS (loudnorm two-pass)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P019_chilaquiles_crujientes

# 2. Etalonaje inteligente (pale_pop en S01-S03, golden_pop desde S04)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P019_chilaquiles_crujientes --preset inteligente --golden-from 4 --stats

# 3. Calibrar banda vocal y verificar grillas
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P019_chilaquiles_crujientes

# 4. Ensamblar y renderizar master
python3 projects/P019_chilaquiles_crujientes/assemble.py
npx hyperframes check projects/P019_chilaquiles_crujientes
npx hyperframes render projects/P019_chilaquiles_crujientes --quality delivery --output projects/P019_chilaquiles_crujientes/renders/P019_chilaquiles_final.mp4

# 5. Extraer portadas de alto CTR para YouTube / TikTok (segundo 00:01.0 y clímax limpio 00:32.4)
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P019_chilaquiles_crujientes/renders/P019_chilaquiles_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P019_chilaquiles_crujientes/renders/P019_chilaquiles_final.mp4 --at 00:32.4
```
