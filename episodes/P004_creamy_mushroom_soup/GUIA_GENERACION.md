# Guía Maestra de Generación en Google Flow — Piloto P004: Sopa Cremosa de Champiñones con Crutones Crujientes al Tomillo

- **Fecha:** 2026-10-21
- **Formato:** Formato 1: Cocina POV Editorial ASMR (1080x1920 Full 9:16, 50mm f/2.0 a 4500K, foley envolvente a -10 dB, cero rostros).
- **Referencia Base:** Video de referencia `Creamy Mushroom Soup 🍲-recetas AMSR.mp4`.
- **Duración final:** **`20.00 segundos`** (`16 planos de video .mp4` · promedio `1.25 s/corte` · `1080x1920` a `30 fps`).
- **Proyecto HyperFrames:** `projects/P004_creamy_mushroom_soup/`

---

## 1. Reglas Canónicas y Flujo de Trabajo en Google Flow

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                       DIRECTIVAS INNEGOCIABLES DE FLOW                      │
├─────────────────────────────────────────────────────────────────────────────┤
│ 1. 100% VIDEO (.mp4): Cero imágenes fijas en el ensamblaje.                │
│ 2. ANCLAS MAESTRAS: Generar ANCHOR_01, ANCHOR_02 y ANCHOR_03 vacías primero. │
│ 3. REGLA L17 (STEP-ANCHOR CHAINING): En los pasos de emplatado final        │
│    (S14, S15, S16), adjuntar en [+] la imagen del plano anterior            │
│    para garantizar 100% de coherencia en el cuenco, crutones y tomillo.     │
│ 4. DURACIÓN DE VEO: Siempre generar 4 segundos en Image-to-Video.           │
│    HyperFrames recortará la inercia inicial (data-media-start).             │
└─────────────────────────────────────────────────────────────────────────────┘
```

### Protocolo de Trabajo en 2 Pasos por Plano:
1. **Paso A — Fotograma Inicial (`[IMG]`):**
   - Modo: `Create Image` → Modelo: `Nano Banana Pro` (o `Nano Banana 2.1`) → Formato: `Portrait (9:16)`.
   - Adjuntar en el botón **`[+]`** la referencia indicada (`ANCHOR_0X` o plano anterior por regla L17).
   - Pegar el prompt `[IMG]`.
2. **Paso B — Animación y Sonido Foley (`[VID]`):**
   - Seleccionar la imagen generada como **Start Frame**.
   - Modo: `Image to Video` → Modelo: `Veo 3.1 Fast` o `Veo 3.1 Quality` (según se indica).
   - Duración: `4s`.
   - Pegar el prompt `[VID]`.
3. **Descarga y Nombres de Archivo:**
   - Descarga los videos generados directamente en:
     `projects/P004_creamy_mushroom_soup/assets_flow/`
   - Nómbralos exactamente: **`S01.mp4`, `S02.mp4` ... hasta `S16.mp4`**.

---

## 2. Imágenes Ancla de Escenario (Generar primero en `Nano Banana Pro`)

Genera estas 3 imágenes vacías antes de crear ningún ingrediente y tenlas descargadas para adjuntarlas en el botón **`[+]`**:

### `ANCHOR_01`: Estación de Corte y Preparación (Tabla de Madera Rústica)
```text
Vertical 9:16, 45-degree high-angle POV shot of a warm rustic kitchen workstation. A thick teak wooden cutting board with a herringbone grain pattern resting on a matte countertop, ceramic spice jars with wooden lids and decorative Portuguese kitchen tiles softly blurred in the background. Soft natural morning daylight coming from a window on the left (4500K), subtle warm shadows, 50mm f/2.0 lens, shallow depth of field, photorealistic editorial food photography. Empty center of the board ready for food, no food, no hands, no people, no text.
```

### `ANCHOR_02`: Estación de Fuego (Cocotte de Hierro Esmaltado Rojo)
```text
Vertical 9:16, 45-degree high-angle close-up shot of a classic cherry red enameled cast-iron Dutch oven round casserole with light cream enamel interior, sitting on a sleek black glass induction cooktop. Decorative ceramic tile backsplash behind, warm natural side lighting from the left (4500K), realistic glossy reflections, shallow depth of field, 50mm f/2.0 lens, photorealistic, empty pot, no food, no hands, no text.
```

### `ANCHOR_03`: Estación de Emplatado (Cuenco Cerámico Artesanal)
```text
Vertical 9:16, 45-degree high-angle shot of a handcrafted matte sage-green and cream ceramic stoneware soup bowl resting on a dark herringbone wooden board. Soft warm side window light from the left (4500K), rustic kitchen tiles blurred in the background, 50mm f/2.0 lens, photorealistic editorial food photography, empty bowl, no food, no hands, no text.
```

---

## 3. Mapa Cronométrico Sincronizado (20.00 segundos)

| Clip | Tiempo en Short | Duración | Recorte (`media-start`) | Acción Clave | Foley Nativo Veo 3.1 |
|---|---|---|---|---|---|
| **`S01.mp4`** | `0.00 s – 1.40 s` | `1.40 s` | `0.35 s` | **Hook 1:** Hero reveal de sopa cremosa, crutones y tomillo | Murmullo cálido y vapor vivo |
| **`S02.mp4`** | `1.40 s – 2.80 s` | `1.40 s` | `0.30 s` | **Hook 2:** Cuchara sumergiéndose y rompiendo un crutón crujiente | `LOUD CRUNCH` y chapoteo denso |
| **`S03.mp4`** | `2.80 s – 4.00 s` | `1.20 s` | `0.30 s` | Corte de bloque grueso de mantequilla amarilla | Corte limpio y golpe en madera |
| **`S04.mp4`** | `4.00 s – 5.30 s` | `1.30 s` | `0.30 s` | Láminas finas de champiñones cremini cortadas a ritmo | Cortes firmes rítmicos en madera |
| **`S05.mp4`** | `5.30 s – 6.60 s` | `1.30 s` | `0.30 s` | Picado rápido de cebolla blanca y dientes de ajo | Picado rápido acelerado en madera |
| **`S06.mp4`** | `6.60 s – 7.90 s` | `1.30 s` | `0.35 s` | Bloque de mantequilla cayendo en olla de hierro roja | Chisporroteo de espuma dorada |
| **`S07.mp4`** | `7.90 s – 9.20 s` | `1.30 s` | `0.35 s` | Champiñones y cebolla cayendo a la olla caliente | Siseo fuerte al tocar mantequilla |
| **`S08.mp4`** | `9.20 s – 10.50 s` | `1.30 s` | `0.35 s` | Espátula salteando champiñones caramelizados | Salteo jugoso y borboteo tierno |
| **`S09.mp4`** | `10.50 s – 11.80 s` | `1.30 s` | `0.35 s` | Lluvia de harina espolvoreada para ligar el roux | Fricción suave ligando el roux |
| **`S10.mp4`** | `11.80 s – 13.10 s` | `1.30 s` | `0.35 s` | Vertido de caldo caliente hirviendo en la olla | Cascada de caldo y vapor aromático |
| **`S11.mp4`** | `13.10 s – 14.30 s` | `1.20 s` | `0.30 s` | Pinzas sumergen ramillete de tomillo y laurel | Sumergido de hierbas en caldo |
| **`S12.mp4`** | `14.30 s – 15.60 s` | `1.30 s` | `0.35 s` | Vertido en espiral de crema de leche espesa | Cascada cremosa y remolinos |
| **`S13.mp4`** | `15.60 s – 16.80 s` | `1.20 s` | `0.35 s` | Cucharón sirve la sopa cremosa en cuenco artesanal | Vertido aterciopelado en cuenco |
| **`S14.mp4`** | `16.80 s – 17.90 s` | `1.10 s` | `0.30 s` | Mano coloca pirámide de crutones dorados | Asentamiento crujiente en crema |
| **`S15.mp4`** | `17.90 s – 18.90 s` | `1.00 s` | `0.30 s` | Hojas de tomillo fresco y pimienta negra molida | Crujido aromático de molinillo |
| **`S16.mp4`** | `18.90 s – 20.00 s` | `1.10 s` | `0.35 s` | **Payoff:** Cucharada cremosa con crutón y vapor hacia cámara | Levantamiento denso con vapor vivo |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `S16`)

---

### BLOQUE 1 — Doble Hook Sensorial (`0.00 s – 2.80 s`)

#### Plano `S01` (`0.00 s – 1.40 s`) — Hero Reveal de la Sopa Cremosa
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_03` (Cuenco Cerámico Artesanal)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a steaming handcrafted sage-green and cream ceramic bowl filled with velvety rich creamy wild mushroom soup, crowned in the center with a mound of golden crispy butter-toasted croutons and scattered fresh green thyme leaves. Warm morning side window light from the left (4500K), delicate wisps of hot aromatic steam curling upwards, shallow depth of field, 50mm f/2.0 lens, photorealistic editorial food photography, no hands, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  Slow cinematic push-in toward the steaming mushroom soup as thick velvety curls of aromatic steam rise and golden toasted croutons glisten under warm morning window light. Crisp ASMR kitchen audio: faint bubbling warmth and quiet cozy room ambiance, no music, no voice, no glitches.
  ```

---

#### Plano `S02` (`1.40 s – 2.80 s`) — The Spoon Dip & Crouton Crunch
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_03` (Cuenco Cerámico Artesanal)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle macro close-up of a vintage silver soup spoon pressing firmly down onto a golden crispy crouton resting in the velvety creamy mushroom soup. The crouton has just cracked, sending toasted bread crumbs into the rich cream, warm side lighting (4500K), 50mm f/2.0 lens, photorealistic culinary photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The silver spoon crushes down decisively through the crispy toasted crouton, making a loud crunchy snap, and scoops deeply into the thick velvety soup, lifting a luscious spoonful coated in cream and tender mushroom slices. Crisp ASMR kitchen audio: loud ultra-crispy bread crust crunch followed by a rich velvety creamy liquid slosh, no music, no voice, no glitches.
  ```

---

### BLOQUE 2 — Preparación y Físicas de Corte (`2.80 s – 6.60 s`)

#### Plano `S03` (`2.80 s – 4.00 s`) — Corte de Bloque de Mantequilla
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` (Tabla de Madera Rústica)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a thick golden block of unsalted butter resting in its open wrapper on a teak cutting board. A stainless steel kitchen knife blade is poised 2 centimeters horizontally above the butter, ready to slice a generous square pat. Warm natural side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The knife blade slices cleanly down through the cold butter in one smooth glide, dropping a generous thick pat onto the board with a clean soft tap. Crisp ASMR kitchen audio: smooth clean butter slice and dull solid tap, no music, no voice, no glitches.
  ```

---

#### Plano `S04` (`4.00 s – 5.30 s`) — Corte Rápido de Champiñones Cremini
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` (Tabla de Madera Rústica)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of fresh whole brown cremini mushrooms on the teak herringbone cutting board, with one hand holding a mushroom in a chef claw grip and a sharp chef's knife blade poised 2 centimeters above, ready to slice. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The chef's knife executes rapid, rhythmic slicing cuts through the firm cremini mushrooms, producing clean paper-thin slices that tumble across the wooden board. Crisp ASMR kitchen audio: rhythmic sharp knife chops slicing firm fresh mushrooms against solid wood, no music, no voice, no glitches.
  ```

---

#### Plano `S05` (`5.30 s – 6.60 s`) — Picado de Cebolla y Dientes de Ajo
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` (Tabla de Madera Rústica)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a peeled yellow onion half and crushed garlic cloves on the wooden board. The knife blade is positioned 2 centimeters above the onion in a fine brunoise dice stance. Warm morning side light, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The knife rapidly dices the yellow onion and garlic into fine translucent cubes with brisk, crisp taps against the cutting board. Crisp ASMR kitchen audio: fast rhythmic sharp onion chopping taps against teak cutting board, no music, no voice, no glitches.
  ```

---

### BLOQUE 3 — Fuego, Sofreído y Roux (`6.60 s – 11.80 s`)

#### Plano `S06` (`6.60 s – 7.90 s`) — Mantequilla en Olla de Hierro Roja
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a thick square pat of yellow butter landing in the hot, cream-enameled interior of a cherry red Dutch oven on a black induction cooktop, the bottom edges already melting into bubbly golden foam. Warm metallic reflections, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The butter pat slides across the hot cream enamel, vigorously sizzling and foaming into rich golden bubbles that release aromatic nutty steam. Crisp ASMR kitchen audio: immediate punchy sizzling melted butter crackle and rich foaming pan sound, no music, no voice, no glitches.
  ```

