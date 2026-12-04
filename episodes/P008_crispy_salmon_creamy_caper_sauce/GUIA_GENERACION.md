# Guía Maestra de Generación en Google Flow — Episodio P008: Crispy Skin Salmon with Creamy Caper Sauce

- **Fecha:** 2026-10-28
- **Combinación Matriz 2×2:** **1A**
  - **Formato Editorial:** Formato 1 — Cocina POV Editorial ASMR (Full 9:16 Pantalla Completa, 1080x1920, 50mm f/2.0 a 4500K, foley envolvente a -10 dB, cero caras ni voz en off).
  - **Estilo de Fabricación:** Estilo A — 100% Video Continuo (.mp4 en todos los planos, física continua de vapor, grasas chisporroteantes y fluidos sedosos).
- **Inspiración y Estilo:** `@alenakhmil`, `@namcook`, `@moribyan` (Alta cocina de bistró moderno con equipamiento y utensilios de vanguardia).
- **Proyecto HyperFrames asociado:** `projects/P008_crispy_salmon_creamy_caper_sauce/`
- **Duración final del Short:** **`20.00 segundos`** (`16 planos de video .mp4` · `1.25 s` promedio por plano · `1080x1920` a `30 fps`).

---

## 1. Reglas Canónicas y Flujo de Trabajo en Google Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       DIRECTIVAS INNEGOCIABLES DE FLOW                      │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1. 100% VIDEO (.mp4): Prohibido usar fotos fijas en el ensamblaje.          │
│ 2. ANCLAS MAESTRAS AL INAUGURAR ESTACIÓN: Generar ANCHOR_01, ANCHOR_02 y     │
│    ANCHOR_03 vacías al inicio y adjuntarlas SOLO al estrenar la estación.  │
│ 3. REGLA L17 (STEP-ANCHOR CHAINING): En cualquier plano donde la comida     │
│    ya está en la tabla, sartén o plato, NUNCA adjuntar el Anchor vacío.     │
│    Adjuntar en [+] el fotograma/imagen del plano anterior S(N-1) para       │
│    mantener 100% la continuidad del salmón y la emulsión sin mutaciones.   │
│ 4. REGLA DEL ESTADO INICIAL (L06/L07): En cortes, el cuchillo o espátula    │
│    se suspende 2 cm arriba; en vertidos, la botella o cuchara se inclina    │
│    tocando la primera gota antes de iniciar el movimiento.                  │
│ 5. DURACIÓN DE VEO: Generar siempre 4 segundos en Image-to-Video.           │
│    HyperFrames recortará la inercia inicial (data-media-start 0.30s–0.35s). │
│ 6. AUDIO FOLEY A -10 dB: Todo clip se procesa con process_clips.py          │
│    para nivelar picos y respaldar en originals_raw/.                        │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Paleta de Utensilios de Vanguardia (ADN Visual del Episodio):
1. **Sartén Multicapa:** *All-Clad d5 / Demeyere Proline 28cm* de acero inoxidable cepillado satinado con borde de núcleo de cobre visible y mango frío ergonómico.
2. **Espátula de Pescado:** *Japanese Slotted Fish Turner* flexible de acero inoxidable japonés satinado con bordes biselados y mango de nogal ahumado.
3. **Pinzas de Emplatado:** *Offset Chef Tweezers* de precisión de 20 cm en titanio negro mate.
4. **Cuchillo:** *Kiritsuke / Petty Knife* de 150mm con hoja de acero Damasco de 67 capas y mango octogonal de ébano.
5. **Rallador:** *Microplane Master Series* con marco de acero negro mate y mango de madera de nogal aceitada.
6. **Aceitera de Precisión:** Botella cilíndrica de borosilicato transparente con cuello de cisne y tapón de acero inoxidable antigoteo.
7. **Vajilla de Emplatado:** Plato llano de ala suave en cerámica artesanal gres (*stoneware*) color arena texturizada mate.

---

## 2. Imágenes Ancla de Escenario (Generar primero en `Nano Banana Pro`)

Genera estas 3 imágenes ancla una sola vez antes de comenzar. Descárgalas para tenerlas listas al pulsar el botón **`[+]`**:

