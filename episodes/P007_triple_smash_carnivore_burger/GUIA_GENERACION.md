# Guía Maestra de Generación en Google Flow — Episodio P007: Triple Smash Carnivore Burger con Salsa Relish Especial

- **Fecha:** 2026-10-26
- **Combinación Matriz 2×2:** `1B`
  - **Formato Editorial:** Formato 1: Cocina POV Editorial ASMR (Full 9:16 Pantalla Completa, 1080x1920)
  - **Estilo de Fabricación:** Estilo B: Híbrido Percusivo (9 Jump-Cuts de Imágenes Consecutivas 0.30s–0.35s con SFX de Impacto + 8 Clips de Video .mp4 en Fuego, Salsas y Clímax)
- **Referencia base:** Video viral de Bayashi TV (`videoreferencia.mp4`) — Smash burger triple sin pan, guantes negros, ritmo percusivo acelerado y foley crujiente.
- **Proyecto HyperFrames asociado:** `projects/P007_triple_smash_carnivore_burger/`
- **Duración final del Short:** **`20.00 segundos`** (`17 planos` · `1080x1920` a `30 fps`)

---

## 1. Justificación Estratégica: ¿Por qué Formato 1 con Estilo B es la Elección Perfecta?

1. **Alineación 1:1 con la Referencia:**
   - La referencia triunfa gracias al impacto sensorial directo: POV cenital/inclinado a 45°, guantes negros de nitrilo, madera de nogal oscura, cortes a gran velocidad y sonido ASMR puro sin música comercial que distraiga.
2. **Superioridad del Estilo B (Reglas Canónicas L17 y L19):**
   - **Cero Deformaciones de Dedos (L19):** Generar picado ultra rápido de pepinillos a cuchillo o apilado rápido en video continuo con IA deforma los dedos y ablanda el cuchillo. Las imágenes consecutivas a 0.30s–0.35s resuelven la transformación con nitidez fotográfica impecable y sonido de impacto real (`knife_chop_wood.wav`, `bench_scraper.wav`).
   - **Físicas Reservadas para Veo 3.1:** El video se reserva estratégicamente para el fuego real: el aplastado en la plancha (*smash press*), la grasa chisporroteando, el queso fundiéndose y el aplastado jugoso final.
   - **Retención Orgánica Máxima:** El contraste entre cortes secos y fluidos mantiene la dopamina alta durante los 20 segundos sin saturar al espectador.

---

## 2. Reglas de Oro y Protocolo de Continuidad Canónica (Regla L17)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                 PROTOCOLO DE CONTINUIDAD ACUMULATIVA EN [+] (L17)           │
├─────────────────────────────────────────────────────────────────────────────┤
│ 🟢 INICIO DE ESTACIÓN (Superficie limpia):                                  │
│    Usa `ANCHOR_01` (Tabla limpia) o `ANCHOR_02` (Sartén vacía) ÚNICAMENTE   │
│    cuando la estación se inaugura vacía por primera vez.                    │
│                                                                             │
│ 🔗 PLATO EN PROGRESO (Regla L17 Step-Anchor Chaining):                       │
│    Cuando la carne ya está en el cuenco, en la sartén o cuando se apila     │
│    la hamburguesa en la tabla, NUNCA adjuntes el Anchor vacío. Adjunta      │
│    en [+] la IMAGEN O FRAME DEL PLANO ANTERIOR `S(N-1)` para conservar      │
│    exactamente la misma carne, el mismo grosor y los mismos ingredientes.   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

## 3. Imágenes Ancla de Escenario (Generar una sola vez en `Nano Banana Pro 9:16`)

### `ANCHOR_01` (Estación Principal — Tabla de Nogal Oscuro Vacía)
```text
Vertical 9:16, 45-degree high-angle POV shot of a rustic kitchen workstation. A heavy dark end-grain walnut butcher block cutting board resting on a matte dark slate countertop. Moody warm side studio lighting from the left (4200K), deep rich wood grain, subtle soft shadows, shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, empty board, no hands, no food, no text.
```