---

#### Plano `S07` (`7.90 s – 9.20 s`) — Champiñones y Cebolla a la Olla
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a mound of freshly sliced cremini mushrooms and diced onions tumbling into the hot foaming butter inside the red enameled Dutch oven. Wisps of steam rising, warm side light, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The sliced mushrooms hit the bubbling butter with an energetic, loud sizzle, immediately wilting and releasing flavorful moisture with fragrant steam puffs. Crisp ASMR kitchen audio: loud explosive high-heat pan sizzle as fresh mushrooms contact hot foaming butter, no music, no voice, no glitches.
  ```

---

#### Plano `S08` (`9.20 s – 10.50 s`) — Salteo y Caramelizado Dorado
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a wooden spatula stirring caramelized, deeply browned glistening mushroom slices in the red Dutch oven, with rich golden pan juices bubbling at the base. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The wooden spatula stirs the deeply browned mushrooms in smooth circular sweeps, with flavorful golden juices bubbling vigorously and aromatic steam wafting upwards. Crisp ASMR kitchen audio: rich juicy simmering mushroom pan slosh and lively sizzling bubbles, no music, no voice, no glitches.
  ```

---

#### Plano `S09` (`10.50 s – 11.80 s`) — Lluvia de Harina para el Roux
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a spoon sprinkling a fine snowfall of white all-purpose flour over the glistening caramelized mushrooms in the red Dutch oven, the flour beginning to absorb the golden butter. Warm side light, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The flour dusts over the sizzling mushrooms as the wooden spoon stirs briskly, creating a thick golden-brown roux paste that clings to the mushroom slices. Crisp ASMR kitchen audio: soft flour snowfall scatter and gentle wooden spoon roux friction stir, no music, no voice, no glitches.
  ```

---

### BLOQUE 4 — Fusión de Caldo, Hierbas y Crema (`11.80 s – 15.60 s`)

#### Plano `S10` (`11.80 s – 13.10 s`) — Vertido de Caldo Caliente en Olla
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a clear glass pitcher tilted above the red Dutch oven, pouring a steaming golden stream of vegetable/chicken broth into the caramelized mushrooms, deglazing the bottom. Dense steam rising, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The hot golden broth cascades into the pot with a vigorous boiling hiss, dissolving the roux and mushroom fond into a velvety simmering brown soup base. Crisp ASMR kitchen audio: sharp pan deglazing hiss and rich heavy steaming liquid pour, no music, no voice, no glitches.
  ```

