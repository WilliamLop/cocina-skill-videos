# Guía Maestra de Generación en Google Flow — Episodio P005: El Burrito Multicarne de los Jim Bros (Un Show Más / Regular Show)

- **Fecha:** 2026-10-21
- **Combinación Matriz 2×2:** `2A`
  - **Formato Editorial:** Formato 2: Recreación de Caricaturas en Split-Screen (Dual-Screen 1080x612 arriba + 1080x1276 abajo con expansión a Pantalla Completa 1080x1920 en el segundo `22.50s`).
  - **Estilo de Fabricación:** Estilo A: 100% Video Continuo (.mp4 en Veo 3.1 con foley natural balanceado).
- **Episodio animado de origen:** *Un Show Más* (*Regular Show*), Temporada 4, Episodio 26: *"El mejor burrito del mundo"* (*"Limousine Lunchtime"* / *"Every Meat Burrito"*). Doblaje original latino con los Jim Bros anunciando las carnes extremas y Mordecai & Rigby comiendo hasta el remate cómico de Rigby (*"Sabe a pollo"*).
- **Duración final del Short:** **`29.20 segundos`** (`18 planos en video .mp4` · `1080x1920` a `30 fps`).
- **Clip animado superior:** `projects/P005_burrito_multicarne_regular_show/assets/cartoon_top.mp4` (`1080x612 px`, `30 fps`, audio limpio sin subtítulos, finaliza en `SPLIT_END = 22.50 s`).
- **Audio maestro continuo:** `projects/P005_burrito_multicarne_regular_show/assets/cartoon_audio.mp3` (48kHz estéreo, `0.00s a 29.20s` continuo).
- **Proyecto HyperFrames asociado:** `projects/P005_burrito_multicarne_regular_show/`

---

## 1. Reglas Canónicas y Protocolo de Continuidad (`ANCHOR` vs. `Regla L17`)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                REGLAS DE ORO CANÓNICAS DE GENERACIÓN EN FLOW                │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1. 100% VIDEO (.mp4): Cada plano se genera en Veo 3.1 a 4 segundos.        │
│    HyperFrames recortará automáticamente la inercia (data-media-start=0.30s)│
│                                                                             │
│ 2. PROTOCOLO DE CONTINUIDAD EN 2 NIVELES (ANCHOR vs. L17 S(N-1)):           │
│    - 🟢 INICIO DE ESTACIÓN: Adjuntar ANCHOR_01 o ANCHOR_02 SOLO cuando la   │
│      tabla o la sartén empiezan vacías y limpias.                           │
│    - 🔗 PLATO EN PROGRESO (Regla L17): Cuando el plato o la sartén YA       │
│      tienen ingredientes acumulados, NUNCA adjuntes el Anchor vacío.        │
│      Adjunta en [+] el fotograma del plano anterior S(N-1) para conservar   │
│      idéntica la comida en curso.                                           │
│                                                                             │
│ 3. ADN DEL MASTER HERO (Las 5 Carnes Reales):                               │
│    - Arrachera de res marinada en tiras selladas.                           │
│    - Tocino ahumado grueso (thick-cut bacon) crujiente en dados.            │
│    - Chorizo parrillero artesanal en rodajas doradas.                       │
│    - Chicharrón carnudo crujiente de cerdo en trozos rústicos.              │
│    - Pollo jugoso marinado al wok (justifica el punchline "Sabe a pollo").  │
│    Acompañados de frijoles negros, queso fundido, aguacate y salsa tatemada.│
│                                                                             │
│ 4. CLÍMAX FULLSCREEN EN 22.50s:                                             │
│    A los 22.50s, el video de la caricatura se oculta limpiamente y la       │
│    cocina pasa al 100% de la pantalla (1080x1920) para el corte de cuchillo,│
│    el cheese pull épico y el bocado final con el diálogo de Rigby.          │
│                                                                             │
│ 5. BALANCE DE FOLEY: Los planos split van a volumen 0.25 para respetar los  │
│    diálogos. El plano S16 (corte Fullscreen) sube a 0.90 con crujido épico. │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Flujo Operativo por Cada Plano (`S01` a `S18`):
1. **Paso A (`[IMG]`):**
   - Entra a **Google Flow** → `Create Image`.
   - Modelo: `Nano Banana Pro` (o `Nano Banana 2.1`) → Formato: `Portrait (9:16)`.
   - Haz clic en **`[+]`** y adjunta la referencia indicada en el encabezado (`🟢 ANCHOR_0X` o `🔗 Frame S(N-1)`).
   - Pega el prompt `[IMG]` correspondiente.
