# Guía Maestra de Generación en Google Flow — Episodio P006: Corona de Papines al Romero y Tocino con Camembert Fundente al Horno

- **Fecha:** 2026-10-21
- **Combinación Matriz 2×2:** `1B`
  - **Formato Editorial:** Formato 1: Cocina POV Editorial ASMR (Full 9:16 Pantalla Completa, 1080x1920)
  - **Estilo de Fabricación:** Estilo B: Híbrido Percusivo (7 Jump-Cuts de Imágenes Consecutivas 0.35s con SFX de Impacto + 8 Clips de Video .mp4 en Fuego, Horno y Payoff)
- **Referencia base:** Video viral *Potatoes with Camembert* (POV ASMR comfort food rústico)
- **Proyecto HyperFrames asociado:** `projects/P006_camembert_papas_tocino/`
- **Duración final del Short:** **`18.50 segundos`** (`15 planos` · `1080x1920` a `30 fps`)

---

## 1. Justificación Estratégica: ¿Por qué Formato 1 con Estilo B es la Elección Perfecta?

1. **Alineación con Formato 1 (POV ASMR 9:16):**
   - La referencia original es cocina editorial inmersiva sin presentador ni diálogo: manos que ejecutan acciones precisas sobre madera noble, texturas doradas, chisporroteo y queso fundente.
2. **Superioridad de Estilo B frente a Estilo A en esta receta:**
   - **Cero Deformaciones de IA en Manos:** Envolver 6-8 papitas con tiras de tocino o picar ajo en video continuo hace que los modelos generativos deformen dedos o generen inconsistencias anatómicas. El Jump-Cut percusivo de 0.35s resuelve la acción con impacto instantáneo y perfección geométrica.
   - **Ritmo Adictivo y Aceleración:** Los 7 jump-cuts en tabla (S03 a S09) condensan toda la preparación en solo 2.45 segundos con sonidos de impacto real (`knife_slice.wav`, `knife_chop_wood.wav`, `bench_scraper.wav`, `spice_sprinkle.wav`), elevando la dopamina y la retención del espectador.
   - **Eficiencia y Calidad Máxima:** Ahorra el 46% de las generaciones de video, reservando **Veo 3.1 Quality** exclusivamente para donde las físicas de calor importan: el hervor dentro del horno, el doramiento del tocino y el estiramiento cremoso del queso en el payoff.

---

## 2. Reglas de Oro y Protocolo de Continuidad Canónica (Regla L17)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                 PROTOCOLO DE CONTINUIDAD ACUMULATIVA EN [+] (L17)           │
├─────────────────────────────────────────────────────────────────────────────┤
│ 🟢 INICIO DE ESTACIÓN (Superficie limpia):                                  │
│    Usa `ANCHOR_01` vacío SOLO cuando la tabla de nogal se inaugura en S03. │
│                                                                             │
│ 🔗 PLATO EN PROGRESO (Regla L17 Step-Anchor Chaining):                       │
│    Desde que el Camembert se corta y se arma la corona, NUNCA adjuntes      │
│    el Anchor vacío. Adjunta en [+] la IMAGEN O FRAME DEL PLANO ANTERIOR     │
│    `S(N-1)` para conservar exactamente la misma comida, el mismo molde y   │
│    las mismas capas.                                                        │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Imágenes Ancla de Escenario (Generar una sola vez en `Nano Banana Pro 9:16`)

### `ANCHOR_01` (Estación Principal de Nogal — Tabla Vacía)
```text
Vertical 9:16, 45-degree high-angle POV shot of a warm rustic kitchen workstation. A thick dark end-grain walnut wooden cutting board resting on a matte warm-grey limestone countertop. Soft natural morning daylight coming from a window on the left (4500K), subtle warm shadows, shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, empty center ready for ingredients, no hands, no food, no text.
```

