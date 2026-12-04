# Guía Maestra de Generación en Google Flow + ElevenLabs — Episodio `P018`: Cheesecake de Fresa Sin Horno (Compota Espejo) 🍓🍰

- **Fecha:** 2026-11-12
- **Skill / Formato:** **Personajes Cocina 3D `v1.1.0`+ · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (`720p` $\rightarrow$ edición conversacional $\rightarrow$ `1080p`) + **ElevenLabs** (Voz Paisa masculina + Música por 4 momentos) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/P018_cheesecake_fresa_sin_horno/`
- **Duración objetivo:** **`~65.00 segundos`** *(`14` clips en Flow -> `19` cortes con jump-cuts `S03a–c`, `S06a–c`, `S09a–b` · `1080×1920` a `30 fps`)*
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente_dulce --golden-from 10` *(aplica `pale_pop` en `S01–S09` y **`berry_pop`** desde `S10`)*

---

## 1. Biblia del Episodio, Voz Paisa y Reglas Anti-Fotocopia (`L20`, `L29–L32`)

1. **Desastre único y física real del plato:** Todo mundo ha intentado hacer cheesecake sin horno en casa y termina con **una sopa líquida de yogur flotando sobre galleta desmoronada** y mermelada falsa de frasco. Aquí **la receta manda**: base prensada + frío (`15 min`) $\rightarrow$ queso crema a temperatura ambiente + crema fría en picos firmes $\rightarrow$ compota natural de fresa + azúcar + limón (**cero agua, cero colorante**) hasta punto espejo rubí $\rightarrow$ corte perfecto de 3 capas. *(Prohibido reciclar pinzas de arranque, toallitas en hombros o golpes desde el techo).*
2. **Protagonista principal (`CHARACTER_ANCHOR` — "La Fresa / El Fresón"):**
   - **Cuerpo:** Fresa cónica-corazón gorda y jugosa rojo rubí brillante, semillas doradas como pecas, **hojitas verdes frescas arriba peinadas como fleco/corona súper expresiva**. Ojos miel-ámbar gigantes con *catchlights*, cejas oscuras gruesas, boca expresiva con dientes blancos superiores, **estrictamente `2` brazos rojo-fresa con `4` dedos/mano y `2` piernas con `3` deditos/pie**.
   - **Voz asignada (sello paisa del canal):** **Voz masculina colombiana paisa** cálida, cantadita, pícara y expresiva. En `Omni 1.2 Flash` se pide `warm charismatic young adult Colombian Paisa (Medellín) male voice, melodic upbeat cadence` para que el *lip-sync* calce con el ritmo paisa, y luego se refuerza/reemplaza minuciosamente con **tu voz paisa masculina de ElevenLabs** (ver Sección 6).
   - **Conectores humanos (70 % latino universal / 30 % sabor paisa):** *"Vea pues"*, *"Ojo con esto"*, *"Hagamos una cosa"*, *"¿Sí me entiendes?"*, *"Ponga cuidado"*, *"¡Eh, ave maría!"*, *"Qué pecao"*, *"Qué belleza"*.
3. **2º Personaje (`CHARACTER_ANCHOR_2` — "Don Limón"):**
   - **Cuerpo:** Limón verde persa redondo y más bajito (`~48%` de altura), piel cítrica verde vibrante texturizada, cejas gruesas fruncidas de gruñón, ojos expresivos con *catchlights*, sonrisa cínica, **estrictamente `2` brazos verdes con `4` dedos/mano y `2` piernas verdes con `3` deditos/pie**.
   - **Voz asignada (contraste inmediato):** `distinctive deeper grumpy dry mature Latin American Spanish male voice` (tono seco, cínico y cascarrabias para que jamás se confunda con la voz paisa alegre de La Fresa).
4. **Regla visual `35 / 30 / 35` (`~65.00 s`):**
   - **~35 % (`~22.5 s`) Fresa física:** ahogada en sopa (`S01`), diagnosticando base rota (`S02`), tiritando en refri (`S04`), defendiendo su corona verde (`S08`), probando corte en `3/4` (`S12`).
   - **~30 % (`~19.0 s`) *Food Porn* puro sin personaje (VO + *Jump Cuts*):** base (`S03a–c`), picos firmes (`S06a–c`), cubos de fresa al cazo (`S09a–b`), hervor espejo rubí (`S10`) + corte ASMR inicial (`S12`).
   - **~35 % (`~23.5 s`) Dúo Fresa + Don Limón:** queso ambiente vs crema fría (`S05`), gotas de acidez (`S07`), exprimida espejo (`S11`), debate (`S13`), robo de cucharada final (`S14`).
5. **Candado Crítico (`L17` + Estado C `berry_pop`) y Regla de Música:**
   - En Google Flow, **TODOS los `[VID]` llevan `NO background music`**. La música dinámica entra por **4 momentos desde ElevenLabs** en `assemble.py` (`MUSIC_CUES`).
   - Planos *Food Porn* (`S03`, `S06`, `S09`, `S10`) **NO** adjuntan personajes. Desde **`S11` en adelante**, encadenar **`Frame S10`/`S11`/`S12`/`S13`** (+ **`Frame S01`** en `S12` para callback del plato blanco).
