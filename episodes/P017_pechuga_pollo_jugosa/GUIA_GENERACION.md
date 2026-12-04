# Guía Maestra de Generación en Google Flow — Episodio `P017`: Pechuga de Pollo que NUNCA se Seca 🍗💦

- **Fecha:** 2026-11-11
- **Formato:** **Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–5 s** con `Frames`, probados primero en borrador `720p` -> edición conversacional si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P017_pechuga_pollo_jugosa/`
- **Duración final objetivo:** **`41.60 segundos`** (`12` planos · `1080×1920` a `30 fps`)

---

## 1. Estrategia Anti-Regresión y Reglas Validadas en `P016`

1. **Un solo cuerpo protagonista (3 estados de textura):** Una **pechuga de pollo gruesa sin hueso ni piel (`chunky plump chicken breast fillet`)** con el mismo rostro 3D estilo Pixar:
   - **Estado A (`S01`):** Sobrecocida, blanca opaca, agrietada y fibrosa como **suela de zapato / cartón seco**.
   - **Estado B (`S02–S07`):** Pechuga cruda rosada fresca, firme y jugosa.
   - **Estado C (`S08–S12`):** Sellada con **costra dorada-ámbar caramelizada (Maillard)** y brillo cálido de mantequilla.
2. **Candado Crítico de Estado (`L17` aprendido en `P016`):**
   - `S02–S06` usan **`CHARACTER_ANCHOR`** (Estado B crudo).
   - `S07` usa **`CHARACTER_ANCHOR` + `Frame S06`** (misma sartén de hierro).
   - **DESDE `S09` EN ADELANTE (`S09–S12`), PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** adjunta siempre **`Frame S08` / `S09` / `S10` / `S11`** para mantener el color dorado sellado y evitar que regrese a crudo pálido.
   - **Etalonaje calibrado:** Compatible nativamente con `python3 scripts/color_grade.py --project projects/P017_pechuga_pollo_jugosa --preset inteligente` (`pale_pop` en `S01–S07` y `golden_pop` automático desde `S08`).
3. **Flujo óptimo de producción (Storyboard 100 % aprobado antes de animar):**
   - **Paso 1:** Genera las 4 anclas base + las 13 fotos (`S01`–`S12` + `S01_END`) en **Nano Banana Pro (`9:16`)**. Revísalas antes de pasar a video (`2` brazos, `2` piernas, `4` dedos, escala `50–65%`, cero caras en el pollo secundario).
   - **Paso 2:** Anima en **Gemini Omni 1.2 Flash (`Video · Frames · 9:16 · 720p`)**:
     - **`S01`** usa el truco invertido **`Start = S01_END` · `End = S01` (`5 s`)** para arrancar gritando con la boca abierta desde el frame `0` sin perder tiempo en silencio muerto.
     - **`S02–S12`** usan **solo `Start = SXX aprobada`** (`End` vacío), de `4 s` (`5 s` únicamente en `S10` para dar espacio al ASMR del jugo + frase).
     - En **`S10`**, el personaje mira en **3/4 hacia cámara** (nunca perfil estricto de `90°`) para lograr lip-sync impecable.
   - **Audio limpio:** Pide siempre `no background music, dry close voice + crisp kitchen foley only`.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Pechuga de Pollo" (Estado B Base — Cruda Rosada Gordita)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit kitchen counter background, character filling 65% of the vertical frame height. A single thick plump boneless skinless anthropomorphic raw chicken breast fillet (substantial chunky tapered oval fillet shape, fresh pale blush-pink raw poultry texture with subtle natural moist sheen, NOT breaded, NOT cooked), Pixar-style 3D photorealistic rendering. Huge expressive glossy hazel-brown eyes with bright circular catchlights, thick expressive dark brown eyebrows, large lively mouth with neat white upper teeth and pink tongue, short chicken-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to the camera, warm natural morning side light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Nogal Lisa (Sin Texto)
```text
Vertical 9:16, tight medium close-up of a sunlit rustic kitchen workstation. A thick, completely plain smooth dark walnut wooden cutting board (no engraved text, no logos) resting on a warm wooden counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred green potted herbs and warm beige-brown tiled backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Fuego — Sartén de Hierro Negro sobre Flama Azul
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para garantizar exactamente la misma ventana soleada y azulejos detrás de la estufa)*
```text
Vertical 9:16, tight medium close-up shot of a heavy seasoned matte black cast-iron skillet resting over a stainless steel gas burner with a subtle electric-blue gas flame ring underneath. Keep the exact same sunlit warm wooden kitchen background, window light from back-left, blurred potted green herbs, and warm beige-brown tiled backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty dry pan, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Prueba — Primer Plano de Plato Blanco (Callback `S01` = `S10`)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(misma iluminación y fondo desenfocado)*
```text
Vertical 9:16, tight close-up eye-level shot focused closely on the top edge of a matte warm-white ceramic plate resting on a warm rustic wooden table (camera close enough that the plate edge fills only the bottom third, leaving large blurred golden sunlit kitchen background from ANCHOR_01 above). Soft golden morning window light from the left, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, empty plate, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`41.60 s` totales)

