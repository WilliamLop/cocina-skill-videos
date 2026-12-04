# Narrativa Guiada por Receta, Continuidad `L17` y Prompts en Google Flow

Especificación creativa y de prompts para **`personajes-cocina-3d`** (Formato 3: *De Desastre a Leyenda*), adaptando el ADN de `cocina-audiovisual-flow` (`L02`, `L04–L08`, `L17`) a protagonistas 3D parlantes con `Nano Banana Pro` + `Gemini Omni 1.2 Flash` tanto en **platos salados** como en **postres de frutas y repostería**.

---

## 1. Principio Central: Fórmula `100K–500K` + Cadencia Sagrada `3-1 -> 1-1` (`v1.3.0`)

En **`v1.3.0`** (tras auditar los 14 Reels publicados en Facebook en [`ESTRATEGIA_FACEBOOK_100K_500K.md`](./ESTRATEGIA_FACEBOOK_100K_500K.md)), el guion combina **storytelling de 1 villano + 1 truco contraintuitivo compartible en 1 frase** (cero listas largas de 8 ingredientes) con una **cadencia rítmica probada (`3-1 -> 1-1`)** y presupuesto ágil **`48–53 s`** (o modo turbo **`38–46 s`**):

1. **Hook de Desastre Específico + Filtro de Portada `100K` (`S01`, `0.0 – 4.5 s`):**
   - Muestra el fracaso real y visceral de **ese plato** (carne gris hervida, clara rasgada pegada, frijol duro rebotando el tenedor, crispeta tiznada).
   - **Portada `100K` obligatoria (`L34`):** Diseñar `S01` bajo **Encuadre A (*Efecto Maíz 75K*: `80–85 %` rostro, ojos en pánico, boca abierta al máximo)** o **Encuadre B (*Efecto Carne 63K / Chicharrón 61K / Arroz 50K*: alimento obvio en `0.2 s` + tenedor/espátula atacando + lágrimas + textura visceral)**. Prohibido boca cerrada o tristeza pasiva; debe aprobar el **Test de `0.5 s`** antes de animar.
   - **Truco invertido obligatorio (`S01_END -> S01`):** En `Omni 1.2 Flash` usar `Start = S01_END` (plano cerrado gritando con boca bien abierta) y `End = S01` (plano más abierto revelando el desastre), arrancando en el frame `0` sin silencio muerto.
   - **Rotación de 4 dinámicas narrativas (`L35`, anti-déjà-vu):** Alternar entre **⚔️ Duelo Casero vs. Perfecto**, **🚨 Policía de la Cocina** (acusación directa), **🤫 Ingrediente Secreto Oculto** y **💸 Precio de Calle/Cine vs. Casa**. Prohibido repetir siempre *"aaah... -> pues claro... -> ojo pues..."*.
2. **Cadencia Sagrada `3-1 -> 1-1` + Regla Visual `35 / 30 / 35` (`L33`, `S01–S10`):**
   - **`S01–S03` (`3` clips de caricatura 3D):** `S01` Hook $\rightarrow$ `S02` Dúo diagnóstico con 2º personaje $\rightarrow$ `S03` Preparación + **Bucle Abierto (*Open Loop*)** sembrando curiosidad hacia `S07` (*"espérate a ver lo que hace una pizca de [ingrediente secreto]..."*).
   - **`S04` (`S04a/b/c`, 4º plano):** Entra el **narrador en Voz en Off sobre comida REAL (*Food Porn* + *jump cuts*)** — nunca antes en `S03`, ni después de `S04`.
   - **Alternancia estricta `1 a 1` (`S05` a `S10`):** `S05` Caricatura $\rightarrow$ `S06` Comida real VO $\rightarrow$ `S07` Caricatura (**Revelación del Truco "Imposible"**) $\rightarrow$ `S08` Comida real VO (*jump cuts* `S08a/b`) $\rightarrow$ `S09` Protagonista `Estado C` (`L17`) $\rightarrow$ `S10` Clímax ASMR real sin personaje.
   - **Equilibrio `35/30/35`:** ~35% protagonista sufriendo/viviendo la acción + ~30% *Food Porn* VO sin personaje + ~35% duelo con **2º personaje**.
3. **Clímax / Prueba Estrella (`S10–S11`) + Falso Final:**
   - Transformación visual extrema (`golden_pop` o `berry_pop`) con **`0.6–0.7 s` de silencio vocal inicial** en `S10` para ASMR puro (corte, *CRACK*, vapor, jugo) + portada limpia sin subtítulo.
   - En `S11`, rostro en **`3/4` hacia cámara** (nunca perfil `90°`) lanzando una **pregunta polarizante** para comentarios *antes* del twist final.
4. **Remate / Twist Propio (`S12`, últimos `3–4.5 s`) — Elegir 1 de 4 Arquetipos:**
   - **Arquetipo 1 — Duelo / Escape con 2º personaje:** Discusión rápida o golpe cómico donde uno huye o explota *(ej. Don Limón exprimiéndose sobre Don Chicharrón)*.
   - **Arquetipo 2 — Autocanibalismo o Revelación absurda:** Un personaje prueba un bocado perfecto frente al protagonista atónito *(ej. Don Ajo mordiendo a su primo con hogao)*.
   - **Arquetipo 3 — Robo o Sabotaje Humano:** La mano del cocinero roba el plato o añade el ingrediente prohibido (*kétchup*, *crema en carbonara*), cortando el grito directo hacia `S01` en bucle.
   - **Arquetipo 4 — Botón Tierno / Cómico:** Gesto inesperado de orgullo o cariño con otro ingrediente.

