# Guía Maestra de Generación en Google Flow — Episodio P010: Costillas BBQ Glaseadas al Gochujang y Miel Ahumada con Sartén de Corn Cheese Fundente

- **Fecha:** 2026-10-28
- **Combinación Matriz 2×2:** **1B**
  - **Formato Editorial:** Formato 1 — Cocina POV Editorial ASMR (Full 9:16 Pantalla Completa, 1080x1920, 50mm f/2.0 a 4500K, foley táctil envolvente a -10 dB, cero caras ni voz en off).
  - **Estilo de Fabricación:** Estilo B — Híbrido Percusivo (Jump-Cuts rítmicos de imágenes consecutivas `.png` de 0.40s con SFX de corte/especias + Clips de Video `.mp4` en fuego, glaseado vivo, soplete y payoff).
- **Flujo de Trabajo Operativo en Google Flow:**
  - **Planos de Video (`.mp4`):** Requieren SIEMPRE 2 pasos:
    1. **`[IMG]` en Nano Banana Pro (9:16):** Generar el fotograma inicial estático con el estado previo (cuchillo a 2cm, mano sobre el hueso, etc.).
    2. **`[VID]` en Veo 3.1 (Image-to-Video):** Subir esa imagen como fotograma inicial y animar la física, el movimiento y el audio Foley nativo.
  - **Planos de Jump-Cut (`.png`):** Requieren ÚNICAMENTE 1 paso (`[IMG]` en Nano Banana Pro). HyperFrames aplica el corte percusivo a 0.40s y el SFX de `assets/sfx/`.
- **Proyecto HyperFrames asociado:** `projects/P010_korean_bbq_ribs_corn_cheese/`
- **Duración final del Short:** **`18.50 segundos`** (`16 planos` · 8 Jump-Cuts de imagen `.png` + 8 clips de video `.mp4` · `1080x1920` a `30 fps`).

---

## 1. Reglas Canónicas y Flujo de Trabajo en Estilo B

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                 DIRECTIVAS DEL ESTILO B (HÍBRIDO PERCUSIVO)                 │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1. IMAGE-TO-VIDEO OBLIGATORIO PARA VEO 3.1:                                 │
│    Todo video parte de una imagen generada en Nano Banana Pro ([IMG]).      │
│    NUNCA se lanza Veo 3.1 desde texto puro, para evitar mutaciones de plato.│
│                                                                             │
│ 2. AHORRO INTELIGENTE DE CRÉDITOS (50% MENOS VEO):                          │
│    Los picados y sazonados en tabla son JUMP-CUTS DE IMÁGENES (.png).       │
│    NO generes video para esos planos (S03, S04, S05, S08, S09, S10, S12,    │
│    S13). HyperFrames les aplica el corte percusivo de 0.40s y el sonido     │
│    Foley real de assets/sfx/ (knife_chop_wood.wav, knife_slice.wav, etc.).  │
│                                                                             │
│ 3. PROTOCOLO DE CONTINUIDAD L17 EN IMÁGENES CONSECUTIVAS:                   │
│    En la secuencia de Jump-Cuts, la primera imagen (ej. S03) usa ANCHOR_01  │
│    en [+]. La siguiente imagen (S04) usa obligatoriamente la imagen previa  │
│    S03 en [+] para que la carne y la tabla no muten de color ni textura.   │
│                                                                             │
│ 4. REGLA DEL ESTADO INICIAL (L06/L07):                                      │
│    En los [IMG] de video, la brocha, pinzas o manos comienzan ya en         │
│    posición a 2 cm del costillar antes de iniciar el movimiento en Veo.     │
│                                                                             │
│ 5. AUDIO BALANCEADO: Foley a 1.00 (-10 dBFS pico) y música con muesca en    │
│    2600 Hz (-3.5 dB, Q: 1.2).                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Paleta de Utensilios de Vanguardia:
1. **Tabla de Trabajo:** *End-grain Walnut Butcher Block* extra grueso de nogal oscuro con veteado profundo y tacto satinado.
2. **Cuchillo:** *Chef Knife Kiritsuke 200mm* en acero negro mate con filo satinado y mango octogonal de palisandro.
3. **Espátula de Banco:** *Stainless Steel Bench Scraper* con regla grabada a láser.
4. **Sartén de Servicio:** Sartén redonda pesada de hierro fundido negro mate de 24 cm (*Cast Iron Skillet*).
5. **Brocha de Glaseado:** Brocha de parrilla con cerdas de silicona termo-resistente y mango de acero inoxidable cepillado.
6. **Soplete Gastronómico:** Soplete de repostería/parrilla profesional con llama azul regulable.
7. **Pinzas:** *Precision Offset Chef Tweezers* de 20 cm en titanio negro mate.