| Plano | Tiempo final | Duración | Transición entrada | Adjuntar en `[+]` (`[IMG]`) | Estado Personaje | Guion literal (Voz masculina latina ágil) |
|---|---:|---:|---|---|---|---|
| **`S01`** | `0.00 – 4.00 s` | `4.00 s` | Inicio directo | `CHARACTER_ANCHOR` + `ANCHOR_03` *(y luego `S01` -> `S01_END`)* | Estado A (seca suela) | *"¡AAAH! ¡AGUA! ¡PAREZCO SUELA DE ZAPATO! ¿POR QUÉ ME MATAS ASÍ?!"* |
| **`S02`** | `4.00 – 7.30 s` | `3.30 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo rosado) | *"¿Quieres jugo? Primero emparéjame, o mi punta muere seca."* |
| **`S03`** | `7.30 – 10.90 s` | `3.60 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo) | *"Quince minutos en agua fría con sal y guardo jugo adentro."* |
| **`S04`** | `10.90 – 14.10 s` | `3.20 s` | Corte seco + Zoom `1.12x` | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (toalla) | *"¡Sécame bien! Si entro mojada, me hiervo gris sin sabor."* |
| **`S05`** | `14.10 – 17.50 s` | `3.40 s` | Corte seco | `CHARACTER_ANCHOR` + `ANCHOR_01` | Estado B (crudo) | *"Sal, pimienta, ajo y paprika. ¡Nada de pollo triste de hospital!"* |
| **`S06`** | `17.50 – 21.10 s` | `3.60 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_02` | Estado B (crudo) | *"¡QUIETOOO! ¡No me muevas! Cuando me suelte sola, ya sellé."* |
| **`S07`** | `21.10 – 24.50 s` | `3.40 s` | Corte seco (Macro POV) | `CHARACTER_ANCHOR` + `Frame S06` | Estado B (crudo) | *"¿Ves esa costra? Ahí quedan atrapados todos mis jugos."* |
| **`S08`** | `24.50 – 28.20 s` | `3.70 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `ANCHOR_02` | **Estado C (dorada)** | *"¡Ahora sí, mantequilla, ajo y tomillo! Báñame que ya voy saliendo."* |
| **`S09`** | `28.20 – 31.60 s` | `3.40 s` | Dip-to-Black `0.14 s` | **`Frame S08` (dorada)** + `ANCHOR_01` | Estado C (dorada) | *"¡Frena ese cuchillo! Cinco minutos de reposo o pierdo todo el jugo."* |
| **`S10`** | `31.60 – 35.40 s` | `3.80 s` | Dip-to-Black `0.14 s` | **`Frame S08/S09` (dorada)** + **`Frame S01`** | Estado C (3/4 frente) | *(ASMR jugo)* *"¿Viste ese río? ¡Ni el desierto me vuelve a secar!"* |
| **`S11`** | `35.40 – 38.60 s` | `3.20 s` | Corte seco + Zoom `1.08x` | **`Frame S10`** | Estado C (orgullosa) | *"Ahora dime sin pelear: ¿el pollo se lava antes de cocinarlo, sí o no?"* |
| **`S12`** | `38.60 – 41.60 s` | `3.00 s` | Corte seco (Loop a `S01`) | **`Frame S11`** | Estado C -> aplastada | *"¡NOOO, no me aplastes que me sec—!"* |

---

## 4. Prompts Exactos Plano por Plano (`Nano Banana Pro` -> `Omni 1.2 Flash`)

> **Instrucción operativa:**
> 1. Primero genera **todas las imágenes** en `Nano Banana Pro (9:16)` adjuntando en **`[+]`** exactamente los archivos indicados y copiando **`[IMG]`**.
> 2. Una vez aprobadas todas las imágenes, abre **Gemini Omni 1.2 Flash (`Video · Frames · 9:16 · 720p`)**:
>    - **`S01`:** Pon `Start = S01_END` y `End = S01` (`5 s`).
>    - **`S02–S12`:** Pon **solo `Start = SXX aprobada`** (`End` vacío), `4 s` (`5 s` en `S10`).
>    - Corrige conversacionalmente si cambia la voz o falla un dedo/utensilio, haz **upscale a `1080p`** y guarda como `S01.mp4` ... `S12.mp4` en `projects/P017_pechuga_pollo_jugosa/assets_flow/`.

---

### `S01` (`0.00 – 4.00 s`) — HOOK EXPLOSIVO: Suela de Zapato + Grito + Zoom-Out
- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro, 9:16, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, tight hero close-up portrait (85mm f/1.8 lens, shallow creamy bokeh), keeping the warm sunlit kitchen lighting and white ceramic plate edge softly blurred in the bottom third from ANCHOR_03. Filling 60% of the center frame, stainless steel tongs entering horizontally from the right grip ONLY the bottom tapered feet-end of ONE oversized chunky anthropomorphic overcooked chicken breast character keeping the exact huge eyes and eyebrows from CHARACTER_ANCHOR—now completely bone-dry, chalky matte pale-white, parched, stiff, and fibrous with dry surface cracks like dry shoe leather/cardboard, slightly bent stiffly sideways to the left over the plate with wide panicked dry-eyed horror, parched shouting expression, 2 short dry chicken arms waving weakly near its shoulders, and 2 short legs hanging on the right (strictly 2 arms, 2 legs, NO extra limbs). Two plain dry pale overcooked inanimate chicken strips lie blurred on the plate below (strictly NO faces, NO eyes, NO arms on background chicken). Photorealistic, no text.
  ```
- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro, 9:16, adjuntar **`S01` aprobada**):**
  ```text
  Keep the exact same bone-dry chalky pale-white overcooked fibrous chicken breast character gripped at the lower waist/hips from the right by horizontal stainless steel tongs, same sunlit kitchen and white plate from S01. Move the camera noticeably closer into an intense tight hero close-up focused on the character's parched screaming face (tongs lifted slightly higher above the plate), with the character screaming wildly in dry panic: mouth wide open even wider in a loud hoarse shout, panicked raised eyebrows, 2 little arms waving outward in distress, STILL bone-dry matte fibrous shoe-leather texture (strictly 2 arms, 2 legs below the tongs, plain faceless dry chicken on the plate below). Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on the character's screaming wide-open parched face and zooming out smoothly while shaking slightly from 0.0s to 0.8s to reveal the stainless steel tongs and white plate below. Anchor lock: the bone-dry chalky pale-white overcooked chicken breast character MUST keep its stiff dry matte shoe-leather texture and sideways grip in the tongs without turning juicy or standing upright on the plate. Action: IMMEDIATELY at 0.0s the dry chicken character starts screaming mid-shout with both little arms waving frantically while the tongs jerk and shake it slightly above the plate and its two legs kick weakly. Voice starts IMMEDIATELY at 0.0s at full explosive volume: high-energy raspy hoarse panicked young adult Latin American Spanish male voice screaming loudly in comedic agony with tight lip-sync: "¡AAAH! ¡AGUA! ¡PAREZCO SUELA DE ZAPATO! ¿POR QUÉ ME MATAS ASÍ?!" Audio: loud explosive panicked hoarse scream from frame 0 + crisp metallic tong shake + dry stiff leathery rattle, NO silence at start, NO background music, NO subtitles, NO text. STRICTLY DO NOT drop onto the plate, DO NOT add extra limbs or legs, NO faces on plate chicken.
  ```

---

