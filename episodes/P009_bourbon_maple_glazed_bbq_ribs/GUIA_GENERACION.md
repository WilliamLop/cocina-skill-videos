# Guía Maestra de Generación en Google Flow — Episodio P009: Costillar BBQ Glaseado al Bourbon & Maple con Coleslaw de Manzana Verde

- **Fecha:** 2026-10-28
- **Combinación Matriz 2×2:** **1B**
  - **Formato Editorial:** Formato 1 — Cocina POV Editorial ASMR (Full 9:16 Pantalla Completa, 1080x1920, 50mm f/2.0 a 4500K, foley táctil envolvente a -10 dB, cero caras ni voz en off).
  - **Estilo de Fabricación:** Estilo B — Híbrido Percusivo (Jump-Cuts rítmicos de imágenes consecutivas `.png` de 0.40s con SFX de corte/especias + Clips de Video `.mp4` en fuego, glaseado vivo y payoff).
- **Inspiración y Estilo:** `@alenakhmil`, `@cookingWITHfred`, `@moribyan` (Alta cocina de humo contemporánea con equipamiento vanguardista y ritmo percusivo adictivo).
- **Proyecto HyperFrames asociado:** `projects/P009_bourbon_maple_glazed_bbq_ribs/`
- **Duración final del Short:** **`18.50 segundos`** (`16 planos` · 8 Jump-Cuts de imagen `.png` + 8 clips de video `.mp4` · `1080x1920` a `30 fps`).

---

## 1. Reglas Canónicas y Flujo de Trabajo en Estilo B

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                 DIRECTIVAS DEL ESTILO B (HÍBRIDO PERCUSIVO)                 │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1. AHORRO INTELIGENTE DE CRÉDITOS (50% MENOS VEO):                          │
│    Los picados y sazonados en tabla son JUMP-CUTS DE IMÁGENES (.png).       │
│    NO generes video para esos planos (S03, S04, S05, S08, S09, S10, S12,    │
│    S13). HyperFrames les aplica el corte percusivo de 0.40s y el sonido     │
│    Foley real de assets/sfx/ (knife_chop_wood.wav, etc.).                   │
│                                                                             │
│ 2. PROTOCOLO DE CONTINUIDAD L17 EN IMÁGENES CONSECUTIVAS:                   │
│    En la secuencia de Jump-Cuts, la primera imagen (S03) usa ANCHOR_01 en   │
│    [+]. La siguiente imagen (S04) usa obligatoriamente la imagen previa S03 │
│    en [+] para que la carne y la tabla no muten de color ni forma.         │
│                                                                             │
│ 3. VEO 3.1 SOLO EN MOVIMIENTOS VIVOS (.mp4):                                │
│    Se reserva Veo 3.1 para el desprendimiento del hueso, el burbujeo de la  │
│    salsa de Bourbon, el glaseado con brocha y el bocado humeante.           │
│                                                                             │
│ 4. REGLA DEL ESTADO INICIAL (L06/L07):                                      │
│    En los clips de video, la brocha o pinzas comienzan ya en posición a     │
│    2 cm del costillar antes de deslizarse.                                  │
│                                                                             │
│ 5. AUDIO BALACEADO: Foley a 0.60 y música a 0.70 con muesca en 2600 Hz.     │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Paleta de Utensilios de Vanguardia:
1. **Tabla de Trabajo:** *End-grain Walnut Butcher Block* extra grueso de nogal oscuro con surco perimetral para jugos.
2. **Cuchillo:** *Chef Knife Kiritsuke 200mm* en acero negro mate con filo satinado y mango de palisandro.
3. **Espátula de Banco:** *Stainless Steel Bench Scraper* con regla grabada a láser.
4. **Brocha de Glaseado:** Brocha de repostería/parrilla con cerdas de silicona termo-resistente y mango de acero inoxidable cepillado.
5. **Bandeja de Asado:** Bandeja pesada de hierro fundido esmaltado negro mate con rejilla de acero inoxidable elevada.
6. **Pinzas:** *Precision Offset Chef Tweezers* de 20 cm en titanio negro mate.
7. **Vajilla de Emplatado:** Bandeja plana rectangular de cerámica gres carbón mate texturizada.