### `ANCHOR_01`: Estación de Corte y Preparación (Tabla de Nogal Vacía)
```text
Vertical 9:16, 45-degree high-angle POV shot of a modern luxury culinary workstation. A thick dark end-grain walnut wooden butcher block cutting board resting on a matte warm-grey limestone countertop. Soft natural morning window daylight coming from the left (4500K), gentle directional shadows falling to the right, softly blurred minimalist kitchen background. 50mm f/2.0 lens, shallow depth of field, photorealistic editorial food photography. Empty center of the board ready for food, no food, no hands, no people, no text.
```

### `ANCHOR_02`: Estación de Fuego (Sartén All-Clad Inox Vacía)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a pristine 28cm brushed stainless steel chef skillet with copper-core rim sitting on a sleek matte-black induction cooktop. Warm natural side window lighting from the left (4500K), realistic soft metallic reflections on brushed steel, shallow depth of field, 50mm f/2.0 lens, photorealistic editorial kitchen setting, completely empty pan, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Emplatado (Plato Cerámico Stoneware Vacío)
```text
Vertical 9:16, 45-degree high-angle shot of a handcrafted matte sand-cream ceramic stoneware rimmed plate resting on a dark walnut table. Soft warm side window light from the left (4500K), subtle folded linen napkin edge in the blurred background, 50mm f/2.0 lens, photorealistic editorial food photography, completely empty plate ready for serving, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico Sincronizado Segundo a Segundo (16 Planos · 20.00s)

| Plano | Tipo | Rango Tiempo | Duración | Referencia `[+]` | Acción Culinaria & Físicas | Audio Foley ASMR Clave |
|---|---|---|---|---|---|---|
| **`S01`** | `.mp4` | `0.00s – 1.25s` | `1.25s` | 🟢 `ANCHOR_03` | **Hero Reveal:** Salmón terminado sobre espejo de salsa; dorso de cuchillo rasca la piel dorada. | `CRICK-SCRATCH` ultra crujiente |
| **`S02`** | `.mp4` | `1.25s – 2.50s` | `1.25s` | 🔗 `Frame S01` | **Hook Táctil:** Tenedor presiona y desprende una lasca rosada jugosa con vapor vivo en la salsa. | `CRUNCH` suave y emulsión húmeda |
| **`S03`** | `.mp4` | `2.50s – 3.75s` | `1.25s` | 🟢 `ANCHOR_01` | Papel absorbente de cocina secando firmemente la piel del filete de salmón fresco. | Fricción seca de papel sobre piel |
| **`S04`** | `.mp4` | `3.75s – 5.00s` | `1.25s` | 🔗 `Frame S03` | Cuchillo Damasco Kiritsuke realizando 3 micro-cortes geométricos en la piel. | `SLICE` fino y limpio sobre la piel |
| **`S05`** | `.mp4` | `5.00s – 6.25s` | `1.25s` | 🔗 `Frame S04` | Lluvia de sal Maldon en escamas y giro de molinillo mate soltando pimienta negra fresca. | `SHAKE` de cristales crujientes |
| **`S06`** | `.mp4` | `6.25s – 7.50s` | `1.25s` | 🟢 `ANCHOR_02` | Aceitera de borosilicato vertiendo un fino hilo de aceite de oliva en la sartén de acero caliente. | Hilo de aceite deslizándose con brillo |
| **`S07`** | `.mp4` | `7.50s – 8.75s` | `1.25s` | 🔗 `Frame S06` | Filete entra piel abajo con chisporroteo; espátula de pescado flexible presiona el lomo 5 segundos. | `TSSSS SIZZLE` de alta temperatura |
| **`S08`** | `.mp4` | `8.75s – 10.00s` | `1.25s` | 🔗 `Frame S07` | Espátula flexible voltea el salmón revelando una piel dorada cristalina e hiper crujiente. | `SIZZLE FLIP` y burbujeo de grasa |
| **`S09`** | `.mp4` | `10.00s – 11.25s` | `1.25s` | 🔗 `Frame S08` | Pinzas de titanio negro retiran el salmón y lo posan piel arriba sobre rejilla metálica. | `TINK` metálico de rejilla y reposo |
| **`S10`** | `.mp4` | `11.25s – 12.50s` | `1.25s` | 🔗 `Frame S08` | En los jugos dorados de la misma sartén, cae cubo de mantequilla espumando con ajo picado. | `FOAM SIZZLE` de mantequilla y ajo |
| **`S11`** | `.mp4` | `12.50s – 13.75s` | `1.25s` | 🔗 `Frame S10` | Alcaparras chisporrotean y chorro de vino blanco desglasa el fondo con vapor intenso. | `PSHHH` y hervor aromático rápido |
| **`S12`** | `.mp4` | `13.75s – 15.00s` | `1.25s` | 🔗 `Frame S11` | Vertido en espiral de nata espesa emulsionándose en una salsa aterciopelada dorada. | Vertido denso y cuchara removiendo |
| **`S13`** | `.mp4` | `15.00s – 16.25s` | `1.25s` | 🔗 `Frame S12` | Microplane nogal ralla cáscara de limón amarillo y cae lluvia de eneldo fresco picado. | Raspado cítrico y toque de hierbas |
| **`S14`** | `.mp4` | `16.25s – 17.50s` | `1.25s` | 🟢 `ANCHOR_03` | Cuchara saucier vierte un espejo generoso y humeante de salsa cremosa con alcaparras en el plato. | Vertido sedoso formando piscina |
| **`S15`** | `.mp4` | `17.50s – 18.75s` | `1.25s` | 🔗 `Frame S14` | Pinzas de titanio negro posan el salmón piel arriba sobre la salsa con ramita de eneldo fresco. | Asentamiento suave de la proteína |
| **`S16`** | `.mp4` | `18.75s – 20.00s` | `1.25s` | 🔗 `Frame S15` | **Payoff:** Tenedor levanta bocado humeante con piel crujiente y lasca rosada bañada en salsa hacia la lente. | Vapor denso y bocado jugoso crujiente |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `S16`)

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.50 s`)