### `ANCHOR_02` (Estación de Fuego — Plancha / Sartén de Hierro Fundido Vacía)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a heavy 30cm pre-seasoned matte black cast iron skillet on a dark modern induction cooktop. Faint shimmering heat haze rising from the dry black surface, soft directional warm side lighting from the left (4200K), shallow depth of field, 50mm f/2.0 lens, photorealistic, empty pan, no hands, no food, no text.
```

---

## 4. Mapa Cronométrico Sincronizado Segundo a Segundo (20.00s)

| Plano | Tipo | Rango de Tiempo | Duración | Referencia en `[+]` | Acción Culinaria | Audio Foley / SFX |
|---|---|---|---|---|---|---|
| **`S01`** | `video` (.mp4) | `0.00s – 1.40s` | `1.40s` | 🟢 `ANCHOR_01` | **Hero Reveal:** Torre triple smash burger humeante sobre nogal | Chisporroteo y vapor suave |
| **`S02`** | `video` (.mp4) | `1.40s – 2.80s` | `1.40s` | 🔗 `Frame S01` | **Acción Hook:** Mano con guante negro presiona la torre; queso y jugos fluyen | `SQUISH` + crujido denso |
| **`S03`** | `image` (.png) | `2.80s – 3.12s` | `0.32s` | 🟢 `ANCHOR_01` | Paquete de carne molida fresca colocado sobre la tabla de nogal | `knife_chop_wood.wav` |
| **`S04`** | `image` (.png) | `3.12s – 3.44s` | `0.32s` | 🔗 `Imagen S03` | Molinillo de madera moliendo sal gruesa y pimienta negra en bowl | `spice_sprinkle.wav` |
| **`S05`** | `image` (.png) | `3.44s – 3.80s` | `0.36s` | 🔗 `Imagen S04` | Manos con guantes negros forman 3 bolas de carne compactas en tabla | `bench_scraper.wav` |
| **`S06`** | `video` (.mp4) | `3.80s – 5.40s` | `1.60s` | 🟢 `ANCHOR_02` | Bola de carne en sartén humeante aplastada con prensa metálica (*Smash*) | `pan_sizzle.wav` (Intenso) |
| **`S07`** | `video` (.mp4) | `5.40s – 7.20s` | `1.80s` | 🔗 `Frame S06` | Espátula metálica voltea la carne con costra crocante + lámina de cheddar | Chisporroteo y fusión |
| **`S08`** | `image` (.png) | `7.20s – 7.52s` | `0.32s` | 🟢 `ANCHOR_01` | Pepinillos kosher enteros extraídos del frasco en la tabla de madera | `knife_slice.wav` |
| **`S09`** | `image` (.png) | `7.52s – 7.84s` | `0.32s` | 🔗 `Imagen S08` | Pepinillos cortados velozmente en cubitos finos (*brunoise*) | `knife_chop_wood.wav` |
| **`S10`** | `image` (.png) | `7.84s – 8.16s` | `0.32s` | 🔗 `Imagen S09` | Pepinillo picado + cebolla rallada fina caen en cuenco de vidrio | `bench_scraper.wav` |
| **`S11`** | `video` (.mp4) | `8.16s – 10.00s`| `1.84s` | 🔗 `Imagen S10` | Batidor mezcla la salsa relish tártara cremosa de tono rosado-naranja | `cream_pour_swirl.wav` + batido |
| **`S12`** | `image` (.png) | `10.00s – 10.35s`| `0.35s` | 🟢 `ANCHOR_01` | Primera smash patty con cheddar en tabla + cucharada de salsa untada | `knife_slice.wav` |
| **`S13`** | `image` (.png) | `10.35s – 10.70s`| `0.35s` | 🔗 `Imagen S12` | Rodaja gruesa de tomate maduro cae sobre la salsa | `knife_chop_wood.wav` |
| **`S14`** | `image` (.png) | `10.70s – 11.05s`| `0.35s` | 🔗 `Imagen S13` | Segunda patty con cheddar + capa de salsa especial montada | `knife_chop_wood.wav` |
| **`S15`** | `image` (.png) | `11.05s – 11.40s`| `0.35s` | 🔗 `Imagen S14` | Segunda rodaja de tomate + tercera patty con queso cheddar fundido | `knife_chop_wood.wav` |
| **`S16`** | `video` (.mp4) | `11.40s – 15.60s`| `4.20s` | 🔗 `Imagen S15` | Mano con guante negro apoya y presiona; queso fundido y salsa escurren | `SQUISH` ASMR + vapor caliente |
| **`S17`** | `video` (.mp4) | `15.60s – 20.00s`| `4.40s` | 🔗 `Frame S16` | Payoff: Bocado levantado o corte al medio mostrando interior jugoso y vapor | Vapor caliente + mordida crujiente |

---

## 5. Prompts Exactos Plano por Plano (`S01` a `S17`)

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.80 s`)