---

## 2. Imágenes Ancla de Escenario (Generar primero en `Nano Banana Pro`)

Genera estas 3 imágenes ancla una sola vez antes de comenzar y tenlas listas para adjuntar en **`[+]`**:

### `ANCHOR_01`: Estación de Corte y Preparación (Tabla de Nogal Vacía)
```text
Vertical 9:16, 45-degree high-angle POV shot of a luxury modern barbecue kitchen workstation. A thick dark end-grain walnut butcher block cutting board resting on a matte charcoal slate countertop. Soft warm side morning window daylight from the left (4500K), gentle directional shadows falling to the right, softly blurred minimalist dark kitchen background. 50mm f/2.0 lens, shallow depth of field, photorealistic editorial food photography. Empty center of the board ready for food, no food, no hands, no people, no text.
```

### `ANCHOR_02`: Estación de Fuego y Glaseado (Bandeja con Rejilla Vacía)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a heavy matte-black enameled cast-iron roasting tray fitted with a shiny stainless steel elevated wire cooling rack, sitting beside a sleek matte black cooktop. Warm side window lighting from the left (4500K), realistic soft metallic reflections, shallow depth of field, 50mm f/2.0 lens, photorealistic kitchen setup, empty rack, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Emplatado (Bandeja Cerámica Carbón Vacía)
```text
Vertical 9:16, 45-degree high-angle shot of a handcrafted matte dark-charcoal ceramic stoneware rectangular serving platter resting on a rustic dark oak table. Soft warm side window light from the left (4500K), linen napkin edge in the blurred background, 50mm f/2.0 lens, photorealistic editorial food photography, completely empty platter ready for plating, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico Sincronizado Segundo a Segundo (16 Planos · 18.50s)

| Plano | Tipo de Activo | Rango Tiempo | Duración | Referencia en `[+]` | Acción Culinaria | Sonido Foley / SFX |
|---|---|---|---|---|---|---|
| **`S01`** | **`video` (.mp4)** | `0.00s – 1.40s` | `1.40s` | 🟢 `ANCHOR_03` | **Hero Reveal:** Costillar laqueado al bourbon, humeante con brillo espejo sobre tabla. | Foley nativo Veo (chisporroteo cálido) |
| **`S02`** | **`video` (.mp4)** | `1.40s – 2.80s` | `1.40s` | 🔗 `Frame S01` | **Hook Táctil:** Manos tiran de un hueso central que se desprende limpio (*Bone Pull*). | `SLIDE & SQUELCH` carne tierna |
| **`S03`** | **`image` (.png)** | `2.80s – 3.20s` | `0.40s` | 🟢 `ANCHOR_01` | Costillar crudo en tabla; cuchillo levantando la membrana trasera. | `knife_slice.wav` (SFX automático) |
| **`S04`** | **`image` (.png)** | `3.20s – 3.60s` | `0.40s` | 🔗 `Imagen S03` | Lluvia densa de rub artesanal ahumado rojo sobre la carne fresca. | `spice_sprinkle.wav` (SFX automático) |
| **`S05`** | **`image` (.png)** | `3.60s – 4.00s` | `0.40s` | 🔗 `Imagen S04` | Costillar masajeado con el rub uniforme y listo para cocción. | `knife_chop_wood.wav` (SFX automático) |
| **`S06`** | **`video` (.mp4)** | `4.00s – 6.00s` | `2.00s` | 🟢 `ANCHOR_02` | Costillar asado humeante; sartén con salsa al Bourbon burbujeando espesa. | Burbujeo aromático de reducción |
| **`S07`** | **`video` (.mp4)** | `6.00s – 8.00s` | `2.00s` | 🔗 `Frame S06` | Brocha de silicona pinta el glaseado brillante sobre las costillas crepitantes. | `SIZZLE` de brocha y caramelo |
| **`S08`** | **`image` (.png)** | `8.00s – 8.40s` | `0.40s` | 🟢 `ANCHOR_01` | Manzana verde Granny Smith y col morada enteras en la tabla limpia. | `knife_chop_wood.wav` (SFX automático) |
| **`S09`** | **`image` (.png)** | `8.40s – 8.80s` | `0.40s` | 🔗 `Imagen S08` | Manzana y col en juliana fina milimétrica con cuchillo al lado. | `knife_slice.wav` (SFX automático) |
| **`S10`** | **`image` (.png)** | `8.80s – 9.20s` | `0.40s` | 🔗 `Imagen S09` | Bench scraper de acero recogiendo la juliana hacia un cuenco cerámico. | `bench_scraper.wav` (SFX automático) |
| **`S11`** | **`video` (.mp4)** | `9.20s – 10.40s` | `1.20s` | 🔗 `Imagen S10` | Vertido de aderezo cremoso de mostaza Dijon y mezcla con pinzas. | Mezcla húmeda y cremosa |
| **`S12`** | **`image` (.png)** | `10.40s – 10.80s` | `0.40s` | 🟢 `ANCHOR_01` | Costillar laqueado entero reposando en tabla; cuchillo chef apoyado entre costillas. | `knife_chop_wood.wav` (SFX automático) |
| **`S13`** | **`image` (.png)** | `10.80s – 11.20s` | `0.40s` | 🔗 `Imagen S12` | 3 costillas separadas limpias mostrando el anillo de humo rosado (*smoke ring*). | `knife_slice.wav` (SFX automático) |
| **`S14`** | **`video` (.mp4)** | `11.20s – 12.80s` | `1.60s` | 🟢 `ANCHOR_03` | Pinzas de titanio montan las costillas glaseadas sobre la cama de coleslaw crujiente. | Asentamiento suave de carne sobre ensalada |
| **`S15`** | **`video` (.mp4)** | `12.80s – 15.50s` | `2.70s` | 🔗 `Frame S14` | Hilo de miel de maple tibia cayendo en zigzag dorado brillante con vapor vivo. | Vertido de miel densa y vapor |
| **`S16`** | **`video` (.mp4)** | `15.50s – 18.50s` | `3.00s` | 🔗 `Frame S15` | **Payoff:** Manos separan una costilla jugosa en cámara lenta deshebrándose con vapor. | Vapor vivo y bocado tierno supremo |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `S16`)

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.80 s`)

