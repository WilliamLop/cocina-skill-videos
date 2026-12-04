# Protocolo de Packaging, Subida y Archivo Ligero (`personajes-cocina-3d`)

Mantiene coherencia exacta con la estructura de publicación del canal (*Cocina con Lele*) adaptada al **Formato 3** (`P016`, `P017`, `P018`...).

---

## 1. Las 4 Palancas del Episodio Animado

| Palanca | Regla validada |
|---|---|
| **1. Portada `100K` verificada sin subtítulo (`L34`)** | **Opción 1 (Ganadora Facebook `50K–75K`, `~00:00.7–00:01.0`):** Debe cumplir **Encuadre A (`80–85 %` rostro gritando boca abierta, efecto Maíz `75K`)** o **Encuadre B (alimento obvio en `0.2 s` + tenedor/espátula atacando + lágrimas, efecto Carne `63K`/Chicharrón `61K`/Arroz `50K`)**, verificado sin texto encima (si el master lleva `HOOK_BANNER`, extraer el frame limpio desde `assets_flow/graded/S01*.mp4` o con `--no-hook-banner`). **Opción 2 (Clímax `S10`):** Ventana ASMR limpia previa al primer subtítulo. |
| **2. Título Curiosidad + Truco Compartible (< 65 chars)** | Fórmula ganadora en Facebook Reels y Shorts: `Por qué tu [PLATO] SIEMPRE queda [DESASTRE] (y el truco de [INGREDIENTE/CIENCIA]) [EMOJIS] #hashtags`. Priorizar el truco contraintuitivo (*AGUA*, *BICARBONATO*, *GOTA DE AGUA*) que dispara **Compartidos por WhatsApp y Guardados**. |
| **3. Receta bilingüe con gramajes exactos** | Español e Inglés completos con ingredientes en gramos/ml y pasos concretos (incluyendo temperaturas/tiempos de reposo) para disparar **Guardados (*Saves*)**. |
| **4. Comentario fijado espejo del debate** | Trasladar el debate polarizante del falso final al comentario fijado al minuto 0 (`¿Chilaquiles rojos o verdes?`, `¿Base de galleta clásica o chocolate?`) + pedir la siguiente receta a rescatar. |

---

## 2. Empaquetado y Registro Coherente en el Workspace

Al aprobar el master final (`projects/<proyecto>/renders/<codigo>_final.mp4`):

1. **Actualizar `FICHA_PUBLICACION.md` del proyecto:**
   - Completar duración real exacta, tamaño en `MB`, segundo exacto verificado de Portada 2 en `S10`, y marcar el *Checklist de Cierre* con las mediciones reales de LUFS y `hyperframes check` (dejando sin marcar únicamente la subida final a plataformas).
2. **Empaquetar en `subidas_youtube/` (y espejo `~/Downloads/carpeta_subida_youtube`):**
   - Crear `subidas_youtube/<NN>_<Codigo>_<Nombre_Corto>/` (siguiendo el número correlativo del calendario).
   - Copiar byte a byte el `.mp4` master y `FICHA_PUBLICACION.md` renombrada a `publicacion.md`. Verificar `cmp -s` y `diff -u`.
3. **Archivar versión ligera en `episodes/`:**
   - Crear `episodes/<nombre_proyecto>/` copiando **únicamente** `GUIA_GENERACION.md`, `assemble.py` y `FICHA_PUBLICACION.md` (**jamás almacenar `.mp4` ni `assets_flow/` dentro de `episodes/`**).
   - Nota: `GUIA_GENERACION.md` conserva la escaleta de pre-generación y su duración estimada original, mientras `assemble.py`, `FICHA_PUBLICACION.md`, `episodes/README.md` y el calendario reflejan la **duración real calibrada**.
4. **Actualizar índices globales del canal:**
   - Añadir la fila correspondiente en [`episodes/README.md`](../../../../episodes/README.md) indicando `Formato 3 (Personaje 3D + Prueba de Fuego)` y duración final real.
   - Añadir la fila y carpeta en [`CALENDARIO_PUBLICACION_YOUTUBE.md`](../../../../CALENDARIO_PUBLICACION_YOUTUBE.md) en el siguiente día correlativo.
5. **Cerrar ciclo en `EVOLUTION_LOG.md`:**
   - Registrar aprendizajes de producción/métricas del episodio antes de pasar al siguiente.