### `ANCHOR_02` (Estación de Horno — Molde Rústico con Papel Pergamino Vacío)
```text
Vertical 9:16, 45-degree high-angle POV shot of a round 26cm fluted glass and ceramic baking dish lined with rustic crumpled brown baking parchment paper, resting on a dark walnut wooden kitchen counter. Warm side daylight from the left (4500K), 50mm f/2.0 lens, shallow depth of field, photorealistic, empty parchment ready for food, no hands, no food, no text.
```

---

## 4. Mapa Cronométrico Sincronizado Segundo a Segundo (18.50s)

| Plano | Tipo | Rango de Tiempo | Duración | Referencia en `[+]` | Acción Culinaria | Audio Foley / SFX |
|---|---|---|---|---|---|---|
| **`S01`** | `video` (.mp4) | `0.00s – 1.40s` | `1.40s` | 🟢 `ANCHOR_02` | **Hero Reveal:** Fuente de horno humeante con Camembert dorado y papas crujientes | Burbujeo cálido suave |
| **`S02`** | `video` (.mp4) | `1.40s – 2.70s` | `1.30s` | 🔗 `Frame S01` | **Acción Hook:** Tenedor clava papa y dipea en el queso elástico fundido | `CRUNCH` + queso elástico |
| **`S03`** | `image` (.png) | `2.70s – 3.05s` | `0.35s` | 🟢 `ANCHOR_01` | Camembert entero desenvuelto con cuchillo apoyado arriba | `knife_slice.wav` |
| **`S04`** | `image` (.png) | `3.05s – 3.40s` | `0.35s` | 🔗 `Imagen S03` | Corte en cuadrícula de rombos en la corteza superior | `knife_chop_wood.wav` |
| **`S05`** | `image` (.png) | `3.40s – 3.75s` | `0.35s` | 🔗 `Imagen S04` | Papines cocidos alineados con tiras de tocino ahumado al lado | `knife_chop_wood.wav` |
| **`S06`** | `image` (.png) | `3.75s – 4.10s` | `0.35s` | 🔗 `Imagen S05` | Papines envueltos individualmente en tiras de tocino | `knife_chop_wood.wav` |
| **`S07`** | `image` (.png) | `4.10s – 4.45s` | `0.35s` | 🔗 `Imagen S06` | Ajo prensado cayendo en cuenco con mantequilla fundida | `bench_scraper.wav` |
| **`S08`** | `image` (.png) | `4.45s – 4.80s` | `0.35s` | 🔗 `Imagen S07` | Lluvia de tomillo fresco deshojado y sal en la mantequilla | `spice_sprinkle.wav` |
| **`S09`** | `image` (.png) | `4.80s – 5.15s` | `0.35s` | 🔗 `Imagen S08` | Montaje: Camembert central con corona de papines en el molde | `knife_chop_wood.wav` |
| **`S10`** | `video` (.mp4) | `5.15s – 6.60s` | `1.45s` | 🔗 `Imagen S09` | Brocha untando la mantequilla de ajo y tomillo sobre papas y queso | Pincelado húmedo y hierbas |
| **`S11`** | `video` (.mp4) | `6.60s – 8.10s` | `1.50s` | 🔗 `Frame S10` | Entrada de la bandeja al horno caliente sobre la rejilla | Sonido metálico de horno |
| **`S12`** | `video` (.mp4) | `8.10s – 10.00s` | `1.90s` | 🔗 `Frame S11` | Interior del horno: Tocino chisporroteando y queso inflando dorado | `SIZZLE` activo de horno |
| **`S13`** | `video` (.mp4) | `10.00s – 11.50s`| `1.50s` | 🔗 `Frame S12` | Manoplas sacan la bandeja humeante del horno a la mesa | Apoyo contundente en madera |
| **`S14`** | `video` (.mp4) | `11.50s – 14.80s`| `3.30s` | 🔗 `Frame S13` | Tenedor pincha papa con tocino y la sumerge en el Camembert fundido | Inmersión densa en queso |
| **`S15`** | `video` (.mp4) | `14.80s – 18.50s`| `3.70s` | 🔗 `Frame S14` | Payoff: Bocado levantado con hilo de queso y vapor hacia la lente | Vapor caliente y crujido |

---