#### Plano `S01` (`0.00 s – 1.40 s`) — Hero Reveal: Costillar Laqueado y Glaseado `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_03` (Bandeja Carbón Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a magnificent rack of slow-cooked pork baby back ribs resting on a dark charcoal ceramic serving board. The ribs are coated in an ultra-glossy, lacquered Bourbon-maple BBQ glaze with deep mahogany tones and caramelized charred edges. Delicate flecks of sliced green chives and toasted sesame seeds glisten on top. A silicone pastry brush with stainless steel handle is touching the sticky glaze in the center, leaving a glossy trail. Dense curling wisps of hot aromatic steam rise. Warm side window daylight (4500K), 50mm f/2.0 lens, shallow depth of field, photorealistic Michelin-level food photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The silicone brush slides smoothly across the glossy mahogany ribs, spreading a thick wave of bubbling sticky Bourbon-maple glaze as billows of hot aromatic steam rise upward. Crisp ASMR kitchen audio: faint bubbling glaze sizzle, warm steam whisper, and sticky sauce suction, no music, no voice, no glitches.
  ```

---

#### Plano `S02` (`1.40 s – 2.80 s`) — Hook Táctil: Tirón Limpio del Hueso (*Bone Pull*) `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S01` *(Regla L17: Mantiene el mismo costillar laqueado)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same glossy Bourbon-glazed ribs from the reference image intact. Two fingers gently grasp the white tip of a center rib bone protruding from the tender meat, beginning to slide it straight upward out of the glistening succulent meat. Intense wisps of hot steam vent out from around the bone. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fingers smoothly pull the clean white bone straight out of the rack with zero resistance, leaving a juicy steaming cavity as ultra-tender mahogany meat falls apart like butter. Crisp ASMR kitchen audio: wet succulent meat squelch and smooth clean bone sliding free, followed by steam release, no music, no voice, no glitches.
  ```