### `S02` (`4.00 – 7.30 s`) — Emparejar el Grosor (Regla `L06`: Mazo Elevado `2 cm`)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the plain dark walnut cutting board from ANCHOR_01 (no engraved text). Filling 50-55% of the vertical frame in the right foreground, the plump fresh pale blush-pink raw chicken breast character from CHARACTER_ANCHOR stands upright close to camera with determined furrowed eyebrows, pointing toward the center-left where a faceless human hand holds a clean wooden meat mallet poised 2cm in the air directly above a whole raw pink boneless chicken breast covered by clear plastic wrap (plain inanimate chicken breast with NO faces, NO eyes, NO limbs, clearly thicker on one side than the tapered tip). Warm morning side window light (4500K), 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S02` aprobada · `End` vacío):**
  ```text
  Camera: subtle lively handheld kitchen breathing with a smooth progressive push-in toward the pounding area and character's determined face. Anchor lock: the plump raw pink chicken breast character stays standing firmly on the right side of the walnut board, ONLY tilting its upper torso slightly and wagging its pointing index finger toward the wrapped breast while keeping its other hand resting on its hip. Action: on the left side of the board, the faceless human hand gently brings the wooden mallet down twice in clean rhythmic taps onto the thick end of the wrapped raw chicken breast to flatten it evenly. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice (clear confident chef tone, NO rasp), tight lip-sync speaking: "¿Quieres jugo? Primero emparéjame, o mi punta muere seca." Audio: crisp rhythmic dull thuds of mallet on wooden cutting board and dry kitchen room tone only. STRICTLY DO NOT smash or tear the chicken violently, DO NOT move the character off the board, NO extra fingers or limbs, NO faces on wrapped chicken, NO text on board, NO music, NO subtitles.
  ```

---

### `S03` (`7.30 – 10.90 s`) — Salmuera Express (`15 min` Agua Fría + Sal)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut counter from ANCHOR_01. In the right foreground filling 50% of frame height, the plump raw pink chicken breast character leans eagerly beside a clear glass bowl filled with crystal-clear cold water and one submerged plain inanimate raw pink chicken breast (NO faces on the submerged breast), while a faceless human hand above the bowl tilts a small plain unlabelled glass ramekin pouring a stream of coarse white salt crystals mid-air onto the water surface. Excited wide eyes, warm window light, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S03` aprobada · `End` vacío):**
  ```text
  Camera: subtle handheld camera tilting slightly from the pouring salt stream toward the character's excited face with a gentle push-in. Anchor lock: the clear glass bowl, submerged plain chicken breast, and walnut counter stay steady in their positions. Action: the human hand tilts the small glass dish slightly to pour a glistening cascade of white salt crystals splashing softly into the cold water creating delicate ripples while the raw pink chicken character perched beside the bowl nods enthusiastically and points happily toward the water. Voice starts at 0.15s: same consistent energetic young adult Latin American Spanish male voice, enthusiastic teaching tone, tight lip-sync speaking: "Quince minutos en agua fría con sal y guardo jugo adentro." Audio: crisp gentle salt pour and soft cold water ripple foley only. STRICTLY DO NOT drop the character into the bowl, DO NOT add extra limbs, NO faces on submerged chicken, NO text or labels on bowls, NO music, NO subtitles.
  ```

---

### `S04` (`10.90 – 14.10 s`) — El Secado Mortal (Toalla de Papel)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut cutting board and kitchen background from ANCHOR_01 (no glass bowl, no mallet). Standing large in the left foreground filling 55% of frame height, the plump raw pink chicken breast character wears a tiny white cotton towel draped loosely over its shoulders like after a shower, hands on hips glaring sarcastically right into the camera lens. Behind/right on the walnut board, faceless human hands press folded white paper towels firmly onto a plain inanimate wet raw pink chicken breast (NO faces, NO eyes, NO arms on the board chicken). 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S04` aprobada · `End` vacío):**
  ```text
  Camera: slow confident dramatic push-in gliding closer toward the sarcastic glaring chicken character's face for comedic emphasis. Anchor lock: the tiny white towel stays draped over the character's shoulders, both feet stay planted firmly on the walnut board, and left hand rests on hip. Action: the raw pink chicken character leans slightly toward camera raising one sarcastic eyebrow and gesturing briefly with its right index finger while glaring cheekily; behind it, the human hands press and pat white paper towels twice firmly onto the wet chicken breast to blot surface moisture. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, sharp sarcastic cheeky tone, tight lip-sync speaking: "¡Sécame bien! Si entro mojada, me hiervo gris sin sabor." Audio: crisp soft paper towel patting and subtle cloth rustle only. STRICTLY DO NOT remove shoulder towel, DO NOT duplicate hands/fingers, NO faces on background chicken, NO music, NO text, NO subtitles.
  ```