#### Plano `S01` (`0.00 s – 1.40 s`) — Hero Reveal de la Triple Burger `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de nogal vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a towering Triple Carnivore Smash Burger resting on the dark end-grain walnut butcher block. Three lacy smash beef patties with deeply browned caramelized crispy edges, draped in cascading sheets of melted vibrant yellow cheddar cheese, separated by thick slices of ripe red beefsteak tomato and creamy pinkish-orange relish burger sauce dripping down the sides. Glossy hot meat juices, delicate wisps of rising steam, moody warm studio side lighting (4200K), shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Slow cinematic push-in toward the towering hot triple smash carnivore burger on the wooden board as glossy meat juices glisten and delicate steam swirls upward from the melted cheese edges. Crisp ASMR audio: faint sizzling room tone, no music, no voice, pristine food foley.
  ```

---

#### Plano `S02` (`1.40 s – 2.80 s`) — Acción Táctil del Hook (*Squish Juicy Press*) `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S01` *(Regla L17: Conserva idéntica la hamburguesa del Hook)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same triple smash burger from the reference image intact. A chef's hand wearing a sleek matte black nitrile glove is poised directly atop the upper melted cheese layer, fingertips beginning to firmly press downward. Droplets of savory juice and creamy sauce starting to bead at the edges, moody warm side lighting (4200K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The black-gloved hand firmly presses downward on top of the burger stack, causing glossy melted cheddar cheese and savory hot meat juices to squish and ooze out from between the patties in high definition. Crisp ASMR audio: rich squelch and sizzling meat drip sound, no music, no talking.
  ```

---

### BLOQUE 2 — Preparación Percusiva de la Carne (`2.80 s – 3.80 s`)

#### Plano `S03` (`2.80 s – 3.12 s`) — Paquete de Carne en Tabla `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot of a white butcher styrofoam tray filled with freshly coarse-ground chuck beef (80/20 lean-to-fat ratio), freshly set in the center of the dark walnut cutting board. Deep ruby-red color with bright white fat marbling, clean and cold, moody warm side lighting (4200K), shallow depth of field, 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_chop_wood.wav` (Golpe seco en madera al caer).

---

#### Plano `S04` (`3.12 s – 3.44 s`) — Sazonado con Sal y Pimienta `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S03` *(Regla L17: Misma carne transferida a cuenco)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The ground beef from the previous image is now inside a large clear glass mixing bowl on the dark walnut board. Coarse white kosher salt crystals and freshly cracked black pepper flakes are scattered generously across the top surface. A dark wooden pepper mill held above in background, moody warm lighting (4200K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **Efecto de Audio Ensamblado:** `spice_sprinkle.wav`.

---

#### Plano `S05` (`3.44 s – 3.80 s`) — Tres Bolas de Carne Formadas `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S04` *(Regla L17: Misma carne sazonada)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. Three equal-sized loose ground beef meatballs (around 120 grams each) neatly lined up on the dark walnut cutting board. Visible salt grains and coarse pepper flakes embedded in the meat. Chef hands in matte black nitrile gloves resting at the top edge of frame, moody lighting (4200K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **Efecto de Audio Ensamblado:** `bench_scraper.wav`.

---

### BLOQUE 3 — Fuego, Smash y Costra Caramelizada (`3.80 s – 7.20 s`)