#### Plano `S01` (`0.00 s – 1.25 s`) — Hero Reveal: Rascado de Piel Hiper Crujiente `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_03` (Plato Cerámico Vacío)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a gourmet pan-seared salmon fillet resting skin-side up on a glossy pool of velvety creamy lemon-caper sauce, on a handcrafted matte sand-cream ceramic stoneware plate. The salmon skin is blistered, ultra-crispy, and deep golden brown. Plump green capers, minced dill fronds, and micro-lemon zest glisten in the cream. A chef's stainless steel knife blade is held horizontally with the spine resting directly against the golden fish skin, ready to scrape across. Delicate wisps of aromatic steam rise. Warm side window lighting (4500K), 50mm f/2.0 lens, shallow depth of field, photorealistic Michelin-star food photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The blunt spine of the chef knife firmly scrapes across the blistered golden salmon skin from right to left, vibrating against the rock-hard crispy crust as delicate wisps of steam rise from the fish and warm sauce. Crisp ASMR kitchen audio: loud sharp abrasive skin-scratching crunch, followed by gentle bubbling sauce warmth, no music, no voice, no glitches.
  ```

---

#### Plano `S02` (`1.25 s – 2.50 s`) — Hook Táctil: Lasca Rosada y Vapor `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S01` *(Regla L17: Conserva exactamente el mismo plato y filete)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same crispy salmon fillet, creamy caper sauce, and sand-cream plate from the reference image intact. A matte stainless steel dining fork is positioned with its tines pressing 1 centimeter into the golden crust near the center edge, beginning to separate a luscious, tender, pink flake of salmon with glossy moisture. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic food photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fork presses down firmly through the crackling skin and smoothly flakes off a thick, juicy, tender coral-pink chunk of salmon, gently dragging it through the velvety cream sauce with capers and lifting it upward into rising aromatic steam. Crisp ASMR kitchen audio: sharp audible skin crack followed by wet succulent flaking and soft sauce squelch, no music, no voice, no glitches.
  ```

---

### BLOQUE 2 — Preparación de Precisión en Tabla (`2.50 s – 6.25 s`)