---

### `S05` (`14.10 – 17.50 s`) — Sazonado Real (Paprika, Ajo y Pimienta)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the plain dark walnut cutting board from ANCHOR_01. On the center-left rests a patted-dry plain inanimate raw pink chicken breast (NO faces) while faceless human fingers positioned just above pinch and sprinkle vibrant smoked red paprika, cracked black pepper, and garlic powder catching warm sunlight as colorful dust falls mid-air onto the meat. Filling 52% of frame height in the right foreground, our plump raw pink chicken breast character smiles cheekily directing toward the spices with one 4-finger hand while resting the other hand on its hip. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S05` aprobada · `End` vacío):**
  ```text
  Camera: lively smooth handheld push-in tracking slightly from the falling spice shower toward the character's cheeky smiling face. Anchor lock: the raw pink chicken character stays standing firmly on the right side of the walnut board with its left hand on hip and clean pink skin (not buried in spice). Action: the human fingers rub gently above sprinkling a vibrant fine shower of red paprika, garlic powder, and black pepper settling naturally onto the raw chicken breast on the left; the character gestures proudly with its right hand and grins sarcastically at camera. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, confident witty tone, tight lip-sync speaking: "Sal, pimienta, ajo y paprika. ¡Nada de pollo triste de hospital!" Audio: subtle delicate dry spice sprinkle patter and cozy kitchen room tone only. STRICTLY DO NOT add faces to the seasoned breast, NO spice jars with readable text, NO extra fingers or limbs, NO music, NO subtitles.
  ```

---

### `S06` (`17.50 – 21.10 s`) — Sartén Caliente: "¡No Me Muevas!"
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_02`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up of the heavy matte black cast-iron skillet from ANCHOR_02 over an electric-blue gas flame, coated in shimmering hot golden oil. Inside the skillet, a plain inanimate seasoned chicken breast (NO faces) sears quietly while a faceless human hand holding stainless steel tongs hovers 3cm above trying to grab and flip it too early. Standing large on the wooden counter edge beside the skillet rim (filling 50% of frame height), our plump raw pink chicken breast character throws both 4-finger hands forward in an urgent "STOP" warning gesture with wide bossy eyes. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S06` aprobada · `End` vacío):**
  ```text
  Camera: subtle energetic handheld motion shifting attention slightly between the sizzling skillet, hovering tongs, and the character's bossy warning face on the right. Anchor lock: the raw pink character stays planted firmly on the right edge beside the cast-iron skillet, and the black cast-iron skillet stays steady over the blue gas flame. Action: the raw chicken character waves both raised 4-finger hands urgently in a stop warning while the faceless human hand holding the tongs hesitates and pulls back 2cm away from the sizzling breast; inside the skillet, the seasoned chicken breast stays flat untouched while oil shimmers briskly around its edges with delicate rising steam. Voice starts immediately at 0.10s with strong urgent shouting energy: same consistent young adult Latin American Spanish male voice, bossy chef warning shout, tight lip-sync speaking: "¡QUIETOOO! ¡No me muevas! Cuando me suelte sola, ya sellé." Audio: crisp bright hot pan oil sizzle underneath clean dry voice. STRICTLY DO NOT lift or flip the breast in the skillet, DO NOT step inside the hot skillet, NO extra limbs, NO faces on skillet chicken, NO music, NO text, NO subtitles.
  ```

---