#### Plano `S06` (`3.80 s – 5.40 s`) — El Aplastado Smash en Sartén al Fuego `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Sartén de hierro vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the smoking hot black cast iron skillet on the induction cooktop. One of the seasoned beef meatballs is in the center, being firmly smashed flat by a heavy round stainless steel burger press held by a black-gloved hand. Sizzling fat bubbling aggressively around the ultra-thin lacy edges, plumes of hot white steam rising, moody warm lighting, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The heavy metal burger press pushes firmly down, flattening the beef patty into a sizzling thin smash patty as hot savory oil crackles violently and white steam billows upward. Intense crisp ASMR foley: violent pan sizzling and hot grease popping, no music, no voice.
  ```

---

#### Plano `S07` (`5.40 s – 7.20 s`) — Vuelta de Espátula & Fusión de Cheddar `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S06` *(Regla L17: Misma carne en sartén con costra)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the cast iron skillet. The smash patty has been flipped over, showcasing an intense deep mahogany-brown caramelized crispy Maillard crust. A thick square of vibrant yellow-orange cheddar cheese is placed on top, its corners already beginning to soften and melt down the hot meat ridges. Hot bubbles of rendered fat around the edges, rising steam, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The cheese softens and quickly melts over the blistered crispy crust of the burger patty in the smoking pan, hot bubbles of rendered beef tallow sputtering along the rim. Crisp ASMR audio: steady frying sizzle and gentle cheese bubbling, no music, no voice.
  ```

---

### BLOQUE 4 — Preparación de la Salsa Relish Especial (`7.20 s – 10.00 s`)

#### Plano `S08` (`7.20 s – 7.52 s`) — Pepinillos Kosher en Tabla `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot on the dark walnut cutting board. Two whole plump glistening green kosher dill pickles freshly removed from brine, resting side by side with droplets of vinegar clinging to their ribbed warty skin. A sharp chef's knife blade resting beside them, moody side lighting (4200K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_slice.wav`.

---

#### Plano `S09` (`7.52 s – 7.84 s`) — Picado Fino en Cubitos (*Brunoise*) `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S08` *(Regla L17: Mismos pepinillos cortados)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot on the dark walnut board. The kosher pickles from the previous image are now chopped into a clean, uniform pile of tiny fine green diced relish cubes. The wide stainless steel knife blade rests at an angle next to the pile with hands in black nitrile gloves, moody lighting (4200K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_chop_wood.wav`.

---

#### Plano `S10` (`7.84 s – 8.16 s`) — Cuenco de Mezcla con Relish y Cebolla `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S09` *(Regla L17: Pepinillos al cuenco)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. Inside a medium clear glass bowl on the dark walnut board, the finely diced green pickle relish is joined by a mound of finely grated white onion pulp and creamy mayonnaise dollops. Clean ingredients unmixed, moody warm lighting, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **Efecto de Audio Ensamblado:** `bench_scraper.wav`.

---

#### Plano `S11` (`8.16 s – 10.00 s`) — Batido Enérgico de la Salsa Especial `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S10` *(Regla L17: Mismo cuenco con salsa)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the glass bowl from the previous shot. A small wire whisk held by a hand in a black nitrile glove is stirring the ingredients into a luscious, glossy pale-salmon-orange special burger relish sauce with visible green pickle flecks, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The whisk swirls rapidly around the glass bowl, blending the mayonnaise, grated onion, and green pickle relish into a thick, ultra-creamy velvety burger sauce with smooth vortex ripples. Crisp ASMR foley: creamy whisking swirl and soft bowl contact, no music, no voice.
  ```

---

### BLOQUE 5 — Ensamblaje Percusivo de la Torre Carnívora (`10.00 s – 11.40 s`)

#### Plano `S12` (`10.00 s – 10.35 s`) — Base: Patty 1 con Queso + Salsa `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up on the dark walnut cutting board. The first hot smash beef patty with melted cheddar cheese blanket is centered on the board. A generous dollop of the creamy pale-orange relish burger sauce from S11 is spooned directly across the melted cheese. Glistening savory meat juices, faint steam, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_slice.wav`.

---

#### Plano `S13` (`10.35 s – 10.70 s`) — Capa de Tomate Fresco `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S12` *(Regla L17: Conserva base idéntica)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up maintaining the exact same base from the previous image intact. A thick, juicy round slice of ripe red beefsteak tomato with glistening seed pockets rests directly on top of the burger sauce layer. Black gloved hand visible at top edge, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_chop_wood.wav`.

---

#### Plano `S14` (`10.70 s – 11.05 s`) — Capa Intermedia: Patty 2 con Queso + Salsa `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S13` *(Regla L17: Conserva capas inferiores intactas)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up maintaining the previous layers intact. The second hot smash beef patty with melted cheddar cheese is stacked on top of the tomato slice, followed by another rich spoonful of special relish sauce oozing slightly over the rim. Hot steam rising, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_chop_wood.wav`.