## 5. Prompts Exactos Plano por Plano (`S01` a `S15`)

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.70 s`)

#### Plano `S01` (`0.00 s – 1.40 s`) — Hero Reveal del Plato Terminado `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Molde rústico con papel pergamino)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot of a freshly baked, sizzling gourmet Camembert and potato wreath in a round glass dish lined with crumpled rustic parchment paper on a dark walnut table. In the center, a 250g round Camembert cheese with crosshatch diamond score marks on its bubbly, golden-brown blistered top, molten melted cheese oozing from the center. Surrounding the cheese in a tight circular wreath are 8 golden baby potatoes individually wrapped in crispy browned bacon slices, glistening with melted garlic herb butter and flecks of fresh green thyme. Wisps of aromatic steam rising, warm side window lighting (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Cinematic slow push-in toward the sizzling baked Camembert dish as delicate hot steam rises continuously from the golden blistered cheese and tiny oil bubbles sizzle along the crispy bacon edges. Glistening butter sheen under warm natural side lighting. Crisp ASMR kitchen audio: faint warm cheese bubbling and sizzling bacon fat, cozy kitchen ambience, no music, no voice, no glitches.
  ```

---

#### Plano `S02` (`1.40 s – 2.70 s`) — Acción Táctil del Hook (Dip Elástico) `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S01` (Regla L17: Conserva idéntico el plato terminado)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same baked Camembert and crispy bacon potato wreath from the reference image intact. A stainless steel fork with wooden handle has pierced one crispy bacon-wrapped potato and is positioned 2 centimeters above the bubbling molten center of the Camembert, ready to plunge into the molten cheese. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fork presses the crispy bacon-wrapped potato down into the molten, velvety Camembert cheese, breaking through the golden scored crust as creamy warm white cheese oozes and swirls outward around the potato. The fork then begins lifting upward, stretching a thick gooey strand of melted cheese. Crisp ASMR kitchen audio: crispy bacon crunch, gooey cheese plunge, squelch, and rising steam, no voice, no music.
  ```

---

### BLOQUE 2 — Jump-Cuts Percusivos de Preparación en Tabla (`2.70 s – 5.15 s`)
*(Secuencia percusiva de 7 imágenes consecutivas a 0.35s cada una. Descarga solo el `.png` a `assets_flow/`. `assemble.py` insertará los SFX de `assets/sfx/`).*

#### Plano `S03` (`2.70 s – 3.05 s`) — Camembert Entero con Cuchillo `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de nogal vacía)
- **SFX:** `knife_slice.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot of a whole 250g round Camembert cheese wheel unwrapped on its wooden box base resting in the center of the dark end-grain walnut cutting board. A sharp stainless steel chef's knife blade is held horizontally 2 centimeters above the white bloomy rind, ready to make score cuts. Soft side daylight (4500K), 50mm f/2.0 lens, photorealistic editorial food photography, clean board, no text.
  ```

---

#### Plano `S04` (`3.05 s – 3.40 s`) — Rombos Tallados en el Queso `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S03` (Regla L17: Mantiene la misma tabla y posición)
- **SFX:** `knife_chop_wood.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same dark walnut cutting board and lighting from the reference image, now showing the exact same 250g Camembert cheese with deep, precise diamond criss-cross score lines cut cleanly into the top white rind, revealing the creamy ivory interior beneath the incisions. Photorealistic, 50mm f/2.0 lens, knife resting neatly on the wood beside it, no hands, no text.
  ```

---

#### Plano `S05` (`3.40 s – 3.75 s`) — Papines y Láminas de Tocino `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S04` (Regla L17)
- **SFX:** `knife_chop_wood.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up on the dark walnut cutting board keeping the same warm lighting from the reference image. In the center, 8 small golden-yellow baby potatoes with tender skins, sitting neatly alongside 8 long strips of thin streaky smoked bacon laid out flat on the wood. Photorealistic, 50mm f/2.0 lens, shallow depth of field, no hands, no text.
  ```

---

#### Plano `S06` (`3.75 s – 4.10 s`) — Papines Enrollados con Tocino `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S05` (Regla L17)
- **SFX:** `knife_chop_wood.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same dark walnut cutting board and lighting from the reference image. The 8 golden baby potatoes are now each neatly wrapped around the middle with a tight strip of smoked bacon, arranged in a tidy double row across the board, ready to bake. Photorealistic, 50mm f/2.0 lens, no hands, no text.
  ```

---

#### Plano `S07` (`4.10 s – 4.45 s`) — Prensado de Ajo en Mantequilla Fundida `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S06` (Regla L17)
- **SFX:** `bench_scraper.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a small white ribbed ceramic ramekin on the walnut board filled with shimmering golden melted butter. A stainless steel garlic press is squeezing two peeled garlic cloves directly into the butter, with freshly crushed garlic strands falling into the golden liquid. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```

---

#### Plano `S08` (`4.45 s – 4.80 s`) — Tomillo Fresco y Romero en la Mantequilla `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S07` (Regla L17)
- **SFX:** `spice_sprinkle.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the same white ramekin with garlic butter on the walnut board from the reference image. Hand pinching fresh green thyme leaves and finely minced rosemary needles, sprinkling them over the aromatic melted butter along with coarse Maldon sea salt flakes. Warm lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```

---

#### Plano `S09` (`4.80 s – 5.15 s`) — Montaje de la Corona en la Fuente `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S08` (Regla L17)
- **SFX:** `knife_chop_wood.wav`
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot of a round baking dish lined with crumpled rustic parchment paper on the walnut counter. In the exact center rests the scored 250g Camembert cheese with its checkered paper collar. Encircling the cheese in a tight circular wreath are all 8 bacon-wrapped baby potatoes arranged snugly around it. Clean, unbaked, ready for seasoning. Warm side daylight (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```

---

### BLOQUE 3 — Barnizado, Horno y Fusión Térmica (`5.15 s – 11.50 s`)

#### Plano `S10` (`5.15 s – 6.60 s`) — Barnizado con Mantequilla de Ajo y Hierbas `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S09` (Regla L17: Conserva la fuente montada intacta)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact unbaked Camembert and bacon potato wreath from the reference image in the parchment-lined dish. A silicone pastry brush coated with golden melted butter, minced garlic, and thyme is poised directly above the scored top of the cheese, with a glistening butter droplet ready to touch the rind. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The pastry brush generously glazes the scored Camembert cheese and the bacon-wrapped potatoes, brushing back and forth as glistening golden garlic herb butter coats every crack and bacon fold, leaving a wet glossy shine. Crisp ASMR kitchen audio: soft wet brushing sound, buttery strokes, cozy kitchen ambiance, no music, no voice.
  ```

---

#### Plano `S11` (`6.60 s – 8.10 s`) — Entrada de la Bandeja al Horno Caliente `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S10` (Regla L17)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle view inside a modern kitchen oven with the glass door open and warm interior light on. Two gloved hands are holding the glass baking dish containing the glazed Camembert and bacon potato wreath, resting it onto the stainless steel wire rack inside the oven. 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The hands slide the baking dish smoothly onto the center wire rack of the warm oven, and the oven door smoothly closes shut, with warm golden light illuminating the baking dish through the glass. Crisp ASMR kitchen audio: metallic wire rack slide, oven door latch click, no music, no voice.
  ```

---

#### Plano `S12` (`8.10 s – 10.00 s`) — Fusión y Chisporroteo dentro del Horno `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S11` (Regla L17)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, straight-on macro view through clean oven glass illuminated by warm internal oven light. The Camembert cheese in the center is bubbling vigorously through its opened diamond score marks, turning deep golden brown on top. The bacon wrapped around each baby potato is sizzling intensely, rendering golden fat with crispy toasted edges. Hot oven heat shimmer, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Intense high-heat baking action: The molten Camembert puffs up slightly and bubbles with creamy golden froth, while the bacon wrapped tightly around each potato actively crackles and sizzles with sizzling fat droplets. Golden caramelization deepens across the cheese rind. Crisp ASMR kitchen audio: intense oven sizzle, active bacon fat crackling, bubbling cheese, no music, no voice.
  ```

---

#### Plano `S13` (`10.00 s – 11.50 s`) — Extracción de la Bandeja Humeante `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S12` (Regla L17)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle shot as two heat-resistant silicone oven mitts grip the hot glass baking dish, lifting the golden sizzling Camembert and potato wreath out of the oven door and setting it down onto the dark walnut wooden board. Plumes of hot aromatic steam billow upward. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The hands place the hot baking dish down firmly onto the wooden counter with a satisfying solid thud. Dense clouds of white aromatic steam curl and rise into the air from the bubbling cheese and crispy bacon wreath. Crisp ASMR kitchen audio: heavy dish clack on wood, soft steam hiss, residual sizzling, no music, no voice.
  ```

---

### BLOQUE 4 — Payoff Supremo: El Dip de Queso y Bocado Crujiente (`11.50 s – 18.50 s`)

#### Plano `S14` (`11.50 s – 14.80 s`) — El Dip Profundo en el Corazón de Camembert `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S13` (Regla L17)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle macro close-up of the steaming baked dish on the dark walnut table. A fork holds one crispy, browned bacon-wrapped potato and plunges it right into the molten center of the Camembert cheese, breaking through the golden scored crust as luxurious ivory melted cheese swells up around the potato. Wisps of steam rising, 50mm f/1.8 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fork swishes and twirls the crispy bacon potato through the deep pool of creamy melted Camembert, coating the potato in a thick layer of gooey bubbling hot cheese. The fork lifts slowly, creating a thick velvety ribbon of stretching melted cheese. Crisp ASMR kitchen audio: crispy bacon crunch, luscious creamy cheese squelch and swirl, rising steam whisper, no music, no voice.
  ```

---

#### Plano `S15` (`14.80 s – 18.50 s`) — Payoff Clímax: Bocado Humeante hacia Cámara `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S14` (Regla L17)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree close-up of the fork holding the steaming bacon-wrapped baby potato lifted high above the dish toward the camera. Thick, stretchy strings of molten glossy Camembert cheese drape down from the potato back into the fondue dish below. Delicate wisps of aromatic steam rise toward the lens, crispy bacon edges glistening, green thyme flecks. 50mm f/1.8 lens, shallow depth of field, warm side lighting (4500K), photorealistic editorial food photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fork lifts the steaming, cheese-draped potato gently toward the lens in a slow cinematic motion. Molten strands of creamy Camembert stretch and slowly drip, while fragrant hot steam billows softly around the crispy golden bacon. The dish in the soft-focus background continues to shimmer and bubble. Crisp ASMR kitchen audio: gooey cheese drip, quiet sizzling, warm steam whisper, no music, no voice, pristine finish.
  ```

---

## 6. Parámetros de Ingesta, Audio Foley y Ensamblaje

1. **Ingesta de Videos e Imágenes:**
   - Descarga los clips de video en `projects/P006_camembert_papas_tocino/assets_flow/` (`S01.mp4`, `S02.mp4`, `S10.mp4`, `S11.mp4`, `S12.mp4`, `S13.mp4`, `S14.mp4`, `S15.mp4`).
   - Descarga las imágenes de los jump-cuts en la misma carpeta (`S03.png`, `S04.png`, `S05.png`, `S06.png`, `S07.png`, `S08.png`, `S09.png`).
2. **Nivelación Foley Obligatoria (-10 dBFS):**
   ```bash
   python3 scripts/process_clips.py --project projects/P006_camembert_papas_tocino
   ```
3. **Generación del Ensamblaje en HyperFrames:**
   ```bash
   python3 projects/P006_camembert_papas_tocino/assemble.py
   npx hyperframes check projects/P006_camembert_papas_tocino
   ```
4. **Render Master:**
   ```bash
   npx hyperframes render projects/P006_camembert_papas_tocino --quality delivery --output projects/P006_camembert_papas_tocino/renders/P006_camembert_papas_tocino_final.mp4
   ```
