# Ficha de Packaging y Publicación — Episodio `P024`

- **Fecha de Producción:** 2026-11-17
- **Formato:** Formato 3 (Personajes Cocina 3D · *De Desastre a Leyenda · Misión Cine en Casa*)
- **Archivo Master:** `projects/P024_maiz_pira_caramelizado/renders/P024_maiz_pira_caramelizado_final.mp4` (`1080×1920`, `30.0 fps`, `57.967 s`, `112.1 MB`)

---

## 1. Selección del Frame de Portada (*Thumbnail* del Short / Reel / TikTok)

- **Opción Portada 1 (Recomendada — Gancho visual inmediato):** Segundo **`00:01.0`** *(Plano `S01`: Don Crispeto tiznado entre azúcar quemada y granos sin reventar dentro de la olla humeante — verificado visualmente sin subtítulo encima)*.
- **Opción Portada 2 (Clímax / Payoff Visual — Muy alto antojo):** Segundo **`00:44.2`** *(Ventana ASMR limpia en `S10` previa al subtítulo `"escucha"` en `45.116 s`: dedos partiendo en dos mitades la crispeta acaramelada con esquirlas de azúcar volando a contraluz — verificado visualmente sin subtítulo encima)*.

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español · Curiosidad + Ciencia):
```text
Por qué tu maíz pira caramelizado queda QUEMADO (y el truco de cine) 🍿🍯 #recetas #crispeta #shorts
```

### Opción B (Reto / Error común):
```text
¡NO mezcles maíz y azúcar juntos! Así queda el caramelo vítreo de cine 🍿🔥 #cocinafacil #palomitas #shorts
```

### Opción C (Corta directa para TikTok / Reels):
```text
De CARBÓN rompe-muelas a crispeta de CINE en casa 🍿✨ #tipsdecocina #maizpira #receta
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Tu maíz pira caramelizado siempre termina amargo, quemado o convertido en una piedra rompe-muelas? El secreto real está en 3 trucos químicos: calibrar el aceite con 3 granos testigo, hacer el caramelo SIN meter la cuchara, y agregar mantequilla + bicarbonato fuera del fuego para crear una espuma aérea que endurece como vidrio fino.

📌 Guarda esta receta para tu próxima noche de película:

Ingredientes (4 porciones):
- Maíz pira (maíz para palomitas): 100 g
- Aceite vegetal neutro: 30 ml (2 cucharadas)
- Azúcar blanco granulado: 200 g
- Agua: 60 ml
- Mantequilla sin sal: 40 g
- Bicarbonato de sodio: 2 g (1/2 cucharadita rasa)
- Sal fina: 1 pizca (1 g)

Paso a paso:
1. Calienta el aceite a fuego medio-alto en olla honda con solo 3 granos de maíz. Apenas revienten los 3, agrega el resto de los 100 g, tapa y agita suavemente hasta que paren de explotar; pasa a un bowl amplio.
2. En una cacerola limpia a fuego medio, pon los 200 g de azúcar y los 60 ml de agua SIN revolver con cuchara (solo gira suavemente la cacerola por el asa) hasta lograr un tono ámbar dorado brillante (aprox. 165–170 °C).
3. Apaga el fuego de inmediato, agrega los 40 g de mantequilla, la pizca de sal y los 2 g de bicarbonato; mezcla rápido con espátula hasta que espume ligero y aireado.
4. Vierte el caramelo espumoso sobre las crispetas, envuelve rápido y extiende en una sola capa sobre papel pergamino durante 5 minutos para que cristalice suelto y ultra crocante.

---

Why does homemade caramel popcorn always burn or turn into rock-hard tooth-breakers? The real cinema secret comes down to 3 simple steps: test oil heat with 3 kernels first, swirl caramel WITHOUT stirring with a spoon, and whisk in butter + baking soda off the heat for a light glassy crunch.

Ingredients (4 servings):
- Popcorn kernels: 100 g
- Neutral vegetable oil: 30 ml (2 tbsp)
- Granulated white sugar: 200 g
- Water: 60 ml
- Unsalted butter: 40 g
- Baking soda: 2 g (1/2 tsp)
- Fine salt: 1 g (1 pinch)

Steps:
1. Warm oil over medium-high heat with 3 test kernels. Once all 3 pop, pour in the remaining kernels, cover, and shake gently until popping stops; transfer to a large bowl.
2. In a clean saucepan over medium heat, combine sugar and water WITHOUT stirring with a spoon (gently swirl the pan by its handle only) until bright golden-amber.
3. Turn off the heat immediately, whisk in butter, salt, and baking soda until foamy and airy.
4. Fold over the popped corn right away and spread on parchment paper for 5 minutes to cool into a crisp glass-like glaze.
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Confiesa sin pena 👀👇: ¿en el cine eres equipo caramelo dulce o mantequilla con sal? (Y dime qué otra receta cotidiana rescatamos en el próximo episodio)
```

---

## 5. Checklist de Cierre

- [x] Anclas (`ANCHOR_01`–`03`, `CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`) y `18/18` fotos del storyboard aprobadas en Nano Banana Pro antes de generar video (`2` brazos/`4` dedos, `2` piernas/`3` deditos, cero caras extra).
- [x] Clips descargados en `assets_flow/`, respaldados en `originals_raw/` y nivelados por `prepare_audio.py` (`S10` consolidado combinando video `7ac0b298` + audio `fca496a6` con voz corregida, `loudnorm` two-pass `-14.5 LUFS` -> **`-14.49 LUFS` / `-0.95 dBTP`** en master final).
- [x] Etalonaje `color_grade.py --preset inteligente --golden-from 8 --stats` aplicado hacia `assets_flow/graded/` (`pale_pop` `S01–S07`, `golden_pop` `S08–S12`).
- [x] Calibración `analyze_episode.py`, `SHOTS` (`15` cortes incluyendo jump-cuts `S04a/b/c` y `S08a/b`) y `CAPTIONS` word-by-word validados en `assemble.py` (`ENABLE_CAPTIONS = True`, `57.955 s` línea de tiempo / `57.967 s` master, `168` palabras sin solapamientos).
- [x] `npx hyperframes check projects/P024_maiz_pira_caramelizado` aprobado (`0 errors`, `0 warnings` en Lint/Runtime/Layout/Motion/Contrast/Audio; `116` avisos `line_unread` esperados en `Craft`).
- [x] Render master generado, audio auditado (`-14.49 LUFS`, `S10` verificado con el *CRACK* ASMR + voz correcta), portadas `00:01.0` y `00:44.2` verificadas visualmente sin subtítulos, empaquetado en `subidas_youtube/29_P024_Maiz_Pira_Caramelizado/`, archivado sin `.mp4` en `episodes/P024_maiz_pira_caramelizado/` y registrado en `CALENDARIO_PUBLICACION_YOUTUBE.md` + `EVOLUTION_LOG.md`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