---

#### Plano `S11` (`13.10 s – 14.30 s`) — Ramas de Tomillo Fresco y Laurel
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of kitchen tweezers submerging fresh green thyme sprigs and two dried bay leaves into the gently simmering brown mushroom soup in the red Dutch oven. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The fresh thyme sprigs and bay leaves submerge tenderly into the bubbling broth, releasing fragrant aromatic oils into the simmering soup with soft bubbles. Crisp ASMR kitchen audio: gentle herb immersion in hot broth and quiet warm bubbling, no music, no voice, no glitches.
  ```

---

#### Plano `S12` (`14.30 s – 15.60 s`) — Vertido en Espiral de Crema de Leche
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_02` (Cocotte de Hierro Esmaltado Roja)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a small ceramic creamer tilted above the simmering pot, pouring a thick ribbon of heavy whipping cream in a spiral over the dark mushroom soup, creating swirling cream-colored marbling. Warm side light, 50mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  A thick velvety stream of heavy cream smoothly blends into the simmering soup, transforming the liquid into a luxurious, glossy café-au-lait colored creamy mushroom soup. Crisp ASMR kitchen audio: rich velvety heavy liquid pour meeting warm simmering soup with gentle creamy slosh, no music, no voice, no glitches.
  ```

---

### BLOQUE 5 — Emplatado, Crutones y Payoff Supremo (`15.60 s – 20.00 s`)
*(Aplicando con rigor la Regla L17: Step-Anchor Chaining)*

#### Plano `S13` (`15.60 s – 16.80 s`) — Cucharón Sirve Sopa en Cuenco
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_03` (Cuenco Cerámico Artesanal)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of a stainless steel soup ladle tilted above the handcrafted sage-green ceramic bowl, with a steaming stream of thick creamy mushroom soup filled with tender sliced mushrooms pouring smoothly into the bowl. Soft side window light (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The ladle smoothly pours the hot velvety mushroom soup into the ceramic bowl, filling it with creamy, steaming comfort as tender mushroom slices settle near the surface. Crisp ASMR kitchen audio: rich velvety soup pour into ceramic bowl and gentle warm steam rustle, no music, no voice, no glitches.
  ```

---

#### Plano `S14` (`16.80 s – 17.90 s`) — Pirámide de Crutones Crujientes
- **📎 ADJUNTAR EN `[+]`:** Imagen de `S13` (Regla L17: para mantener exactamente el mismo cuenco lleno de sopa humeante)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle close-up of fingers carefully placing a neat mound of golden-brown butter-toasted brioche croutons right in the center of the steaming creamy mushroom soup in the sage-green ceramic bowl. Warm side lighting (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The golden crispy croutons settle tenderly in the center of the creamy soup, floating proudly with a delicate toasted bread crunch sound as steam curls rise around them. Crisp ASMR kitchen audio: crispy toasted croutons gentle click settle on creamy soup and quiet cozy steam exhale, no music, no voice, no glitches.
  ```

---

#### Plano `S15` (`17.90 s – 18.90 s`) — Hojitas de Tomillo y Pimienta Negra
- **📎 ADJUNTAR EN `[+]`:** Imagen de `S14` (Regla L17: continuidad con los crutones recién colocados)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle macro close-up of fingers scattering fresh green thyme leaves over the golden croutons in the mushroom soup, alongside freshly cracked black pepper flecks showering from a wooden pepper mill. Warm side light (4500K), 50mm f/2.0 lens, photorealistic, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Fast, Image-to-Video, 4s)`:**
  ```text
  The fresh thyme leaves flutter down onto the golden croutons while the pepper mill twists with two sharp clicks, depositing fragrant black pepper grains across the cream surface. Crisp ASMR kitchen audio: two crisp sharp pepper mill clicks and delicate herbal scatter, no music, no voice, no glitches.
  ```

---

#### Plano `S16` (`18.90 s – 20.00 s`) — Payoff: Cucharada con Crutón y Vapor hacia Cámara
- **📎 ADJUNTAR EN `[+]`:** Imagen de `S15` (Regla L17: para conservar el mismo cuenco terminado de fondo)
- **`[IMG] Prompt (Nano Banana Pro, 9:16)`:**
  ```text
  Vertical 9:16, 45-degree high-angle macro close-up of a silver soup spoon lifting a generous, steaming spoonful of velvety creamy mushroom soup coated in rich cream, carrying tender mushroom slices and a golden crispy crouton directly above the bowl. Plumes of hot steam curling into warm morning sunlight (4500K), 50mm f/1.8 lens, shallow depth of field, photorealistic editorial food photography, no faces, no text.
  ```
- **`[VID] Prompt (Veo 3.1 Quality, Image-to-Video, 4s)`:**
  ```text
  The silver spoon smoothly elevates the steaming spoonful of creamy soup and crispy crouton toward the camera lens, showcasing glistening velvety textures while delicate curls of hot steam billow into the light. Crisp ASMR kitchen audio: lush creamy spoon lift and soft warm breath of rising steam, no music, no voice, no glitches.
  ```

---

## 5. Empaquetado SEO Bilingüe de Alto Impacto

### Título Optimizado (YouTube Shorts / Reels / TikTok):
> **Creamy Mushroom Soup with Crispy Herb Croutons 🍲🍄 #mushroomsoup #asmrcooking #soupseason #comfortfood #creamy**

---

### Descripción con Gramajes Exactos (Bilingüe ES / EN):

```text
SOPA CREMOSA DE CHAMPIÑONES CON CRUTONES CRUJIENTES AL TOMILLO (POV ASMR)
La reina del confort culinario: champiñones dorados en mantequilla, roux aterciopelado, crema densa y crutones ultra crujientes.

