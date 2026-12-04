# Guía Maestra de Generación en Google Flow — Episodio `P022`: Pasta Carbonara Real (¡Sin Crema!) — De Huevo Revuelto a Seda Pura 🍝🥚🔥

- **Fecha:** 2026-11-15
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0` · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, borrador `720p` $\rightarrow$ edición conversacional si hace falta $\rightarrow$ upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P022_pasta_carbonara_sedosa/`
- **Duración objetivo:** **`56.00 – 62.00 segundos`** (`12` clips en Flow $\rightarrow$ **`15` cortes** en línea de tiempo con *jump-cuts* `S04a/S04b/S04c` y `S08a/S08b` · `1080×1920` a `30 fps` · cero música de fondo)
- **Perfil Vocal:**
  - **Don Espagueti (Protagonista + Narrador VO):** Voz masculina latina ágil, expresiva, pícara y carismática (`energetic charismatic young adult Colombian Paisa / Pan-Latin Spanish male voice`, estilo `P017`/`P019`/`P021`).
  - **Doña Yema (2º Personaje):** Voz femenina dramática, pícara, intensa y con carácter (`expressive sassy fiery Latin American Spanish female voice`) para máximo contraste en los dúos.
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente --golden-from 8 --stats` (`pale_pop` en `S01–S07` para conservar el desastre pálido/grumoso y la fase cruda/hervida limpias sin amarillearlas, y `golden_pop` desde la emulsión dorada espejo en `S08–S12`).

---

## 1. Biblia del Episodio, Expresividad Extrema y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real de la Carbonara:**
   - **El error real (`S01`):** Echar el huevo batido sobre la pasta con el fuego prendido (y/o usar crema de leche o partir los espaguetis). La yema se cocina de golpe y termina hecha **grumos secos de huevo revuelto** pegados a pasta pálida y masuda.
   - **La ciencia real paso a paso (cero gags reciclados):**
     1. Agua hirviendo **solo con sal** (cero aceite en el agua) y **jamás partir la pasta**.
     2. Guanciale/tocineta dorándose desde sartén fría sin aceite extra + pimienta negra recién molida tostada en esa grasa.
     3. Pasta madre de **yema + queso Pecorino/Parmesano rallado fino + pimienta**.
     4. Pasar la pasta al sartén + **chorro de agua de cocción con almidón**.
     5. **APAGAR EL FUEGO** antes de verter la mezcla de yema y queso $\rightarrow$ el calor residual + almidón crean una **salsa espejo sedosa** sin un solo grumo.
2. **Protagonista principal (`CHARACTER_ANCHOR`): "Don Espagueti"**
   - **Diseño anti-deformación de alta expresividad:** En lugar de fideos sueltos finitos (que en IA suelen romper dedos), Don Espagueti es un **manojo/nido cilíndrico compacto y robusto de spaghettoni frescos dorados** firmemente entrelazados formando un cuerpo sólido estilo Pixar, con **ojos enormes color miel-avellana con *catchlights* brillantes**, **cejas gruesas ultra móviles**, boca grande elástica con dientes superiores y lengua para expresiones extremas (pánico, horror, euforia, picardía), **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
   - **Evolución física sobre el mismo cuerpo:**
     - **Estado A (`S01`):** Pálido, desinflado y empapado entre pasta pegoteada y **grumos secos blanco-amarillos de huevo revuelto**.
     - **Estado B (`S02`, `S03`, `S06`):** Pasta firme limpia / al dente brillante.
     - **Estado C (`S09`, `S11`, `S12`):** Recubierto en **emulsión carbonara dorada espejo, sedosa y brillante**, salpicado de pimienta negra molida y trocitos crujientes de guanciale.
3. **2º Personaje (`CHARACTER_ANCHOR_2`): "Doña Yema"**
   - Una **yema de huevo fresca entera**, redonda, gordita, satinada y elástica de color **ámbar-naranja intenso**, con ojos grandes expresivos con pestañas definidas y *catchlights*, cejas arqueadas muy dramáticas, boca viva, **estrictamente `2` brazos (`4` dedos/mano) y `2` piernas (`3` deditos/pie)**.
4. **Regla visual `35 / 30 / 35`:**
   - **~35 % Protagonista sufriendo/viviendo la acción:** `S01` (atrapado en huevo revuelto), `S03` (aterrorizado ante unas manos que lo quieren partir en dos junto a la olla), `S06` (saltando al sartén con agua de almidón), `S09` (Estado C cubierto en salsa espejo), `S11` (Estado C `3/4` lanzando pregunta debate).
   - **~30 % *Food Porn* puro sin personaje (Voz en Off + *Jump-Cuts*):** `S04` (`S04a/b/c`: guanciale soltando grasa, lluvia macro de pimienta negra, chisporroteo dorado), `S08` (`S08a/b`: cascada de pasta de yema-queso + *swirl* emulsionado brillante), `S10` (Clímax ASMR: tenedor girando nido cremoso + lluvia de Pecorino).
   - **~35 % Dúo/duelo con 2º Personaje:** `S02` (diagnóstico en tabla con Doña Yema regañando), `S05` (Doña Yema batiéndose feliz con queso y pimienta en bowl), `S07` (Don Espagueti + Doña Yema exigiendo fuego CERO), `S12` (Twist final de sabotaje con jarra de crema blanca).
5. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02` y `ANCHOR_03` heredan `ANCHOR_01` para congelar la misma cocina, ventana y luz.
   - `S04`, `S08` y `S10` (planos *Food Porn*) **NO adjuntan personajes** y llevan pasta 100 % inanimada sin caras.
   - **DESDE `S08/S09` EN ADELANTE (Estado C emulsionado), QUEDA PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** `S09` encadena **`Frame S08` + `Frame S06`** (Don Espagueti ya cocido al dente en la sartén + la salsa espejo de `S08`), `S11` encadena **`Frame S10` + `Frame S09`**, y `S12` encadena **`Frame S11` + `CHARACTER_ANCHOR_2`**.