6. **Checklist de Storyboard (`15/15` fotos aprobadas ANTES de animar `1` solo clip):**
   - [ ] `5` anclas + `15` fotos (`S01–S14` + `S01_END`), `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos.
   - [ ] Tercio inferior (`top > 1420 px`) libre para subtítulos; **cero caras** en fresas picadas/galletas/rebanadas; **cero textos** en moldes o jarras.
   - [ ] En `S12`, Fresa en **`3/4` hacia cámara** + **`0.0–0.8 s`** de silencio vocal inicial para ASMR puro del cuchillo y portada limpia sin subtítulo.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "La Fresa / El Fresón" (Estado Base Fresco)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit kitchen counter background, character filling 62% of the vertical frame height. A single chunky heart-shaped anthropomorphic fresh ripe strawberry, rich glossy ruby-red skin with natural golden seed freckles and a lively lush green leafy calyx crown on top of its head styled like expressive cool swept hair, Pixar-style 3D photorealistic rendering. Huge expressive glossy honey-brown eyes with bright circular catchlights, thick expressive dark eyebrows, lively charming mouth with neat white upper teeth and pink tongue, short strawberry-red arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm natural morning side light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista "Don Limón" (Verde Cítrico Gruñón)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01` *(para igualar exactamente la misma iluminación de cocina)*
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background from ANCHOR_01, character filling 48% of the vertical frame height. A single chunky anthropomorphic fresh Persian green lime (oval citrus shape with natural glossy dimpled bright green peel), Pixar-style 3D photorealistic rendering. Huge expressive skeptical eyes with bright circular catchlights, thick furrowed dark-green grumpy eyebrows, wry cynical mouth with neat upper teeth, short lime-green arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Arms crossed grumpily, warm natural morning side light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal — Tabla de Nogal Lisa (Sin Texto)
```text
Vertical 9:16, tight medium close-up of a sunlit rustic kitchen workstation. A thick, completely plain smooth dark walnut wooden cutting board (no engraved text, no logos) resting on a warm wooden counter, filling the lower foreground. Soft golden morning window light coming from the back-left with softly blurred green potted herbs and warm beige-brown tiled backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty board, no hands, no food, no text.
```

### `ANCHOR_02`: Estación de Fuego — Cazo Claro sobre Flama Azul
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of a heavy clean matte cream-white enameled saucepan sitting over a stainless steel gas burner with a subtle electric-blue gas flame ring underneath. Keep the exact same sunlit warm wooden kitchen background, window light from back-left, blurred potted green herbs, and warm beige-brown tiled backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty dry saucepan, no hands, no food, no text.
```

### `ANCHOR_03`: Estación de Prueba — Plato Blanco en Primer Plano (Callback `S01` = `S12–S14`)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight close-up eye-level shot focused closely on the top edge of a matte warm-white ceramic dessert plate resting on a warm rustic wooden table (plate edge filling only the bottom third, leaving large blurred golden sunlit kitchen background from ANCHOR_01 above). Soft golden morning window light from the left, 85mm f/2.0 lens, shallow creamy bokeh, photorealistic, empty plate, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`~65.00 s` · `14` clips -> `19` cortes)

| Clip Flow | Cortes `SHOTS` | Tipo (`35/30/35`) | Clip Flow | Adjuntar en `[+]` (`[IMG]`) | Guion humanizado con conectores (Paisa masculino / Limón seco) |
|---|---|---|---|---|---|
| **`S01`** | `S01` (`~5.0 s`) | Fresa física | `5 s` (`S01_END->S01`) | `CHARACTER_ANCHOR` + `ANCHOR_03` *(y `S01` -> `S01_END`)* | **Fresa:** *"¡AY, AVE MARÍA, ME ESTOY AHOGANDO! ¿Oye, hiciste cheesecake o sopa de yogur pues?!"* |
| **`S02`** | `S02` (`~4.5 s`) | Fresa física | `5 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Fresa:** *"Vea pues, ¿sabes por qué esa base se desarma como arena? Es que la armas al ojo, campeón."* |
| **`S03`** | `S03a` `1.4s`, `S03b` `1.4s`, `S03c` `1.5s` | **Food Porn VO** *(sin muñeco)* | `5 s` | `ANCHOR_01` | **Fresa (VO):** *"Hagamos una cosa: galleta bien molida, / mantequilla medida, / ¡y aplastas firme con vaso!"* |
| **`S04`** | `S04` (`~4.5 s`) | Fresa física | `5 s` | `CHARACTER_ANCHOR` | **Fresa:** *"Ojo pues: ¡quince minutos al frío! Porque si no endurece primero, la crema la rompe."* |
| **`S05`** | `S05` (`~5.0 s`) | **Dúo Fresa + Limón** | `5 s` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Fresa:** *"Y aquí viene el secreto: queso a temperatura ambiente."* **Limón:** *"¡Y crema helada, papá, o ni sube!"* |
| **`S06`** | `S06a` `1.4s`, `S06b` `1.4s`, `S06c` `1.5s` | **Food Porn VO** *(sin muñeco)* | `5 s` | `ANCHOR_01` | **Fresa (VO):** *"¿Sí me entiendes? Bates el queso suave, / levantas picos firmes, / ¡y mezclas sin bajarle el aire!"* |
| **`S07`** | `S07` (`~5.0 s`) | **Dúo Fresa + Limón** | `5 s` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | **Limón:** *"Sin mis gotas quedas más empalagoso que tu ex."* **Fresa:** *"¡Eh, ave maría, poquito que no es limonada!"* |
| **`S08`** | `S08` (`~4.8 s`) | Fresa física | `5 s` | `CHARACTER_ANCHOR` + `ANCHOR_01` | **Fresa:** *"¡NI POR EL BERRACO ME QUITAS LA CORONA! ¿O qué, vas a comprar mermelada falsa de frasco?"* |
| **`S09`** | `S09a` `1.7s`, `S09b` `1.8s` | **Food Porn VO** *(sin muñeco)* | `4 s` | `ANCHOR_02` | **Fresa (VO):** *"Ponga cuidado: fresas reales, azúcar y limón, / ¡cero agua y cero pintura roja!"* |
| **`S10`** | `S10` (`~4.8 s`) | **Food Porn VO** *(Estado C `berry_pop`)* | `5 s` | `Frame S09` | **Fresa (VO):** *"Déjelo hervir espesito hasta que saque este espejo rubí natural. Qué belleza, pues."* |
| **`S11`** | `S11` (`~4.8 s`) | **Dúo Estado C** | `5 s` | `Frame S10` + `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` | **Limón:** *"¡Soy limón, no esponja!"* **Fresa:** *"Aguanta mijo, que eso me deja brillando como espejo."* |
| **`S12`** | `S12` (`~5.2 s`) | **Clímax ASMR + Fresa `3/4`** | `5 s` (`0.8s` ASMR) | `Frame S11` + `Frame S01` | *(0.0–0.8 s ASMR corte limpio)* **Fresa:** *"¡Epa! ¿Viste ese corte? Firme como roca y ni una gota de sopa."* |
| **`S13`** | `S13` (`~4.5 s`) | **Dúo · Debate** | `5 s` | `Frame S12` + `CHARACTER_ANCHOR_2` | **Fresa:** *"Ahora sí confiesa sin pelear: ¿esto lleva grenetina o cuaja con pura crema?"* |
| **`S14`** | `S14` (`~4.5 s`) | **Dúo · Twist Robo** | `5 s` | `Frame S13` | **Fresa:** *"Eso sí, respeta cuatro horas—"* **Limón:** *"¡Llevaba escondido desde la base!"* **Fresa:** *"¡QUÉ PECAO, RATA CÍTRICA—!"* |