---

## 2. Imágenes Ancla de Escenario (Generar primero en `Nano Banana Pro`)

Genera estas 3 imágenes ancla una sola vez antes de comenzar y tenlas listas para adjuntar en **`[+]`**:

### `ANCHOR_01`: Estación de Corte y Preparación (Tabla de Nogal Vacía)
```text
Vertical 9:16, 45-degree high-angle POV shot of a luxury modern barbecue kitchen workstation. A thick dark end-grain walnut butcher block cutting board resting on a matte charcoal slate countertop. Soft warm side morning window daylight from the left (4500K), gentle directional shadows falling to the right, softly blurred minimalist dark kitchen background. 50mm f/2.0 lens, shallow depth of field, photorealistic editorial food photography. Empty center of the board ready for food, no food, no hands, no people, no text.
```

### `ANCHOR_02`: Estación de Fuego y Rejilla (Quemador Vacío)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a heavy matte-black enameled cast-iron roasting tray fitted with an elevated stainless steel wire rack, sitting beside a sleek matte black induction cooktop. Warm side window lighting from the left (4500K), realistic soft metallic reflections, shallow depth of field, 50mm f/2.0 lens, photorealistic kitchen setup, empty rack, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Servicio Caliente (Sartén de Hierro Vacía)
```text
Vertical 9:16, 45-degree high-angle shot of a classic seasoned 24cm round matte-black cast iron skillet resting on a rustic dark oak trivet over a slate table. Soft warm side window light from the left (4500K), linen napkin edge in the softly blurred background, 50mm f/2.0 lens, photorealistic editorial food photography, completely empty skillet ready for cooking, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico Sincronizado Segundo a Segundo (16 Planos · 18.50s)

| Plano | Tipo de Activo | Rango Tiempo | Duración | Referencia en `[+]` | Acción Culinaria | Sonido Foley / SFX |
|---|---|---|---|---|---|---|
| **`S01`** | **`video` (.mp4)** | `0.00s – 1.40s` | `1.40s` | 🟢 `ANCHOR_03` | **Hero Reveal:** Costillar laqueado al Gochujang rojo rubí sobre sartén crepitante de Corn Cheese dorado. | Foley nativo Veo (chisporroteo cálido) |
| **`S02`** | **`video` (.mp4)** | `1.40s – 2.80s` | `1.40s` | 🔗 `Imagen S01` | **Doble Hook:** Tirón de hueso blanco limpio (*Bone Pull*) + costilla levantada con queso elástico. | `SLIDE & SQUELCH` de carne tierna |
| **`S03`** | **`image` (.png)** | `2.80s – 3.20s` | `0.40s` | 🟢 `ANCHOR_01` | Costillar crudo baby back en tabla de nogal; cuchillo chef levantando la membrana trasera. | `knife_slice.wav` (SFX automático) |
| **`S04`** | **`image` (.png)** | `3.20s – 3.60s` | `0.40s` | 🔗 `Imagen S03` | Lluvia densa de rub coreano ahumado rojo (5 especias, pimentón dulce, azúcar morena, ajo). | `spice_sprinkle.wav` (SFX automático) |
| **`S05`** | **`image` (.png)** | `3.60s – 4.00s` | `0.40s` | 🔗 `Imagen S04` | Costillar masajeado y completamente impregnado con el rub homogéneo, listo para cocción. | `knife_chop_wood.wav` (SFX automático) |
| **`S06`** | **`video` (.mp4)** | `4.00s – 6.00s` | `2.00s` | 🟢 `ANCHOR_02` | Salsa BBQ al Gochujang (rojo profundo, ajo, miel y sésamo) burbujeando espesa en cazuela. | Burbujeo aromático de reducción viva |
| **`S07`** | **`video` (.mp4)** | `6.00s – 8.00s` | `2.00s` | 🔗 `Imagen S06` | Brocha de silicona pinta costillar asado con laca roja brillante + soplete carameliza bordes. | `SIZZLE` de brocha y soplete crujiente |
| **`S08`** | **`image` (.png)** | `8.00s – 8.40s` | `0.40s` | 🟢 `ANCHOR_01` | Maíz dulce desgranado amarillo brillante y manojo de cebollín fresco en tabla de nogal limpia. | `knife_chop_wood.wav` (SFX automático) |
| **`S09`** | **`image` (.png)** | `8.40s – 8.80s` | `0.40s` | 🔗 `Imagen S08` | Cebollín cortado en rodajas milimétricas con cuchillo kiritsuke y cuenco con mayonesa Kewpie. | `knife_slice.wav` (SFX automático) |
| **`S10`** | **`image` (.png)** | `8.80s – 9.20s` | `0.40s` | 🔗 `Imagen S09` | Bench scraper de acero inoxidable volcando el maíz mezclado con mayonesa a la sartén de hierro. | `bench_scraper.wav` (SFX automático) |
| **`S11`** | **`video` (.mp4)** | `9.20s – 10.40s` | `1.20s` | 🔗 `Imagen S10` | Cascada de queso mozzarella sobre el maíz y soplete de cocina fundiendo hasta formar burbujas doradas. | Chisporroteo de queso gratinado |
| **`S12`** | **`image` (.png)** | `10.40s – 10.80s` | `0.40s` | 🟢 `ANCHOR_01` | Costillar glaseado entero reposando en tabla; cuchillo chef colocado entre costillas listo para el corte. | `knife_chop_wood.wav` (SFX automático) |
| **`S13`** | **`image` (.png)** | `10.80s – 11.20s` | `0.40s` | 🔗 `Imagen S12` | Costillas cortadas limpias en abanico mostrando el anillo de humo rosado profundo (*smoke ring*). | `knife_slice.wav` (SFX automático) |
| **`S14`** | **`video` (.mp4)** | `11.20s – 12.80s` | `1.60s` | 🔗 `Imagen S11` | Pinzas de titanio asientan las costillas glaseadas directamente sobre el lecho de queso crepitante. | Asentamiento cálido sobre queso |
| **`S15`** | **`video` (.mp4)** | `12.80s – 15.50s` | `2.70s` | 🔗 `Imagen S14` | Lluvia de sésamo negro tostado y cebollín verde, rematado con fino hilo de miel tibia en zigzag. | Vertido suave de miel y vapor |
| **`S16`** | **`video` (.mp4)** | `15.50s – 18.50s` | `3.00s` | 🔗 `Imagen S15` | **Payoff Supremo:** Dos manos separan una costilla jugosa y el queso se estira 25 cm con vapor vivo. | Sonido envolvente de queso elástico |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `S16`)

---

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.80 s`)