6. **Checklist de Storyboard (`N/N` fotos aprobadas ANTES de animar `1` solo clip en `Omni 1.2 Flash`):**
   - [ ] `5` anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01`, `ANCHOR_02`, `ANCHOR_03`) + `13` fotos (`S01`, `S01_END`, `S02`..`S12`) aprobadas.
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en ambos personajes; cero caras en fideos sueltos o comida secundaria; cero textos en ollas, platos o jarras.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; en `S12` dejar `25 %` de aire arriba para la jarra de crema entrando desde arriba.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Don Espagueti" (Estado Base Seco/Fresco)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit modern rustic kitchen counter background, character filling 58-62% of the vertical frame height. A single chunky, tightly coiled upright cylindrical bundle of thick golden artisanal spaghetti strands forming one stout cohesive anthropomorphic pasta character (smooth warm golden-wheat surface, clean dry uncooked pasta strands wrapping horizontally around the body), Pixar-style 3D photorealistic rendering. Huge ultra-expressive glossy honey-hazel eyes with bright circular catchlights, thick expressive raised eyebrows, wide elastic expressive mouth with neat white upper teeth and pink tongue, short pasta-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera with exaggerated dynamic Pixar personality, warm natural morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Doña Yema" (Yema de Huevo Expresiva)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(o fondo idéntico de cocina)*
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background, character filling 45-50% of the vertical frame height. A single plump, round, glossy anthropomorphic raw egg yolk (rich vibrant amber-orange satin sheen, smooth bouncy translucent-glossy surface, NO shell, NO egg white), Pixar-style 3D photorealistic rendering. Huge expressive warm amber-brown eyes with bright catchlights and expressive feminine eyelashes, dramatically arched dark eyebrows, sassy fiery expressive mouth with neat upper teeth, short golden-orange arms ending strictly in 4 fingers per hand with one hand on hip, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright, warm 4500K morning side light, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Madera Limpia y Encimera
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic kitchen workstation. A thick, completely plain smooth warm oak and walnut cutting board (no engraved text, no logos, no grooves) resting on a dark honed stone counter in the lower foreground. Soft golden morning window light coming from the back-left with softly blurred potted fresh basil and warm cream/brick kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Cocción — Sartén Ancha de Acero Inoxidable sobre Estufa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a wide, clean brushed stainless-steel sauté skillet resting on a modern gas stove burner (flame currently OFF, clean metallic interior surface). Keep the exact same sunlit warm kitchen background, window light from back-left, blurred basil plant, and backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty skillet, no hands, no food, no text.
```