---

## 4. Prompts Exactos Plano por Plano (`Nano Banana Pro` -> `Omni 1.2 Flash`)

> **Regla operativa:** Genera y aprueba las **15 fotos** (`S01–S14` + `S01_END`) antes de animar `1` solo video. En `Omni 1.2 Flash`, prueba en `720p`, corrige conversacionalmente si falla *lip-sync* o dedos, y haz *upscale* a `1080p`. En **todos** los `[VID]` mantenemos `NO background music` para insertar la música por actos desde ElevenLabs en `assemble.py`.

---

### `S01` (`~5.0 s`) — HOOK DESASTRE: Ahogado en Sopa de Cheesecake
- **📎 Paso 1 — `[IMG S01]` (`Nano Banana Pro 9:16`, adjuntar `CHARACTER_ANCHOR` + `ANCHOR_03`):**
  ```text
  Vertical 9:16, tight hero close-up portrait (85mm f/1.8 lens, shallow creamy bokeh), keeping the warm sunlit kitchen lighting and white ceramic dessert plate edge in the bottom third from ANCHOR_03. On the plate sits a collapsed runny white liquid cheesecake mess puddle with soggy broken beige cookie crumbs floating inside (NO extra faces). Filling 58% of the center frame, our plump ruby-red strawberry character from CHARACTER_ANCHOR is submerged waist-deep inside the runny white cheesecake soup with thick white drips splashing onto its cheeks and a shiny silver dessert spoon pushing down beside its shoulder: huge wide panicked eyes, dripping green leafy crown hair, mouth wide open screaming in comedic terror, strictly 2 red arms waving wildly above the white soup (4 fingers per hand, NO extra limbs, leave lower legs hidden in the puddle). Photorealistic, no text.
  ```
- **📎 Paso 2 — `[IMG S01_END]` (`Nano Banana Pro 9:16`, adjuntar **`S01` aprobada**):**
  ```text
  Keep the exact same ruby-red strawberry character submerged in the collapsed runny white cheesecake soup puddle with white drips on its cheeks, same spoon beside its shoulder, same white plate and sunlit kitchen from S01. Move the camera noticeably closer into an intense tight hero close-up focused on the strawberry's panicked screaming face and ruffled leafy green crown: mouth open even wider mid-scream, panicked raised eyebrows, both 4-finger hands splashed with white cream waving urgently in distress. Photorealistic, no text.
  ```
- **`[VID S01]` (`Omni 1.2 Flash`, `5 s`, `Frames`: `Start = S01_END` · `End = S01`):**
  ```text
  Camera: fast dramatic handheld pull-back zoom-out reveal starting tight on the strawberry character's screaming wide-open face and zooming out smoothly with slight panicked shake from 0.0s to 0.8s to reveal the runny collapsed cheesecake soup puddle and silver spoon on the white plate below. Anchor lock: the strawberry character MUST stay submerged waist-deep in the sloppy white liquid puddle from start to end without standing on solid cake. Action: IMMEDIATELY at 0.0s the strawberry character thrashes both arms frantically splashing tiny thick white cream drops while kicking weakly inside the soup puddle. Voice starts IMMEDIATELY at 0.0s at full explosive volume: warm charismatic young adult Colombian Paisa (Medellín) male voice screaming loudly in pure comedic panic with melodic paisa cadence and tight lip-sync: "¡AY, AVE MARÍA, ME ESTOY AHOGANDO! ¿Oye, hiciste cheesecake o sopa de yogur pues?!" Audio: loud explosive panicked male scream from frame 0 + wet thick creamy splash and spoon clink, NO silence at start, NO background music, NO subtitles, NO text. STRICTLY DO NOT turn the soup solid, NO extra arms, NO faces on background crumbs.
  ```

---