#### Plano `S03` (`2.50 s – 3.75 s`) — Secado de la Piel con Papel Absorbente `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a raw fresh Norwegian salmon fillet resting skin-side up in the center of a dark end-grain walnut cutting board. The silver-grey salmon skin is fresh and scaled. A hand holding a folded white culinary paper towel is pressed flat against the top of the salmon skin, ready to dab and absorb every trace of surface moisture. Soft natural morning window light (4500K), 50mm f/2.0 lens, shallow depth of field, photorealistic culinary preparation, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The hand firmly presses the paper towel across the entire surface of the raw salmon skin, dabbing from left to right, leaving the skin completely matte, dry, and moisture-free on the walnut board. Crisp ASMR kitchen audio: textured paper towel pressing firmly against fish skin and subtle wooden board thud, no music, no voice, no glitches.
  ```

---

#### Plano `S04` (`3.75 s – 5.00 s`) — Micro-Incisiones con Kiritsuke Damasco `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S03` *(Regla L17: Conserva el mismo salmón seco en la tabla de nogal)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same dry raw salmon fillet on the dark walnut board from the reference image. A chef's hand holds a razor-sharp 150mm Damascus steel Kiritsuke knife poised 2 millimeters above the skin at a 45-degree angle, ready to score shallow micro-incisions across the surface without cutting into the flesh. Warm side daylight (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The sharp Damascus blade makes three swift, millimeter-shallow diagonal slice incisions across the dry salmon skin with surgical precision, parting the silver skin smoothly while keeping the fillet intact. Crisp ASMR kitchen audio: precise clean slicing sound of sharp blade drawing across taut dry fish skin, no music, no voice, no glitches.
  ```

---

#### Plano `S05` (`5.00 s – 6.25 s`) — Sazonado con Sal Maldon y Pimienta Negra `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S04` *(Regla L17: Mantiene el salmón con los cortes en la piel)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same scored salmon fillet on the dark walnut board from the reference image. Fingers suspended 15 centimeters above are sprinkling glistening, geometric pyramid flakes of Maldon sea salt down onto the scored skin, alongside coarse cracked black pepper falling from a sleek matte-black grinder. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  Flaky sea salt pyramids and coarsely cracked black pepper rain down in crisp slow-motion onto the scored salmon skin, scattering evenly across the dry silver surface. Crisp ASMR kitchen audio: satisfying crystalline tap-tap shower of salt crystals landing on taut skin, no music, no voice, no glitches.
  ```

---

### BLOQUE 3 — Cocción y Sellado en Acero Inoxidable (`6.25 s – 11.25 s`)

#### Plano `S06` (`6.25 s – 7.50 s`) — Hilo de Aceite en Sartén All-Clad Inox Caliente `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Sartén All-Clad Inox Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a heavy brushed stainless steel All-Clad chef skillet with copper-core rim heating on a black induction surface. A sleek borosilicate glass oil dispenser with a stainless steel gooseneck spout is tilted right above the center, with the first golden glossy ribbon of extra virgin olive oil contacting the hot steel. Faint shimmer of heat distortion. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  A thin stream of shimmering golden olive oil pours smoothly into the hot stainless steel skillet, instantly spreading into a glossy coating that ripples under the heat. Crisp ASMR kitchen audio: smooth liquid oil swirl meeting hot metal surface, subtle heat shimmer ambiance, no music, no voice, no glitches.
  ```

---

#### Plano `S07` (`7.50 s – 8.75 s`) — Entrada Piel Abajo y Presión de Espátula Flexible `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S06` *(Regla L17: Conserva la sartén caliente con el aceite reluciente)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the same hot shimmering oiled stainless steel skillet from the reference image. The seasoned salmon fillet is placed skin-side down in the center, and a flexible Japanese slotted stainless steel fish spatula with a walnut handle is pressed firmly and evenly flat against the flesh of the salmon to ensure 100% skin contact with the pan. Intense micro-bubbles of oil foaming around the edges. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fish spatula presses down firmly on the salmon fillet as white steam and violent sizzling oil bubbles burst intensely around the bottom perimeter of the fish, keeping the fillet totally flat against the hot metal. Crisp ASMR kitchen audio: immediate explosive high-heat pan sizzle and crackle, no music, no voice, no glitches.
  ```

---