### `ANCHOR_03`: Estación Secundaria — Olla Alta con Agua Hirviendo (Para `S03`)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium shot of a tall clean stainless-steel pasta pot filled with clear rolling boiling water and vigorous bubbles on the modern gas stove burner, with subtle steam rising. Keep the exact same sunlit warm kitchen background, window light from back-left, blurred basil plant, and backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, no hands, no pasta, no text.
```

---

## 3. Mapa Cronométrico de Producción (`~56–60 s` · `12` clips en Flow $\rightarrow$ `15` cortes)

| Plano | Tipo Visual (`35/30/35`) | Clip Flow | `Frames` en Flow | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor latino expresivo) |
|---|---|---|---|---|---|
| **`S01`** | Físico · Hook Desastre | `5 s` | `Start = S01_END` · `End = S01` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"¡NOOO! ¡Me hiciste HUEVO REVUELTO encima! ¡Esto parece desayuno triste, no carbonara!"* |
| **`S02`** | Dúo · Diagnóstico | `5 s` | `Start = S02` · `End = VACÍO` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"¡Claro! Me tiras con el fuego prendido y me vuelvo tortilla, ¡y esto NO lleva crema!"* |
| **`S03`** | Físico · Olla + No Partir | `5 s` | `Start = S03` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_03` | *"¡Ni se te ocurra partirme en dos ni echar aceite al agua, solo buena sal!"* |
| **`S04`** | **Food Porn VO (`S04a/b/c`)** | `5 s` | `Start = S04` · `End = VACÍO` | `ANCHOR_02` *(SIN personaje)* | *"Guanciale o tocineta en sartén sin aceite, que suelte su grasa y tueste pimienta negra."* |
| **`S05`** | Dúo/Acción · Pasta Madre | `5 s` | `Start = S05` · `End = VACÍO` | `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"Me bates con harto queso rallado y pimienta hasta formar esta pastica dorada espesa."* |
| **`S06`** | Físico · Agua de Almidón | `5 s` | `Start = S06` · `End = VACÍO` | `CHARACTER_ANCHOR` + `ANCHOR_02` | *"Ojo con esto: el secreto es el agua de cocción, puro almidón mágico."* |
| **`S07`** | Dúo · Apagar el Fuego | `5 s` | `Start = S07` · `End = VACÍO` | `Frame S06` + `CHARACTER_ANCHOR_2` | *"¡Sartén FUERA del fuego! Si apagas la llama ya, nadie se corta aquí."* |
| **`S08`** | **Food Porn VO (`S08a/b`)** | `4 s` | `Start = S08` · `End = VACÍO` | `Frame S07` *(SIN personaje)* | *"Vierte la mezcla y mueve rápido: calor residual más almidón igual a seda pura."* |
| **`S09`** | Físico · Estado C Terciopelo | `5 s` | `Start = S09` · `End = VACÍO` | `Frame S08` + `Frame S06` *(L17!)* | *"¡Mírame ese brillo, qué belleza! Ni una gota de crema y parezco terciopelo."* |
| **`S10`** | **Clímax ASMR (`0.6s` silencio)** | `5 s` | `Start = S10` · `End = VACÍO` | `Frame S08` + `ANCHOR_01` *(SIN personaje)* | *(0.0–0.6s ASMR twirl cremoso)* *"Escucha esa cremosidad... ¡sin crema de caja, pura física en tu sartén!"* |
| **`S11`** | Físico · Estado C `3/4` + Debate | `5 s` | `Start = S11` · `End = VACÍO` | `Frame S10` + `Frame S09` *(L17!)* | *"Ahora sí, dígame la verdad: ¿carbonara con crema de leche o pecado mortal?"* |
| **`S12`** | Twist · Sabotaje Crema Blanca | `5 s` | `Start = S12` · `End = VACÍO` | `Frame S11` + `CHARACTER_ANCHOR_2` | *"¡Epa, quieto! ¿Qué es esa jarra blanca? ¡NO LE ECHES CREMA DE LECHE! ¡NOOO!"* |

---

## 4. Prompts Completos Plano por Plano (`[IMG]` y `[VID]`)

---

### `S01` — Hook de Desastre: Espagueti Enterrado en Huevo Revuelto y Pasta Masuda
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16 dramatic macro shot inside the stainless-steel skillet from ANCHOR_02, cluttered with limp, pale overcooked spaghetti tangled in ugly, dry, grainy curdled scrambled-egg chunks and lumpy white cheese curds (zero glossy sauce, zero smoothness). In the center, Don Espagueti (keeping the exact eyes and face from CHARACTER_ANCHOR, now in State A: pale, soggy, messy with dry scrambled egg bits stuck to his forehead and shoulders) is half-buried in the lumpy pasta mess, raising both pasta arms in sheer comedic horror, mouth wide open screaming, eyebrows shot high up, teary glossy eyes. Strictly 2 arms (4 fingers per hand), 2 legs (3 toes per foot), NO faces on any surrounding pasta strands. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro 9:16, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same pale soggy Don Espagueti character stuck with dry curdled scrambled-egg lumps inside the messy skillet from S01. Move the camera dramatically closer into an intense tight extreme close-up focused squarely on Don Espagueti's panicked screaming face: huge wide-open mouth mid-shout showing teeth and tongue, eyebrows raised in maximum terror, tiny curdled egg crumb on his cheek, 2 pasta arms flailing desperately in the immediate foreground (strictly 2 arms, faceless lumpy pasta behind). Photorealistic, no text.
  ```

