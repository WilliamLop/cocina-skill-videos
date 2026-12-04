# Ficha de Packaging y Publicación — Episodio `P023`

- **Fecha de Producción:** 2026-11-16
- **Formato:** Formato 3 (Personajes Cocina 3D · *De Desastre a Leyenda · Misión: Impresionar*)
- **Archivo Master:** `projects/P023_volcan_chocolate_lava/renders/P023_volcan_chocolate_final.mp4` (`1080×1920`, `30.0 fps`, `63.233 s`, `129.0 MB`)

---

## 1. Selección del Frame de Portada (*Thumbnail* del Short / Reel / TikTok)

- **Opción Portada 1 (Recomendada — Gancho visual inmediato):** Segundo **`00:00.6`** *(Plano `S01`: Don Volcán seco y agrietado como ladrillo con la cuchara clavada gritando en primer plano — verificado visualmente sin subtítulo encima)*.
- **Opción Portada 2 (Clímax / Payoff Visual — Muy alto antojo):** Segundo **`00:44.3`** *(Ventana ASMR limpia en `S10` previa al subtítulo `"escucha"` en `44.527 s`: cuchara partiendo la corteza con nieve de azúcar y río espeso de lava de chocolate negro 70 % con vapor tibio — verificado visualmente sin subtítulo encima)*.

---

## 2. Opciones de Título de Alto CTR (Copiar y Pegar 1)

### Opción A (Principal — Español · Misión Impresionar + Curiosidad):
```text
¡Con este Volcán de Chocolate impresiona en casa en 10 min! 🍫🌋🍨 #postres #volcandechocolate #recetas #shorts
```

### Opción B (Hook Desastre + Truco del Cacao):
```text
Por qué tu Volcán de Chocolate queda SECO (y el truco del cacao) 🍫🔥 #reposteria #cocinafacil #shorts
```

### Opción C (Corta directa para TikTok / Reels):
```text
De LADRILLO seco a LAVA pura en 10 minutos 🌋🍫 #coulant #postrescaseros #receta
```

---

## 3. Descripción Completa Bilingüe con Gramajes Exactos (Copiar y Pegar)

```text
¿Quieres lucirte con un postre de restaurante en casa sin hacer el oso? El secreto del Volcán de Chocolate (Coulant) con lava líquida por dentro está en 4 claves exactas: chocolate 70 % a baño María, molde engrasado con CACAO (nunca harina blanca), 10 minutos de horno y 1 minuto de reposo antes de desmoldar.

📌 Guarda esta receta para tu próxima cena especial:

Ingredientes (4 volcanes individuales):
- Chocolate oscuro 70 % cacao: 170 g
- Mantequilla sin sal: 115 g (+ 10 g extra para los moldes)
- Huevos grandes: 2 unidades + 2 yemas extra (a temperatura ambiente)
- Azúcar blanco o pulverizado: 70 g
- Harina de trigo todo uso: 35 g (apenas 2 cucharadas rasas)
- Sal fina: 1 pizca (1 g)
- Cacao en polvo sin azúcar: 15 g (para espolvorear los moldes en vez de harina)
- Para servir: Azúcar pulverizada al gusto y 4 bolas de helado artesanal de vainilla

Paso a paso:
1. Engrasa 4 ramequines individuales con mantequilla y cúbrelos por dentro con cacao en polvo (sacude el exceso; así salen negros y sedosos, sin manchas blancas).
2. Funde el chocolate 70 % picado junto con la mantequilla a baño María suave sin que el agua hierva ni queme el chocolate; retira y deja entibiar 2 minutos.
3. Bate los 2 huevos, las 2 yemas, el azúcar y la pizca de sal hasta espumar ligeramente. Integra el chocolate tibio en hilo y luego envuelve los 35 g de harina tamizada sin batir de más.
4. Reparte en los moldes y hornea en horno bien precalentado a 200 °C durante 9 a 10 minutos exactos (bordes firmes y centro ligeramente tembloroso).
5. Deja reposar 1 minuto exacto fuera del horno, desmolda con cuidado sobre el plato, espolvorea azúcar pulverizada, sirve con helado de vainilla y parte al instante.

---

Want to pull off a 5-star restaurant Molten Chocolate Lava Cake at home in 10 minutes? The secret is gentle double-boiler melting, dusting ramekins with cocoa powder (NEVER white flour), 10 minutes at 200 °C, and resting 1 minute before unmolding!

Ingredients (4 lava cakes):
- 70% dark chocolate: 170 g
- Unsalted butter: 115 g (+ 10 g for greasing ramekins)
- Eggs: 2 whole eggs + 2 extra egg yolks
- Sugar: 70 g
- All-purpose flour: 35 g
- Fine salt: 1 g
- Unsweetened cocoa powder: 15 g (for dusting ramekins)
- To serve: Powdered sugar and vanilla bean ice cream

Steps:
1. Grease 4 ramekins with butter and coat inside with cocoa powder instead of white flour.
2. Gently melt dark chocolate and butter over a double boiler; let cool slightly.
3. Whisk eggs, yolks, sugar, and salt, fold in warm chocolate, then gently fold in sifted flour.
4. Bake at 200 °C (400 °F) for exactly 9–10 minutes until edges are set and centers still jiggle softly.
5. Rest 1 minute outside the oven, unmold gently, dust with powdered sugar, add vanilla ice cream, and dig in!
```