#### Plano `S08` (`8.75 s – 10.00 s`) — Volteado Revelando Piel Dorada Cristalina `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S07` *(Regla L17: Conserva el mismo salmón y sartén en plena cocción)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same stainless steel skillet and salmon from the reference image. The flexible slotted fish spatula is slipped smoothly under the salmon fillet, flipping it over in mid-air to reveal an extraordinarily crispy, blistered, honey-amber golden crust on the skin facing upward. Sizzling golden oil ripples below. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The spatula flips the salmon fillet over fluidly. The newly revealed skin glistens with blistered, crunchy golden perfection, while the pink underside meets the hot butter-oil with a fresh burst of sizzling steam. Crisp ASMR kitchen audio: heavy pan sizzle transition, crisp skin friction, and bubbling pan drippings, no music, no voice, no glitches.
  ```

---

#### Plano `S09` (`10.00 s – 11.25 s`) — Retiro con Pinzas de Titanio a Rejilla de Reposo `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S08` *(Regla L17: Conserva el salmón perfectamente sellado)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same seared salmon fillet with its blistered golden crispy skin. Matte-black titanium offset chef tweezers gently lift the seared salmon fillet out of the skillet and transfer it onto a stainless steel wire resting rack resting next to the pan on the dark walnut surface. Plentiful golden fond and pan drippings remain in the skillet. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The black titanium tweezers smoothly lift the steaming seared salmon out of the skillet, letting a few drops of hot oil fall back, and gently set it down on the wire rack skin-side up, leaving delicious caramelized pan fond behind. Crisp ASMR kitchen audio: metallic rack contact, gentle dripping, and receding sizzle, no music, no voice, no glitches.
  ```

---

### BLOQUE 4 — La Salsa Cremosa de Alcaparras en la Misma Sartén (`11.25 s – 16.25 s`)

#### Plano `S10` (`11.25 s – 12.50 s`) — Mantequilla Espumando con Ajo en Fond Fondos `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S08` *(Regla L17: Conserva la misma sartén de acero con los jugos dorados del salmón)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up looking directly into the hot brushed stainless steel skillet containing the golden salmon drippings and caramelized brown bits on the bottom. A cold thick cube of yellow French butter is dropped right into the center along with two tablespoons of finely minced garlic. The butter begins foaming with fine white micro-bubbles. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The yellow butter cube melts and violently foams into frothy golden bubbles across the browned pan fond, swirling together with the minced garlic as fragrant white aromatic steam billows up. Crisp ASMR kitchen audio: rich foaming butter hiss, sizzling minced garlic, and bubbling warmth, no music, no voice, no glitches.
  ```

---

#### Plano `S11` (`12.50 s – 13.75 s`) — Alcaparras y Desglasado con Vino Blanco `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S10` *(Regla L17: Conserva la mantequilla con ajo espumando)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the same foaming butter and garlic inside the stainless steel skillet from the reference image. Two tablespoons of plump, briny green capers are tossed into the sizzling butter, while a small glass carafe pours a splash of crisp dry white wine directly into the pan, producing a dramatic plume of clean aromatic steam and deglazing the fond. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The capers pop gently in the butter as the splash of white wine hits the hot pan base with an instant hiss, boiling and dissolving the caramelized salmon bits into a rich, reduced glaze. Crisp ASMR kitchen audio: loud wine deglaze whoosh, violent bubbling boil, and popping capers, no music, no voice, no glitches.
  ```

---

#### Plano `S12` (`13.75 s – 15.00 s`) — Vertido de Nata Espesa y Emulsión Aterciopelada `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S11` *(Regla L17: Conserva la reducción de vino y alcaparras en la sartén)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the reduced wine, capers, and garlic inside the skillet from the reference image. A small matte ceramic creamer pours a velvety spiral of thick heavy cream into the simmering center, forming dense rippling ribbons that start blending with the golden butter glaze into an ivory silk emulsion. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The heavy cream pours in a thick spiral and immediately bubbles around the perimeter, smoothly emulsifying into a glossy, velvety, pale golden sauce as capers tumble through the creamy currents. Crisp ASMR kitchen audio: smooth velvety liquid stream meeting a simmering pan with thick rolling bubbles, no music, no voice, no glitches.
  ```

---

#### Plano `S13` (`15.00 s – 16.25 s`) — Ralladura Microplane de Limón y Eneldo Fresco `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S12` *(Regla L17: Conserva la salsa cremosa con alcaparras en la sartén)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the simmering velvety cream sauce with capers in the skillet from the reference image. A Microplane Master Series zester with a walnut handle is held directly over the pan, showering bright yellow lemon zest like yellow snow onto the bubbling cream, followed by a shower of finely chopped fresh emerald dill fronds. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  Bright yellow lemon zest falls like micro-confetti into the gently bubbling cream sauce, followed by vibrant green dill, as a saucier spoon stirs once through the center blending the aromatics. Crisp ASMR kitchen audio: soft citrus rasping on steel, gentle cream simmering stir, no music, no voice, no glitches.
  ```

---

### BLOQUE 5 — Emplatado de Alta Cocina y Payoff Gourmet (`16.25 s – 20.00 s`)