---

## 2. Candados Críticos de Continuidad (`ANCHOR`, 2º Personaje y `L17` Estado C)

| Bloque | Planos | Qué adjuntar en `[+]` en `Nano Banana Pro` | Qué protege |
|---|---|---|---|
| **Set Base** | `ANCHOR_02`, `ANCHOR_03` | `ANCHOR_01` | Congela exactamente la misma cocina, ventana, luz y fondo. |
| **Desastre** | `S01` -> `S01_END` | `CHARACTER_ANCHOR` + ancla de escena (y luego `S01` para `S01_END`) | Conserva rostro/anatomía con la textura arruinada (Estado A). |
| **Preparación** | Estaciones crudas | `CHARACTER_ANCHOR` + `ANCHOR_01/02` (o `Frame S(N-1)` si continúa el mismo bowl/sartén) | Mantiene identidad física y cocina constante. |
| **Food Porn VO** | Planos sin personaje | `ANCHOR_01/02` o `Frame S(N-1)` | Comida 100 % fotorrealista sin muñeco ni caras alucinadas. |
| **Dúo 2º Personaje** | Escenas compartidas | `CHARACTER_ANCHOR` + `CHARACTER_ANCHOR_2` (+ fondo si cabe en `[+]`) | Mantiene separados rostro/silueta de ambos personajes; especificar claramente posición izquierda/derecha de cada uno. |
| **Tras Estado C** | **Todo plano post-transformación** | **`Frame S(transformado)`** + fondo — **PROHIBIDO `CHARACTER_ANCHOR` crudo** | Evita la regresión fatal a crudo/pálido (`P017`). |
| **Callbacks / Contiguos** | Cierre / *Loop* | `Frame S(transformado)` (+ `Frame S01` si vuelve al inicio) | Clava iluminación, plato y continuidad exacta hasta el remate. |

---

## 3. Reglas de Diseño Visual, Humor y Aprobación (`N/N` Fotos)

### Regla `L20`: Aprobar `100 %` de las fotos (`N/N`) ANTES de animar `1` solo video
Verificar con lupa en cada imagen de `Nano Banana Pro (9:16)`:
1. **Anatomía estricta:** Exactamente **`2` brazos** (`4` dedos/mano) y **`2` piernas** (`3` deditos/pie) por personaje. En dúos, verificar que no se intercambien extremidades ni rasgos.
2. **Comida secundaria sin cara:** Las otras porciones en tabla, sartén o molde deben llevar `plain inanimate [food], strictly NO faces, NO eyes, NO limbs`.
3. **Cero textos alucinados:** Pedir `completely plain smooth surface, no engraved text, no logos, no labels, no watermark`.
4. **Zona de subtítulos despejada:** Rostros y acción clave por encima de `y = 1400 px` (`top: 1470 px` libre para subtítulos).
5. **Prohibición de repetición creativa (`L29`):** Nunca reutilizar el gag de la toallita en hombros, *"calcetín/suela"*, ni meter pasos inventados de agua/secado si la receta real no los lleva.
6. **Test de `0.5 s` en `S01` (`L34`):** Ver `S01` en tamaño miniatura de celular sin texto: el alimento y la emoción de pánico (boca abierta gritando/llorando) deben leerse en menos de medio segundo antes de pasar a video.

---

## 4. Ritmo, Humor y Operación en `Gemini Omni 1.2 Flash`

- **Humor con filo, conectores humanos y cadencia paisa pan-latina:** Evitar listas robóticas tipo IA. Enlazar ideas con conectores orales humanos (*"vea pues"*, *"ojo con esto"*, *"hagamos una cosa"*, *"¿sí me entiendes?"*, *"ponga cuidado"*, *"qué pecao"*) bajo regla **70 % español latino universal / 30 % sabor paisa entendible en todo LATAM**, metiendo un dardo cómico cada `2–3` planos.
- **Consistencia de voz (Flow + ElevenLabs):** En Google Flow declarar un perfil vocal consistente (protagonista: `warm charismatic young adult Colombian Paisa (Medellín) male voice`; 2º personaje: timbre claramente contrastante, ej. voz seca gruñona). En postproducción se puede reforzar/reemplazar con **ElevenLabs Speech-to-Speech** sobre `.calibration/wavs/SXX.wav` (para preservar *lip-sync*) o **TTS directo** sobre planos *Food Porn* sin boca.
- **Duración modular y sub-cortes (`L31`):**
  - Generar clips de `4–6 s` según el respiro natural de cada frase (`8–15` palabras cuando el personaje actúa con ritmo).
  - En estaciones repetitivas o de preparación rápida (picar, batir, triturar, emplatar toppings), generar `1` clip rico en acción y dividirlo en `2–4` ***jump cuts* de `0.4–1.0 s`** en `assemble.py` usando códigos `S04a`, `S04b`, `S04c` (todos apuntando al mismo `S04.mp4` con distintos `media_start`).
- **Ahorro + Voz consistente:** Probar primero en `720p`; usar **edición conversacional** antes de regenerar de cero si cambia el timbre o falla una mano. Hacer *upscale* a **`1080p`** solo tras aprobar voz y *lip-sync*.
- **Cláusula obligatoria de audio en cada `[VID]`:**
  `Audio: ... NO background music, dry close voice + crisp kitchen foley only, NO subtitles, NO text.`
- **Consistencia de voz:** Declarar siempre el perfil vocal asignado a cada personaje (ej. protagonista: `same consistent young adult Latin American Spanish male/female voice`; 2º personaje: timbre contrastante claro) más la emoción del plano.