2. **Paso B (`[VID]`):**
   - Selecciona la imagen generada como **Start Frame**.
   - Haz clic en `Image to Video` → Modelo: `Veo 3.1 Quality` (o `Fast`).
   - Duración: `4s`.
   - Pega el prompt `[VID]` correspondiente.
3. **Descarga y Nomenclatura:**
   - Descarga cada clip de video y guárdalo en la carpeta:
     `projects/P005_burrito_multicarne_regular_show/assets_flow/`
   - Nómbralo exactamente: **`S01.mp4`, `S02.mp4`, `S03.mp4` ... hasta `S18.mp4`**.

---

## 2. Imágenes Ancla de Escenario (Generar primero en `Nano Banana Pro`)

Genera estas 2 imágenes ancla limpias antes de cocinar ningún alimento y guárdalas para adjuntarlas en el botón **`[+]`**:

### `ANCHOR_01`: Estación Principal de Ensamblaje y Corte (Tabla de Nogal Oscuro)
```text
Vertical 9:16, 45-degree high-angle POV shot of a warm rustic kitchen workstation. A thick dark end-grain walnut wooden cutting board resting on a matte warm-grey limestone countertop. Soft natural morning daylight coming from a window on the left (4500K), subtle warm shadows falling to the right, softly blurred warm-grey kitchen wall behind. 50mm f/2.0 lens, shallow depth of field, photorealistic editorial food photography. Empty center of the board ready for food, no food, no hands, no people, no text.
```

### `ANCHOR_02`: Estación de Fuego y Plancha (Sartén de Hierro Fundido Curado)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a heavy seasoned 28cm black cast-iron skillet sitting on a sleek commercial induction cooktop. Warm natural side lighting from the left (4500K), subtle metallic oil sheen, shallow depth of field, 50mm f/2.0 lens, photorealistic, empty pan ready for cooking, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico Sincronizado Segundo a Segundo (29.20 s)