---

#### Plano `S15` (`11.05 s – 11.40 s`) — Corona: Tomate + Patty 3 con Queso Fundido `[SOLO IMAGEN .png]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S14` *(Regla L17: Conserva torre completa)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the complete towering carnivore burger. Over the second tomato slice sits the third and final smash patty, crowned with a square of melted glossy yellow cheddar cheese draping like a blanket over the top. The entire triple stack is assembled without bread buns, steaming hot on the walnut board, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **Efecto de Audio Ensamblado:** `knife_chop_wood.wav`.

---

### BLOQUE 6 — Payoff Supremo y Mordida Clímax (`11.40 s – 20.00 s`)

#### Plano `S16` (`11.40 s – 15.60 s`) — Compresión Jugosa a Dos Manos (*The Heavy Squish*) `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S15` *(Regla L17: Mantiene la torre exacta recién armada)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the fully stacked triple smash carnivore burger on the walnut board. Chef hands wearing clean matte black nitrile gloves rest with palms flat on the top melted cheese patty, applying slow, firm downward pressure. Streams of warm burger sauce and molten cheese cascade down the sides, glistening beef fat, wisps of hot steam, photorealistic, 50mm f/2.0 lens, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The hands in black nitrile gloves slowly press down on the towering burger, making savory hot meat juices, molten yellow cheddar cheese, and creamy burger sauce squish and flow out in heavy glossy ribbons down the sides as hot steam billows. Ultra crisp ASMR foley: deep squishing and hot sizzling drippings hitting the wood board, no music, no talking.
  ```

---

#### Plano `S17` (`15.60 s – 20.00 s`) — Bocado / Corte Clímax hacia Cámara `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S16` *(Regla L17: Misma hamburguesa aplastada y jugosa)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, eye-level close-up POV shot. The triple carnivore smash burger is held up firmly by two black-gloved hands toward the camera lens, sliced in half or showcasing a massive deep bite. The cross-section reveals intensely juicy caramelized smash beef layers, melted gooey cheese pockets, crisp tomato, and creamy sauce, with plumes of hot steam swirling toward the viewer. Warm soft lighting, shallow depth of field, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The burger is gently lifted toward the camera lens, revealing the succulent cross-section as melted cheese slowly stretches and thick plumes of hot steam curl into the air under warm lighting. Crisp ASMR foley: satisfying crunch, subtle juicy squeeze, and warm room resonance, no music, no voice, pristine audio.
  ```

---

## 6. Checklist de Generación y Entrega

```
[ ] 1. Generar ANCHOR_01 y ANCHOR_02 en Nano Banana Pro (9:16).
[ ] 2. Generar S01 y S02 (Hook inicial en Veo 3.1) -> Descargar S01.mp4 y S02.mp4.
[ ] 3. Generar S03, S04 y S05 en Nano Banana Pro -> Descargar S03.png, S04.png, S05.png.
[ ] 4. Generar S06 y S07 en Veo 3.1 -> Descargar S06.mp4 y S07.mp4.
[ ] 5. Generar S08, S09 y S10 en Nano Banana Pro -> Descargar S08.png, S09.png, S10.png.
[ ] 6. Generar S11 en Veo 3.1 -> Descargar S11.mp4.
[ ] 7. Generar S12, S13, S14 y S15 en Nano Banana Pro -> Descargar S12.png, S13.png, S14.png, S15.png.
[ ] 8. Generar S16 y S17 en Veo 3.1 Quality -> Descargar S16.mp4 y S17.mp4.
[ ] 9. Procesar clips crudos con scripts/process_clips.py:
       python3 scripts/process_clips.py --project projects/P007_triple_smash_carnivore_burger
[ ] 10. Ensamblar en HyperFrames:
       python3 projects/P007_triple_smash_carnivore_burger/assemble.py
       npx hyperframes check projects/P007_triple_smash_carnivore_burger
[ ] 11. Render final:
       npx hyperframes render projects/P007_triple_smash_carnivore_burger --quality delivery --output projects/P007_triple_smash_carnivore_burger/renders/P007_triple_smash_carnivore_burger_final.mp4
```