### `S02` (`~4.5 s`) — Diagnóstico: La Base Armada al Ojo
- **📎 ADJUNTAR EN `[+]` (`[IMG S02]`):** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG S02]`:**
  ```text
  Vertical 9:16, tight medium close-up on the plain dark walnut cutting board from ANCHOR_01 (no engraved text). Standing upright in the right foreground filling 54% of frame height, the ruby-red strawberry character from CHARACTER_ANCHOR stands with both hands on its hips and exasperated raised eyebrows, pointing cheekily toward the center-left where a messy dry pile of crumbled beige Maria biscuits spills loosely out of an unlatched stainless steel springform cake ring (dry loose sand-like crumbs failing to hold together) beside a small clear glass bowl of melted golden butter and a digital kitchen scale with blank screen (NO text, NO numbers). Warm morning window light, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S02]` (`Omni 1.2 Flash`, `5 s`, `Start = S02`):**
  ```text
  Camera: subtle lively handheld kitchen push-in drifting smoothly closer toward the crumbling dry cookie base and the strawberry character's expressive face. Anchor lock: the strawberry character stays standing firmly on the right side of the walnut board, strictly 2 arms and 2 legs, tilting its head playfully and gesturing emphatically with its right 4-finger hand toward the loose crumbs. Action: a small crumble of dry biscuit dust slides weakly off the loose cake ring edge on the left while the strawberry character shakes its leafy green hair in disbelief. Voice starts at 0.15s: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, sharp witty conversational tone with natural melodic paisa inflection, tight lip-sync speaking: "Vea pues, ¿sabes por qué esa base se desarma como arena? Es que la armas al ojo, campeón." Audio: subtle dry crumbly biscuit rustle and clean cozy kitchen room tone only, NO background music, NO subtitles, NO text. STRICTLY NO text on scale, NO extra fingers or limbs.
  ```

---

### `S03` (`~4.3 s` en `3` jump-cuts `S03a/S03b/S03c`) — FOOD PORN VO: Base Compacta (SIN Personaje)
- **📎 ADJUNTAR EN `[+]` (`[IMG S03]`):** `ANCHOR_01` *(PROHIBIDO adjuntar `CHARACTER_ANCHOR`)*
- **`[IMG S03]`:**
  ```text
  Vertical 9:16, tight overhead-angled food-porn macro close-up on the plain walnut board from ANCHOR_01 (strictly NO animated characters, NO faces anywhere). Center frame holds a crystal-clear glass bowl filled with finely crushed golden-beige Maria biscuit crumbs; poised 2cm above the crumbs on the left, a faceless human hand holds a wooden rolling pin ready to crush larger biscuit pieces, while on the right another faceless human hand tilts a small clear glass pitcher pouring the very first glistening golden drop of melted butter toward the crumbs, beside an empty round springform pan and a flat-bottomed clear drinking glass. Warm golden morning backlight, 85mm f/2.0 lens, hyper-realistic food photography, no text.
  ```
- **`[VID S03]` (`Omni 1.2 Flash`, `5 s`, `Start = S03` — `3` beats con micro-pausas para `S03a/S03b/S03c`):**
  ```text
  Camera: crisp dynamic macro kitchen camera performing three tight rhythmic micro push-ins synced to three rapid prep beats (0.0-1.6s, 1.7-3.1s, 3.2-4.8s). Strictly NO characters in frame. Action: (0.0-1.6s) faceless human hands press down firmly with the wooden rolling pin crushing golden biscuits into ultra-fine sandy crumbs; (1.7-3.1s) the glass pitcher tilts smoothly pouring a rich glossy golden stream of melted butter into the fine crumbs as they darken appetizingly; (3.2-4.8s) hands use the flat-bottomed drinking glass to press and pack the buttered biscuit crust tight, flat, and compact across the bottom of the springform pan. Voice-over starts at 0.15s in three crisp distinct conversational phrases with clean 0.25s pauses between them: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice speaking briskly off-screen: "Hagamos una cosa: galleta bien molida... [0.25s pause] mantequilla medida... [0.25s pause] ¡y aplastas firme con vaso!" Audio: crisp dry cookie crunch, silky warm butter pour, and solid glass-thump pressing crust foley only, NO background music, NO subtitles, NO text.
  ```

---

### `S04` (`~4.5 s`) — Fresa Tiritando en la Nevera (`15 min`)
- **📎 ADJUNTAR EN `[+]` (`[IMG S04]`):** `CHARACTER_ANCHOR`
- **`[IMG S04]`:**
  ```text
  Vertical 9:16, tight eye-level close-up inside an open softly lit modern stainless-steel refrigerator shelf bathed in crisp cool pale-blue interior fridge light (warm blurred kitchen faintly visible outside the door edge on the left). Filling 56% of the center-right frame, our ruby-red strawberry character from CHARACTER_ANCHOR stands on the clean glass fridge shelf hugging both 4-finger arms tightly around its chest, shivering violently with frosty white breath mist, raised freezing eyebrows, and delicate tiny frost sparkles dusting its leafy green crown. Beside it on the left sits the stainless steel springform pan holding the neatly packed, firm, flat golden biscuit crust chilling cleanly (NO text, NO faces on pan). 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S04]` (`Omni 1.2 Flash`, `5 s`, `Start = S04`):**
  ```text
  Camera: tight handheld camera with subtle chilly shiver micro-vibration pushing gently toward the freezing strawberry character. Anchor lock: the packed biscuit crust pan sits steady on the glass shelf on the left, cool fridge light illuminates the scene. Action: the strawberry character shivers continuously from head to toe, rubbing its own arms and exhaling tiny visible puffs of cold white mist as its teeth chatter comedically while tapping the firm chilled pan edge once. Voice starts at 0.15s: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, shivering comedic delivery turning clear and emphatic, tight lip-sync speaking: "Ojo pues: ¡quince minutos al frío! Porque si no endurece primero, la crema la rompe." Audio: crisp cold air hum, comedic teeth chatter, and solid tap on cold metal pan only, NO background music, NO subtitles, NO text. STRICTLY NO extra arms or legs.
  ```

---

### `S05` (`~5.0 s`) — DÚO: Queso Ambiente vs Crema Helada
- **📎 ADJUNTAR EN `[+]` (`[IMG S05]`):** `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`
- **`[IMG S05]`:**
  ```text
  Vertical 9:16, tight two-character medium close-up on the plain walnut board from ANCHOR_01. On the left foreground (55% height), our ruby-red strawberry character from CHARACTER_ANCHOR leans excitedly toward a glossy smooth brick of soft room-temperature cream cheese resting in a small glass bowl, pointing cleanly with one 4-finger hand. On the right foreground (46% height), the grumpy green Persian lime character "Don Limón" from CHARACTER_ANCHOR_2 stands with furrowed eyebrows and arms crossed smugly beside a chilled stainless steel bowl and a cold heavy-cream glass carafe beaded with fresh ice-cold condensation droplets (strictly NO text or labels on carafe, strictly 2 arms and 2 legs per character with NO merged limbs). Warm morning window light, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S05]` (`Omni 1.2 Flash`, `5 s`, `Start = S05`):**
  ```text
  Camera: lively subtle handheld push-in balanced between both characters on the walnut board. Anchor lock: the strawberry character stays on the left beside the cream cheese, and the green lime character Don Limón stays on the right beside the condensation-beaded cream carafe; strictly 2 arms and 2 legs each. Action: (0.0-2.7s) the strawberry character smiles brightly pointing at the soft cream cheese while speaking first; (2.8-4.9s) Don Limón uncrosses one arm to tap the cold frosted bowl knowingly with a grumpy smug smirk as he interrupts. Two clearly contrasting male voices with tight lip-sync: (0.15-2.65s) warm charismatic young adult Colombian Paisa (Medellín) male voice: "Y aquí viene el secreto: queso a temperatura ambiente." Immediately at (2.75-4.85s) distinctive deeper grumpy dry mature Latin American Spanish male voice: "¡Y crema helada, papá, o ni sube!" Audio: soft finger tap on chilled metal bowl and cozy room tone only, NO background music, NO subtitles, NO text.
  ```

---

### `S06` (`~4.3 s` en `3` jump-cuts `S06a/S06b/S06c`) — FOOD PORN VO: Picos Firmes y Envolvente (SIN Personaje)
- **📎 ADJUNTAR EN `[+]` (`[IMG S06]`):** `ANCHOR_01` *(PROHIBIDO adjuntar personajes)*
- **`[IMG S06]`:**
  ```text
  Vertical 9:16, tight food-porn macro close-up on the sunlit counter from ANCHOR_01 (strictly NO animated characters, NO faces). Center frame holds a spotless clear glass mixing bowl of snowy-white whipped heavy cream with stainless steel electric hand-mixer beaters lifting upward to reveal a sharp glossy stiff peak holding its shape crisply; beside it sits a second bowl of silky smooth whipped cream cheese and a clean white silicone spatula ready to fold gently. Crisp morning window highlights showing pure snowy-white dairy texture, 85mm f/2.0 lens, hyper-realistic food photography, no text.
  ```
- **`[VID S06]` (`Omni 1.2 Flash`, `5 s`, `Start = S06` — `3` beats con micro-pausas para `S06a/S06b/S06c`):**
  ```text
  Camera: crisp appetizing food-porn macro camera performing three quick rhythmic push-ins across three pure dairy texture beats. Strictly NO characters in frame. Action: (0.0-1.6s) the silicone spatula swirls silky glossy whipped cream cheese smoothly in a creamy ribbon; (1.7-3.1s) the stainless beaters lift cleanly out of the whipped cream leaving tall glossy snowy-white stiff peaks standing straight up without drooping; (3.2-4.8s) the silicone spatula gently folds the snowy whipped cream over the cream cheese in slow airy swoops preserving fluffy volume. Voice-over starts at 0.15s in three crisp conversational phrases with 0.25s pauses: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice speaking briskly off-screen: "¿Sí me entiendes? Bates el queso suave... [0.25s pause] levantas picos firmes... [0.25s pause] ¡y mezclas sin bajarle el aire!" Audio: creamy soft whisking, crisp stiff-cream lift, and velvety spatula fold ASMR sound only, NO background music, NO subtitles, NO text.
  ```

---

### `S07` (`~5.0 s`) — DÚO: Choque de Acidez (Limón vs Empalague)
- **📎 ADJUNTAR EN `[+]` (`[IMG S07]`):** `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01`
- **`[IMG S07]`:**
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut counter from ANCHOR_01. Center frame holds the stainless steel springform pan filled neatly with thick, silky, pure snowy-white cheesecake cream smoothed flat on top (resting over the chilled biscuit crust inside the rim). Standing on the right edge (48% height), the grumpy green lime character Don Limón holds a tiny stainless spoon of fresh lemon juice smugly above the cream, raising one eyebrow cheekily; standing on the left edge (56% height), our ruby-red strawberry character raises one 4-finger hand in an urgent comedic "just a drop!" pinch gesture with skeptical narrowed eyes. Strictly 2 arms and 2 legs each, NO extra limbs, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S07]` (`Omni 1.2 Flash`, `5 s`, `Start = S07`):**
  ```text
  Camera: playful energetic handheld close-up easing subtly between Don Limón's smug face and the strawberry character's warning hand. Anchor lock: the snowy-white cheesecake pan stays steady in the center, strawberry on the left, Don Limón on the right. Action: (0.0-2.5s) Don Limón tilts the tiny spoon smugly letting three tiny bright drops of clear lemon juice fall delicately onto the white cream while smirking; (2.6-4.9s) the strawberry character leans in quickly blocking the spoon with a pinched "tiny bit only!" finger gesture and expressive paisa eye-roll. Two clearly contrasting male voices with tight lip-sync: (0.15-2.45s) distinctive deeper grumpy dry mature Latin American Spanish male voice: "Sin mis gotas quedas más empalagoso que tu ex." Immediately at (2.55-4.85s) warm charismatic young adult Colombian Paisa (Medellín) male voice: "¡Eh, ave maría, poquito que no es limonada!" Audio: delicate tiny liquid drop plinks and quiet kitchen room tone only, NO background music, NO subtitles, NO text.
  ```