#### Plano `S01` (`0.00 s – 1.40 s`) — Hero Reveal: Costillar Laqueado y Sartén Crepitante `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🟢 ANCHOR_03` (Sartén de hierro vacía).
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle close-up of a magnificent whole rack of tender pork ribs resting sizzling hot inside the seasoned black cast-iron skillet from ANCHOR_03, embedded in a thick base of golden bubbling melted mozzarella corn cheese. The rib rack has a sticky, deep ruby-red Gochujang barbecue glaze with roasted caramelized edges, sprinkled with toasted black sesame seeds and finely sliced green scallion rounds. Delicate wisps of rising hot steam, warm moody side lighting (4500K), 50mm f/2.0 lens, shallow depth of field, photorealistic luxury food photography, no hands, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S01_IMG`).
  * **Prompt `[VID]`:**
    ```text
    Slow cinematic push-in toward the sizzling hot Korean BBQ glazed pork ribs resting on the bubbling golden mozzarella corn cheese in the cast iron skillet. Aromatic white steam gently swirls upward as the glossy sauce glistens under warm light. Crisp ASMR audio: gentle hot pan sizzle and faint bubbling sound, no music, no talking, pristine culinary audio.
    ```

---

#### Plano `S02` (`1.40 s – 2.80 s`) — Doble Hook: Bone Pull Limpio y Cheese Pull Elástico `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S01_IMG` *(Regla L17: Misma comida y sartén).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle close-up keeping the exact same glazed ribs and corn cheese in the cast iron skillet from S01_IMG intact. Two clean chef hands are positioned at the center: the right hand holds one central rib bone by its tip, ready to pull it outward, while the left hand gently supports the meat next to it. Droplets of sticky red sauce beading on the surface, hot steam rising, warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S02_IMG`).
  * **Prompt `[VID]`:**
    ```text
    The right hand gently pulls the central rib bone outward; the bone slides smoothly and effortlessly out of the tender meat completely clean and white with zero meat clinging to it, releasing hot steam. Concurrently, the hand lifts the rib slice slightly, causing the melted mozzarella corn cheese beneath to stretch upwards in gooey, elastic strands. Crisp ASMR audio: tender meat sliding squelch and stretchy cheese sound, no music, no voice.
    ```