| Plano | Tipo | Tiempo Short | Duración | Referencia en `[+]` | Audio Caricatura (ARRIBA) | Acción Cocina en Flow (ABAJO) | Foley Calibrado |
|---|---|---|---|---|---|---|---|
| **`S01.mp4`** | `split` | `0.00s – 1.80s` | `1.80s` | 🟢 `ANCHOR_01` | Jingle de guitarra rockera inicial | **Hook 1 (Hero Reveal):** Burrito gigante dorado a la mitad con vapor vivo | Mudo (mantiene jingle limpio) |
| **`S02.mp4`** | `split` | `1.80s – 3.80s` | `2.00s` | 🔗 `Frame S01` | Remate de guitarra del Jingle | **Hook 2 (Textura):** Espátula presiona la costra dorada (**CRUNCH**) | Crujido nítido a -10 dB |
| **`S03.mp4`** | `split` | `3.80s – 6.00s` | `2.20s` | 🟢 `ANCHOR_02` | Coro: *"¡Los Jim, los Burritos!"* | Mantequilla dorada deslizándose y espumando en sartén de hierro | Chisporroteo suave a -10 dB |
| **`S10.mp4`** | `split` | `6.00s – 8.80s` | `2.80s` | 🟢 `ANCHOR_01` | Jimbo: *"¡Somos los Jim Bros! Jimbo, Jimmy y Jim..."* | Manos extienden tortilla de trigo gigante caliente sobre la tabla | Mudo (diálogo limpio) |
| **`S11.mp4`** | `split` | `8.80s – 11.40s` | `2.60s` | 🔗 `Frame S10` | Jimbo: *"Presentando nuestro burrito multicarne..."* | Cama de frijoles negros y lluvia de quesos Monterey y Cheddar | Mudo (diálogo limpio) |
| **`S04.mp4`** | `split` | `11.40s – 12.00s` | `0.60s` | 🔗 `Frame S03` | Jim Bros gritan: **¡¡¡RES!!!** | Arrachera de res en tiras cae al hierro caliente siseando | Siseo de res a -10 dB |
| **`S05.mp4`** | `split` | `12.00s – 12.60s` | `0.60s` | 🔗 `Frame S04` | Jim Bros gritan: **¡¡¡TOCINO!!!** | Tiras gruesas de tocino ahumado caen chisporroteando | Burbujeo de tocino a -10 dB |
| **`S06.mp4`** | `split` | `12.60s – 13.20s` | `0.60s` | 🔗 `Frame S05` | Jim Bros gritan: **¡¡¡CUERVO!!!** | Rodajas gruesas de chorizo parrillero caramelizándose | Fritura de chorizo a -10 dB |
| **`S07.mp4`** | `split` | `13.20s – 13.80s` | `0.60s` | 🔗 `Frame S06` | Jim Bros gritan: **¡¡¡LAGARTO!!!** | Chicharrón carnudo crujiente de cerdo cae con golpe seco | Crujido de chicharrón a -10 dB |
| **`S08.mp4`** | `split` | `13.80s – 14.60s` | `0.80s` | 🔗 `Frame S07` | Jim Bros gritan: **¡¡¡BISONTE!!!** | Pinzas metálicas saltean con vigor las carnes caramelizadas | Salteado jugoso a -10 dB |
| **`S09.mp4`** | `split` | `14.60s – 15.60s` | `1.00s` | 🔗 `Frame S08` | Jim Bros: **¡¡¡CHACAL! ¡SILLÓN! ¡POLLO!!!** | Pechuga de pollo marinada al wok entrando para dorarse | Sellado de pollo a -10 dB |
| **`S12.mp4`** | `split` | `15.60s – 17.20s` | `1.60s` | 🔗 `Frame S11` | **¡¡¡CRUSTÁCEO, RATA TOPO Y CUALQUIER OTRA!!!** | Pinzas depositan montaña colosal de las 5 carnes sobre la tortilla | Mudo (voces cósmicas limpias) |
| **`S13.mp4`** | `split` | `17.20s – 19.40s` | `2.20s` | 🔗 `Frame S12` | Musculoso llega con la bolsa: *"¡Aquí los tengo!"* | Abanico de aguacate fresco + cascada de salsa taquera tatemada | Mudo (diálogo de Musculoso limpio) |
| **`S14.mp4`** | `split` | `19.40s – 21.30s` | `1.90s` | 🔗 `Frame S13` | Mordecai y Rigby: *"¡El mejor burrito de la vida!"* | Manos pliegan y enrollan el burrito en cilindro firme y compacto | Mudo (grito eufórico limpio) |
| **`S15.mp4`** | `split` | `21.30s – 22.80s` | `1.50s` | 🟢 `ANCHOR_02` | **Mordecai y Rigby dan el gran mordisco** | Espátula prensa el burrito en sartén sellando costra dorada | Tostado en mantequilla a -10 dB |
| **`S16.mp4`** | `split` | `22.80s – 25.00s` | `2.20s` | 🟢 `ANCHOR_01` | Masticado salvaje (*NOM NOM NOM*) | **Corte Clímax:** Cuchillo corta en diagonal con **cheese pull** | Crujido de corte potente a 0.85 |
| **`S17.mp4`** | `split` | `25.00s – 26.65s` | `1.65s` | 🔗 `Frame S16` | Personajes devoran y tragan con fruición | Macro paneo detallado por las 5 carnes humeantes y queso | Mudo (sonidos cartoon limpios) |
| **`S18.mp4`** | `split` | `26.65s – 29.20s` | `2.55s` | 🔗 `Frame S17` | Rigby se detiene y dice: **"Sabe a pollo."** | **Hero Payoff hacia cámara:** Hebra jugosa de pollo en primer plano | Mudo (remate de Rigby limpio) |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `S18`)