- **`[VID S01]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: explosive handheld pull-back zoom-out reveal starting extreme close-up on Don Espagueti's terrified screaming face and zooming out rapidly with subtle camera shake from 0.0s to 0.8s to reveal him buried in the lumpy scrambled-egg pasta disaster inside the skillet. Anchor lock: Don Espagueti stays pale, messy, and covered in dry egg curds (NO glossy sauce). Action: IMMEDIATELY at 0.0s Don Espagueti is screaming at the top of his lungs, flailing both arms in panic as he tries to push the ugly egg chunks away. Voice starts IMMEDIATELY at 0.0s at full explosive volume: energetic charismatic young adult Latin American Spanish male voice screaming in outraged comedy with tight lip-sync: "¡NOOO! ¡Me hiciste HUEVO REVUELTO encima! ¡Esto parece desayuno triste, no carbonara!" Audio: explosive panicked scream from frame 0 + dry sticky pasta squelch foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` — Dúo Diagnóstico: Don Espagueti y Doña Yema en la Tabla
*Duración clip en Flow:* **`5 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S02]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium close-up on the clean oak and walnut cutting board from ANCHOR_01. On the left filling 45% of frame, Don Espagueti (CHARACTER_ANCHOR, clean dry uncooked golden pasta bundle) shrinks slightly looking nervous with hunched shoulders and guilty eyes. On the right filling 42% of frame, Doña Yema (CHARACTER_ANCHOR_2, plump glossy amber-orange egg yolk) stands fiercely with one hand on her hip and the other pointing a sharp scolding finger right at camera/Don Espagueti, furious sassy expression with raised arched eyebrow and wide expressive mouth. Warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, photorealistic, no text.
  ```

- **`[VID S02]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S02` aprobada · `End` = VACÍO):**
  ```text
  Camera: lively slight push-in toward Doña Yema and Don Espagueti standing on the wooden cutting board. Anchor lock: both characters keep their exact clean uncooked textures and positions on left and right. Action: Doña Yema wags her golden finger dramatically with fiery Italian-mom energy while scolding, and Don Espagueti nods rapidly with wide guilty eyes. Voice starts at 0.15s: expressive, sassy, fiery Latin American Spanish female voice (Doña Yema) with crisp lip-sync: "¡Claro! Me tiras con el fuego prendido y me vuelvo tortilla, ¡y esto NO lleva crema!" Audio: quiet warm kitchen room tone and subtle wooden counter tap, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S03` — Físico: El Sacrilegio de Partir la Pasta y el Mito del Aceite en el Agua
*Duración clip en Flow:* **`5 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S03]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, dynamic medium close-up beside the tall stainless-steel pot of vigorous rolling boiling salted water from ANCHOR_03 on the gas stove. Don Espagueti (CHARACTER_ANCHOR, dry uncooked golden pasta bundle) stands on the stove edge in 3/4 view shielding himself in comedic terror, both arms crossed defensively in front of his chest and eyes wide open with sweat drops. Approaching from the top-left are two human chef hands holding a dry handful of inanimate spaghetti strands (strictly NO faces on those strands) as if about to snap them in half, while a clear glass olive oil cruet waits far back pushed away by Don Espagueti's attitude. Warm kitchen steam rising from the boiling pot, 85mm f/2.0 lens, strictly 2 arms (4 fingers), 2 legs (3 toes), photorealistic, no text.
  ```

- **`[VID S03]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S03` aprobada · `End` = VACÍO):**
  ```text
  Camera: punchy slight handheld zoom-in toward Don Espagueti defending himself beside the steaming boiling pot. Anchor lock: Don Espagueti remains dry uncooked golden pasta, NO faces on the extra spaghetti in the human hands. Action: as the human hands begin to bend the dry spaghetti slightly to snap it, Don Espagueti gasps wildly, waves both arms frantically in a giant "NO!" gesture blocking the snap, and points fiercely toward the rolling salted boiling water. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, dramatic outraged warning: "¡Ni se te ocurra partirme en dos ni echar aceite al agua, solo buena sal!" Audio: loud vigorous boiling water bubble rumble and dramatic hand swoosh, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S04` — Food Porn VO #1 (`Jump-Cuts S04a/b/c`): Guanciale Crujiente y Pimienta Tostada