---

### BLOQUE 2 — Preparación y Rub en Seco (`2.80 s – 4.00 s` · 3 Jump-Cuts)

#### Plano `S03` (`2.80 s – 3.20 s`) — Retiro de Membrana Trasera `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🟢 ANCHOR_01` (Tabla de nogal vacía).
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. A full raw baby back pork ribs rack lying meat-side down on the dark end-grain walnut butcher block from ANCHOR_01. A matte-black chef knife tip is lifting the corner of the translucent silvery paper-like membrane from the underside of the bones, ready to peel back. Clean professional prep work, soft warm side light from the left (4500K), 50mm f/2.0 lens, crisp photorealistic food photography, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_slice.wav` (Corte deslizado en madera).

---

#### Plano `S04` (`3.20 s – 3.60 s`) — Lluvia de Rub Coreano Ahumado `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S03` *(Regla L17: Misma carne en la tabla).*
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. Exact same walnut butcher block and rack of raw pork ribs from S03, now flipped meat-side up. A dense red cloud and dusting of Korean barbecue spice rub (smoked paprika, Chinese five-spice, dark brown sugar, garlic powder, ground ginger) raining down uniformly over the glistening raw meat. Fine spice particles suspended in the air. 50mm f/2.0 lens, warm side lighting (4500K), sharp photorealistic editorial detail, no hands, no faces, no text.
  ```
* **Audio HyperFrames:** `spice_sprinkle.wav` (Lluvia de especias).

---