---

### `S08` (`~4.8 s`) — Fresa Sufriendo: ¡Ni Por el Berraco Me Quitas la Corona!
- **📎 ADJUNTAR EN `[+]` (`[IMG S08]`):** `CHARACTER_ANCHOR` + `ANCHOR_01`
- **`[IMG S08]`:**
  ```text
  Vertical 9:16, tight hero close-up on the plain dark walnut cutting board from ANCHOR_01. Filling 58% of the center-right frame, our ruby-red strawberry character from CHARACTER_ANCHOR pulls its head sharply back in outrage while tightly clutching its lush leafy green crown hair with its left 4-finger hand and pointing furiously with its right index finger, because a faceless human hand entering from the top-left gently pinches the very tip of its leafy green crown trying to hull/pluck it off! On the left of the walnut board sit fresh ripe whole red strawberries (plain inanimate fruit, strictly NO faces, NO eyes, NO limbs) beside a small paring knife lying flat. 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S08]` (`Omni 1.2 Flash`, `5 s`, `Start = S08`):**
  ```text
  Camera: quick dynamic comedic push-in toward the outraged strawberry character protecting its leafy green crown. Anchor lock: the strawberry character keeps both feet planted on the walnut board with strictly 2 arms and 2 legs while plain faceless strawberries sit on the left. Action: at 0.15s the strawberry character slaps the human fingers lightly away from its green leafy crown, ruffles its leaves indignantly, and points straight into the camera lens as the human hand pulls back quickly to the upper-left. Voice starts immediately at 0.1s with fiery comedic paisa indignation: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, loud animated comedic protest, tight lip-sync speaking: "¡NI POR EL BERRACO ME QUITAS LA CORONA! ¿O qué, vas a comprar mermelada falsa de frasco?" Audio: brisk leaf rustle, light comedic slap, and clean room tone only, NO background music, NO subtitles, NO text. STRICTLY NO faces on board strawberries, NO extra arms.
  ```

---