---

### BLOQUE 2 — Preparación Percusiva del Rub (Jump-Cuts `2.80 s – 4.00 s`)

> [!IMPORTANT]
> En los planos `S03`, `S04` y `S05` genera **ÚNICAMENTE la imagen en Nano Banana Pro**. Descárgalas como `S03.png`, `S04.png` y `S05.png`. NO generes video en Veo 3.1. `assemble.py` les inyecta automáticamente el corte percusivo de 0.40s y el SFX.

#### Plano `S03` (`2.80 s – 3.20 s`) — Retiro de Membrana Trasera `[SOLO IMAGEN .png + SFX knife_slice.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Vacía)
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a raw fresh rack of pork baby back ribs lying bone-side up on the dark end-grain walnut butcher block. A sharp stainless steel chef knife blade is gently lifting the translucent thin membrane at the corner of the bones, ready to peel back. Warm side window daylight (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```

---

#### Plano `S04` (`3.20 s – 3.60 s`) — Lluvia Densa de Rub Artesanal Ahumado `[SOLO IMAGEN .png + SFX spice_sprinkle.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S03` *(Regla L17: Mantiene la misma carne en la tabla de nogal)*
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same rack of pork ribs on the dark walnut board from the reference image, now flipped meat-side up. A hand suspended above is showering a dense, vibrant deep-red artisanal barbecue rub of smoked paprika, brown sugar crystals, garlic powder, and coarse sea salt evenly across the raw meat. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```

---

#### Plano `S05` (`3.60 s – 4.00 s`) — Masaje Firme de Especias `[SOLO IMAGEN .png + SFX knife_chop_wood.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S04` *(Regla L17: Conserva la carne y el rub)*
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same rack of pork ribs on the dark walnut board from the reference image, now showing the dark red spice rub firmly and completely massaged into every crevice of the meat, forming an intense, glistening mahogany-red paste coating ready for slow cooking. Photorealistic, 50mm f/2.0 lens, no hands, no text.
  ```

---

### BLOQUE 3 — Horneado & Glaseado Vivo al Bourbon (`4.00 s – 8.00 s`)

#### Plano `S06` (`4.00 s – 6.00 s`) — Costillar Asado Humeante y Reducción al Bourbon `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Bandeja con Rejilla Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the tender, slow-roasted rack of ribs resting on the stainless wire rack inside the matte black enameled cast-iron roasting tray. The meat is deeply browned and juicy with bones slightly protruding. Beside the tray, a small copper saucepan bubbles with a thick, glossy, dark amber Bourbon-maple BBQ glaze releasing billowing steam. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The dark amber Bourbon glaze rolls in violent, thick glossy bubbles inside the copper saucepan as intense aromatic steam rises, while the roasted ribs on the rack sizzle gently. Crisp ASMR kitchen audio: thick simmering sauce bubbling blurp-blurp and gentle roast pan sizzle, no music, no voice, no glitches.
  ```

---

#### Plano `S07` (`6.00 s – 8.00 s`) — Brocha Aplicando Glaseado Caramelizante `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S06` *(Regla L17: Conserva el costillar y la bandeja de asado)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the same roasted ribs on the wire rack from the reference image. A silicone basting brush heavily saturated with the steaming mahogany Bourbon-maple glaze is pressed against the top of the ribs, beginning to paint a thick, glass-like sticky coat across the hot meat. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The basting brush coats the sizzling hot ribs with thick glossy glaze, which immediately begins caramelizing and micro-bubbling against the hot bark under rising curls of steam. Crisp ASMR kitchen audio: wet sticky glaze brushing sizzle and caramel bubbling hiss, no music, no voice, no glitches.
  ```

---

### BLOQUE 4 — Coleslaw Crujiente de Manzana Verde (Jump-Cuts `8.00 s – 10.40 s`)

> [!IMPORTANT]
> En los planos `S08`, `S09` y `S10` genera **ÚNICAMENTE la imagen en Nano Banana Pro**. Descárgalas como `S08.png`, `S09.png` y `S10.png`. NO generes video en Veo 3.1.

#### Plano `S08` (`8.00 s – 8.40 s`) — Manzana Granny Smith y Col Enteras `[SOLO IMAGEN .png + SFX knife_chop_wood.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Vacía)
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a crisp bright-green whole Granny Smith apple sitting beside a half head of vibrant purple-red cabbage on the clean dark walnut cutting board, with a sleek black-titanium chef knife blade resting beside them. Warm morning window light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```

---

#### Plano `S09` (`8.40 s – 8.80 s`) — Corte en Juliana Ultrafina `[SOLO IMAGEN .png + SFX knife_slice.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S08` *(Regla L17: Mantiene los mismos vegetales en la tabla de nogal)*
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same dark walnut cutting board and lighting from the reference image, now showing the green apple and purple cabbage cleanly and uniformly sliced into delicate, paper-thin matchstick julienne strips piled neatly in the exact same spot. Photorealistic, 50mm f/2.0 lens, no hands, no text.
  ```

---

#### Plano `S10` (`8.80 s – 9.20 s`) — Bench Scraper Recogiendo Vegetales `[SOLO IMAGEN .png + SFX bench_scraper.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S09` *(Regla L17: Mantiene la juliana fresca cortada)*
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the same walnut board from the reference image, showing a wide stainless steel bench scraper sliding under the colorful green apple and purple cabbage julienne, transferring them cleanly into a wide matte dark-grey ceramic mixing bowl beside the board. Photorealistic, 50mm f/2.0 lens, no text.
  ```

---

#### Plano `S11` (`9.20 s – 10.40 s`) — Vertido de Aderezo Cremoso de Mostaza Dijon `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S10` *(Regla L17: Conserva el cuenco cerámico con la juliana de manzana y col)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up looking into the dark ceramic bowl containing the crisp green apple and purple cabbage slaw. A small glass beaker tilted above pours a ribbon of velvety creamy Dijon-cider dressing over the slaw. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The creamy Dijon dressing pours over the crisp slaw, and black chef tongs toss the ingredients together, coating the vibrant green apple matchsticks and purple cabbage in a glossy emulsion. Crisp ASMR kitchen audio: wet creamy salad toss and crunchy cabbage friction, no music, no voice, no glitches.
  ```

---

### BLOQUE 5 — Corte y Emplatado de Precisión (`10.40 s – 15.50 s`)

> [!IMPORTANT]
> En los planos `S12` y `S13` genera **ÚNICAMENTE la imagen en Nano Banana Pro**. Descárgalas como `S12.png` y `S13.png`. NO generes video en Veo 3.1.

#### Plano `S12` (`10.40 s – 10.80 s`) — Costillar Glaseado Listo para Corte `[SOLO IMAGEN .png + SFX knife_chop_wood.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Vacía)
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the fully glazed, sticky mahogany Bourbon-maple rack of ribs resting on the center of the dark walnut cutting board, with a razor-sharp chef knife poised between two bones ready to slice down. Glossy caramelized sheen, wisps of steam. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```

---

#### Plano `S13` (`10.80 s – 11.20 s`) — Costillas Cortadas Revelando Smoke Ring `[SOLO IMAGEN .png + SFX knife_slice.wav]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Imagen S12` *(Regla L17: Mantiene el mismo costillar en la tabla)*
- **`[SOLO IMG] Prompt (Nano Banana Pro, 9:16 — NO generar video)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same dark walnut cutting board from the reference image, now showing three thick individual rib portions cleanly sliced apart, exposing the juicy succulent pink smoke ring beneath the dark caramelized bark. Wisps of steam rise. Photorealistic, 50mm f/2.0 lens, no hands, no text.
  ```

---

#### Plano `S14` (`11.20 s – 12.80 s`) — Pinzas Montando Costillas sobre Cama de Coleslaw `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_03` (Bandeja Carbón Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of the rectangular dark charcoal ceramic platter with a fresh, vibrant mound of the creamy green apple and purple cabbage slaw on one side. Matte-black titanium chef tweezers are lowering two stacked, glistening glazed ribs gently on top of the slaw base. Rising curls of aromatic steam. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The black tweezers nestle the sticky glazed ribs onto the crisp apple slaw mound. The glazed ribs settle gently as steam rises and the glaze glistens under the soft warm daylight. Crisp ASMR kitchen audio: soft squelch of sticky ribs settling onto crisp slaw, rising steam warmth, no music, no voice, no glitches.
  ```

---

#### Plano `S15` (`12.80 s – 15.50 s`) — Hilo de Miel de Maple en Zigzag Brillante `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S14` *(Regla L17: Conserva las costillas montadas en la bandeja con el coleslaw)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same plated ribs and apple slaw from the reference image intact. A small glass creamer with warm amber pure maple syrup is tilted directly above, with a golden translucent thread of syrup beginning to drizzle down across the glazed meat. Warm side window daylight (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Pure golden maple syrup drizzles in a smooth, continuous glowing ribbon in zigzag across the dark mahogany ribs, accentuating the glossy lacquered bark as aromatic steam swirls around the plate. Crisp ASMR kitchen audio: smooth viscous liquid drip and gentle ambient warmth, no music, no voice, no glitches.
  ```

---

### BLOQUE 6 — Payoff Clímax (`15.50 s – 18.50 s`)

#### Plano `S16` (`15.50 s – 18.50 s`) — Payoff Clímax: Carne Deshebrándose con Vapor `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S15` *(Regla L17: Conserva el plato final con el glaseado de miel de maple)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same completed Bourbon-maple ribs and apple slaw plate from the reference image. Two hands gently hold the ends of a single thick rib lifted toward the camera lens: as the hands pull gently in opposite directions, the ultra-tender mahogany meat begins separating smoothly along the bone, revealing glistening juicy pink tender meat fibers bursting with hot billowing steam. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic food payoff, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The hands pull the tender rib apart in luscious slow-motion: the juicy pink meat fibers separate like silk, releasing a thick puff of fragrant white steam toward the camera lens, while glossy droplets of sticky Bourbon-maple glaze slowly bead and drip from the bone. Crisp ASMR kitchen audio: wet succulent meat shredding squelch, sticky glaze stretch, and deep rising steam breath, no music, no voice, no glitches.
  ```

---

## 5. Resumen de Archivos a Descargar en `assets_flow/`

Al terminar de generar en Google Flow, tu carpeta `projects/P009_bourbon_maple_glazed_bbq_ribs/assets_flow/` debe contener exactamente:

```
├── S01.mp4  (Video Veo 3.1)
├── S02.mp4  (Video Veo 3.1)
├── S03.png  (SOLO Imagen Nano Banana Pro)
├── S04.png  (SOLO Imagen Nano Banana Pro)
├── S05.png  (SOLO Imagen Nano Banana Pro)
├── S06.mp4  (Video Veo 3.1)
├── S07.mp4  (Video Veo 3.1)
├── S08.png  (SOLO Imagen Nano Banana Pro)
├── S09.png  (SOLO Imagen Nano Banana Pro)
├── S10.png  (SOLO Imagen Nano Banana Pro)
├── S11.mp4  (Video Veo 3.1)
├── S12.png  (SOLO Imagen Nano Banana Pro)
├── S13.png  (SOLO Imagen Nano Banana Pro)
├── S14.mp4  (Video Veo 3.1)
├── S15.mp4  (Video Veo 3.1)
└── S16.mp4  (Video Veo 3.1)
```

*(Total: 8 archivos `.mp4` y 8 archivos `.png` · ¡Ahorras la mitad de tiempo y créditos de Veo!).*
