# Cocina Skill Videos — Suite de Producción (`cocina-audiovisual-flow` v2.1 + `personajes-cocina-3d` v1.3.0)

[![Agent Skill](https://img.shields.io/badge/Antigravity-2%20Skills%20(v2.1%20%2B%20v1.3.0)-blue.svg)](https://github.com/WilliamLop/cocina-skill-videos.git)
[![Pipeline](https://img.shields.io/badge/Pipeline-Google%20Flow%20%2B%20HyperFrames-green.svg)](https://github.com/WilliamLop/cocina-skill-videos.git)
[![Resolution](https://img.shields.io/badge/Format-1080x1920%20(9%3A16)-orange.svg)](https://github.com/WilliamLop/cocina-skill-videos.git)

Repositorio maestro del equipo (*Cocina con Lele*) para sincronizar entre Macs las **2 Agent Skills de producción audiovisual vertical (`9:16`)**, la **estrategia viral de Facebook Reels (`100K–500K+`) con banco de propuestas `P030+`**, los scripts de audio/color/HyperFrames y el catálogo ligero de episodios (`P001`–`P029`).

---

## 🧩 Las 2 Skills del Repositorio

| Skill | Ruta en este repo | Formatos que cubre | Destacados recientes |
|---|---|---|---|
| **`cocina-audiovisual-flow` (`v2.1`)** | Raíz ([`SKILL.md`](./SKILL.md)) | **Formato 1** (POV Editorial ASMR `1A/1B`) y **Formato 2** (Caricaturas Split-Screen `2A/2B`) | Matriz 2×2, `L17`, librería SFX, `color_grade.py`, `extract_frame.py` y protección de silencio `< -30 dB` en `process_clips.py`. |
| **`personajes-cocina-3d` (`v1.3.0`)** | [`personajes-cocina-3d/`](./personajes-cocina-3d/SKILL.md) | **Formato 3** (Personajes Alimenticios 3D Parlantes estilo Pixar · Salados y Postres) | **Estrategia Facebook Reels `100K–500K+`**, cadencia sagrada **`3-1 -> 1-1`**, bucle abierto `S03`, duración `48–53 s` (turbo `38–46 s`), **Filtro Portada `100K`**, **`HOOK_BANNER` mute (`0–2.5 s`)**, `⚠️TAIL < 80 ms`, soporte `SXXVID_`, `MUSIC_CUES`/`VOICE_TRACKS` ElevenLabs y **Banco de Propuestas `P030+`**. |

> **🔥 Punto de entrada directo para Facebook `100K–500K` y próximas recetas (`P030+`):**
> Ver [`personajes-cocina-3d/references/ESTRATEGIA_FACEBOOK_100K_500K.md`](./personajes-cocina-3d/references/ESTRATEGIA_FACEBOOK_100K_500K.md) y el historial de aprendizajes reales en [`personajes-cocina-3d/references/EVOLUTION_LOG.md`](./personajes-cocina-3d/references/EVOLUTION_LOG.md).

---

## 🔄 Cómo Sincronizar el Otro Mac (1 Solo Repo para Ambas Skills)

Ejecuta estos comandos en la raíz del proyecto (`resetasfenbaru/`) en el **otro Mac** para recibir **todo actualizado** (`cocina-audiovisual-flow` v2.1 + `personajes-cocina-3d` v1.3.0 + propuestas Facebook `100K–500K` + episodios `P001`–`P029`):

```bash
# 1. Actualizar el repositorio principal (o clonar si es un Mac nuevo):
git -C .agent/skills/cocina-audiovisual-flow pull origin main
# Si aún no estaba clonado:
# git clone git@github.com:WilliamLop/cocina-skill-videos.git .agent/skills/cocina-audiovisual-flow

# 2. Enlazar `personajes-cocina-3d` como skill de primer nivel en el workspace
#    (así cada futuro `git pull` actualiza AMBAS skills automáticamente):
rm -rf .agent/skills/personajes-cocina-3d
ln -sfn "$(pwd)/.agent/skills/cocina-audiovisual-flow/personajes-cocina-3d" .agent/skills/personajes-cocina-3d

# 3. (Opcional) Si también usas la copia global en ~/.gemini/config/skills/:
git -C ~/.gemini/config/skills/cocina-audiovisual-flow pull origin main
ln -sfn ~/.gemini/config/skills/cocina-audiovisual-flow/personajes-cocina-3d ~/.gemini/config/skills/personajes-cocina-3d
```

### Subir nuevos episodios o aprendizajes desde cualquier Mac (`git push`)
- Guardar en `episodes/<codigo_episodio>/` únicamente archivos de texto (`GUIA_GENERACION.md`, `assemble.py` y `FICHA_PUBLICACION.md` — **nunca videos `.mp4`**).
- Actualizar `personajes-cocina-3d/references/EVOLUTION_LOG.md` (y `CHANGELOG.md` si se promueve una mejora a `scripts/`).
- Ejecutar `git add . && git commit -m "..." && git push origin main` dentro de `.agent/skills/cocina-audiovisual-flow`.

---

## 🚀 Resumen Rápido: Estrategia Facebook Reels `100K–500K` (`v1.3.0`)

Destilada de la auditoría real de **14 Reels publicados (`P016`–`P029`)** donde 4 episodios alcanzaron `50K–75K+` (`P024` Maíz `75K↑`, `P021` Bistec `63K`, `P027` Chicharrón `61K↑`, `P020` Arroz `50K`):

1. **Cadencia Sagrada `3-1 -> 1-1` (`L33`):** `3` clips de caricatura (`S01–S03`) $\rightarrow$ narrador/comida real (*Food Porn* + *jump-cuts*) en el **4º plano (`S04`)** $\rightarrow$ alternancia `1 a 1` hasta `S10` ASMR real.
2. **`1` Villano + `1` Truco "Imposible" (Despensa diaria pan-latina):** Cero listas largas de 8 ingredientes; 1 truco contraintuitivo contable en 1 frase por WhatsApp.
3. **Filtro Obligatorio de Portada `100K` (`L34`):** **Encuadre A** (`80–85 %` rostro gritando boca abierta, efecto Maíz `75K`) o **Encuadre B** (alimento obvio en `0.2 s` + tenedor/espátula + lágrimas, efecto Carne/Chicharrón/Arroz) aprobando el **Test de `0.5 s`** antes de animar.
4. **Retención `100K–500K` (`L35–L36`):** Bucle abierto en `S03`, duración **`48–53 s`** (turbo `38–46 s`), rotación de **4 dinámicas narrativas** y **`HOOK_BANNER` mute (`0.0–2.5 s`)** integrado en `build_hyperframes.py`.
5. **Próximos episodios priorizados (`P030`–`P035`):**
   - **#1** Maíz Pira de Mantequilla de Cine *(secuela directa del `75K`)* · **#2** El Huevo Frito Prisionero · **#3** Carne Molida en Sopa Gris *(heredero del `63K`)* · **#4** Pescado Frito sin piel rota *(efecto `61K`)* · **#5** Frijoles "Bala de Cañón" · **#6** Tajadas de Plátano Maduro *(+ #7 Espagueti Salsa Roja y #8 Pollo/Yuca Frita)*.

---

## 🍳 La Matriz 2×2 (`cocina-audiovisual-flow` · Formatos 1 y 2)

| Formato \ Estilo | **Estilo A: 100% Video Continuo (`.mp4`)** | **Estilo B: Híbrido Percusivo (`Jump-Cuts` `.png` + `.mp4`)** |
|---|---|---|
| **Formato 1: Cocina POV Editorial ASMR** (`1080×1920` Full 9:16) | **Combinación `1A`:** Todos los planos son `.mp4` con vapor y movimiento continuo (`P001`–`P003`, `P008`). | **Combinación `1B`:** 2–3 imágenes consecutivas (`0.28–0.40 s` con `L17` + SFX `assets/sfx/`) + clips `.mp4` (`P006`, `P007`, `P010`–`P015`). |
| **Formato 2: Caricaturas en Split-Screen** (`35%/65%` → `100% Fullscreen`) | **Combinación `2A`:** Caricatura arriba + `.mp4` abajo + expansión Fullscreen (`P004B`, `P005`). | **Combinación `2B`:** Caricatura arriba + *Jump-Cuts* con SFX + `.mp4` y cierre Fullscreen. |

---

## 📂 Estructura del Repositorio

```text
cocina-skill-videos/
├── SKILL.md                                           # Skill cocina-audiovisual-flow v2.1 (Formatos 1 y 2)
├── README.md                                          # Guía maestra de ambas skills y sincronización entre Macs
├── .gitignore                                         # Bloquea .mp4 pesados; permite librería assets/sfx/*.wav
├── assets/sfx/                                        # 8 efectos Foley (.wav) para Estilo B
├── references/                                        # Documentación Formatos 1 y 2, L17 y Packaging
├── templates/                                         # Plantillas Formatos 1 y 2 (con soporte assets_flow/graded/)
├── scripts/                                           # process_clips.py, color_grade.py, extract_frame.py
├── personajes-cocina-3d/                              # Skill completa personajes-cocina-3d v1.3.0 (Formato 3)
│   ├── SKILL.md                                       # Manual maestro v1.3.0 (L02–L36 + cadencia 3-1 -> 1-1)
│   ├── CHANGELOG.md                                   # Versionado v1.0.0 -> v1.3.0
│   ├── references/
│   │   ├── ESTRATEGIA_FACEBOOK_100K_500K.md           # Auditoría 14 Reels + Fórmula 100K–500K + Banco Propuestas P030+
│   │   ├── NARRATIVA_Y_PROMPTS_3D.md                  # Storytelling, cadencia 3-1 -> 1-1, L17 y prompts Flow
│   │   ├── AUDIO_COLOR_Y_ENSAMBLAJE.md                # Loudnorm -14.5 LUFS, color, ⚠️TAIL, HOOK_BANNER y ElevenLabs
│   │   ├── PACKAGING_Y_PUBLICACION.md                 # Portada 100K, títulos CTR y comentario fijado
│   │   └── EVOLUTION_LOG.md                           # Bitácora viva P016–P029 + métricas reales Facebook
│   ├── scripts/                                       # prepare_audio.py, color_grade.py, analyze_episode.py, build_hyperframes.py, extract_frame.py, media_utils.py
│   └── templates/                                     # GUIA_GENERACION_TEMPLATE.md, ASSEMBLE_TEMPLATE.py, FICHA_PUBLICACION_TEMPLATE.md
└── episodes/                                          # Bitácora ligera P001–P029 (solo .md y .py, cero .mp4)
```