### `S09` (`~3.5 s` en `2` jump-cuts `S09a/S09b`) — FOOD PORN VO: Fresas + Azúcar + Limón (SIN Agua)
- **📎 ADJUNTAR EN `[+]` (`[IMG S09]`):** `ANCHOR_02` *(PROHIBIDO adjuntar personajes)*
- **`[IMG S09]`:**
  ```text
  Vertical 9:16, tight angled food-porn close-up over the clean cream-white enameled saucepan on the low blue gas flame from ANCHOR_02 (strictly NO animated characters, NO faces). Inside the dry heated saucepan lie glistening freshly chopped bright ruby-red fresh strawberry cubes (plain inanimate fruit cubes, NO faces), while above the rim one faceless human hand tilts a small wooden board dropping more diced red strawberries in and a second hand sprinkles sparkling white granulated sugar crystals + a squeeze of fresh lemon juice mid-air into the pan (NO water pitcher, NO artificial food coloring). Warm morning rim light, 85mm f/2.0 lens, hyper-realistic food photography, no text.
  ```
- **`[VID S09]` (`Omni 1.2 Flash`, `4 s`, `Start = S09` — `2` beats claros para `S09a/S09b`):**
  ```text
  Camera: dynamic appetizing macro kitchen camera with two snappy rhythmic beats (0.0-1.9s, 2.0-3.9s). Strictly NO characters in frame. Action: (0.0-1.9s) crisp diced bright red strawberry cubes tumble cleanly off the wooden board edge into the warm saucepan with tiny natural berry juice drops; (2.0-3.9s) sparkling white sugar crystals rain down onto the ruby strawberry cubes followed by a crisp spritz of fresh lemon juice hitting the warm fruit and releasing a soft delicate sizzle and glossy crimson moisture (zero water added). Voice-over starts at 0.15s in two punchy conversational phrases with a 0.25s pause between them: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice speaking enthusiastically off-screen: "Ponga cuidado: fresas reales, azúcar y limón... [0.25s pause] ¡cero agua y cero pintura roja!" Audio: crisp soft fruit drop, crystalline sugar rain, and bright fresh citrus sizzle foley only, NO background music, NO subtitles, NO text.
  ```

---

### `S10` (`~4.8 s`) — ESTADO C (`berry_pop`): Macro POV Compota Rubí Espejo
- **📎 ADJUNTAR EN `[+]` (`[IMG S10]`):** `Frame S09` *(SIN personajes · mantiene exactamente la misma ollita y luz)*
- **`[IMG S10]`:**
  ```text
  Vertical 9:16, extreme macro food-porn close-up right at the rim of the cream-white enameled saucepan from Frame S09 over a low gas flame (strictly NO animated characters, NO faces). Inside the pan, the natural strawberry compote has reduced into a thick, voluptuous, ultra-glossy mirror-shine deep ruby-red glaze swirling with tender jewel-like ruby strawberry chunks and slow thick glossy bubbles catching crisp white morning window specular highlights. A shiny stainless steel spoon lifts slowly out of the glaze letting a velvety thick ruby ribbon coat the back of the spoon like liquid glass. Shallow depth of field, hyper-realistic food cinematography, no text.
  ```
- **`[VID S10]` (`Omni 1.2 Flash`, `5 s`, `Start = S10`):**
  ```text
  Camera: hypnotic slow cinematic macro glide pushing closer across the bubbling mirror-gloss ruby-red strawberry glaze and rising shiny spoon. Strictly NO characters in frame. Action: thick slow jewel-like ruby-red bubbles pop lazily inside the velvety natural strawberry compote while the silver spoon lifts smoothly and tilts slightly, pouring a luxurious silky ribbon of mirror-gloss ruby glaze back over the rich berry surface with crisp glistening specular window reflections and faint aromatic steam. Voice-over starts at 0.2s: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, mesmerized admiring paisa tone speaking clearly off-screen: "Déjelo hervir espesito hasta que saque este espejo rubí natural. Qué belleza, pues." Audio: ultra-crisp close-up thick syrupy bubble ASMR simmer and velvety spoon drip only, NO background music, NO subtitles, NO text.
  ```

---

### `S11` (`~4.8 s`) — DÚO ESTADO C: Exprimida Final + Reflejo Espejo (`L17`)
- **📎 ADJUNTAR EN `[+]` (`[IMG S11]`):** **`Frame S10`** *(brillo rubí espejo exacto)* + `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2`
- **`[IMG S11]`:**
  ```text
  Vertical 9:16, tight medium close-up on the sunlit walnut counter from Frame S10 / ANCHOR_01. Center-lower frame sits the unmolded tall snowy-white cheesecake on a serving stand, NOW gloriously topped with a thick, smooth, ultra-glossy mirror-shine deep ruby-red strawberry compote from Frame S10 cascading slightly with rich berry chunks along the crisp top edge (contrast of pure snowy-white cream layer over firm golden biscuit base). Standing proudly on the left (52% height), our ruby-red strawberry character adjusts its leafy green crown smugly looking down at its reflection in the shiny ruby glaze; standing on the right (45% height), the green lime character Don Limón winces comedically as a faceless human hand above gently squeezes one final drop of lime sheen near the glaze. Strictly 2 arms and 2 legs each, 85mm f/2.0 lens, photorealistic, no text.
  ```
- **`[VID S11]` (`Omni 1.2 Flash`, `5 s`, `Start = S11`):**
  ```text
  Camera: lively comedic handheld push-in moving smoothly closer to both characters flanking the mirror-glazed cheesecake. Anchor lock: the tall snowy-white cheesecake with mirror-gloss ruby-red strawberry compote topping stays gleaming in the center, strawberry on the left, Don Limón on the right. Action: (0.0-2.1s) Don Limón shakes his little arms and squints dramatically as the last sparkling citrus drop lands toward the ruby compote; (2.2-4.8s) the strawberry character smooths its leafy green crown proudly smiling toward its mirror reflection on the glossy red top. Two clearly contrasting male voices with tight lip-sync: (0.15-2.05s) distinctive deeper grumpy dry mature Latin American Spanish male voice: "¡Soy limón, no esponja!" Immediately at (2.15-4.8s) warm charismatic young adult Colombian Paisa (Medellín) male voice: "Aguanta mijo, que eso me deja brillando como espejo." Audio: crisp citrus squeeze squirt and cozy kitchen room tone only, NO background music, NO subtitles, NO text.
  ```

---

