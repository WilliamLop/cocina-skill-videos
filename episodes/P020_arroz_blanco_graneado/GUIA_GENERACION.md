# Guía Maestra de Generación en Google Flow — Episodio `P020`: Arroz Blanco Graneado Perfecto (Cero Masudo) 🍚✨

- **Fecha:** 2026-11-13
- **Formato:** **Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (modo `Frames` en 9:16 · borrador `720p` -> edición si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P020_arroz_blanco_graneado/`
- **Duración final objetivo:** **`49.00 – 52.00 segundos`** (`11` planos · `1080×1920` a `30 fps` · Cero música de fondo)
- **Perfil Vocal:** **Voz masculina latina ágil, enérgica y directa de chef** (fórmula de pechuga `P017` y chilaquiles `P019`, sin BGM, voz seca a `-14.5 LUFS` + foley nítido).
- **Etalonaje (`color_grade.py`):** `--preset inteligente` (`pale_pop` en `S01–S03` y `golden_pop` automático desde el nacarado `S04–S11` con `--golden-from 4`).

---

## 1. El Flujo de Trabajo Operativo en 2 Fases (Regla de Oro)

```text
┌────────────────────────────────────────────────────────────────────────┐
│ FASE 1: NANO BANANA PRO (9:16)                                         │
│ • Generar y APROBAR primero TODAS las fotos fijas (N/N):               │
│   4 Anclas base + S01 + S01_END + S02 + S03 ... hasta S11.             │
│ • Cero caras en comida secundaria, 2 brazos (4 dedos), 2 piernas.      │
├────────────────────────────────────────────────────────────────────────┤
│ FASE 2: GOOGLE FLOW — GEMINI OMNI 1.2 FLASH (Video · Frames · 9:16)    │
│ • S01 (Hook): Start = S01_END y End = S01 (Duración: 5s).              │
│ • S02 a S11: Start = [Foto aprobada de esa escena] y End = VACÍO.      │
│ • Duración del clip: Configurada a 4s o 5s según el largo del texto    │
│   (evita que la voz se corte o hable acelerada como ardilla).          │
└────────────────────────────────────────────────────────────────────────┘
```

---

## 2. Imágenes Ancla Base (Generar en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "Granito de Arroz" (Estado B Base — Crudo / Limpio)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit modern rustic kitchen counter background, character filling 55-60% of the vertical frame height. A single anthropomorphic polished long-grain white rice kernel (slender, smooth pearlescent white surface with subtle translucent porcelain depth, firm and dry, completely clean), Pixar-style 3D photorealistic rendering. Huge expressive glossy dark hazel eyes with bright circular catchlights, thick expressive eyebrows, lively mouth with neat white upper teeth and pink tongue, short slender rice-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Ajo"
```text
Vertical 9:16 tight full-body portrait on the same softly blurred warm sunlit kitchen counter background, character filling 50-55% of the vertical frame height. A single anthropomorphic plump aromatic white garlic clove with silky ivory paper skin peeling back around its shoulders like a rustic chef collar, tiny root tuft on top, Pixar-style 3D photorealistic rendering. Expressive determined brown eyes with bushy wise eyebrows, an authoritative energetic mouth, short garlic-toned arms ending strictly in 4 fingers per hand with hands on hips, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright, warm 4500K lighting, 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Madera y Encimera Limpia
```text
Vertical 9:16, tight medium close-up of a sunlit modern rustic kitchen workstation. A thick, completely plain smooth light beechwood cutting board (no engraved text, no logos) resting on a polished quartz counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred fresh potted parsley and warm subway tile backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Cocción — Cacerola Mediana de Fondo Grueso sobre Estufa de Gas
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a medium heavy-bottom stainless steel saucepot resting on a modern gas stove burner with a subtle blue ring flame underneath. The interior bottom of the stainless pot is spotless and clean with a faint mirror sheen. Keep the exact same sunlit warm kitchen background, window light from back-left, and backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty pot, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico: Duración del Clip vs. Largo del Texto

| Plano | Palabras Guion | Duración Clip en Flow | Configuración en Pestaña `Frames` |
|---|:---:|:---:|---|
| **`S01`** | 11 palabras | **`5 s`** | `Start = S01_END` · `End = S01` *(Zoom-out explosivo con grito)* |
| **`S02`** | 18 palabras | **`5 s`** | `Start = S02` · `End = VACÍO` |
| **`S03`** | 13 palabras | **`4 s`** | `Start = S03` · `End = VACÍO` |
| **`S04`** | 17 palabras | **`5 s`** | `Start = S04` · `End = VACÍO` |
| **`S05`** | 19 palabras | **`5 s`** | `Start = S05` · `End = VACÍO` |
| **`S06`** | 14 palabras | **`4 s`** | `Start = S06` · `End = VACÍO` |
| **`S07`** | 17 palabras | **`5 s`** | `Start = S07` · `End = VACÍO` |
| **`S08`** | 16 palabras | **`4 s`** | `Start = S08` · `End = VACÍO` |
| **`S09`** | 13 palabras + ASMR | **`5 s`** | `Start = S09` · `End = VACÍO` *(0.6s silencio ASMR al inicio)* |
| **`S10`** | 12 palabras | **`4 s`** | `Start = S10` · `End = VACÍO` |
| **`S11`** | 19 palabras | **`5 s`** | `Start = S11` · `End = VACÍO` |

---

## 4. Prompts Completos Plano por Plano (`[IMG]` y `[VID]`)

---

### `S01` — Hook de Desastre: Arroz Masudo Tipo Cemento
*Duración clip en Flow:* **`5 s`** | *Guion:* 11 palabras

- **📎 Paso 1 — `[IMG S01]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR`):**
  ```text
  Vertical 9:16 macro shot of a white ceramic bowl filled with an unappealing, dense, gummy lump of overcooked mushy white rice stuck together like wet paste. In the center, ONE anthropomorphic long-grain white rice character (keeping the exact eyes and face from CHARACTER_ANCHOR) is half-submerged and trapped in the sticky starch mush, with slender arms flailing in panic and mouth wide open screaming in comedic horror with teary eyes. A shiny metal fork lifts part of the sticky rice mass, dragging the character upwards as gooey starchy strings stretch between grains. Background is a softly blurred sunlit kitchen. Strictly 2 arms (4 fingers), 2 legs (3 toes), NO faces on background food. Photorealistic, no text.
  ```

- **📎 Paso 2 — `[IMG S01_END]` (Nano Banana Pro 9:16, adjuntar `S01` aprobada):**
  ```text
  Keep the exact same trapped white rice character stuck in gooey starchy rice on the fork from S01. Move the camera noticeably closer into an intense tight macro hero close-up focused directly on the character's panicked screaming face: mouth wide open even wider in an urgent comedic shout, panicked raised eyebrows, 2 slender arms waving frantically, gooey starchy strings stretching off its cheeks (strictly 2 arms, 2 legs, faceless mush around). Photorealistic, no text.
  ```

- **`[VID S01]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on the screaming rice character's panicked face and zooming out smoothly while shaking slightly from 0.0s to 0.8s to reveal the metal fork and gooey starchy rice bowl below. Anchor lock: the rice character remains trapped in the gummy paste without turning loose or fluffy. Action: IMMEDIATELY at 0.0s the character starts screaming mid-shout with both slender arms flailing frantically while gooey strings of starch stretch. Voice starts IMMEDIATELY at 0.0s at full explosive volume: high-energy raspy panicked Latin American Spanish male voice screaming in comedic agony with tight lip-sync: "¡SÁCAME DE AQUÍ! ¡ESTAMOS PEGADOS COMO CEMENTO! ¡AYUDA!" Audio: explosive panicked shout from frame 0 + wet gooey suction foley, NO silence at start, NO background music, NO subtitles, NO text.
  ```

---

### `S02` — Diagnóstico Cómico: Don Ajo y el Almidón Suelto
*Duración clip en Flow:* **`5 s`** | *Guion:* 18 palabras

- **📎 Paso 1 — `[IMG S02]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`):**
  ```text
  Vertical 9:16, tight medium close-up on the light beechwood cutting board from ANCHOR_01. Filling 45% of the frame on the left, the slender white rice character (CHARACTER_ANCHOR) stands looking down at its body covered in a fine powdery film of dry raw white starch. On the right filling 45% of frame, Don Ajo (CHARACTER_ANCHOR_2, chunky garlic clove with rustic chef collar) stands firmly with hands on hips, pointing an authoritative accusing finger at the rice character with a comical grumpy scowl. Warm morning side window light (4500K), 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S02]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S02` aprobada · `End` = VACÍO):**
  ```text
  Camera: subtle handheld kitchen camera with a gentle push-in toward Don Ajo and the powder-dusted rice character. Anchor lock: both characters stay on their respective sides on the beechwood board. Action: Don Ajo wags his garlic finger authoritatively while speaking with stern culinary wisdom; the rice character sheepishly dusts its shoulders. Voice starts at 0.15s: energetic, punchy Latin American Spanish male chef voice (authoritative teaching tone), tight lip-sync speaking: "¡Te ahogaste en tu propio almidón, novato! Si no me lavas ese polvo suelto, vas a crear engrudo de piñata." Audio: quiet kitchen room tone and soft wooden board presence, NO music, NO text.
  ```

---

### `S03` — Paso 1: Lavado Purificador en Agua Fría
*Duración clip en Flow:* **`4 s`** | *Guion:* 13 palabras

- **📎 Paso 1 — `[IMG S03]` (Nano Banana Pro 9:16, adjuntar `CHARACTER_ANCHOR`):**
  ```text
  Vertical 9:16, close-up shot inside a stainless steel fine-mesh colander. A clear stream of cold tap water gushes down over raw white long-grain rice grains. Standing in the center, the slender rice character (CHARACTER_ANCHOR) happily enjoys the stream of water like a luxury spa shower, smiling with eyes closed and wiping its face clean. In the bottom of the basin, initial cloudy milky-white water is draining away, turning into 100% sparkling crystal-clear water. Plain inanimate rice grains around (NO extra faces). 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S03]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S03` aprobada · `End` = VACÍO):**
  ```text
  Camera: lively close-up tracking the splashing stream of cold water over the colander. Anchor lock: the rice character stays centered enjoying the water rinse; rice grains remain individual and raw. Action: clear water splashes refreshingly while the rice character wipes its brow and beams happily. Voice starts at 0.15s: consistent energetic Latin American Spanish male chef voice, crisp confident delivery: "Agua fría en el colador hasta que salga limpia como lágrima de envidioso." Audio: loud, crisp, refreshing rushing water sound with sparkling droplet splashes, NO music, NO text.
  ```

---

### `S04` — Paso 2: El Nacarado en Grasa Caliente (Sellar el Grano)
*Duración clip en Flow:* **`5 s`** | *Guion:* 17 palabras

- **📎 Paso 1 — `[IMG S04]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, tight close-up angle looking inside the stainless steel pot from ANCHOR_02. A thin shimmering pool of hot golden cooking oil sizzles with one crushed aromatic garlic clove (Don Ajo, CHARACTER_ANCHOR_2) releasing tiny bubbling pearls. A generous cup of drained, clean raw rice grains cascades into the pot. A smooth wooden spoon glides across the bottom, showing the translucent kernels beginning to toast into opaque, glossy, pearlescent white jewels. High-end culinary lighting, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S04]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S04` aprobada · `End` = VACÍO):**
  ```text
  Camera: dynamic slight push-in looking into the pot with rich culinary sizzle. Action: the wooden spoon smoothly stirs the rice kernels across the shimmering hot oil; Don Ajo sizzles happily releasing fragrant aroma; grains turn glossy pearlescent white. Voice starts at 0.15s: consistent energetic Latin American Spanish male chef voice, sharp instructional cadence: "Aceite caliente, diente de ajo aplastado y sofríes dos minutos hasta nacarar cada grano. ¡Eso sella el almidón exterior!" Audio: loud, rhythmic crackling sizzle of grains in hot oil and wooden spoon gliding, NO music, NO text.
  ```

---

### `S05` — Proporción Sagrada: Agua Hirviendo a Borbotones (1:1.5)
*Duración clip en Flow:* **`5 s`** | *Guion:* 19 palabras

- **📎 Paso 1 — `[IMG S05]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02`):**
  ```text
  Vertical 9:16, dramatic medium close-up of the stainless steel pot with pearlescent rice. A stainless measuring pitcher pours boiling hot water directly into the sizzling rice. A huge, dramatic plume of billowing white culinary steam rises upward with intense energy. Exactly one and a half cups of bubbling boiling water hitting the rice, instantly entering an active rolling boil. Fingers from above sprinkle a pinch of fine sea salt. High-contrast culinary lighting, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S05]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S05` aprobada · `End` = VACÍO):**
  ```text
  Camera: dynamic slow-motion push-in capturing the explosive billowing cloud of steam. Action: the pitcher pours boiling water; an intense instant hiss ("TSZZZZZZ") erupts as steam clouds fill the frame and water rolls at a vigorous boil. Voice starts at 0.15s: intense punchy Latin American Spanish male chef voice, authoritative emphasis: "¡Y NADA de agua fría! Agua hirviendo a borbotones: taza y media por taza de arroz, sal y nada más." Audio: explosive sizzling boiling hiss ("TSZZZZZZ") and rolling bubbling boil foley, NO music, NO text.
  ```

---

### `S06` — Cráteres Volcánicos de Vapor (Macro Hervido)
*Duración clip en Flow:* **`4 s`** | *Guion:* 14 palabras

- **📎 Paso 1 — `[IMG S06]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02`):**
  ```text
  Vertical 9:16, extreme macro top-down view inside the simmering pot. The boiling water has receded just beneath the surface of the swollen, plump white rice grains, revealing distinct steam crater holes (tiny volcanic steam chimneys) bubbling gently across the surface with fragrant steam wisps shooting upward through each hole. Grains are separate, distinct, and holding their elongated shape perfectly. 85mm f/2.8 macro lens, photorealistic, no text.
  ```

- **`[VID S06]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S06` aprobada · `End` = VACÍO):**
  ```text
  Camera: steady macro shot slowly tilting down into the steam craters. Action: delicate bubbles pop softly inside each crater hole while tiny geysers of fragrant steam puff out; rice grains settle neatly. Voice starts at 0.15s: precise instructional Latin American Spanish male chef voice: "Fuego vivo destapado hasta que el agua baje y veas estos cráteres de vapor." Audio: soft bubbling pops and gentle whistling steam vents foley, NO music, NO text.
  ```

---

### `S07` — El Candado Sagrado: Tapa Hermética y Fuego Corona
*Duración clip en Flow:* **`5 s`** | *Guion:* 17 palabras

- **📎 Paso 1 — `[IMG S07]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` + `CHARACTER_ANCHOR`):**
  ```text
  Vertical 9:16, medium eye-level shot of the stainless steel pot. A heavy stainless steel lid with a sturdy handle is placed snugly over the pot, sealing it shut. Below, a hand turns the stove knob, reducing the blue gas flame to the absolute lowest delicate "crown flame" ring. Standing on the counter right next to the pot, the rice character (CHARACTER_ANCHOR) stands with arms crossed, waving a stern warning finger directly at the camera with an intense comical stare. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S07]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S07` aprobada · `End` = VACÍO):**
  ```text
  Camera: subtle handheld shot framing the sealed pot and the warning rice character. Action: the hand turns the knob and the flame drops to a tiny whisper; the rice character firmly wags its finger at the viewer in strict prohibition. Voice starts at 0.15s: stern, humorous, no-nonsense Latin American Spanish male chef voice: "¡Ahora fuego mínimo, tapas hermético y por lo que más quieras: PROHIBIDO destapar quince minutos!" Audio: solid metallic lid thud ("CLANK") and the faint whisper of low flame, NO music, NO text.
  ```

---

### `S08` — El Reposo al Vapor: Dejar Nivelar la Humedad
*Duración clip en Flow:* **`4 s`** | *Guion:* 16 palabras

- **📎 Paso 1 — `[IMG S08]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, medium shot of the stainless pot resting on the completely extinguished burner, lid still tightly sealed with condensation droplets along its metallic rim. On the counter beside the pot, Don Ajo (CHARACTER_ANCHOR_2) taps an analog mechanical kitchen timer ticking away on the table, nodding patiently with a wise chef smile. Warm morning light, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S08]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S08` aprobada · `End` = VACÍO):**
  ```text
  Camera: gentle slow push-in toward the sealed pot and patient Don Ajo. Action: Don Ajo points to the mechanical timer while nodding knowingly; subtle steam condensation trickles down the pot rim. Voice starts at 0.15s: calm, wise Latin American Spanish male chef voice: "Apagas el fuego y lo dejas descansar cinco minutos tapado. La humedad tiene que repartirse sola de arriba a abajo." Audio: gentle ticking of mechanical kitchen timer and quiet kitchen presence, NO music, NO text.
  ```

---

### `S09` — Clímax / Payoff ASMR: El Desgrane con Tenedor
*Duración clip en Flow:* **`5 s`** | *Guion:* 13 palabras + 0.6s ASMR

- **📎 Paso 1 — `[IMG S09]` (Nano Banana Pro 9:16, adjuntar `ANCHOR_02`):**
  ```text
  Vertical 9:16, ultra high-detail macro beauty shot inside the freshly cooked rice pot. The lid is lifted aside, revealing a gorgeous fragrant cloud of white steam. A stainless steel fork gently enters the surface and fluffs the rice: every single grain is long, plump, distinct, separate, glistening with a pearlescent sheen, tumbling effortlessly like a cascade of loose white pearls with ZERO clumping or mushiness. Commercial food photography, 85mm f/2.0 lens, shallow depth of field, photorealistic, no text.
  ```

- **`[VID S09]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S09` aprobada · `End` = VACÍO):**
  ```text
  Camera: luxurious close-up focusing on the fork tines lifting and fluffing the fluffy rice. Action: from 0.0s to 0.6s the fork fluffs the grains releasing a gentle whoosh of steam and soft rustling grain sounds in absolute vocal silence. At 0.6s the chef voice enters ecstatic and proud. Voice starts at 0.6s: enthusiastic Latin American Spanish male chef voice: "Mira esta nube de gloria... cada grano suelto, hinchado y sin pegarse." Audio: 0.0s to 0.6s pure rich ASMR steam whoosh and delicate fork fluffing foley, then clear voice at 0.6s, NO music, NO text.
  ```

---

### `S10` — La Prueba de Libertad: Granito Transformado (Estado C)
*Duración clip en Flow:* **`4 s`** | *Guion:* 12 palabras

- **📎 Paso 1 — `[IMG S10]` (Nano Banana Pro 9:16, adjuntar `Frame S09` aprobado):**
  > ⚠️ **Regla L17:** PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo. Usar el grano cocido de `S09`.
  ```text
  Vertical 9:16, joyful medium close-up of a white porcelain plate mounded with fluffy, perfectly separated white rice. In the center, the protagonist rice character (now in transformed State C: plump, tender, gleaming ivory-white, healthy, based strictly on Frame S09 grains) stands triumphantly in 3/4 view facing camera with both slender arms raised in total victory, circular catchlights in its happy eyes, and a huge beaming smile. Loose separate grains tumble around its feet like soft snow with zero paste. 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S10]` (Omni 1.2 Flash, `4 s`, `Frames`: `Start = S10` aprobada · `End` = VACÍO):**
  ```text
  Camera: lively handheld camera with a slight punch-in on the triumphant rice character. Anchor lock: the rice character keeps its plump gleaming ivory-white cooked texture and victorious posture. Action: the character does a little victory jump on the mound of fluffy rice, cheering with arms raised high. Voice starts at 0.15s: joyful, triumphant Latin American Spanish male character voice: "¡SOY LIBRE! ¡Mírame rodar sin una sola gota de goma pegajosa!" Audio: soft pleasant tumbling foley of fluffy rice grains and joyous shout, NO music, NO text.
  ```

---

### `S11` — Twist Final + Pregunta Algorítmica de Debate
*Duración clip en Flow:* **`5 s`** | *Guion:* 19 palabras

- **📎 Paso 1 — `[IMG S11]` (Nano Banana Pro 9:16, adjuntar `Frame S10` + `CHARACTER_ANCHOR_2`):**
  ```text
  Vertical 9:16, beauty shot of the completed gourmet white porcelain plate of fluffy white rice, garnished with a tiny sprig of fresh flat-leaf parsley on top, gentle steam rising gracefully. On the wooden counter next to the plate, Don Ajo (CHARACTER_ANCHOR_2) crosses his arms with a smug, proud smile alongside Granito (State C), both characters looking directly into camera with friendly expressions. Warm cinematic lighting, beautiful creamy background bokeh, 85mm f/2.0 lens, photorealistic, no text.
  ```

- **`[VID S11]` (Omni 1.2 Flash, `5 s`, `Frames`: `Start = S11` aprobada · `End` = VACÍO):**
  ```text
  Camera: smooth slow tracking shot framing the proud culinary duo and the steaming plate of rice. Action: Don Ajo nods sagely while Granito smiles and waves gently at the viewer. Voice starts at 0.15s: friendly, engaging Latin American Spanish male chef voice with a wink in the delivery: "¿En tu casa lo lavan antes o lo echan directo como viene? Cuéntame abajo antes de que se te vuelva a batir 👇" Audio: gentle kitchen room tone and delicate fork clink on porcelain, NO music, NO text.
  ```