#### Plano `S14` (`16.25 s – 17.50 s`) — Cuchara Saucier Sirviendo Espejo de Salsa en Plato `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_03` (Plato Cerámico Vacío)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a handcrafted matte sand-cream ceramic stoneware rimmed plate. A polished stainless steel saucier spoon with a pointed spout tilted above pours a generous, steaming pool of the glossy creamy caper sauce with visible green capers and dill into the shallow center of the plate, forming a perfect circular mirror. Wisps of steam rise. Warm side window lighting (4500K), 50mm f/2.0 lens, photorealistic Michelin-level plating, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The saucier spoon smoothly releases the warm, velvety cream and capers into the plate, spreading outward into a luxurious steaming pool of sauce that ripples gently to a rest. Crisp ASMR kitchen audio: silky sauce pouring smoothly into ceramic plate and soft steam whisper, no music, no voice, no glitches.
  ```

---

#### Plano `S15` (`17.50 s – 18.75 s`) — Pinzas Posando el Salmón Piel Arriba sobre la Salsa `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S14` *(Regla L17: Conserva el espejo de salsa humeante en el plato cerámico)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same steaming creamy caper sauce pool on the sand-cream plate from the reference image. Matte-black titanium offset chef tweezers hold the crispy-skin salmon fillet by the sides and are gently nestling it right in the center of the sauce pool, skin-side up, with its honey-golden blistered crust fully exposed to stay crunchy. Plentiful aromatic steam rises. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The black tweezers carefully lower the seared salmon fillet into the center of the cream sauce. The bottom rests gently in the cream while the blistered crunchy top stays elevated and dry as steam curls upward. Crisp ASMR kitchen audio: subtle soft squelch of fish resting into thick sauce, rising steam warmth, no music, no voice, no glitches.
  ```

---

#### Plano `S16` (`18.75 s – 20.00 s`) — Payoff Clímax: Bocado Humeante y Cremoso hacia Cámara `[VIDEO .mp4]`
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S15` *(Regla L17: Conserva exactamente el plato terminado con el salmón montado)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same completed salmon and creamy caper plate from the reference image. A matte stainless steel fork lifts a gorgeous bite-sized piece of salmon straight toward the camera lens: the bite has a blistered crunchy golden skin on top, succulent translucent pink flaking flesh in the middle, and is heavily coated on the bottom with glossy creamy sauce and two plump capers. Dense billowing curls of hot steam rise from the bite. Warm side window daylight (4500K), 50mm f/2.0 lens, photorealistic culinary payoff, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The fork slowly elevates the steaming salmon bite toward the camera lens, showcasing the glistening crispy skin, tender juicy salmon flakes, and a slow, glossy drip of velvety cream sauce falling back to the plate in beautiful slow motion. Crisp ASMR kitchen audio: deep rising steam ambiance, delicate sauce drip sound, and faint room warmth, no music, no voice, no glitches.
  ```

---

## 5. Instrucciones de Post-Producción, Ensamblaje y Render

A medida que generes los videos en Google Flow:
1. **Descarga:** Guarda cada clip generado en:
   `projects/P008_crispy_salmon_creamy_caper_sauce/assets_flow/`
   nombrados exactamente: `S01.mp4`, `S02.mp4` ... hasta `S16.mp4`.
2. **Nivelación Foley (-10 dB):**
   ```bash
   python3 .agent/skills/cocina-audiovisual-flow/scripts/process_clips.py --project projects/P008_crispy_salmon_creamy_caper_sauce
   ```
3. **Ensamblaje HyperFrames:**
   ```bash
   python3 projects/P008_crispy_salmon_creamy_caper_sauce/assemble.py
   npx hyperframes check projects/P008_crispy_salmon_creamy_caper_sauce
   ```
   *(Asegura 0 errores y 0 advertencias).*
4. **Render Master Final (1080x1920 a 30 fps):**
   ```bash
   npx hyperframes render projects/P008_crispy_salmon_creamy_caper_sauce --quality delivery --output projects/P008_crispy_salmon_creamy_caper_sauce/renders/P008_crispy_salmon_creamy_caper_sauce_final.mp4
   ```
5. **Packaging y Publicación:** Abre [`FICHA_PUBLICACION.md`](./FICHA_PUBLICACION.md) para copiar los títulos de alto CTR, descripción bilingüe en gramos y comentario fijado.