### `S12` (`~5.2 s`) — LA PRUEBA DE FUEGO: Corte ASMR + Fresa `3/4` (Callback `S01`)
- **📎 ADJUNTAR EN `[+]` (`[IMG S12]`):** **`Frame S11`** *(cheesecake blanco puro + compota espejo rubí)* + **`Frame S01`** *(mismo plato blanco, mesa y cocina del segundo `0.0`)* — **PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo**
- **`[IMG S12]`:**
  ```text
  Vertical 9:16, exact same tight hero close-up framing (85mm lens), morning window lighting, blurred wooden kitchen background, and matte warm-white ceramic dessert plate in the bottom third from Frame S01 (NO puddle, NO soup, spotless clean plate). On the left-center of the plate stands ONE tall, razor-sharp, picture-perfect triangular slice of no-bake strawberry cheesecake matching Frame S11: firm compact golden biscuit crust on the bottom, thick pure snowy-white cloud-smooth cream cheese layer holding razor-clean vertical edges without drooping a single millimeter, crowned with lush glistening mirror-shine deep ruby-red strawberry compote (NO faces on slice). A clean shiny stainless steel cake knife rests poised right against the cleanly cut edge. Standing proudly on the right side of the plate (filling 50% of frame height, body and triumphant smiling face turned 3/4 directly toward camera—NOT strict 90-degree side profile—one hand on hip and other hand gesturing toward the spotless slice, strictly 2 arms, 2 legs). Photorealistic, no text.
  ```
- **`[VID S12]` (`Omni 1.2 Flash`, `5 s`, `Start = S12` — `0.0–0.8 s` ASMR puro):**
  ```text
  Camera: smooth luxurious cinematic push-in glide closely tracking the clean cake knife pulling gently away from the perfect three-layer cheesecake slice during the first 0.8s, then easing smoothly toward the strawberry character's triumphant 3/4 face. Anchor lock: the tall cheesecake slice stays razor-sharp, firm, and rock-solid on the spotless dry white plate with zero liquid leak; the strawberry character stays in 3/4 angle on the right. Action: during the first 0.8 seconds (vocal silence), the clean stainless knife glides smoothly outward leaving the glossy ruby glaze and pure white cream standing tall and firm like velvet architecture while the biscuit crust gives one tiny crisp settle; at 0.85s the strawberry character winks proudly, taps the firm cream side lightly, and speaks clearly toward camera. Voice starts at 0.85s: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, triumphant smug paisa tone, tight lip-sync speaking: "¡Epa! ¿Viste ese corte? Firme como roca y ni una gota de sopa." Audio: 0.0–0.8s ULTRA-CRISP clean knife-glide velvet cut and firm biscuit micro-crunch ASMR sound alone, then dry confident male voice, NO background music, NO subtitles, NO text. STRICTLY DO NOT melt or slump the slice, DO NOT rotate character to 90-degree profile.
  ```

---

### `S13` (`~4.5 s`) — FALSO FINAL: Pregunta Polarizante de Postres
- **📎 ADJUNTAR EN `[+]` (`[IMG S13]`):** **`Frame S12`** *(plato blanco, rebanada perfecta 3 capas, Fresa y luz)* + **`CHARACTER_ANCHOR_2`**
- **`[IMG S13]`:**
  ```text
  Vertical 9:16, keeping the exact same sunlit blurred kitchen background, spotless white plate in the bottom third, and razor-sharp three-layer cheesecake slice on the left-center from Frame S12 (NO knife in frame). Standing proudly on the right side of the plate (50% height), the ruby-red strawberry character points its right index finger straight at the camera lens with a playful challenging grin while resting its left hand on its hip; standing just behind-left beside the slice (42% height), the green lime character Don Limón crosses both arms nodding deadpan serious toward camera. Strictly 2 arms and 2 legs per character, NO extra limbs, 85mm f/1.8 lens, photorealistic, no text.
  ```
- **`[VID S13]` (`Omni 1.2 Flash`, `5 s`, `Start = S13`):**
  ```text
  Camera: smooth confident comedic push-in gliding closer toward the strawberry character's pointing finger and challenging grin while keeping Don Limón nodding deadpan in frame. Anchor lock: same spotless plate, three-layer cheesecake slice, and positions of both characters. Action: the strawberry character leans forward playfully wagging its pointing index finger squarely at the viewer as it poses the debate question, while Don Limón raises one thick green eyebrow skeptically. Voice starts at 0.15s: same consistent warm charismatic young adult Colombian Paisa (Medellín) male voice, playful teasing conversational tone, tight lip-sync speaking: "Ahora sí confiesa sin pelear: ¿esto lleva grenetina o cuaja con pura crema?" Audio: clean quiet kitchen room tone and dry crisp voice only, NO background music, NO subtitles, NO text.
  ```

---

### `S14` (`~4.5 s`) — TWIST PROPIO (Arquetipo Dúo/Robo): El Ladrón de Cucharada
- **📎 ADJUNTAR EN `[+]` (`[IMG S14]`):** **`Frame S13`** *(exactamente mismo plato, luz, Fresa y Don Limón)*
- **`[IMG S14]`:**
  ```text
  Vertical 9:16, exact same tight close-up framing, morning lighting, spotless white plate, and three-layer ruby-glazed cheesecake slice from Frame S13—EXCEPT the very front pointed tip of the cheesecake slice now has a clean rounded spoonful scoop neatly missing! Standing beside the slice on the left, the green lime character Don Limón holds a shiny silver dessert spoon heaped with the stolen snowy-white cheesecake and ruby berry bite right up to his blissfully smirking mouth with eyes half-closed in guilty pleasure. Beside him on the right, our ruby-red strawberry character whips its head toward Don Limón with huge outraged wide-open eyes, bristling leafy green hair, and mouth wide open mid-outburst (strictly 2 arms, 2 legs each, NO extra limbs). 85mm f/1.8 lens, photorealistic, no text.
  ```