#### Plano `S05` (`3.60 s – 4.00 s`) — Costillar con Rub Homogéneo `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S04` *(Regla L17: Misma carne sazonada).*
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The exact same rack of pork ribs on the walnut cutting board from S04, now fully and evenly coated in the rich reddish-mahogany spice rub with a slight moist sheen from the spices absorbing meat juices. Pristine cutting board perimeter, 50mm f/2.0 lens, warm directional lighting (4500K), hyperrealistic gourmet food preparation, no hands, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_chop_wood.wav` (Golpe seco de asentamiento).

---

### BLOQUE 3 — Fuego, Reducción y Glaseado Rojo Rubí (`4.00 s – 8.00 s`)

#### Plano `S06` (`4.00 s – 6.00 s`) — Reducción al Fuego en Cazuela `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🟢 ANCHOR_02` (Quemador vacío).
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle close-up of a small matte-black cast iron saucepan resting on the induction cooktop from ANCHOR_02. Inside the pan is a thick, glossy, deep ruby-red Korean barbecue sauce (Gochujang paste, honey, soy sauce, minced garlic, sesame oil) with smooth surface ripples and delicate steam starting to rise. Warm dramatic lighting (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S06_IMG`).
  * **Prompt `[VID]`:**
    ```text
    The deep red barbecue sauce in the saucepan simmers actively with thick, glossy, viscous bubbles bursting gently on the surface, sending swirling fragrant steam upward. Crisp ASMR audio: rich, thick simmering and bubbling liquid sauce sound, no music, no voice.
    ```

---

#### Plano `S07` (`6.00 s – 8.00 s`) — Brocha Glaseando y Soplete Caramelizando `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S05` *(Regla L17: Mismo costillar ya cocido y dorado).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle close-up of the tender roasted rack of pork ribs on the wire roasting rack. A black silicone basting brush loaded with glossy ruby-red Gochujang glaze is poised 2 centimeters above the caramelized meat surface, ready to sweep across. Beside it, a culinary kitchen blowtorch tip is angled toward the edge with a crisp blue flame ready to touch. Hot wisps of steam, warm lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S07_IMG`).
  * **Prompt `[VID]`:**
    ```text
    The black silicone basting brush smoothly sweeps across the roasted ribs, painting a thick, mirror-shiny ruby-red glaze over the caramelized crust. The mini kitchen torch flame glides along the edges, instantly sizzling the sauce into charred golden-brown bubbles with rising smoke. Crisp ASMR audio: gentle brushing sound, gas torch hiss, and sharp meat crackle sizzle, no music, no voice.
    ```

---

### BLOQUE 4 — La Sartén de Corn Cheese (`8.00 s – 10.40 s` · 3 Jump-Cuts + 1 Video)

#### Plano `S08` (`8.00 s – 8.40 s`) — Maíz Dulce y Cebollín en Tabla `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🟢 ANCHOR_01` (Tabla de nogal limpia).
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The clean dark end-grain walnut butcher block from ANCHOR_01. In the center, a neat mound of golden sweet corn kernels glistening with natural moisture, and a fresh bundle of bright green scallions lying beside a matte-black Japanese kiritsuke chef knife. Warm side daylight (4500K), 50mm f/2.0 lens, clean minimalist kitchen composition, photorealistic ingredients, no hands, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_chop_wood.wav` (Golpe de ingredientes en tabla).

---

#### Plano `S09` (`8.40 s – 8.80 s`) — Cebollín Picado y Mayonesa Kewpie `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S08` *(Regla L17: Misma tabla y vegetales).*
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The same walnut cutting board from S08. The scallions are now sliced into paper-thin, millimeter-precise green and white rounds neatly piled next to the corn. A small dark ceramic condiment bowl containing creamy Japanese Kewpie mayonnaise and freshly cracked black pepper sits nearby. Matte-black knife blade resting parallel. 50mm f/2.0 lens, warm side lighting (4500K), sharp editorial culinary detail, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_slice.wav` (Corte fino deslizado).

---