Ingredientes (2 Porciones):
- 400 g de Champiñones Cremini y blancos, cortados en láminas
- 40 g de Mantequilla sin sal
- 1 Cebolla blanca mediana, finamente picada
- 3 dientes de Ajo, picados
- 25 g de Harina de trigo
- 450 ml de Caldo de verduras o pollo caliente
- 150 ml de Crema de leche / Nata para cocinar (35% M.G.)
- 3 ramas de Tomillo fresco
- 2 hojas de Laurel seco
- 50 g de Crutones de pan brioche tostados en mantequilla
- Pimienta negra recién molida y sal marina en escamas

Paso a paso:
1. Derretir la mantequilla en una olla de hierro fundido hasta que esté espumosa y dorada.
2. Incorporar los champiñones y la cebolla; saltear 5 minutos hasta caramelizar y dorar.
3. Espolvorear la harina sobre los champiñones y remover 1 minuto para ligar el roux.
4. Verter el caldo caliente hirviendo sin dejar de remover para emulsionar la base.
5. Añadir las ramas de tomillo y el laurel; cocinar a fuego suave 8 minutos.
6. Verter la crema de leche y mezclar hasta obtener una textura aterciopelada color café con leche.
7. Servir en cuenco cerámico, coronar con la pirámide de crutones crujientes, tomillo fresco y pimienta negra. ¡Disfrutar de la cucharada humeante!