- **`[VID S14]` (`Omni 1.2 Flash`, `5 s`, `Start = S14` — ping-pong cómico):**
  ```text
  Camera: rapid comedic push-in snap toward Don Limón's guilty bite and the strawberry character's explosive reaction at the end. Anchor lock: same white plate and scooped cheesecake slice; Don Limón holds the loaded spoon on the left, strawberry character stands on the right. Action: (0.0-1.45s) the strawberry character starts shaking a bossy finger at camera; (1.5-3.2s) it turns and catches Don Limón cheekily taking a blissful bite off the stolen spoonful while he shrugs innocently; (3.25-4.8s) the strawberry character flares its arms in hilarious outrage cut mid-yell. Two clearly contrasting male voices with snappy comedic timing and tight lip-sync: (0.10-1.40s) warm charismatic young adult Colombian Paisa (Medellín) male voice: "Eso sí, respeta cuatro horas—" (1.50-3.20s) distinctive deeper grumpy dry mature Latin American Spanish male voice speaking smugly around a bite: "¡Llevaba escondido desde la base!" (3.25-4.75s) loud outraged comedic paisa male yell cut sharply at end: "¡QUÉ PECAO, RATA CÍTRICA—!" Audio: crisp ceramic spoon clink, satisfied comedic mmm-bite, and snappy yell cutoff only, NO background music, NO subtitles, NO text.
  ```

---

## 5. Prompts de Música por 4 Momentos para ElevenLabs (`assets/music_01..04.mp3`)

> Genera estos **4 clips instrumentales** en **ElevenLabs Music** (sin letra, sin vocales que pisen la voz) y guárdalos en `projects/P018_cheesecake_fresa_sin_horno/assets/`. `assemble.py` ya viene pre-cableado con EQ vocal (`2600 Hz`, `-4.5 dB`), *fades* y silencio total sobre el corte ASMR de `S12` (`50.5–51.5 s`).

1. **`assets/music_01_hook.mp3` (`6 s` · para `0.00–5.00 s` Hook Desastre `S01`):**
   ```text
   6-second comedic chaotic kitchen cartoon pizzicato strings and quirky upright bass cue, fast frantic bouncy tempo 135 BPM, playful panic cartoon energy with crisp dry acoustic percussion, ending on a clean abrupt comic hit at 5 seconds, instrumental only, no vocals, dry tight mix.
   ```
2. **`assets/music_02_groove.mp3` (`40 s` · para `5.00–40.90 s` Ciencia + Jump-Cuts `S02–S09b`):**
   ```text
   40-second upbeat cheeky modern cooking show groove, light Latin bossa-funk acoustic guitar plucks, warm bouncy upright bass, crisp subtle shaker and playful marimba accents, 112 BPM, warm mid-cut friendly mix that leaves lots of space for voice-over, rhythmic and mischievous, instrumental only, no vocals, no heavy brass.
   ```
3. **`assets/music_03_climax.mp3` (`22 s` · para `40.90–60.20 s` Compota Espejo + Corte + Debate `S10–S13`):**
   ```text
   22-second warm luxurious gourmet dessert reveal soundtrack, sparkling felt piano arpeggios, silky warm pizzicato-to-legato strings swell, uplifting triumphant feel-good culinary magic at 105 BPM, sparkling clean highs without muddying human speech, instrumental only, no vocals.
   ```
4. **`assets/music_04_sting.mp3` (`6 s` · para `60.20–65.00 s` Twist Robo de Don Limón `S14`):**
   ```text
   6-second sneaky comedic cartoon tip-toe bassline for 1.5 seconds followed by a crisp humorous record-scratch stop and cheeky muted trombone/percussion comic sting at 3.5 seconds, clean dry comedic ending, instrumental only, no vocals.
   ```

---

## 6. Flujo de Sincronización Minuciosa (Flow + Voz Paisa ElevenLabs + Música)

```bash
# 1. Guardar S01.mp4 .. S14.mp4 de Google Flow en projects/P018_cheesecake_fresa_sin_horno/assets_flow/

# 2. Respaldo inmutable en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/P018_cheesecake_fresa_sin_horno

# 3. Etalonaje adaptativo DULCE (`pale_pop` en S01–S09 y `berry_pop` desde S10!)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/P018_cheesecake_fresa_sin_horno --preset inteligente_dulce --golden-from 10 --stats

# 4. Calibración acústica (250–3500 Hz), grillas 25/50/75% y stems WAV listos en .calibration/wavs/
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/P018_cheesecake_fresa_sin_horno
```

### Cómo aplicar tu voz paisa masculina de ElevenLabs con sincronización exacta:
1. **Planos con boca en cámara (`S01, S02, S04, S05, S07, S08, S11, S12, S13, S14`):**
   - Toma los `.wav` ya extraídos automáticamente en `.calibration/wavs/SXX.wav` y pásalos por **ElevenLabs Voice Changer (Speech-to-Speech)** usando tu voz paisa masculina (conserva el *lip-sync* exacto frame a frame de Flow!).
   - En dúos (`S05, S07, S11, S13, S14`), si quieres dejar a **Don Limón** con su voz gruñona original de Flow y convertir solo las intervenciones de **La Fresa**, recorta el tramo temporal exacto de La Fresa en `VOICE_TRACKS` de `assemble.py`!
2. **Planos *Food Porn* sin boca (`S03, S06, S09, S10`):**
   - Genera directo en **ElevenLabs Text-to-Speech** con tu voz paisa masculina (`assets/voice_S03.mp3`, `voice_S06.mp3`, `voice_S09.mp3`, `voice_S10.mp3`).
   - En `assemble.py`, baja `SHOT_VOL_OVERRIDES` de `S03a–c`, `S06a–c`, `S09a–b`, `S10` a `"0.28"` (para conservar intacto el Foley de galletas, batidora y burbujas de Flow por debajo!) mientras entra `VOICE_TRACKS` al `"1.00"` (normalizado automáticamente a `-14.5 LUFS` con `atempo` si hace falta ajuste fino).
3. **Ensamblaje, check y render final:**
   ```bash
   python3 projects/P018_cheesecake_fresa_sin_horno/assemble.py
   npx hyperframes check projects/P018_cheesecake_fresa_sin_horno
   npx hyperframes render projects/P018_cheesecake_fresa_sin_horno --quality delivery --output projects/P018_cheesecake_fresa_sin_horno/renders/P018_cheesecake_fresa_final.mp4
   python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/P018_cheesecake_fresa_sin_horno/renders/P018_cheesecake_fresa_final.mp4
   ```
