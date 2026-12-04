# Guía Maestra de Generación en Google Flow — Episodio `[CÓDIGO]`: [TÍTULO DEL EPISODIO]

- **Fecha:** [YYYY-MM-DD]
- **Skill / Formato:** **Personajes Cocina 3D · Formato 3 (*De Desastre a Leyenda · Storytelling Culinario*)**
- **Motor de Producción:** **Nano Banana Pro (9:16)** + **Gemini Omni 1.2 Flash en Google Flow** (clips modulares de **4–6 s** con `Frames`, borrador `720p` -> edición conversacional si hace falta -> upscale a `1080p`) + **HyperFrames**.
- **Proyecto HyperFrames asociado:** `projects/[NOMBRE_PROYECTO]/`
- **Duración objetivo:** **`48.00 – 53.00 segundos`** *(meta Facebook `100K–500K` · modo turbo `38–46 s` · `14–16` cortes incluyendo *jump-cuts* `S04a/b/c` y `S08a/b` · `1080×1920` a `30 fps` · sin música en Flow)*
- **Etalonaje recomendado (`color_grade.py`):** `--preset inteligente` *(salados: `golden_pop`)* o `--preset inteligente_dulce` *(postres/frutas/cremas: `berry_pop`)* · `--golden-from S[XX]`
- **Dinámica narrativa elegida (`L35`):** `[⚔️ Duelo Casero vs. Perfecto | 🚨 Policía de la Cocina | 🤫 Ingrediente Secreto Oculto | 💸 Precio Calle/Cine vs. Casa]`
- **Hook Visual en MUTE (`HOOK_BANNER`, `0.0–2.5 s`):** `"[3–5 PALABRAS EN MAYÚSCULAS]"` *(ej. `¿SE TE PEGA EL HUEVO?`)*

---

## 1. Biblia del Episodio y Filtro `100K–500K` (`L20`, `L29–L36`)

1. **Despensa diaria + `1` Villano + `1` Truco "Imposible" (Test de WhatsApp):** Define el fracaso visceral del plato y el **único truco contraintuitivo** contable en 1 frase por WhatsApp (cero recetarios largos de 8 ingredientes; prohibido reciclar gags previos como *toallita en hombros* o *calcetín/suela*).
2. **Filtro Obligatorio de Portada `100K` (`L34` — antes de animar `S01`):** Elegir **Encuadre A (*Efecto Maíz `75K`*: `80–85 %` rostro gritando boca abierta)** o **Encuadre B (*Efecto Carne `63K`/Chicharrón `61K`/Arroz `50K`*: alimento `100 %` obvio + tenedor/espátula + lágrimas + textura visceral)**. Debe pasar el **Test de `0.5 s`** en miniatura celular sin texto.
3. **Protagonista principal (`CHARACTER_ANCHOR`):** Un único **[ALIMENTO PROTAGONISTA 3D]** con rostro estilo Pixar (ojos grandes con *catchlights*, cejas gruesas expresivas, boca elástica, **estrictamente `2` brazos con `4` dedos/mano y `2` piernas con `3` deditos/pie**), evolucionando sobre un mismo cuerpo desde el Estado A (desastre) hasta el Estado C (obra maestra).
4. **2º Personaje / Co-protagonista (`CHARACTER_ANCHOR_2`, obligatorio en cadencia `3-1 -> 1-1`):** Un **[INGREDIENTE ALIADO O ANTAGONISTA]** con voz contrastante para el diagnóstico (`S02`), duelo técnico (`S05`/`S07`) y remate memorable.
5. **Cadencia Sagrada `3-1 -> 1-1` (`L33`) + Regla `35 / 30 / 35`:**
   - **`S01–S03`** = `3` clips de caricatura 3D (`S03` cierra con **Bucle Abierto / Open Loop** sembrando el truco secreto de `S07`).
   - **`S04`** (`S04a/b/c`) = Entra el **narrador en VO sobre comida REAL (*Food Porn* + *jump-cuts*)**.
   - **`S05` a `S10`** = Alternancia estricta **`1 a 1`**: `S05` muñeco $\rightarrow$ `S06` real $\rightarrow$ `S07` muñeco (**Revelación del Truco**) $\rightarrow$ `S08` real (`S08a/b`) $\rightarrow$ `S09` muñeco `Estado C` $\rightarrow$ `S10` Clímax ASMR real.
6. **Candado Crítico de Continuidad (`L17` + Estado C):**
   - `ANCHOR_02`, `ANCHOR_03`... heredan `ANCHOR_01` para congelar la misma cocina.
   - Planos ***Food Porn* sin personaje** (`S04`, `S06`, `S08`, `S10`) adjuntan solo el ancla de estación o `Frame S(N-1)` (cero `CHARACTER_ANCHOR`).
   - **DESDE QUE INICIA EL ESTADO C TRANSFORMADO (`S09+`), PROHIBIDO adjuntar `CHARACTER_ANCHOR` crudo:** encadenar siempre **`Frame S(transformado)`** previo (+ `Frame S01` si hay callback al inicio).