---

CREAMY ROASTED MUSHROOM SOUP WITH CRISPY CROUTONS (POV ASMR)
The ultimate cozy comfort in a bowl: butter-caramelized mushrooms, rich velvet broth, heavy cream, and crunchy herb croutons.

Ingredients (2 Servings):
- 400g Fresh Cremini and white button mushrooms, thinly sliced
- 40g Unsalted butter
- 1 Medium yellow onion, finely diced
- 3 cloves Garlic, minced
- 25g All-purpose flour
- 450ml Hot vegetable or chicken broth
- 150ml Heavy whipping cream (35% fat)
- 3 sprigs Fresh thyme
- 2 Dried bay leaves
- 50g Butter-toasted brioche croutons
- Freshly cracked black pepper & flaky sea salt
```

---

## 6. Checklist de Ensamblaje y Render Final

Una vez descargues los 16 clips en `projects/P004_creamy_mushroom_soup/assets_flow/`:

1. **Auditoría, Backup Inmutable y Nivelación de Audio a -10 dB:**
   ```bash
   python3 .agent/skills/cocina-audiovisual-flow/scripts/process_clips.py --project projects/P004_creamy_mushroom_soup
   ```
2. **Auto-Ensamblaje en HyperFrames:**
   ```bash
   python3 projects/P004_creamy_mushroom_soup/assemble.py
   ```
3. **Validación Estricta:**
   ```bash
   npx hyperframes check projects/P004_creamy_mushroom_soup
   ```
4. **Render Master de Entrega (1080x1920 a 30 fps):**
   ```bash
   npx hyperframes render projects/P004_creamy_mushroom_soup -o projects/P004_creamy_mushroom_soup/renders/P004_creamy_mushroom_soup_final.mp4
   ```