#### Plano `S10` (`8.80 s – 9.20 s`) — Bench Scraper Cargando Maíz `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S09` *(Regla L17: Continuidad de la mezcla).*
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. A stainless steel bench scraper with laser-etched ruler marks scooping up the sweet corn tossed with creamy Kewpie mayonnaise and scallions, transferring it cleanly into the center of the seasoned black cast-iron skillet from ANCHOR_03. Glossy corn kernels settling in a flat, even round layer on the skillet bottom. 50mm f/2.0 lens, warm directional lighting (4500K), photorealistic textures, no faces, no text.
  ```
* **Audio HyperFrames:** `bench_scraper.wav` (Raspado metálico limpio).

---

#### Plano `S11` (`9.20 s – 10.40 s`) — Mozzarella y Soplete Gratinando `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S10` *(Regla L17: Sartén con la base de maíz).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree close-up of the seasoned black cast-iron skillet containing the sweet corn base from S10, now completely blanketed with a thick, even layer of freshly shredded low-moisture mozzarella cheese. A culinary kitchen blowtorch tip is poised 3 centimeters above the cheese, with its blue flame ignited and ready to sweep. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S11_IMG`).
  * **Prompt `[VID]`:**
    ```text
    The kitchen torch sweeps its focused blue flame across the shredded mozzarella cheese in circular motions; the cheese immediately melts, bubbles aggressively, and develops charred golden-brown blistered spots as rising plumes of white steam billow upward. Crisp ASMR audio: torch hiss and intense crackling, bubbling melted cheese sizzle, no music, no voice.
    ```

---

### BLOQUE 5 — Corte y Montaje en Sartén Crepitante (`10.40 s – 12.80 s`)

#### Plano `S12` (`10.40 s – 10.80 s`) — Costillar en Tabla con Cuchillo Apoyado `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🟢 ANCHOR_01` (Tabla de nogal limpia).
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The finished rack of pork ribs, fully cooked, glossy and lacquered with sticky deep-red Gochujang barbecue glaze, resting on the walnut butcher block. A sharp matte-black chef knife blade is positioned directly between two ribs ready to make the first clean slice down. Light steam rising from the meat. 50mm f/2.0 lens, warm lighting (4500K), photorealistic luxury barbecue photography, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_chop_wood.wav` (Apoyo firme del cuchillo).

---

#### Plano `S13` (`10.80 s – 11.20 s`) — Costillas en Abanico y Smoke Ring `[SOLO IMAGEN .png]`
* 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S12` *(Regla L17: Mismo costillar cortado).*
* **Prompt `[IMG]` (Nano Banana Pro, 9:16):**
  ```text
  Vertical 9:16, 45-degree high-angle POV shot. The exact same rack from S12, now sliced cleanly into four individual rib sections fanned out slightly on the cutting board. The cross-section reveals an unmistakable vivid pink smoke ring just beneath the dark red lacquered crust, with glistening, ultra-juicy tender pork meat fibers and clear meat juices. 50mm f/2.0 lens, warm side lighting (4500K), razor-sharp food macro photography, no faces, no text.
  ```
* **Audio HyperFrames:** `knife_slice.wav` (Corte deslizado limpio).

---

#### Plano `S14` (`11.20 s – 12.80 s`) — Pinzas Montando Costillas sobre el Queso `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S11_IMG` *(Regla L17: Sartén con queso dorado).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle close-up of the sizzling cast-iron skillet with the bubbly golden melted mozzarella corn cheese. Black titanium chef tweezers hold one thick, glistening, ruby-red glazed pork rib section 2 centimeters directly above the center of the molten cheese, poised to set it down. Warm side lighting (4500K), wisps of steam, 50mm f/2.0 lens, photorealistic, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S14_IMG`).
  * **Prompt `[VID]`:**
    ```text
    The black titanium tweezers gently lower the hot, glazed pork ribs directly onto the bubbling golden mozzarella cheese bed. The ribs sink gently into the gooey melted cheese, sending up a gentle burst of white steam and a warm sizzle. Crisp ASMR audio: soft squelch and sizzling contact of hot meat on melted cheese, no music, no voice.
    ```

---

### BLOQUE 6 — Toppings y Payoff Supremo (`12.80 s – 18.50 s`)