---

## 4. Primer Comentario Fijado (*Pinned Comment* para Disparar Debate)

```text
Ahora confiesa sin pena 👀👇: ¿este volcán de chocolate impresiona más a tu pareja o a tu mamá? (Y dime si lo comes con helado de vainilla encima o solito, y qué otro postre quieres que hagamos)
```

---

## 5. Checklist de Cierre

- [x] Anclas (`CHARACTER_ANCHOR`, `CHARACTER_ANCHOR_2`, `ANCHOR_01`–`03`) y `14/14` fotos del storyboard (`S01`, `S01_END`, `S02`–`S13`) aprobadas en Nano Banana Pro antes de generar video (`2` brazos/`4` dedos, `2` piernas/`3` deditos, cero caras extra).
- [x] Clips descargados en `assets_flow/`, respaldados en `originals_raw/` y nivelados por `prepare_audio.py` (`loudnorm` two-pass a `-14.5 LUFS` -> **`-15.17 LUFS` / `-1.54 dBTP`** en master final).
- [x] Etalonaje `color_grade.py --preset inteligente_dulce --golden-from 9 --stats` aplicado hacia `assets_flow/graded/` (`pale_pop` `S01–S08`, `berry_pop` `S09–S13`).
- [x] Calibración `analyze_episode.py`, `SHOTS` (respetando duraciones sincronizadas al milisegundo) y `CAPTIONS` word-by-word validados en `assemble.py` (`ENABLE_CAPTIONS = True`, `63.209 s` línea de tiempo / `63.233 s` master, `171` palabras sin solapamientos).
- [x] `npx hyperframes check projects/P023_volcan_chocolate_lava` aprobado (`0 errors`, `0 warnings` en Lint/Runtime/Layout/Motion/Contrast/Audio; solo avisos `line_unread` esperados en `Craft`).
- [x] Render master generado, audio auditado (`-15.17 LUFS`, `"quemado"` de `S03` completado limpio), portadas `00:00.6` y `00:44.3` verificadas visualmente sin subtítulos, empaquetado en `subidas_youtube/28_P023_Volcan_Chocolate_Lava/`, archivado sin `.mp4` en `episodes/P023_volcan_chocolate_lava/` y registrado en `CALENDARIO_PUBLICACION_YOUTUBE.md` + `EVOLUTION_LOG.md`.
- [ ] Subido a YouTube Shorts / TikTok / Reels con el comentario fijado publicado al minuto 0.