*Duración clip en Flow:* **`5 s`** | *Guion:* 15 palabras *(Voz en Off — se dividirá en 3 jump-cuts en `assemble.py`)*

- **📎 Paso 1 — `[IMG S04]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` — SIN personaje):**
  ```text
  Vertical 9:16, extreme commercial food photography macro shot inside the brushed stainless-steel skillet from ANCHOR_02 over a medium gas flame. Thick golden-cured diced guanciale (or thick-cut pancetta/bacon lardons, strictly inanimate food, NO faces, NO eyes, NO limbs) renders inside the dry skillet with ZERO added oil, surrounded by shimmering pools of rendered amber pork fat and tiny golden sizzling bubbles. A sleek dark wooden peppermill tilts from above ready to shower coarse freshly cracked black pepper onto the sizzling cubes. Warm sunlit kitchen lighting, 85mm f/2.8 macro lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S04]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S04` aprobada · `End` = VACÍO):**
  ```text
  Camera: kinetic high-impact culinary B-roll with 3 crisp visual beats inside the 5s clip for clean jump-cutting: (0.0-1.7s) macro close-up of diced guanciale cubes tumbling and browning into crispy golden edges in their own rendered fat; (1.7-3.3s) tight top-down macro of coarse black pepper showering down onto the shimmering rendered fat pool; (3.3-5.0s) vigorous pan swirl of crispy golden guanciale and fragrant toasted black pepper sizzling loudly. Strictly NO character faces anywhere. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Guanciale o tocineta en sartén sin aceite, que suelte su grasa y tueste pimienta negra." Audio: intense crispy pork fat sizzle ("TSSZZZZ"), rhythmic peppermill crunch ("CRACK-CRACK"), and sizzling pan shake, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S05` — Dúo/Acción: Doña Yema Batiéndose con Queso Pecorino y Pimienta
*Duración clip en Flow:* **`5 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S05]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium macro shot looking slightly down into a clean clear glass mixing bowl resting on the oak cutting board from ANCHOR_01. Inside the bowl, Doña Yema (CHARACTER_ANCHOR_2, plump vibrant amber-orange egg yolk, keeping her exact expressive eyes, eyelashes, and sassy confident grin) is nestled half-submerged in a snowy mountain of finely grated Pecorino Romano and Parmigiano cheese flecked with coarse black pepper, joyfully holding a stainless-steel whisk handle as if conducting an orchestra while golden creamy paste begins forming around her base. Warm sunlit kitchen background, 85mm f/2.0 lens, strictly 2 arms (4 fingers), NO faces on cheese or extra yolk, photorealistic, no text.
  ```

- **`[VID S05]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S05` aprobada · `End` = VACÍO):**
  ```text
  Camera: playful rhythmic macro push-in over the glass mixing bowl on the wooden board. Anchor lock: Doña Yema keeps her exact face and golden-amber glossy yolk look as the cheese blends into a thick creamy golden paste around her. Action: the whisk spins energetically while Doña Yema giggles and shimmies happily inside the golden cheese-and-pepper mixture, turning it velvety thick and rich. Voice starts at 0.15s: expressive, sassy, joyful Latin American Spanish female voice (Doña Yema) with crisp lip-sync: "Me bates con harto queso rallado y pimienta hasta formar esta pastica dorada espesa." Audio: crisp rhythmic metallic whisking against glass bowl ("WHISK-WHISK-WHISK") and creamy paste folding sound, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S06` — Físico: Don Espagueti Cocido (`Estado B`) + El Agua de Almidón Mágica
*Duración clip en Flow:* **`5 s`** | *Guion:* 12 palabras

- **📎 Paso 1 — `[IMG S06]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic medium close-up inside the wide stainless-steel skillet from ANCHOR_02 with crispy golden rendered guanciale pieces resting on one side in shimmering fat. In the center of the skillet, Don Espagueti (keeping the exact face, big glossy eyes, and coiled bundle silhouette from CHARACTER_ANCHOR, now transformed into State B: freshly boiled al dente pasta — slightly softer, glossy, pliable warm golden-yellow strands steaming gently) leans eagerly with wide amazed eyes and mouth in an excited "O" shape as a shiny stainless-steel ladle pours a glistening stream of cloudy starchy pasta cooking water right beside him into the pan. Strictly 2 arms (4 fingers), 2 legs (3 toes), NO faces on other pasta or meat pieces. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S06]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S06` aprobada · `End` = VACÍO):**
  ```text
  Camera: crisp energetic close-up framing Don Espagueti inside the skillet as the ladle pours cloudy starchy pasta water. Anchor lock: Don Espagueti stays glistening boiled al dente golden pasta (NO raw dry look, NO scrambled eggs). Action: as the hot starchy water splashes into the rendered fat creating instant fragrant steam and milky bubbles, Don Espagueti points excitedly at the bubbling starchy emulsion with wide triumphant eyes and animated hand gestures. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, excited revelation tone: "Ojo con esto: el secreto es el agua de cocción, puro almidón mágico." Audio: splash of hot starchy water hitting hot pan ("PSSSHHH-BUBBLE") and gentle steam hiss, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S07` — Dúo: ¡Sartén Fuera del Fuego! (`Transición Crítica L17`)