---

### BLOQUE 1 — Doble Hook Sensorial en Split-Screen (`0.00 s – 3.20 s`)

#### Plano `S01` (`0.00 s – 1.80 s`) — Hero Reveal del Burrito Multicarne Master Hero
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Oscuro Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a massive gourmet Master Hero Every-Meat Burrito cleanly cut in half on a thick dark end-grain walnut cutting board. The toasted flour tortilla has a golden-brown crispy blistered exterior with melted grilled cheese crust on the bottom. The cross-section reveals juicy thick-cut marinated flank steak strips, crispy bacon bits, artisan chorizo slices, crunchy golden pork chicharrón cracklings, and tender shredded spiced chicken, bound together with melted Monterey Jack and Cheddar cheese stretch, creamy refried black beans, fresh avocado, and glistening red charred salsa. Hot steam rising gently, warm morning side window light (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Cinematic slow push-in toward the cut steaming colossal burrito as delicate hot steam billows from the juicy layers of multi-meat and melting cheese, juices glistening under soft natural window light. Crisp ASMR kitchen foley: faint warm pan sizzle and cozy room ambiance, no music, no human voice, no glitches.
  ```

---

#### Plano `S02` (`1.80 s – 3.20 s`) — Textura Hook: Crujido de Costra Dorada (CRUNCH)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S01` *(Regla L17: Mantiene exactamente el mismo burrito de S01)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the exact same Master Hero Burrito on the dark walnut cutting board from the reference image intact, showing a polished stainless steel chef's spatula poised 2 centimeters above the crispy golden-brown blistered tortilla crust ready to press down. Warm side window light (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The metal spatula presses firmly down onto the crispy toasted golden tortilla crust, cracking the blistered exterior with an audible tactile crunch, warm steam puffing out. Crisp ASMR kitchen audio: loud crispy toasted tortilla crunch and metal spatula scrape, no music, no voice, no glitches.
  ```

---

### BLOQUE 2 — Cocción de las 5 Carnes al Fuego (`3.20 s – 13.50 s`)

#### Plano `S03` (`3.20 s – 5.00 s`) — Mantequilla Deslizándose en Sartén de Hierro
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Sartén de Hierro Fundido Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a seasoned black cast-iron skillet on an induction cooktop, with a thick square block of rich golden farmhouse butter sliding across the hot glistening surface, melting into foaming bubbling butter with tiny wisps of steam. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The golden butter block slides smoothly across the hot black skillet, melting rapidly and foaming into aromatic golden bubbles with light rising steam. Crisp ASMR kitchen audio: smooth butter sizzle and melting pan bubbles, no music, no voice, no glitches.
  ```

---

#### Plano `S04` (`5.00 s – 6.60 s`) — Carne 1: Arrachera de Res al Fuego Vivo (*¡RES!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S03` *(Regla L17: Sartén con mantequilla derretida)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the seasoned black cast-iron skillet with bubbling golden butter, as thick seasoned raw marinated flank steak strips (arrachera de res) hit the hot center, searing vigorously with glistening juices and hot steam rising. Warm side lighting (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The thick marinated beef flank strips sizzle intensely against the smoking hot cast iron, developing a dark caramelized sear as steam billows upwards. Crisp ASMR kitchen audio: immediate explosive high-heat beef sear and deep pan sizzle, no music, no voice, no glitches.
  ```

---

#### Plano `S05` (`6.60 s – 7.80 s`) — Carne 2: Tiras Gruesas de Tocino Ahumado (*¡TOCINO!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S04` *(Regla L17: Sartén con arrachera ya sellada)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the seared beef strips inside the black cast-iron skillet from the reference image intact, as a handful of thick-cut smoked pork bacon lardons and strips drop in, rendering golden fat and bubbling furiously alongside the beef. Warm lighting (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The thick bacon strips crackle and bubble furiously beside the searing beef strips, rendering rich golden fat with rapid bubbling. Crisp ASMR kitchen audio: snappy popping bacon sizzle and crackling fat, no music, no voice, no glitches.
  ```

---

#### Plano `S06` (`7.80 s – 9.20 s`) — Carne 3: Rodajas de Chorizo Parrillero (*¡CUERVO!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S05` *(Regla L17: Sartén con res y tocino dorados)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the seared beef and bubbling bacon in the black cast-iron skillet intact from the reference image, as thick vibrant reddish spiced artisan chorizo sausage slices drop in, releasing red paprika-infused oil and caramelizing around the edges. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The chorizo slices sizzle aggressively in the hot rendered fat, tinting the bubbles red with smoked paprika oil as aromatic steam swirls. Crisp ASMR kitchen audio: energetic sausage sizzle and bubbling spiced oil, no music, no voice, no glitches.
  ```

---

#### Plano `S07` (`9.20 s – 10.60 s`) — Carne 4: Chicharrón Crujiente de Cerdo (*¡LAGARTO!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S06` *(Regla L17: Sartén con res, tocino y chorizo)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the sizzling skillet with beef, bacon, and chorizo, as golden crispy rustic pork cracklings (chicharrón de cerdo carnudo) are scattered over the bubbling meat mixture, glistening with airy blistered crunch texture. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The crunchy golden pork cracklings tumble onto the bubbling meats, crackling and soaking up the savory pan juices with lively sizzle. Crisp ASMR kitchen audio: dry crispy crackle meeting hot bubbling fat, no music, no voice, no glitches.
  ```

---

#### Plano `S08` (`10.60 s – 12.00 s`) — Salteado Enérgico con Pinzas (*¡BISONTE!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S07` *(Regla L17: Sartén con las 4 carnes)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the 4 sizzling meats (steak, bacon, chorizo, chicharrón) in the black skillet intact from the reference image, with sleek stainless steel cooking tongs grasping and tossing the glistening meats in a vigorous high-heat stir. Dynamic motion blur on edges, rising steam, warm light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  Stainless steel tongs toss and turn the sizzling meats energetically in the skillet, blending the savory caramelized pan juices as steam plumes upwards. Crisp ASMR kitchen audio: metallic tong clacks and vigorous high-heat meat tossing sizzle, no music, no voice, no glitches.
  ```

---

#### Plano `S09` (`12.00 s – 13.50 s`) — Carne 5: Pollo Marinado al Wok (*¡CHACAL! ¡CARNE DE SILLÓN!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S08` *(Regla L17: Carnes caramelizadas al fuego)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the skillet filled with the caramelized meats, as tender golden marinated spiced chicken breast strips slide in, searing quickly to juicy perfection, completing the ultimate multi-meat blend. Warm lighting (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The tender spiced chicken strips sear rapidly among the caramelized meats, locking in juicy golden edges as thick aromatic steam billows. Crisp ASMR kitchen audio: fast wok-style chicken sear and rich simmering sizzle, no music, no voice, no glitches.
  ```

---

### BLOQUE 3 — Armado Colosal del Burrito en Tabla (`13.50 s – 22.50 s`)

#### Plano `S10` (`13.50 s – 15.00 s`) — Despliegue de Tortilla de Trigo Gigante
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Oscuro Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a massive 35cm warm artisan flour tortilla being smoothly unfolded and smoothed flat across the center of the dark end-grain walnut cutting board by gloved hands. Delicate faint steam on the soft pliable tortilla surface, warm morning window light (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  Hands smoothly spread the warm soft giant flour tortilla flat onto the dark cutting board, stretching it perfectly round with steam rising. Crisp ASMR kitchen audio: gentle soft tortilla slap on wood and warm room ambiance, no music, no voice, no glitches.
  ```

---

#### Plano `S11` (`15.00 s – 16.50 s`) — Cama de Frijoles y Lluvia de Quesos (*¡Y CUALQUIER OTRA!*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S10` *(Regla L17: Tortilla gigante en la tabla)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the giant flour tortilla on the dark walnut board intact from the reference image, showing a wide generous spread of glossy creamy refried black beans in the center, showered with a thick mound of freshly shredded yellow Cheddar and white Monterey Jack cheese. Warm light (4500K), 50mm f/2.0 lens, photorealistic, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  A metal spoon spreads creamy black beans in a smooth oval, followed by a generous rain of shredded cheeses showering softly on top. Crisp ASMR kitchen audio: creamy bean spreading sound and soft shredded cheese flutter, no music, no voice, no glitches.
  ```

---

#### Plano `S12` (`16.50 s – 18.00 s`) — Montaña Colosal de las 5 Carnes
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S11` *(Regla L17: Tortilla con frijoles y quesos)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the tortilla with black beans and shredded cheese from the reference image intact, as metal tongs pile a colossal steaming heap of the cooked 5 meats (steak strips, crisp bacon, chorizo rounds, crunchy chicharrón, and spiced chicken) directly onto the melting cheese bed. Glistening juices, rising steam, warm light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The tongs release a massive steaming mound of the sizzling 5-meat mixture onto the cheese bed, instantly melting the cheese beneath as savory juices seep into the beans. Crisp ASMR kitchen audio: heavy juicy meat pile landing on cheese with soft sizzle, no music, no voice, no glitches.
  ```

---

#### Plano `S13` (`18.00 s – 19.50 s`) — Aguacate Cremoso y Cascada de Salsa Tatemada
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S12` *(Regla L17: Tortilla con carnes humeantes)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up keeping the giant tortilla loaded with the 5 meats from the reference image intact, as fresh ripe Hass avocado slices are fanned across the top and a spoon drizzles a vibrant roasted red charred salsa tatemada with chopped fresh cilantro over the meats. Warm light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  A spoon smoothly drizzles thick charred roasted salsa over the avocado slices and steaming meats, coating the edges with glossy red texture. Crisp ASMR kitchen audio: velvety salsa spoon pour and juicy drip, no music, no voice, no glitches.
  ```

---

#### Plano `S14` (`19.50 s – 21.00 s`) — Enrollado Firme del Burrito Gigante
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S13` *(Regla L17: Todos los rellenos listos para enrollar)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of gloved chef hands tucking the sides of the giant filled tortilla inward and rolling it forward tightly into a dense, colossal cylindrical burrito on the dark walnut cutting board. The seams are clean and firm, warm light (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  Hands tuck the sides in and tightly roll the massive loaded burrito forward with firm chef technique, creating a taut solid burrito cylinder. Crisp ASMR kitchen audio: firm dough folding, tight rolling friction on cutting board, no music, no voice, no glitches.
  ```

---

#### Plano `S15` (`21.00 s – 22.50 s`) — Sellado de Costra Dorada en Plancha
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_02` (Sartén con Mantequilla)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up inside the hot black skillet with melting butter and a thin layer of shredded cheese, as the giant rolled burrito is placed seam-down, with a stainless steel spatula pressing down on top to sear a golden-brown crispy grilled cheese crust. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The metal spatula presses firmly on the searing burrito as the cheese underneath caramelizes into a deep golden-brown crispy crust with vigorous butter sizzle. Crisp ASMR kitchen audio: intense crispy griddle sizzle and cheese searing crunch, no music, no voice, no glitches.
  ```

---

### BLOQUE 4 — Clímax a Pantalla Completa (1080x1920) y Punchline (`22.50 s – 29.20 s`)

> [!IMPORTANT]
> **EXPANSIÓN A PANTALLA COMPLETA:** A partir del segundo **`22.50s`**, la caricatura superior finaliza y la cocina ocupa el **100% de la pantalla** (`1080x1920`). Los planos `S16`, `S17` y `S18` son el clímax visual y gastronómico donde el audio de Rigby remata la escena.

---

#### Plano `S16` (`22.50 s – 25.00 s`) — PANTALLA COMPLETA: Corte Diagonal con Cuchillo y Cheese Pull Épico
- **📎 ADJUNTAR EN `[+]`:** 🟢 `ANCHOR_01` (Tabla de Nogal Oscuro Vacía)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle dramatic close-up of the fully toasted, colossal golden-crusted burrito resting on the dark walnut cutting board. A sharp Japanese chef's santoku knife is slicing straight down through the center at a 45-degree diagonal angle, parting the crispy blistered crust and revealing the juicy steaming interior with melted cheese starting to stretch. Warm side window lighting (4500K), shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The sharp knife slices cleanly down through the toasted crunchy burrito crust in one smooth diagonal stroke, then the two halves pull apart slightly, revealing an elastic gooey cheese stretch between the halves and a thick billow of hot culinary steam. Crisp ASMR kitchen audio: loud ultra-crispy crust knife crunch, board thud, and gooey cheese stretch, no music, no voice, no glitches.
  ```

---

#### Plano `S17` (`25.00 s – 27.20 s`) — PANTALLA COMPLETA: Macro Paneo de las 5 Carnes y Vapor Vivo
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S16` *(Regla L17: Burrito abierto en diagonal en la tabla)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, extreme macro 45-degree close-up keeping the cut open burrito halves from the reference image intact, zooming into the rich cross-section showing clearly the individual layers: glistening seared steak strips, red chorizo rounds, crispy bacon pieces, golden airy chicharrón, tender shredded chicken, wrapped in black beans, melted stretchy cheese, and glossy salsa. Billows of hot white steam rising, warm side light (4500K), 50mm f/1.8 lens, photorealistic editorial food photography, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Slow macro cinematic glide across the cut cross-section of the multi-meat burrito, revealing glistening meat juices, stretchy melted cheese strands, and continuous delicate hot steam swirling gently. Crisp ASMR kitchen audio: gentle warm steam hiss and soft juicy room ambiance, no music, no voice, no glitches.
  ```

---

#### Plano `S18` (`27.20 s – 29.20 s`) — PANTALLA COMPLETA: Hero Payoff hacia Cámara (*"Sabe a pollo"*)
- **📎 ADJUNTAR EN `[+]`:** 🔗 `Fotograma de S17` *(Regla L17: Mitad del burrito cortado)*
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree eye-level close-up of one half of the cut Master Hero Every-Meat Burrito held up tilted slightly toward the camera on the dark walnut table. A prominent tender strand of juicy golden shredded chicken is lifted slightly from the center of the meat layers, catching warm golden light. Hot steam rising, melted cheese dripping over the crispy blistered crust, 50mm f/2.0 lens, shallow depth of field, photorealistic food photography, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The cut burrito half tilts gently toward the camera lens as a single juicy shredded chicken strand glistens under the warm light and delicate steam rises into the air, holding a mouthwatering still hero pose. Crisp ASMR kitchen audio: subtle juicy texture and cozy room tone, perfectly ending as the dialogue delivers the punchline, no music, no voice, no glitches.
  ```

---

## 5. Próximos Pasos tras la Descarga de los Clips

Una vez descargues los 18 archivos (`S01.mp4` a `S18.mp4`) dentro de `projects/P005_burrito_multicarne_regular_show/assets_flow/`:

1. **Nivelación y Normalización de Audio Foley a -10 dB:**
   ```bash
   python3 scripts/process_clips.py --project projects/P005_burrito_multicarne_regular_show
   ```
2. **Ensamblaje y Validación en HyperFrames:**
   ```bash
   python3 projects/P005_burrito_multicarne_regular_show/assemble.py
   npx hyperframes check projects/P005_burrito_multicarne_regular_show
   ```
3. **Renderizado Master en Calidad de Entrega (1080x1920 a 30fps):**
   ```bash
   npx hyperframes render projects/P005_burrito_multicarne_regular_show --quality delivery --output projects/P005_burrito_multicarne_regular_show/renders/P005_burrito_multicarne_final.mp4
   ```
4. **Publicación y Packaging:**
   Consulta `FICHA_PUBLICACION.md` para copiar los títulos A/B/C, la descripción bilingüe en gramos y el comentario fijado para YouTube Shorts, Instagram Reels y TikTok.