### `S07` (`21.10 – 24.50 s`) — PLANO DIFERENCIADOR MACRO: "Por Dentro" (Costra Maillard)
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + **`Frame S06` aprobada** *(conserva exactamente la misma sartén negra y cocina)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, extreme macro close-up right at the rim of the heavy black cast-iron skillet with sizzling golden oil from Frame S06. Close-up of the plain inanimate seasoned chicken breast (NO faces) resting flat in the pan, visibly forming a rich appetizing golden-brown caramelized Maillard crust right along its bottom contact edge with delicate sizzling oil micro-bubbles and faint aromatic steam curling upward. Filling the lower-right foreground close to camera, our plump raw pink chicken breast character leans in with huge fascinated eyes pointing directly at the golden crust line (strictly 2 arms, 2 legs). Shallow depth of field, warm specular highlights, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S07` aprobada · `End` vacío):**
  ```text
  Camera: smooth cinematic macro orbital glide pushing slowly along the black cast-iron rim, creating rich 3D parallax between the fascinated chicken character in foreground and the sizzling Maillard crust edge inside the skillet. Action: crisp lively tiny golden oil micro-bubbles sizzle continuously along the caramelized golden-brown bottom edge of the breast while thin wisps of steam curl upward; peeking closely from lower-right foreground, the chicken character points excitedly at the golden edge with huge amazed eyes and lively lip-sync. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, fascinated enthusiastic tone, tight lip-sync speaking: "¿Ves esa costra? Ahí quedan atrapados todos mis jugos." Audio: crisp close-up macro pan sizzle ASMR sound only. STRICTLY DO NOT touch or move the breast inside the pan, DO NOT morph pointing fingers, NO faces on skillet chicken, NO music, NO text, NO subtitles.
  ```

---

### `S08` (`24.50 – 28.20 s`) — TRANSICIÓN A ESTADO C: Baño de Mantequilla, Ajo y Tomillo
- **📎 ADJUNTAR EN `[+]`:** `CHARACTER_ANCHOR` + `ANCHOR_02`
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up of the black cast-iron skillet from ANCHOR_02 over a low blue gas flame. Inside the skillet, a freshly flipped plain inanimate chicken breast with a deep crispy golden-amber seared Maillard crust (NO faces) sits bathed in foaming golden melted butter alongside whole smashed garlic cloves and fresh green thyme sprigs. A faceless human hand holds a shiny stainless steel spoon tilted just above the breast ready to baste foaming golden butter over it. Standing large in the foreground-left counter edge beside the skillet (filling 52% of frame height), our chunky chicken breast character NOW glows completely with a rich appetizing deep crispy golden-amber seared Maillard crust and glossy warm buttery sheen (NOT raw, NOT pink!), raising both eyebrows thrilled with both tiny 4-finger fists pumped joyfully. Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S08` aprobada · `End` vacío):**
  ```text
  Camera: dynamic energetic handheld push-in surging smoothly toward the foaming butter basting spoon and thrilled golden character. Anchor lock: our deep golden-amber seared chicken character stands firmly on the wooden counter foreground-left, maintaining its exact rich golden-amber seared crust color and glossy buttery texture throughout. Action: the faceless human hand smoothly scoops and pours glistening golden foaming butter from the spoon twice over the seared breast in the skillet as garlic and thyme sizzle richly in butter foam; the golden character pumps both clenched fists joyfully with radiant thrilled eyes. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, hyped triumphant tone, tight lip-sync speaking: "¡Ahora sí, mantequilla, ajo y tomillo! Báñame que ya voy saliendo." Audio: rich luscious foaming butter basting sizzle underneath clean dry voice. STRICTLY DO NOT turn the character raw or pink again, NO extra limbs or fingers, NO faces on skillet chicken, NO music, NO text, NO subtitles.
  ```

---