7. **Checklist de Storyboard (`N/N` fotos aprobadas ANTES de animar `1` solo clip):**
   - [ ] `S01` aprueba **Filtro Portada `100K`** (Encuadre A/B + **Test de `0.5 s`** + boca abierta).
   - [ ] `2` brazos (`4` dedos) y `2` piernas (`3` deditos) exactos en cada personaje; en dúos no hay fusión de rasgos.
   - [ ] Escala protagonista adecuada y tercio inferior (`top > 1420 px`) libre para subtítulos (y zona superior `y ≈ 230 px` despejada para `HOOK_BANNER` en `S01`).
   - [ ] **Cero caras** en la comida secundaria; **cero textos/etiquetas** alucinadas.
   - [ ] En `S10` clímax ASMR: **`0.0–0.7 s` de silencio vocal** inicial para sonido físico puro (y portada limpia sin subtítulo); en `S11`: rostro en **`3/4` hacia cámara** + `25 %` headroom si el twist entra por arriba.

---

## 2. Imágenes Ancla Base (Generar PRIMERO en `Nano Banana Pro 9:16`)

### `CHARACTER_ANCHOR`: Protagonista "[NOMBRE]" (Estado Base)
```text
Vertical 9:16 tight full-body hero portrait on a softly blurred warm sunlit kitchen counter background, character filling 60-65% of the vertical frame height. A single chunky anthropomorphic [INGREDIENTE/PLATO EN INGLÉS], Pixar-style 3D photorealistic rendering. Huge expressive glossy eyes with bright circular catchlights, thick expressive eyebrows, lively mouth with neat upper teeth and tongue, short character-toned arms ending strictly in 4 fingers per hand, and short sturdy legs ending strictly in 3 rounded toes per foot. Standing upright close to camera, warm natural morning light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `CHARACTER_ANCHOR_2`: Co-protagonista / Antagonista "[NOMBRE 2]" *(opcional pero recomendado)*
```text
Vertical 9:16 tight full-body hero portrait on the same softly blurred warm sunlit kitchen counter background, character filling 50-55% of frame height. A single anthropomorphic [SEGUNDO INGREDIENTE EN INGLÉS] with contrasting silhouette and personality, Pixar-style 3D photorealistic rendering, strictly 2 arms ending in 4 fingers per hand and 2 legs ending in 3 rounded toes per foot, warm natural morning light (4500K), 85mm f/2.0 lens, photorealistic, no text, no watermark.
```

### `ANCHOR_01`: Estación Principal (Mesa / Tabla / Superficie Limpia Sin Texto)
```text
Vertical 9:16, tight medium close-up of a sunlit rustic kitchen workstation. [DESCRIBIR SUPERFICIE LIMPIA SIN TEXTO GRABADO]. Soft golden morning window light coming from the back-left with softly blurred green potted herbs and warm kitchen backsplash behind, 50mm f/2.0 lens, shallow depth of field, photorealistic, empty surface, no hands, no food, no text.
```

### `ANCHOR_02`: Estación Secundaria (Comal / Sartén / Batidora / Molde — Hereda `ANCHOR_01`)
- **📎 ADJUNTAR EN `[+]`:** `ANCHOR_01`
```text
Vertical 9:16, tight medium close-up shot of [UTENSILIO/RECIPIENTE REAL DEL PLATO]. Keep the exact same sunlit warm kitchen background, window light from back-left, blurred green herbs, and backsplash from ANCHOR_01. 50mm f/2.0 lens, shallow depth of field, photorealistic, empty setup, no hands, no food, no text.
```

---

## 3. Mapa Cronométrico de Producción (`48–53 s` · Cadencia Sagrada `3-1 -> 1-1`)

| Plano / Corte | Tipo Visual (`3-1 -> 1-1`) | Clip Flow | Transición | Adjuntar en `[+]` (`[IMG]`) | Guion literal (Voz seca + humor + Open Loop) |
|---|---|---|---|---|---|
| **`S01`** | **1 · Caricatura (Hook + Portada `100K`)** | `4.5 s` (`S01_END->S01`) | Inicio directo + `HOOK_BANNER` `0–2.5 s` | `CHARACTER_ANCHOR` + escenario | *"[Apertura según dinámica elegida + desastre visceral]!"* |
| **`S02`** | **2 · Caricatura (Dúo Diagnóstico)** | `4.2 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_01` | *"[2º personaje expone al villano real en casa]."* |
| **`S03`** | **3 · Caricatura (Paso #1 + Open Loop)** | `4.5 s` | Corte seco | `CHARACTER_ANCHOR` + `ANCHOR_01` | *"[Paso clave #1] ... y espérate a ver lo que hace una pizca de [secreto de S07]!"* |
| **`S04a–c`** | **4 · Comida REAL (Food Porn VO + Jump-Cuts)** | `1` clip `4.5 s` $\rightarrow$ `3` cortes | Cortes secos | `ANCHOR_01/02` *(SIN personaje)* | *"(Voz en off rápida sobre 3 micro-acciones reales)"* |
| **`S05`** | **Caricatura (Dúo Técnico)** | `4.2 s` | Dip-to-Black `0.14 s` | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | *"[Choque cómico + regla física clave]."* |
| **`S06`** | **Comida REAL (Food Porn VO)** | `3.8 s` | Corte seco | `ANCHOR_02` o `Frame S04` *(SIN personaje)* | *"(Voz en off sobre transformación en sartén/olla)"* |
| **`S07`** | **Caricatura (REVELACIÓN TRUCO "IMPOSIBLE")** | `4.5 s` | Corte seco | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` + `ANCHOR_02` | *"[Cierra el bucle abierto de S03: el truco compartible en 1 frase!]"* |
| **`S08a–b`** | **Comida REAL (Food Porn VO + Jump-Cuts)** | `1` clip `4.2 s` $\rightarrow$ `2` cortes | Cortes secos | `Frame S06` *(SIN personaje)* | *"(Voz en off sobre ejecución brillante del truco)"* |
| **`S09`** | **Caricatura (`Estado C` Glorioso · `L17`)** | `4.2 s` | Dip-to-Black `0.14 s` | `Frame S08` / `ANCHOR_03` *(PROHIBIDO anchor crudo)* | *"[Protagonista transformado presumiendo textura/color]."* |
| **`S10`** | **Comida REAL (Clímax ASMR · `0.7 s` Silencio)** | `4.2 s` | Corte seco | `Frame S09` *(SIN personaje)* | *(0.0–0.7 s ASMR puro)* *"(VO triunfal sobre textura/corte/crunch)"* |
| **`S11`** | **Caricatura (`Estado C 3/4` + Debate)** | `4.2 s` | Corte seco | `Frame S09` *(candado `L17`)* | *"[Pregunta polarizante binaria/trifásica para comentarios]."* |
| **`S12`** | **Caricatura (Twist Arquetipo 1–4 + Loop)** | `3.8 s` | Corte seco | `Frame S11` (+ `CHARACTER_ANCHOR_2`) | *"[Remate único del plato cortando en bucle hacia S01!]"* |

