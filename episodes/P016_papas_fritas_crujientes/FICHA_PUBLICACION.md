# Ficha de Packaging y Publicación — Episodio `P016`

- **Fecha de Producción:** 2026-11-10
- **Formato:** Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)
- **Archivo Master:** `projects/P016_papas_fritas_crujientes/renders/P016_papas_fritas_final.mp4` (`1080×1920`, `30 fps`, `49.00 s`, `98.5 MB`)

---

## 1. Selección del Frame de Portada (*Thumbnail* del Short / Reel / TikTok)

- **Opción Portada 1 (Recomendada — Gancho visual inmediato):** Segundo **`00:01.0`** (Plano `S01`: La papa pálida doblándose en U sobre las pinzas en pleno grito — dispara curiosidad instantánea en el feed).
- **Opción Portada 2 (Clímax / Prueba de Fuego):** Segundo **`00:37.2`** (Plano `S10`: Papa dorada rígida horizontal con el cuchillo raspando la costra y saltando migajas crujientes).

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español):
```text
Por qué tus papas fritas SIEMPRE quedan aguadas (y el truco de 2 temperaturas) 🍟🔥 #papasfritas #cocinafacil #trucosdecocina #shorts
```

### Opción B (Reto / Curiosidad):
```text
¡Quita esa servilleta! Así logras el CRUJIDO perfecto en tus papas 🍟🔊 #recetas #papas #cocina #asmrcooking
```

### Opción C (Alternativa corta):
```text
El error que arruina tus papas fritas en casa 🚫🍟 #papasfritas #tipsdecocina #recetasfaciles
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Tus papas salen crujientes de la sartén y a los 5 minutos parecen fideo aguado? El secreto es sacar el almidón, secar al 100 % y usar doble fritura sin servilleta al final.

📌 Guarda esta receta para que nunca más te queden blandas:

Ingredientes (2 porciones):
- Papas harinosas (tipo Russet / Papa Pastusa o Blanca): 500 g
- Agua fría con hielo para remojo: 1000 ml
- Vinagre blanco: 15 ml (1 cucharada)
- Aceite vegetal neutro para freír: 750 ml
- Sal fina al gusto: 5 g

Paso a paso:
1. Corta las papas en bastones uniformes de 1 cm de grosor.
2. Remójalas 20 min en agua bien fría con hielo y 15 ml de vinagre blanco; luego sécalas al 100 % con paño limpio.
3. Primera fritura (confitado): fríe 4–5 min a 140 °C sin dorar y deja reposar 5 min sobre rejilla metálica (¡nunca sobre servilleta de papel!).
4. Segunda fritura (sellado): fríe 30–60 s a 190 °C hasta lograr costra dorada firme.
5. Escurre en rejilla y sala al instante apenas salgan del aceite.

---

Why do homemade fries go soggy in 5 minutes? Remove surface starch, dry 100%, double-fry at two temperatures, and ditch the paper towels!

Ingredients (2 servings):
- Starchy potatoes (Russet): 500 g
- Ice-cold water: 1000 ml
- White vinegar: 15 ml (1 tbsp)
- Neutral frying oil: 750 ml
- Fine salt: 5 g

Steps:
1. Cut potatoes into even 1 cm sticks.
2. Soak 20 min in ice water + white vinegar, then pat completely dry with a clean towel.
3. First fry at 140 °C (285 °F) for 4–5 min without browning; cool 5 min on a wire rack (never paper towels!).
4. Second fry at 190 °C (375 °F) for 30–60 s until golden and rigid.
5. Drain on wire rack and salt immediately.
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Pregunta seria para abrir debate hoy 👀🍟: ¿La cátsup/kétchup va ENCIMA de todas las papas o APARTE en un platito? (Y cuéntame qué otro plato quieres que rescatemos en el próximo episodio 👇)
```

---

## 5. Checklist de Cierre

- [x] Clips `S01V3.mp4` y `S02`–`S12` descargados en `assets_flow/`, respaldados en `originals_raw/` y nivelados por `loudnorm` two-pass a `-14.5 LUFS` (`-14.4 LUFS` / `-1.1 dB` pico en master final).
- [x] Etalonaje cinematográfico `inteligente` aplicado con `scripts/color_grade.py` (`pale_pop` en `S01–S07` y `golden_pop` en `S08–S12` hacia `assets_flow/graded/`).
- [x] Timestamps de `SHOTS` y `CAPTIONS` word-by-word calibrados al habla real en `assemble.py` (`ENABLE_CAPTIONS = True`, `49.00 s`).
- [x] `npx hyperframes check projects/P016_papas_fritas_crujientes` aprobado (`0 errors`, `0 warnings` en Lint/Runtime/Layout/Motion/Contrast/Audio; solo avisos esperados `line_unread` en subtítulos de 1 palabra).
- [x] Render master generado (`renders/P016_papas_fritas_final.mp4`) y empaquetado en `subidas_youtube/21_P016_Papas_Fritas_Crujientes/`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