*Duración clip en Flow:* **`5 s`** | *Guion:* 12 palabras
> ⚠️ **Regla L17:** Desde aquí empezamos a encadenar `Frame S06` (Don Espagueti ya cocido al dente en sartén) + `CHARACTER_ANCHOR_2`.

- **📎 Paso 1 — `[IMG S07]` (Nano Banana Pro 9:16, adjuntar `Frame S06` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, intense comedic two-shot around the stainless-steel skillet from Frame S06, now clearly lifted slightly or resting off the gas burner with the stove flame COMPLETELY OFF (zero blue flame underneath). Inside the steaming skillet on the left, Don Espagueti (keeping strictly his glistening boiled al dente pasta body and face from Frame S06) gestures emphatically downward toward the extinguished burner. Perched eagerly on the right rim of the skillet wearing an excited battle-ready grin, Doña Yema (CHARACTER_ANCHOR_2, golden egg yolk) holds a small puddle of creamy pecorino paste ready to dive in safely now that the heat is off. Strictly 2 arms (4 fingers) and 2 legs (3 toes) per character, NO faces on background pasta. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S07` aprobada · `End` = VACÍO):**
  ```text
  Camera: snappy handheld push-in emphasizing the extinguished gas burner and the comedic teamwork between Doña Yema and Don Espagueti. Anchor lock: burner flame stays 100% OFF; Don Espagueti keeps his al dente boiled texture from Frame S06. Action: Doña Yema points dramatically down at the cold burner with fierce triumph while Don Espagueti nods vigorously giving two thumbs up. Voice starts at 0.15s: expressive, fierce, triumphant Latin American Spanish female voice (Doña Yema) with crisp lip-sync: "¡Sartén FUERA del fuego! Si apagas la llama ya, nadie se corta aquí." Audio: sharp stove knob click-off ("CLICK") and soft simmering warmth, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S08` — Food Porn VO #2 (`Jump-Cuts S08a/b`): Cascada de Yema + Swirl Emulsión Espejo
*Duración clip en Flow:* **`4 s`** | *Guion:* 12 palabras *(Voz en Off — se dividirá en 2 jump-cuts en `assemble.py`)*

- **📎 Paso 1 — `[IMG S08]` (Nano Banana Pro 9:16, adjuntar `Frame S07` — SIN personaje):**
  ```text
  Vertical 9:16, ultra high-detail commercial food photography macro shot inside the stainless-steel skillet off the heat from Frame S07 (strictly inanimate food, NO faces, NO eyes, NO arms, NO legs on pasta or sauce). Rich, velvety golden egg-yolk and Pecorino cream is pouring in a glossy ribbon over steaming al dente spaghetti strands dotted with crispy guanciale cubes and cracked black pepper, instantly emulsifying with starchy water into a luxurious, silky, mirror-gloss amber-yellow carbonara sauce clinging tightly to every strand (zero curds, zero lumps). Warm golden culinary lighting, 85mm f/2.8 macro lens, photorealistic, no text.
  ```

- **`[VID S08]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S08` aprobada · `End` = VACÍO):**
  ```text
  Camera: fast, mouth-watering culinary Food Porn B-roll with 2 crisp beats inside the 4s clip for jump-cutting: (0.0-2.0s) macro pour of the rich golden egg-pecorino cream cascading onto the steaming spaghetti; (2.0-4.0s) dynamic chef pan-toss and rapid wooden-spoon swirl whipping the pasta and sauce into an ultra-glossy, creamy, mirror-smooth golden carbonara emulsion with zero lumps. Strictly NO character faces. Voiceover starts at 0.15s (off-screen narrator): consistent energetic charismatic young adult Latin American Spanish male voice: "Vierte la mezcla y mueve rápido: calor residual más almidón igual a seda pura." Audio: rich creamy pour and rapid glossy pasta tossing/swishing foley ("SWISH-SLURP-TOSS"), NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S09` — Físico: Transformación Gloriosa (`Estado C`: Don Espagueti Terciopelo)
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras
> ⚠️ **Regla L17 CRÍTICA:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Adjuntar **`Frame S08` + `Frame S06`** (Don Espagueti ya cocido + salsa sedosa de `S08`).

- **📎 Paso 1 — `[IMG S09]` (Nano Banana Pro 9:16, adjuntar `Frame S08` + `Frame S06`):**
  ```text
  Vertical 9:16, glorious medium close-up inside the skillet from Frame S08. Don Espagueti (keeping the exact facial identity, huge glossy eyes with bright catchlights, thick eyebrows, and coiled pasta shape from Frame S06, now fully transformed into State C matching Frame S08: luxuriously coated head-to-toe in silky, mirror-gloss golden carbonara emulsion flecked with cracked black pepper and nestled beside crispy guanciale cubes, ZERO scrambled egg lumps) stands ecstatically flexing and admiring his gleaming creamy surface with pure bliss and sparkling eyes. Warm golden light catching the glossy sauce sheen, strictly 2 arms (4 fingers), 2 legs (3 toes), NO faces on surrounding strands. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S09]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S09` aprobada · `End` = VACÍO):**
  ```text
  Camera: smooth luxurious hero push-in admiring Don Espagueti coated in glistening golden carbonara sauce. Anchor lock: Don Espagueti keeps his glossy golden-yellow emulsified carbonara State C coating (never reverting to dry raw pasta or scrambled eggs). Action: Don Espagueti sweeps his hands proudly down his silky sauce-coated torso and beams ecstatically at the camera with raised eyebrows and a radiant grin. Voice starts at 0.15s: consistent energetic charismatic young adult Latin American Spanish male voice, pure awe and pride: "¡Mírame ese brillo, qué belleza! Ni una gota de crema y parezco terciopelo." Audio: rich soft creamy glaze shimmer and warm gentle kitchen ambience, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S10` — Clímax ASMR (`0.6 s` Silencio): Twirl en Tenedor y Lluvia de Pecorino
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras + `0.6 s` ASMR puro al inicio

- **📎 Paso 1 — `[IMG S10]` (Nano Banana Pro 9:16, adjuntar `Frame S08` + `ANCHOR_01` — SIN personaje):**
  ```text
  Vertical 9:16, ultra-appetizing fine-dining commercial macro food photography shot on the oak cutting board from ANCHOR_01. Inside a warm matte-cream ceramic pasta bowl sits an abundant, glistening serving of authentic spaghetti carbonara coated in the exact silky mirror-gloss amber-yellow sauce, crispy guanciale lardons, and coarse black pepper from Frame S08 (strictly inanimate pasta, NO face, NO eyes, NO limbs). A gleaming stainless-steel pasta fork twirls a generous luscious ribboned nest high in the center as thick creamy sauce drips slowly, with delicate wisps of steam and freshly grated Pecorino snow falling from above. Warm golden rim light, 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S10]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S10` aprobada · `End` = VACÍO):**
  ```text
  Camera: ultra-smooth slow-motion macro close-up tracking the stainless fork twirling the glossy carbonara ribbons upward as creamy sauce glistens and Pecorino snow rains delicately. Action: from 0.0s to 0.6s the fork twirls through the creamy carbonara producing rich, unmistakable creamy silk-pasta ASMR sound in COMPLETE vocal silence. At 0.6s the proud narrator voice enters smoothly. Voice starts at 0.6s: consistent energetic charismatic young adult Latin American Spanish male voice: "Escucha esa cremosidad... ¡sin crema de caja, pura física en tu sartén!" Audio: 0.0s to 0.6s pure intense creamy pasta twirl ASMR ("SHHLURP-CREAMY-TWIRL") with gentle cheese grate shimmer, then clear voice at 0.6s, NO background music, NO subtitles, NO text.
  ```

---

### `S11` — Estado C Triunfante (`3/4`) + Pregunta Polarizante de Debate
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras
> ⚠️ **Regla L17:** Adjuntar `Frame S10` + `Frame S09` (PROHIBIDO `CHARACTER_ANCHOR` crudo).

- **📎 Paso 1 — `[IMG S11]` (Nano Banana Pro 9:16, adjuntar `Frame S10` + `Frame S09`):**
  ```text
  Vertical 9:16, bright joyful medium close-up on the oak cutting board from Frame S10 beside the steaming ceramic bowl of silky carbonara with crispy guanciale (inanimate bowl of pasta, NO faces in bowl). Standing proudly in the foreground-right in 3/4 view facing camera (keeping 25% empty headroom above), Don Espagueti (strictly State C from Frame S09: silky mirror-gloss golden carbonara coating, black pepper specks, radiant catchlights in huge expressive eyes) leans slightly forward with one eyebrow raised mischievously and one finger pointing toward the viewer in a playful challenge. Warm golden morning light, 85mm f/2.0 lens, strictly 2 arms (4 fingers), 2 legs (3 toes), photorealistic, no text.
  ```

- **`[VID S11]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S11` aprobada · `End` = VACÍO):**
  ```text
  Camera: crisp punch-in toward Don Espagueti in 3/4 view next to the steaming bowl of silky carbonara. Anchor lock: Don Espagueti keeps his glossy State C emulsified carbonara coating from Frame S09 without reverting to dry pasta. Action: Don Espagueti gestures toward the bowl with one hand and raises a teasing eyebrow directly at camera while delivering the debate question. Voice starts at 0.15s: proud, witty, provocative Latin American Spanish male voice (Don Espagueti): "Ahora sí, dígame la verdad: ¿carbonara con crema de leche o pecado mortal?" Audio: warm quiet kitchen ambience and faint creamy steam shimmer, NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.
  ```

---

### `S12` — Twist Final (Arquetipo 3: Sabotaje Humano con Crema de Leche) + Corte en Bucle
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S12]` (Nano Banana Pro 9:16, adjuntar `Frame S11` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, dramatic comedic beauty shot on the oak cutting board from Frame S11 (preserve 25% empty headroom at top). Beside the finished bowl of glossy carbonara, Don Espagueti (State C silky carbonara from Frame S11) on the right and Doña Yema (CHARACTER_ANCHOR_2, golden yolk) on the left both snap their heads upward in extreme cartoon-like horror, jaws dropped wide open and hands clutching their cheeks in sheer betrayal. Entering ominously from the top-left corner is a human hand tilting a completely plain, unbranded white ceramic pitcher (strictly NO label, NO logo, NO text) with a thick white stream of heavy liquid dairy cream beginning to pour toward the carbonara bowl below. Warm kitchen lighting, 85mm f/2.0 lens, strictly 2 arms (4 fingers) per character, photorealistic, no text.
  ```

- **`[VID S12]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S12` aprobada · `End` = VACÍO):**
  ```text
  Camera: sudden dramatic handheld whip-tilt upward toward the plain white pitcher pouring heavy cream and back down to Don Espagueti and Doña Yema screaming in comedic horror. Anchor lock: pitcher is completely plain white ceramic with NO text or logos; Don Espagueti stays State C glossy carbonara. Action: the thick white heavy cream begins tipping over the edge of the pitcher as Don Espagueti and Doña Yema recoil backward waving their arms frantically and screaming at maximum volume until the final frame (ending abruptly mid-scream for seamless loop back into S01). Voice starts at 0.15s: panicked, betrayed, hilarious Latin American Spanish male voice (Don Espagueti) screaming: "¡Epa, quieto! ¿Qué es esa jarra blanca? ¡NO LE ECHES CREMA DE LECHE! ¡NOOO!" Audio: thick liquid glug ("GLUG-GLUG") and explosive final comedic scream with zero silence at the end, NO background music, NO subtitles, NO text.
  ```

---

## 5. Flujo de Ensamblaje (`personajes-cocina-3d`)

Una vez aprobadas `100 %` de las fotos (`5` anclas + `13` planos) y descargados los clips `S01..S12.mp4` en `projects/P022_pasta_carbonara_sedosa/assets_flow/`:

```bash
# 1. Respaldo en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P022_pasta_carbonara_sedosa

# 2. Etalonaje inteligente: pale_pop en S01-S07 (desastre huevo revuelto + crudo) y golden_pop desde S08 (emulsión dorada)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P022_pasta_carbonara_sedosa --preset inteligente --golden-from 8 --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P022_pasta_carbonara_sedosa

# 4. Ajustar SHOTS (incl. jump-cuts S04a/b/c y S08a/b) y CAPTIONS en assemble.py -> generar -> check -> render
python3 projects/P022_pasta_carbonara_sedosa/assemble.py
npx hyperframes check projects/P022_pasta_carbonara_sedosa
npx hyperframes render projects/P022_pasta_carbonara_sedosa --quality delivery --output projects/P022_pasta_carbonara_sedosa/renders/P022_pasta_carbonara_final.mp4

# 5. Auditar master final y extraer portadas limpias sin subtítulos (00:01.0 + clímax S10)
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P022_pasta_carbonara_sedosa/renders/P022_pasta_carbonara_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P022_pasta_carbonara_sedosa/renders/P022_pasta_carbonara_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/P022_pasta_carbonara_sedosa/renders/P022_pasta_carbonara_final.mp4 --at 00:XX.X
```