---

## 4. Prompts Exactos Plano por Plano (`S01` a `SXX`)

> Completar bloque por bloque declarando siempre `📎 ADJUNTAR EN [+]: ...`, perfil vocal consistente y la cláusula `Audio: ... NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.`

---

## 5. Flujo de Ensamblaje (`personajes-cocina-3d`)

```bash
# 1. Respaldo en originals_raw/ y loudnorm two-pass a -14.5 LUFS
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --project projects/[NOMBRE_PROYECTO]

# 2. Etalonaje adaptativo por categoría (--preset inteligente para salados | inteligente_dulce para postres)
python3 .agent/skills/personajes-cocina-3d/scripts/color_grade.py --project projects/[NOMBRE_PROYECTO] --preset inteligente --golden-from [N] --stats

# 3. Calibración acústica (250–3500 Hz) y hojas de contacto con grilla 25/50/75%
python3 .agent/skills/personajes-cocina-3d/scripts/analyze_episode.py --project projects/[NOMBRE_PROYECTO]

# 4. Editar assemble.py (SHOTS incl. sub-cortes S04a/S04b + CAPTIONS) -> validar -> renderizar
python3 projects/[NOMBRE_PROYECTO]/assemble.py
npx hyperframes check projects/[NOMBRE_PROYECTO]
npx hyperframes render projects/[NOMBRE_PROYECTO] --quality delivery --output projects/[NOMBRE_PROYECTO]/renders/[CODIGO]_final.mp4

# 5. Auditar master final y extraer portadas para verificación visual sin subtítulos
python3 .agent/skills/personajes-cocina-3d/scripts/prepare_audio.py --audit-file projects/[NOMBRE_PROYECTO]/renders/[CODIGO]_final.mp4
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/[NOMBRE_PROYECTO]/renders/[CODIGO]_final.mp4 --at 00:01.0
python3 .agent/skills/personajes-cocina-3d/scripts/extract_frame.py projects/[NOMBRE_PROYECTO]/renders/[CODIGO]_final.mp4 --at 00:XX.X
```
