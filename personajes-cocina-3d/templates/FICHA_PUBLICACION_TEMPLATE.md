# Ficha de Packaging y Publicación — Episodio `[CÓDIGO]`

- **Fecha de Producción:** [YYYY-MM-DD]
- **Formato:** Formato 3 (Personajes Cocina 3D · *De Desastre a Leyenda · La Prueba de Fuego*)
- **Archivo Master:** `projects/[NOMBRE_PROYECTO]/renders/[CODIGO]_final.mp4` (`1080×1920`, `30 fps`, `[XX.XX] s`, `[XX.X] MB`)

---

## 1. Selección del Frame de Portada `100K` (*Thumbnail* Reels / Shorts / TikTok)

- **Opción Portada 1 (Recomendada Facebook `100K–500K` — Gancho visual inmediato):** Segundo **`00:00.7–00:01.0`** *(Plano `S01` verificado bajo **Encuadre A `80–85 %` rostro gritando** o **Encuadre B alimento obvio + tenedor/espátula + lágrimas**, aprobando Test de `0.5 s` y sin subtítulo/banner encima)*.
- **Opción Portada 2 (Clímax / Payoff Visual):** Segundo **`00:[XX.X]`** *(Ventana ASMR/visual limpia previa al subtítulo en `S10`: capas perfectas, espejo rubí, queso pull, corte o crunch)*.

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español · Curiosidad + Ciencia):
```text
Por qué tu [PLATO] SIEMPRE queda [DESASTRE] (y el truco de [CIENCIA]) [EMOJIS] #[hashtag1] #[hashtag2] #[hashtag3] #shorts
```

### Opción B (Reto / Error común):
```text
¡Deja de [ERROR COMÚN]! Así queda [RESULTADO PERFECTO] [EMOJIS] #cocinafacil #recetas #[hashtag3]
```

### Opción C (Alternativa corta):
```text
Adiós [DESASTRE] 🚫[EMOJI] #tipsdecocina #[hashtag2] #recetas
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Tu [PLATO] siempre sale [DESASTRE]? El secreto está en [3-4 CLAVES CIENTÍFICAS EXACTAS].

📌 Guarda esta receta para que quede perfecta siempre:

Ingredientes ([N] porciones):
- [Ingrediente 1]: [Cantidad exacta en g / ml]
- [Ingrediente 2]: [Cantidad exacta en g / ml]
- [Ingrediente 3]: [Cantidad exacta en g / ml]

Paso a paso:
1. [Paso 1 con técnica/temperatura exacta]
2. [Paso 2]
3. [Paso 3]

---

Why does [DISH] always turn out [DISASTER]? [SHORT ENGLISH SUMMARY]!

Ingredients ([N] servings):
- [Ingredient 1]: [Exact amount in g / ml]
- [Ingredient 2]: [Exact amount in g / ml]
- [Ingredient 3]: [Exact amount in g / ml]

Steps:
1. [Step 1]
2. [Step 2]
3. [Step 3]
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Pregunta seria para abrir debate hoy 👀👇: [Misma pregunta polarizante de S11, ej. ¿El pollo se lava antes de cocinarlo o va directo?] (Y dime qué otra receta cotidiana rescatamos en el próximo episodio)
```

---

## 5. Checklist de Cierre

- [ ] Anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01..`) y `N/N` fotos del storyboard aprobadas en Nano Banana Pro antes de generar video (`2` brazos, `2` piernas, `4` dedos, cero caras extra, cadencia `3-1 -> 1-1` y Portada `S01` aprobando Test `0.5 s`).
- [ ] Clips descargados en `assets_flow/`, respaldados en `originals_raw/` y nivelados por `prepare_audio.py` (`loudnorm` two-pass a `-14.5 LUFS` -> `[MEDIDO] LUFS` / `[MEDIDO] dBTP` en master final).
- [ ] Etalonaje `color_grade.py --preset [inteligente|inteligente_dulce] --golden-from [SXX]` aplicado hacia `assets_flow/graded/`.
- [ ] Calibración `analyze_episode.py` (incluyendo chequeo de alertas `⚠️TAIL < 80 ms` resueltas con `tpad+apad`), `SHOTS` (jump-cuts `S04a/b/c`, `S08a/b`), `HOOK_BANNER` mute (`0–2.5 s`, si aplica) y `CAPTIONS` word-by-word validados en `assemble.py` (`ENABLE_CAPTIONS = True`, `[XX.XX] s`, `[N]` palabras sin solapamientos).
- [ ] `npx hyperframes check projects/[NOMBRE_PROYECTO]` aprobado (`0 errors`, `0 warnings` en Lint/Runtime/Layout/Motion/Contrast/Audio; solo avisos `line_unread` esperados en `Craft`).
- [ ] Render master generado, revisado completo de audio/video (con portadas `00:01.0` y clímax verificadas sin texto), empaquetado en `subidas_youtube/[XX_CODIGO_Nombre]/`, archivado sin `.mp4` en `episodes/[NOMBRE_PROYECTO]/` y registrado en `CALENDARIO_PUBLICACION_YOUTUBE.md` + `EVOLUTION_LOG.md`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