#### Plano `S15` (`12.80 s – 15.50 s`) — Lluvia de Sésamo, Cebollín e Hilo de Miel `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S14_IMG` *(Regla L17: Costillas ya asentadas sobre el queso).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree macro close-up of the ribs resting on the melted corn cheese in the cast iron skillet. A small copper condiment spoon is tilted directly above the ribs with the very first glossy golden drop of warm honey forming at the tip, ready to drizzle. A few black sesame seeds and scallion rounds are suspended in the air. 50mm f/2.0 lens, warm lighting (4500K), photorealistic, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S15_IMG`).
  * **Prompt `[VID]`:**
    ```text
    A delicate shower of black sesame seeds and green scallion rings falls across the glazed ribs, while a thin, glistening thread of warm golden honey drizzles in a smooth zigzag pattern over the red lacquered crust with rising steam. Crisp ASMR audio: gentle drizzling sound and soft pan sizzling, no music, no voice.
    ```

---

#### Plano `S16` (`15.50 s – 18.50 s`) — Payoff Supremo: Cheese Pull Infinito de 25 cm `[VIDEO .mp4]`
* **Paso 1: Fotograma Inicial `[IMG]` en Nano Banana Pro (9:16):**
  * 📎 **ADJUNTAR EN `[+]`:** `🔗 Imagen S15_IMG` *(Regla L17: Plato terminado con todos los toppings).*
  * **Prompt `[IMG]`:**
    ```text
    Vertical 9:16, 45-degree high-angle POV shot. Two clean chef hands are gripping both sides of one glazed pork rib in the cast iron skillet, having lifted it 2 centimeters above the pan surface, with thick, molten strings of mozzarella cheese beginning to stretch between the meat and the skillet base. Thick plumes of steam rising, warm dramatic lighting (4500K), 50mm f/2.0 lens, mouthwatering food photography, no faces, no text.
    ```
* **Paso 2: Generación de Video `[VID]` en Veo 3.1 (Image-to-Video, 4s):**
  * 📎 **Subir como imagen inicial:** La imagen generada en el Paso 1 (`S16_IMG`).
  * **Prompt `[VID]`:**
    ```text
    Two hands slowly lift the juicy red-glazed rib upward toward the camera; a massive, continuous, thick curtain of melted mozzarella corn cheese stretches seamlessly for over 25 centimeters, clinging to the tender rib with embedded sweet corn kernels. Billowing plumes of white steam rise directly toward the lens in dramatic slow motion. Crisp ASMR audio: gooey, stretchy cheese pulling sound and soft steam hiss, no music, no talking, ultimate culinary payoff.
    ```

---

## 5. Instrucciones de Posproducción y Ensamblaje en HyperFrames

1. **Descarga de Activos:**
   - Guarda los archivos en:
     `projects/P010_korean_bbq_ribs_corn_cheese/assets_flow/`
   - Nombres:
     - `S01.mp4`, `S02.mp4`
     - `S03.png`, `S04.png`, `S05.png`
     - `S06.mp4`, `S07.mp4`
     - `S08.png`, `S09.png`, `S10.png`
     - `S11.mp4`
     - `S12.png`, `S13.png`
     - `S14.mp4`, `S15.mp4`, `S16.mp4`

2. **Normalización Foley a -10 dBFS:**
   ```bash
   python3 scripts/process_clips.py --project projects/P010_korean_bbq_ribs_corn_cheese
   ```

3. **Ensamblaje y Validación:**
   ```bash
   python3 projects/P010_korean_bbq_ribs_corn_cheese/assemble.py
   npx hyperframes check projects/P010_korean_bbq_ribs_corn_cheese
   ```

4. **Render Master de Entrega:**
   ```bash
   npx hyperframes render projects/P010_korean_bbq_ribs_corn_cheese --quality delivery --output projects/P010_korean_bbq_ribs_corn_cheese/renders/P010_korean_bbq_ribs_corn_cheese_final.mp4
   ```