### `S09` (`28.20 – 31.60 s`) — EL SECRETO #1: Reposo de `5` Minutos en Tabla
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S08`** *(por su color dorado sellado — NO usar `CHARACTER_ANCHOR` crudo)* + **`ANCHOR_01`**
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight medium close-up on the plain dark walnut cutting board from ANCHOR_01. On the center-left of the board rests a whole glistening deep golden-amber seared chicken breast garnished with a fresh green thyme sprig (NO faces on the board breast), releasing gentle wisps of hot aromatic steam, while a faceless human hand holds a sharp stainless chef's knife suspended 3cm in the air above it ready to slice too soon. Standing large in the right foreground (filling 55% of frame height), our glistening deep golden-amber seared chicken breast character from S08 (richly seared golden-amber crust, NOT pink, NOT raw) extends its right 4-finger hand firmly outward in a sharp STOP warning toward the knife blade while resting its left hand on its hip. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S09` aprobada · `End` vacío):**
  ```text
  Camera: energetic handheld push-in moving smoothly closer toward the halted chef's knife and stern golden chicken character. Anchor lock: the golden-amber seared chicken breast rests steadily on the walnut board emitting faint warm steam, and our golden-amber character keeps its two feet planted firmly on the board with its exact golden seared crust color. Action: the human hand holding the chef's knife stops abruptly in mid-air and pulls back 2cm without touching the meat while our golden character raises its warning palm sternly and shakes its head firmly. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, urgent authoritative chef warning tone, tight lip-sync speaking: "¡Frena ese cuchillo! Cinco minutos de reposo o pierdo todo el jugo." Audio: subtle clean kitchen room tone and crisp knife pause air whoosh only. STRICTLY DO NOT slice or cut into the chicken breast, DO NOT turn the character raw or pale, NO extra limbs, NO faces on board chicken, NO music, NO text, NO subtitles.
  ```

---

### `S10` (`31.60 – 35.40 s`) — LA PRUEBA DE FUEGO (Callback Exacto `S01` + Rostro `3/4`)
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S08` (o `S09`)** *(dorado brillante)* + **`Frame S01` aprobada** *(mismo plato blanco y fondo de cocina)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, exact same tight hero close-up framing (85mm lens), warm morning window lighting, blurred wooden kitchen background, and white ceramic plate in the bottom third from Frame S01 (NO tongs). Standing upright proudly on the center-right of the plate (filling 52% of frame height, body and smiling smug face turned 3/4 directly toward the camera lens—NOT side profile—with arms crossed confidently, strictly 2 arms, 2 legs, NO extra limbs), our deep golden-amber butter-seared chicken breast character from S08/S09 gleams appetizingly. On the plate in front-left sits a freshly sliced half of a real golden-seared chicken breast exposing thick glistening tender white juicy meat inside (NO faces on plate chicken), with a faceless human hand holding a shiny stainless steel fork resting right on top ready to press gently. Photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S10` aprobada · `End` vacío):**
  ```text
  Camera: subtle cinematic push-in glide closely tracking the stainless steel fork pressing the sliced chicken breast during the first 0.6s, then easing smoothly toward the character's smug 3/4 face as it speaks. Anchor lock: the golden-amber seared chicken character stands upright firmly on the white ceramic plate with both arms crossed smugly, keeping its exact golden seared texture and 3/4 camera angle throughout. Action: during the first 0.6 seconds (vocal silence), the human fork presses gently downward onto the sliced juicy chicken half on the left, visibly squeezing out a glistening clear-golden stream of rich meat juices pooling onto the white plate while subtle steam drifts upward; at 0.7s the fork relaxes slightly as the proud character blinks, raises an eyebrow smugly, and speaks cleanly toward camera. Voice starts at 0.7s: same consistent young adult Latin American Spanish male voice, triumphant smug tone, tight lip-sync speaking: "¿Viste ese río? ¡Ni el desierto me vuelve a secar!" Audio: 0.0–0.6s crisp tender juicy sizzle and succulent meat juice squish ASMR sound alone, then dry confident voice. STRICTLY DO NOT turn the character pale/dry, DO NOT deform the fork, NO faces on sliced plate chicken, NO extra arms, NO music, NO text, NO subtitles.
  ```

---

