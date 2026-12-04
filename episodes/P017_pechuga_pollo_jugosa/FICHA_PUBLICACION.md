# Ficha de Packaging y Publicación — Episodio `P017`

- **Fecha de Producción:** 2026-11-11
- **Formato:** Formato 3 (Serie Original: *De Desastre a Leyenda · La Prueba de Fuego*)
- **Archivo Master:** `projects/P017_pechuga_pollo_jugosa/renders/P017_pechuga_pollo_final.mp4` (`1080×1920`, `30 fps`, `51.00 s`, `113.9 MB`)

---

## 1. Selección del Frame de Portada (*Thumbnail* del Short / Reel / TikTok)

- **Opción Portada 1 (Recomendada — Gancho visual inmediato):** Segundo **`00:01.0`** *(Plano `S01`: La pechuga seca blanca como suela de zapato gritando en las pinzas — dispara identificación instantánea al hacer scroll)*.
- **Opción Portada 2 (Clímax / Prueba de Fuego):** Segundo **`00:38.6`** *(Plano `S10`: Pechuga dorada a la mantequilla con el tenedor presionando y soltando el río de jugo brillante)*.

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español):
```text
Por qué tu pechuga de pollo SIEMPRE queda seca (y el truco de los 5 min) 🍗💦 #pechugadepollo #trucosdecocina #recetasfaciles #shorts
```

### Opción B (Reto / Curiosidad):
```text
¡Deja de aplastar el pollo! Así queda súper jugoso por dentro 🍗🔥 #cocinafacil #recetas #pollosalapancha #asmrcooking
```

### Opción C (Alternativa corta):
```text
Adiós pechuga seca como suela de zapato 🚫🍗 #tipsdecocina #pollojugoso #recetas
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Tu pechuga de pollo siempre sale seca como cartón aunque le pongas aceite? El secreto está en emparejar el grosor, hacer salmuera express, secarla al 100 %, no moverla hasta sellar y dejarla reposar 5 minutos antes de cortar.

📌 Guarda esta receta para que tu pollo quede jugoso siempre:

Ingredientes (2 porciones):
- Pechuga de pollo sin hueso ni piel: 450 g (2 filetes gruesos de ~225 g)
- Agua fría para salmuera: 500 ml
- Sal gruesa (para salmuera): 15 g (1 cucharada)
- Aceite vegetal neutro o de oliva suave: 15 ml
- Paprika ahumada: 3 g (1 cucharadita)
- Ajo en polvo: 3 g (1 cucharadita)
- Sal fina y pimienta negra recién molida: 4 g
- Mantequilla sin sal: 25 g
- Dientes de ajo machacados: 2 piezas (8 g)
- Ramitas de tomillo fresco: 2 piezas (3 g)

Paso a paso:
1. Empareja la parte gruesa de la pechuga con golpes suaves de mazo (cubierta con papel o plástico) para que toda mida ~2 cm de grosor.
2. Remoja 15 min en 500 ml de agua fría con 15 g de sal; luego sécala al 100 % con papel absorbente.
3. Sazona con sal fina, pimienta, ajo en polvo y paprika.
4. Sella en sartén caliente con 15 ml de aceite 3–4 min SIN moverla hasta formar costra dorada (despega sola cuando sella).
5. Voltea, baja a fuego medio-bajo y baña 1–2 min con 25 g de mantequilla espumosa, ajo machacado y tomillo hasta alcanzar 70–72 °C internos.
6. Retira a la tabla y deja REPOSAR 5 minutos obligatorios antes de cortar (y jamás la aplastes con la espátula).

---

Why does pan-seared chicken breast always turn out dry like shoe leather? Even out the thickness, quick-brine for 15 min, pat 100% dry, let it sear untouched, butter-baste, and rest 5 minutes before slicing!

Ingredients (2 servings):
- Boneless skinless chicken breast: 450 g (2 fillets)
- Cold water (for brine): 500 ml
- Kosher salt (for brine): 15 g (1 tbsp)
- Neutral oil: 15 ml
- Smoked paprika: 3 g (1 tsp)
- Garlic powder: 3 g (1 tsp)
- Fine salt & freshly cracked black pepper: 4 g
- Unsalted butter: 25 g
- Smashed garlic cloves: 2 cloves (8 g)
- Fresh thyme sprigs: 2 sprigs (3 g)

Steps:
1. Gently pound the thick end under plastic wrap to an even ~2 cm thickness.
2. Brine 15 min in 500 ml cold water + 15 g salt, then pat 100% dry with paper towels.
3. Season with fine salt, pepper, garlic powder, and smoked paprika.
4. Sear untouched in a hot oiled skillet 3–4 min until a golden Maillard crust forms and releases naturally.
5. Flip, add 25 g butter, garlic, and thyme, and baste 1–2 min to 70–72 °C (160 °F) internal.
6. Transfer to a board and REST 5 full minutes before slicing (never press with a spatula!).
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Pregunta seria para abrir debate hoy 👀🍗: ¿El pollo se LAVA con agua/limón antes de cocinarlo o VA DIRECTO a la sartén? (Y dime qué otra receta cotidiana rescatamos en el próximo episodio 👇)
```

---

## 5. Checklist de Cierre

- [x] Anclas (`CHARACTER_ANCHOR`, `ANCHOR_01/02/03`) y las 13 fotos (`S01`–`S12` + `S01_END`) aprobadas en Nano Banana Pro.
- [x] Clips `S01`–`S12` (`s01_cf633feb_1080p.mp4`–`s11_9847998d_1080p.mp4`, `s12.mp4`) descargados en `assets_flow/`.
- [x] Ejecutado `python3 scripts/process_clips.py --project projects/P017_pechuga_pollo_jugosa` (`originals_raw/`) + normalización `loudnorm` two-pass a `-14.5 LUFS` (`-14.41 LUFS` / `-0.96 dBTP` en master final).
- [x] Ejecutado `python3 scripts/color_grade.py --project projects/P017_pechuga_pollo_jugosa --preset inteligente --stats` (`pale_pop` en `S01–S07` y `golden_pop` en `S08–S12` hacia `assets_flow/graded/`).
- [x] Timestamps de `SHOTS` y `CAPTIONS` word-by-word calibrados contra el habla real en `assemble.py` (`ENABLE_CAPTIONS = True`, `51.00 s`, `126` palabras).
- [x] `npx hyperframes check projects/P017_pechuga_pollo_jugosa` aprobado (`0 errors`, `0 warnings` en Lint/Runtime/Layout/Motion/Contrast/Audio; solo 83 avisos esperados `line_unread` en subtítulos rápidos de 1 palabra).
- [x] Render master generado (`renders/P017_pechuga_pollo_final.mp4`), empaquetado en `subidas_youtube/22_P017_Pechuga_Pollo_Jugosa/` y registrado en `CALENDARIO_PUBLICACION_YOUTUBE.md` + `episodes/P017_pechuga_pollo_jugosa/`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
