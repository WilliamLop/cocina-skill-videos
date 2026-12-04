# Ficha de Packaging y Publicación — Episodio `P025`

- **Fecha de Producción:** 2026-11-26
- **Formato:** Formato 3 (Personajes Cocina 3D · *De Desastre a Leyenda · Especial Navidad*)
- **Archivo Master:** `projects/P025_bunuelos_navidenos_crujientes/renders/P025_bunuelos_navidenos_final.mp4` (`1080×1920`, `30 fps`, `57.43 s`, `114.6 MB`)

---

## 1. Selección del Frame de Portada (*Thumbnail* del Short / Reel / TikTok)

- **Opción Portada 1 (Recomendada — Gancho visual inmediato):** Segundo **`00:00.7`** *(Plano `S01`: Don Buñuelo reventado gritando sobre el aceite burbujeante — verificado sin subtítulo encima)*.
- **Opción Portada 2 (Clímax / Payoff Visual):** Segundo **`00:43.3`** *(Ventana ASMR limpia en `S10` previa al primer subtítulo `"escucha"` en `43.64 s`: dedos partiendo el buñuelo dorado con miga aireada y vapor)*.

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español · Curiosidad + Ciencia):
```text
Por qué tus buñuelos EXPLOTAN en el aceite (y la proporción 1:1) 🎄🧀🔥 #bunuelos #recetasnavideñas #cocinacolombiana #shorts
```

### Opción B (Navidad / Novena):
```text
¡Que NO exploten en la novena! Buñuelos crujientes y aireados 🎄🧀 #bunueloscolombianos #navidad #cocinafacil
```

### Opción C (Alternativa corta):
```text
Adiós buñuelos reventados 🚫🧀🔥 #tipsdecocina #bunuelos #recetas
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Tus buñuelos siempre explotan en el aceite o quedan duros como piedra? El secreto está en la proporción 1:1 de queso seco y almidones, la prueba de la bolita testigo y no moverlos al entrar.

📌 Guarda esta receta para que te queden perfectos en las novenas y Navidad:

Ingredientes (14–16 buñuelos medianos):
- Queso costeño seco finamente rallado/molido (o queso feta/cotija bien seco): 250 g
- Fécula de maíz (maicena): 125 g
- Almidón de yuca (tapioca): 125 g
- Huevo grande: 1 unidad (55 g)
- Azúcar blanco: 15 g (1 cda)
- Polvo de hornear: 4 g (1 cdita)
- Leche fría: 50–70 ml (agregar de a chorritos hasta lograr masa suave sin grietas)
- Aceite vegetal neutro para fritura profunda: ~1 L

Paso a paso:
1. Mezcla el queso seco finamente molido con la fécula de maíz, el almidón de yuca, el azúcar y el polvo de hornear. Agrega el huevo y chorritos de leche fría integrando suavemente SIN sobre-amasar.
2. Bolea esferas lisas con las palmas sin apretar fuerte, asegurándote de que no queden grietas.
3. Calienta abundante aceite en olla honda a fuego medio-bajo (160–165 °C). Echa una bolita pequeña testigo: debe subir a la superficie en 10–12 segundos con burbujitas suaves (si sube en 2 s, baja o apaga el fuego).
4. Desliza los buñuelos con cuidado y NO los toques con la espumadera al principio: por física de aire y temperatura se voltean solos hasta dorar parejo (6–8 min). Escurre en papel absorbente.

---

Why do Colombian buñuelos explode in hot oil or turn dense? The secret is a 1:1 dry cheese-to-starch ratio, the 10-second test ball, and never poking them at the start!

Ingredients (14–16 medium buñuelos):
- Finely grated dry salty white cheese (queso costeño or dry feta): 250 g
- Cornstarch: 125 g
- Cassava (tapioca) starch: 125 g
- Large egg: 1 (55 g)
- Sugar: 15 g (1 tbsp)
- Baking powder: 4 g (1 tsp)
- Cold milk: 50–70 ml (just until smooth and crack-free)
- Neutral oil for deep frying: ~1 L

Steps:
1. Combine finely grated dry cheese, cornstarch, cassava starch, sugar, and baking powder. Add egg and cold milk gradually, folding gently without over-kneading.
2. Roll into smooth, crack-free balls without pressing too hard.
3. Heat oil in a deep pot to medium-low (160–165 °C / 320–330 °F). Drop one tiny test ball: it should float up in 10–12 seconds with gentle fine bubbles.
4. Gently lower the dough balls in and DO NOT stir at first—they rotate on their own until evenly golden-amber (6–8 min). Drain on paper towels.
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Pregunta seria para abrir debate hoy 👀👇: en la novena navideña, ¿el buñuelo va con natilla, con chocolate caliente o solito recién salido? (Y dime qué otra receta navideña rescatamos en el próximo episodio 🎄)
```

---

## 5. Checklist de Cierre

- [x] Anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01..03`) y `13/13` fotos del storyboard aprobadas en Nano Banana Pro antes de generar video (`L20`, `L17` desde `S09`, `25 %` headroom y `3/4` en `S11`).
- [x] `12` clips descargados en `assets_flow/`, respaldados en `originals_raw/` y nivelados por `prepare_audio.py` (`loudnorm` two-pass a `-14.5 LUFS` -> `-14.57 LUFS` / `-0.99 dBTP`, `LRA 1.90 LU` en master final).
- [x] Etalonaje `color_grade.py --preset inteligente --golden-from 8` aplicado hacia `assets_flow/graded/` (`pale_pop` en `S01–S07` y `golden_pop` en `S08–S12`).
- [x] Calibración `analyze_episode.py`, `15` cortes `SHOTS` (incl. *jump-cuts* `S04a/b/c` y `S08a/b` sobre pausas reales) y `160` palabras `CAPTIONS` word-by-word validadas en `assemble.py` (`57.416 s` timeline / `57.433 s` render).
- [x] `npx hyperframes check projects/P025_bunuelos_navidenos_crujientes` aprobado (`0 errors`, `0 warnings` en `Lint/Runtime/Layout/Motion/Contrast/Audio`; solo `97` avisos `line_unread` esperados en `Craft`).
- [x] Render master generado (`114.6 MB`), portadas `00:00.7` y `00:43.3` verificadas visualmente sin subtítulos, empaquetado en `subidas_youtube/30_P025_Bunuelos_Navidenos_Crujientes/`, archivado sin `.mp4` en `episodes/P025_bunuelos_navidenos_crujientes/` y registrado en `CALENDARIO_PUBLICACION_YOUTUBE.md` + `EVOLUTION_LOG.md`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