### `S11` (`35.40 – 38.60 s`) — Falso Final + Guerra Nuclear en Comentarios
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S10`** *(mismo plato, luz y pechuga cortada)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, tight hero close-up keeping the exact same sunlit blurred kitchen background, white ceramic plate in the bottom third, and juicy sliced golden chicken half on the left from S10 (NO fork in frame, leaving 25% clean blurred headroom above the character's head so a spatula can enter in the next shot). Standing upright proudly center-right on the plate (filling 50% of frame height), our deep golden-amber seared chicken character from S10 has a playful challenging grin, pointing its right index finger squarely toward the camera lens while resting its left hand on its hip (strictly 2 arms, 2 legs, 4 fingers). 85mm f/1.8 lens, photorealistic, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S11` aprobada · `End` vacío):**
  ```text
  Camera: smooth confident comedic push-in gliding closer toward the character's pointing finger and teasing grin for the debate question. Anchor lock: the golden-amber character stays standing upright steadily on the white plate beside the sliced chicken half, keeping its deep golden seared texture and left hand on hip. Action: the character leans subtly forward toward the lens, nodding playfully and wagging its pointing right index finger squarely at the viewer as it delivers its cheeky question with crisp lip-sync. Voice starts at 0.15s: same consistent young adult Latin American Spanish male voice, playful challenging conversational tone: "Ahora dime sin pelear: ¿el pollo se lava antes de cocinarlo, sí o no?" Audio: clean quiet cozy kitchen room tone and dry crisp voice only. STRICTLY DO NOT let any spatula or hand enter from above yet, DO NOT turn pale, NO extra fingers on pointing hand, NO faces on plate chicken, NO music, NO text, NO subtitles.
  ```

---

### `S12` (`38.60 – 41.60 s`) — TWIST FINAL + Loop Directo a `S01`
- **📎 ADJUNTAR EN `[+]`:** **`Imagen aprobada S11`** *(mismo encuadre y plato)*
- **`[IMG]`:**
  ```text
  Vertical 9:16, exact same tight close-up framing, warm lighting, white plate, and juicy sliced chicken half on the left from S11. Directly in the top headroom 3cm above the golden chicken character's head, the wide flat slotted head of a shiny stainless steel kitchen spatula held horizontally by a faceless human hand enters from the top edge ready to press straight down onto the character! Our golden-amber seared chicken character looks straight up at the metal spatula in pure wide-eyed terror with mouth wide open in a panicked shout and both tiny 4-finger arms raised defensively above its shoulders (strictly 2 arms, 2 legs). Photorealistic, 85mm lens, no text.
  ```
- **`[VID]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S12` aprobada · `End` vacío):**
  ```text
  Camera: subtle dramatic handheld tremble on impact with a quick slight downward tilt tracking the character getting pressed downward under the spatula. Anchor lock: exact same framing, plate, and juicy sliced chicken on the left from S11. Action: IMMEDIATELY at 0.15s the human hand pushes the flat stainless steel spatula straight down onto the top of the golden chicken character's head and shoulders, squishing and compressing its plump body sharply downward toward the plate as tiny puffs of steam and glistening juice splash out sideways while the character flails both arms in pure comedic horror, cutting mid-squish at the end. Voice starts immediately at 0.10s escalating into a hilarious panicked cut-off scream: same consistent young adult Latin American Spanish male voice: "¡NOOO, no me aplastes que me sec—!" Audio: crisp metallic spatula thud and wet juicy sizzle-squish sound layered under panicked scream, NO background music, NO text, NO subtitles. STRICTLY DO NOT drop spatula off frame, DO NOT add faces to plate chicken, NO extra arms, NO music, NO text.
  ```

---

## 5. Flujo de Ensamblaje en tu Mac (`Google Flow` -> `HyperFrames`)

1. Guarda los 12 clips descargados en `projects/P017_pechuga_pollo_jugosa/assets_flow/` nombrados `S01.mp4` ... `S12.mp4`.
2. Respalda crudos en `originals_raw/` y nivela picos / sonoridad (`-14.5 LUFS` two-pass):
   ```bash
   python3 scripts/process_clips.py --project projects/P017_pechuga_pollo_jugosa
   ```
3. Aplica el etalonaje cinematográfico inteligente (`pale_pop` en `S01–S07` para mantener el contraste seco/crudo y `golden_pop` desde `S08` para encender el dorado Maillard y la mantequilla):
   ```bash
   python3 scripts/color_grade.py --project projects/P017_pechuga_pollo_jugosa --preset inteligente --stats
   ```
4. Calibra `SHOTS` (`media_start` exacto al primer fonema) y `CAPTIONS` word-by-word en `assemble.py`, valida y renderiza:
   ```bash
   python3 projects/P017_pechuga_pollo_jugosa/assemble.py
   npx hyperframes check projects/P017_pechuga_pollo_jugosa
   npx hyperframes render projects/P017_pechuga_pollo_jugosa --quality delivery --output projects/P017_pechuga_pollo_jugosa/renders/P017_pechuga_pollo_final.mp4
   ```
