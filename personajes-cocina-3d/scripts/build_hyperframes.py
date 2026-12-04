#!/usr/bin/env python3
"""
Motor compartido de validación y ensamblaje HyperFrames para `personajes-cocina-3d`.

Elimina duplicación entre episodios: `assemble.py` de cada proyecto solo define datos
(`PROJECT_NAME`, `TOTAL_DURATION`, `SHOTS`, `CAPTIONS`) y llama a `build_episode()`.
También puede auditar proyectos existentes vía CLI (`--audit`).

Uso:
  python3 .agent/skills/personajes-cocina-3d/scripts/build_hyperframes.py --audit projects/P017_pechuga_pollo_jugosa
"""

import argparse
import hashlib
import html as html_lib
import importlib.util
import json
import os
import re
import subprocess
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if SCRIPT_DIR not in sys.path:
    sys.path.insert(0, SCRIPT_DIR)

from media_utils import find_asset

FORBIDDEN_PUNCT_RE = re.compile(r"[¡!¿?.,:;\"'()\[\]]")


def validate_timeline(project_dir, shots, captions, total_duration, enable_captions=True):
    """Valida SHOTS y CAPTIONS (tiempos, solapamientos, minúsculas y cobertura)."""
    errors = []
    warnings = []
    dip_windows = []

    if not shots:
        errors.append("SHOTS está vacío.")
    else:
        prev_end = 0.0
        for idx, shot in enumerate(shots):
            code, start_t, end_t, media_start, dip_in, origin, cam_moves, label = shot
            if end_t <= start_t:
                errors.append(f"{code}: duración inválida ({start_t} -> {end_t}).")
            if abs(start_t - prev_end) > 0.005:
                warnings.append(f"{code}: inicio {start_t:.3f}s no coincide exactamente con fin previo {prev_end:.3f}s.")
            if media_start is not None and media_start < 0:
                errors.append(f"{code}: media_start negativo ({media_start}).")
            if dip_in and start_t > 0.10:
                dip_windows.append((round(start_t - 0.075, 3), round(start_t + 0.075, 3), code))
            asset_path, _ = find_asset(project_dir, code, use_color_grade=True)
            if not asset_path:
                warnings.append(f"{code}: aún sin clip en assets_flow/ (se renderizará placeholder).")
            prev_end = end_t
        if abs(prev_end - total_duration) > 0.01:
            errors.append(f"El último plano termina en {prev_end:.3f}s pero TOTAL_DURATION={total_duration:.3f}s.")

    if enable_captions:
        prev_c_end = -1.0
        for idx, (c_start, c_end, word) in enumerate(captions):
            if c_end <= c_start:
                errors.append(f"Caption #{idx} ('{word}'): duración <= 0 ({c_start} -> {c_end}).")
            if c_start < prev_c_end - 0.0005:
                errors.append(f"Caption #{idx} ('{word}'): se solapa con el anterior ({c_start} < {prev_c_end}).")
            if c_start < 0 or c_end > total_duration + 0.005:
                errors.append(f"Caption #{idx} ('{word}'): fuera de rango [0, {total_duration}].")
            if word != word.lower():
                warnings.append(f"Caption #{idx} ('{word}'): contiene mayúsculas (convención: todo minúsculas).")
            if FORBIDDEN_PUNCT_RE.search(word):
                warnings.append(f"Caption #{idx} ('{word}'): contiene signos de puntuación (convención: sin signos).")
            for d_start, d_end, s_code in dip_windows:
                if c_start < d_end and c_end > d_start:
                    warnings.append(f"Caption #{idx} ('{word}' {c_start}–{c_end}s) cruza dip de {s_code} ({d_start}–{d_end}s).")
            prev_c_end = c_end

    return errors, warnings


def prepare_subtle_bgm(project_dir, raw_bgm_path, total_duration):
    """Prepara cama musical opcional muy atenuada con muesca EQ en 2600 Hz."""
    out_bgm = os.path.join(project_dir, "assets", "bgm_subtle_master.mp3")
    os.makedirs(os.path.dirname(out_bgm), exist_ok=True)
    full_raw = os.path.join(project_dir, raw_bgm_path)
    fade_start = round(total_duration - 0.25, 2)
    cmd = [
        "ffmpeg", "-y", "-t", str(total_duration), "-i", full_raw,
        "-af", f"equalizer=f=2600:width_type=q:w=1.2:g=-4.5,afade=t=in:st=0:d=0.2,afade=t=out:st={fade_start}:d=0.25:curve=hsin",
        "-c:a", "libmp3lame", "-b:a", "192k", out_bgm,
    ]
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
    return "assets/bgm_subtle_master.mp3"


def _run_cached_audio_ffmpeg(project_dir, rel_src, cache_name, media_start, dur, af_filter):
    """Procesa un clip de audio externo (ElevenLabs música/voz) con caché por mtime + filtro."""
    full_src = os.path.join(project_dir, rel_src)
    if not os.path.exists(full_src):
        return None
    cache_dir = os.path.join(project_dir, "assets", ".audio_cache")
    os.makedirs(cache_dir, exist_ok=True)
    sig_raw = f"{rel_src}|{os.path.getmtime(full_src)}|{os.path.getsize(full_src)}|{media_start}|{dur}|{af_filter}"
    sig = hashlib.sha1(sig_raw.encode("utf-8")).hexdigest()[:12]
    out_rel = f"assets/.audio_cache/{cache_name}_{sig}.mp3"
    out_abs = os.path.join(project_dir, out_rel)
    if os.path.exists(out_abs):
        return out_rel

    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    cmd.extend(["-stream_loop", "-1"])
    if media_start and media_start > 0:
        cmd.extend(["-ss", str(media_start)])
    cmd.extend(["-t", str(dur), "-i", full_src])
    if af_filter:
        cmd.extend(["-af", af_filter])
    cmd.extend(["-c:a", "libmp3lame", "-b:a", "192k", "-ar", "48000", out_abs])
    subprocess.run(cmd, check=True)
    return out_rel


def _normalize_cue_spec(item, is_voice=False):
    """Convierte tupla o dict de MUSIC_CUES / VOICE_TRACKS a formato uniforme."""
    if isinstance(item, dict):
        return {
            "id": item["id"],
            "src": item["src"],
            "start_t": float(item["start_t"]),
            "end_t": float(item["end_t"]),
            "volume": str(item.get("volume", "0.95" if is_voice else "0.14")),
            "fade_in": float(item.get("fade_in", 0.02 if is_voice else 0.18)),
            "fade_out": float(item.get("fade_out", 0.03 if is_voice else 0.25)),
            "media_start": float(item.get("media_start", 0.0)),
            "apply_vocal_eq": bool(item.get("apply_vocal_eq", not is_voice)),
            "duck_windows": item.get("duck_windows") or [],
            "atempo": float(item.get("atempo", 1.0)),
            "normalize": bool(item.get("normalize", is_voice)),
        }
    if is_voice:
        # (id, src, start_t, end_t[, media_start[, volume[, atempo]]])
        tid, src, st, et = item[:4]
        ms = float(item[4]) if len(item) > 4 else 0.0
        vol = str(item[5]) if len(item) > 5 else "1.00"
        atempo = float(item[6]) if len(item) > 6 else 1.0
        return {
            "id": tid, "src": src, "start_t": float(st), "end_t": float(et),
            "volume": vol, "fade_in": 0.02, "fade_out": 0.03,
            "media_start": ms, "apply_vocal_eq": False, "duck_windows": [],
            "atempo": atempo, "normalize": True,
        }
    # (id, src, start_t, end_t[, volume[, fade_in[, fade_out[, media_start]]]])
    cid, src, st, et = item[:4]
    vol = str(item[4]) if len(item) > 4 else "0.14"
    fi = float(item[5]) if len(item) > 5 else 0.18
    fo = float(item[6]) if len(item) > 6 else 0.25
    ms = float(item[7]) if len(item) > 7 else 0.0
    return {
        "id": cid, "src": src, "start_t": float(st), "end_t": float(et),
        "volume": vol, "fade_in": fi, "fade_out": fo,
        "media_start": ms, "apply_vocal_eq": True, "duck_windows": [],
        "atempo": 1.0, "normalize": False,
    }


def prepare_music_cue(project_dir, raw_cue):
    """Prepara un cue musical por momento (ElevenLabs) con EQ vocal, ducking y fades."""
    cue = _normalize_cue_spec(raw_cue, is_voice=False)
    dur = round(cue["end_t"] - cue["start_t"], 3)
    if dur <= 0:
        return None, cue

    filters = []
    if cue["apply_vocal_eq"]:
        filters.append("highpass=f=80")
        filters.append("equalizer=f=2600:width_type=q:w=1.2:g=-4.5")

    if cue["duck_windows"]:
        expr = "1.0"
        for abs_s, abs_e, mult in cue["duck_windows"]:
            loc_s = max(0.0, round(abs_s - cue["start_t"], 3))
            loc_e = min(dur, round(abs_e - cue["start_t"], 3))
            if loc_e > loc_s:
                expr = f"if(between(t,{loc_s},{loc_e}),{mult},{expr})"
        if expr != "1.0":
            filters.append(f"volume='{expr}':eval=frame")

    if cue["fade_in"] > 0:
        filters.append(f"afade=t=in:st=0:d={min(cue['fade_in'], dur * 0.4):.3f}")
    if cue["fade_out"] > 0:
        fo_dur = min(cue["fade_out"], dur * 0.4)
        fo_start = max(0.0, round(dur - fo_dur, 3))
        filters.append(f"afade=t=out:st={fo_start}:d={fo_dur:.3f}:curve=hsin")

    rel = _run_cached_audio_ffmpeg(
        project_dir, cue["src"], f"cue_{cue['id']}",
        cue["media_start"], dur, ",".join(filters),
    )
    return rel, cue


def prepare_voice_track(project_dir, raw_track):
    """Prepara una pista de voz ElevenLabs sincronizada con loudnorm -14.5 LUFS y atempo opcional."""
    vt = _normalize_cue_spec(raw_track, is_voice=True)
    dur = round(vt["end_t"] - vt["start_t"], 3)
    full_src = os.path.join(project_dir, vt["src"])
    if dur <= 0 or not os.path.exists(full_src):
        return None, vt

    filters = []
    if abs(vt["atempo"] - 1.0) > 0.005:
        safe_tempo = min(2.0, max(0.5, vt["atempo"]))
        filters.append(f"atempo={safe_tempo:.4f}")

    if vt["normalize"]:
        # Medición Pass 1 en la ventana exacta para nivelar a -14.5 LUFS igual que Flow
        pass1_cmd = ["ffmpeg", "-hide_banner", "-nostats"]
        if vt["media_start"] > 0:
            pass1_cmd.extend(["-ss", str(vt["media_start"])])
        pass1_cmd.extend([
            "-t", str(dur), "-i", full_src,
            "-af", "loudnorm=I=-14.5:TP=-1.0:LRA=11:print_format=json",
            "-vn", "-sn", "-dn", "-f", "null", "/dev/null" if os.name != "nt" else "NUL",
        ])
        res = subprocess.run(pass1_cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
        matches = re.findall(r"\{[^{}]*\"input_i\"[^{}]*\}", res.stderr, re.DOTALL)
        if matches:
            try:
                stats = json.loads(matches[-1])
                filters.append(
                    "loudnorm=I=-14.5:TP=-1.0:LRA=11:linear=true:"
                    f"measured_I={stats['input_i']}:measured_TP={stats['input_tp']}:"
                    f"measured_LRA={stats['input_lra']}:measured_thresh={stats['input_thresh']}:"
                    f"offset={stats['target_offset']}"
                )
            except (json.JSONDecodeError, KeyError):
                pass

    if vt["fade_in"] > 0:
        filters.append(f"afade=t=in:st=0:d={min(vt['fade_in'], dur * 0.25):.3f}")
    if vt["fade_out"] > 0:
        fo_dur = min(vt["fade_out"], dur * 0.25)
        fo_start = max(0.0, round(dur - fo_dur, 3))
        filters.append(f"afade=t=out:st={fo_start}:d={fo_dur:.3f}")

    rel = _run_cached_audio_ffmpeg(
        project_dir, vt["src"], f"voice_{vt['id']}",
        vt["media_start"], dur, ",".join(filters),
    )
    return rel, vt


def _normalize_hook_banner(raw_banner):
    """Normaliza HOOK_BANNER opcional (0.0–2.5 s en zona superior para público en MUTE)."""
    if not raw_banner:
        return None
    if isinstance(raw_banner, str):
        text = raw_banner.strip()
        return {"text": text, "start_t": 0.0, "end_t": 2.5, "top": 230} if text else None
    if isinstance(raw_banner, dict):
        text = str(raw_banner.get("text", "")).strip()
        if not text:
            return None
        return {
            "text": text,
            "start_t": float(raw_banner.get("start_t", 0.0)),
            "end_t": float(raw_banner.get("end_t", 2.5)),
            "top": int(raw_banner.get("top", 230)),
        }
    return None


def build_episode(
    project_dir,
    project_name,
    total_duration,
    shots,
    captions,
    enable_captions=True,
    voice_foley_vol="1.00",
    default_media_start=0.20,
    use_color_grade=True,
    include_bgm=False,
    music_cues=None,
    voice_tracks=None,
    shot_vol_overrides=None,
    hook_banner=None,
    strict=True,
):
    """Valida datos del episodio y genera `index.html` compatible con HyperFrames."""
    errors, warnings = validate_timeline(project_dir, shots, captions, total_duration, enable_captions=enable_captions)
    banner = _normalize_hook_banner(hook_banner)
    if banner:
        b_dur = round(banner["end_t"] - banner["start_t"], 3)
        if b_dur <= 0:
            errors.append(f"HOOK_BANNER: duración inválida ({banner['start_t']} -> {banner['end_t']}).")
        elif b_dur > 3.5:
            warnings.append(f"HOOK_BANNER dura {b_dur:.2f}s (recomendado Facebook mute: 2.0–2.5 s).")
        if len(banner["text"].split()) > 6:
            warnings.append(f"HOOK_BANNER tiene {len(banner['text'].split())} palabras (recomendado: 3–5 palabras de alto impacto).")
    for w in warnings:
        print(f"⚠️  {w}")
    if errors:
        for e in errors:
            print(f"❌ {e}", file=sys.stderr)
        if strict:
            sys.exit(1)

    clip_blocks = []
    audio_blocks = []
    gsap_lines = []
    found_videos = 0
    found_images = 0
    used_shot_ids = {}

    for idx, (code, start_t, end_t, media_start, dip_in, origin, cam_moves, label) in enumerate(shots, start=1):
        dur = round(end_t - start_t, 3)
        asset_path, kind = find_asset(project_dir, code, use_color_grade=use_color_grade)
        base_id = f"shot-{code.lower()}"
        seen = used_shot_ids.get(base_id, 0) + 1
        used_shot_ids[base_id] = seen
        shot_id = base_id if seen == 1 else f"{base_id}-{seen}"
        geo = f"position:absolute;left:0;top:0px;width:1080px;height:1920px;object-fit:cover;transform-origin:{origin};z-index:{idx}"

        if asset_path and kind == "video":
            found_videos += 1
            m_start = media_start if media_start is not None else default_media_start
            clip_vol = str((shot_vol_overrides or {}).get(code, voice_foley_vol))
            has_audio = "false" if float(clip_vol) <= 0.0 else "true"
            clip_blocks.append(
                f'      <video id="{shot_id}" class="clip" src="{asset_path}" data-start="{start_t}" data-duration="{dur}" data-media-start="{m_start}" data-track-index="{idx}" playsinline data-has-audio="{has_audio}" data-volume="{clip_vol}" style="{geo}"></video>'
            )
        elif asset_path and kind == "image":
            found_images += 1
            clip_blocks.append(
                f'      <img id="{shot_id}" class="clip" src="{asset_path}" alt="{code}" data-start="{start_t}" data-duration="{dur}" data-track-index="{idx}" style="{geo}" />'
            )
        else:
            ph_text = f"{code} ({start_t:.2f}s–{end_t:.2f}s) | {label}"
            clip_blocks.append(
                f'      <div id="{shot_id}" class="clip" data-start="{start_t}" data-duration="{dur}" data-track-index="{idx}" style="position:absolute;left:0;top:0px;width:1080px;height:1920px;background:#1c1917;color:#f59e0b;font-family:sans-serif;font-size:32px;font-weight:700;display:flex;align-items:center;justify-content:center;text-align:center;padding:60px;z-index:{idx}">{ph_text}</div>'
            )

        if dip_in and start_t > 0.10:
            t_in = round(start_t - 0.07, 3)
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 1, duration: 0.07, ease: "power1.in" }}, {t_in});')
            gsap_lines.append(f'      tl.to("#dip-overlay", {{ opacity: 0, duration: 0.07, ease: "power1.out" }}, {start_t});')

        for offset_s, move_dur, target_scale, x_px, y_px in cam_moves or []:
            move_at = round(start_t + offset_s, 3)
            if move_at < end_t:
                ease_fn = "power3.out" if move_dur <= 0.18 else "sine.inOut"
                gsap_lines.append(
                    f'      tl.to("#{shot_id}", {{ scale: {target_scale}, x: {x_px}, y: {y_px}, duration: {move_dur}, ease: "{ease_fn}" }}, {move_at});'
                )

    clip_blocks.append(
        '      <div id="dip-overlay" style="position:absolute;left:0;top:0;width:1080px;height:1920px;background:#000000;opacity:0;pointer-events:none;z-index:900"></div>'
    )

    if banner:
        b_dur = round(banner["end_t"] - banner["start_t"], 3)
        safe_btext = html_lib.escape(banner["text"])
        clip_blocks.append(
            f'      <div id="hook-banner" class="clip hook-banner" data-start="{banner["start_t"]}" data-duration="{b_dur}" data-track-index="79" style="top:{banner["top"]}px"><span>{safe_btext}</span></div>'
        )
        fade_out_at = max(banner["start_t"], round(banner["end_t"] - 0.18, 3))
        gsap_lines.append(
            f'      tl.to("#hook-banner", {{ opacity: 0, duration: 0.18, ease: "power1.in" }}, {fade_out_at});'
        )

    if enable_captions and captions:
        for c_idx, (c_start, c_end, word) in enumerate(captions):
            w_dur = round(c_end - c_start, 3)
            clip_blocks.append(
                f'      <div id="cap-{c_idx}" class="clip caption-word" data-start="{c_start}" data-duration="{w_dur}" data-track-index="80">{word}</div>'
            )

    chosen_bgm = None
    active_cues = 0
    active_voices = 0

    if include_bgm and music_cues:
        for cue_idx, raw_cue in enumerate(music_cues, start=1):
            rel_cue, cue = prepare_music_cue(project_dir, raw_cue)
            if rel_cue:
                active_cues += 1
                c_dur = round(cue["end_t"] - cue["start_t"], 3)
                audio_blocks.append(
                    f'      <audio id="bgm-{cue["id"]}" class="clip" src="{rel_cue}" data-start="{cue["start_t"]}" data-duration="{c_dur}" data-track-index="{90 + cue_idx}" data-volume="{cue["volume"]}"></audio>'
                )

    if include_bgm and active_cues == 0:
        for rel in ("assets_flow/musica video.mp3", "assets_flow/musica-video.mp3", "assets/music-video.mp3"):
            if os.path.exists(os.path.join(project_dir, rel)):
                chosen_bgm = prepare_subtle_bgm(project_dir, rel, total_duration)
                audio_blocks.append(
                    f'      <audio id="bgm-main" class="clip" src="{chosen_bgm}" data-start="0" data-duration="{total_duration}" data-track-index="99" data-volume="0.08"></audio>'
                )
                break

    if voice_tracks:
        for v_idx, raw_vt in enumerate(voice_tracks, start=1):
            rel_vt, vt = prepare_voice_track(project_dir, raw_vt)
            if rel_vt:
                active_voices += 1
                v_dur = round(vt["end_t"] - vt["start_t"], 3)
                audio_blocks.append(
                    f'      <audio id="voice-{vt["id"]}" class="clip" src="{rel_vt}" data-start="{vt["start_t"]}" data-duration="{v_dur}" data-track-index="{60 + v_idx}" data-volume="{vt["volume"]}"></audio>'
                )

    html = f"""<!doctype html>
<html lang="es" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <title>{project_name} ({total_duration}s)</title>
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #090807; font-family: Montserrat, Inter, ui-sans-serif, system-ui, sans-serif; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #090807; }}
      .hook-banner {{
        position: absolute;
        left: 60px;
        width: 960px;
        text-align: center;
        pointer-events: none;
        z-index: 940;
      }}
      .hook-banner span {{
        display: inline-block;
        padding: 16px 32px;
        border-radius: 22px;
        background: rgba(10, 10, 10, 0.78);
        border: 3px solid rgba(255, 255, 255, 0.25);
        color: #fff8d6;
        font-size: 52px;
        font-weight: 900;
        line-height: 1.12;
        letter-spacing: -0.4px;
        text-transform: uppercase;
        text-shadow: 0 4px 12px rgba(0,0,0,0.85);
        box-shadow: 0 10px 28px rgba(0,0,0,0.55);
      }}
      .caption-word {{
        position: absolute;
        left: 0;
        top: 1470px;
        width: 1080px;
        text-align: center;
        color: #ffffff;
        font-size: 76px;
        font-weight: 900;
        line-height: 1.05;
        letter-spacing: -0.5px;
        -webkit-text-stroke: 12px #000000;
        paint-order: stroke fill;
        text-shadow: 0 8px 18px rgba(0,0,0,0.85);
        pointer-events: none;
        z-index: 950;
      }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total_duration}" data-width="1080" data-height="1920">
{chr(10).join(clip_blocks)}
{chr(10).join(audio_blocks)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = tl;
{chr(10).join(gsap_lines)}
      tl.seek(0);
    </script>
  </body>
</html>
"""
    out_file = os.path.join(project_dir, "index.html")
    with open(out_file, "w", encoding="utf-8") as f:
        f.write(html)

    bgm_label = (
        f"SÍ ({active_cues} cue(s) ElevenLabs por momentos)"
        if active_cues
        else ("SÍ (muy sutil)" if chosen_bgm else "NO (voz + Foley puro)")
    )
    banner_label = f"SÍ ('{banner['text']}' {banner['start_t']}–{banner['end_t']}s)" if banner else "NO"
    print(f"=== Ensamblaje completado: {project_name} ===")
    print(f"Duración: {total_duration}s | Clips: {found_videos} video(s), {found_images} imagen(es) de {len(shots)} | Captions: {len(captions) if enable_captions else 0} | Hook Mute: {banner_label}")
    print(f"BGM: {bgm_label} | Pistas Voz ElevenLabs: {active_voices} | Generado: {out_file}")
    return out_file


def _load_project_module(assemble_path):
    """Carga un `assemble.py` como módulo de datos sin ejecutar su `__main__`."""
    spec = importlib.util.spec_from_file_location("episode_assemble_cfg", assemble_path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    parser = argparse.ArgumentParser(description="Audita SHOTS/CAPTIONS de un proyecto personajes-cocina-3d.")
    parser.add_argument("--audit", required=True, help="Ruta al directorio del proyecto (que contiene assemble.py)")
    args = parser.parse_args()

    assemble_path = os.path.join(args.audit, "assemble.py")
    if not os.path.exists(assemble_path):
        print(f"❌ No existe {assemble_path}", file=sys.stderr)
        sys.exit(1)

    mod = _load_project_module(assemble_path)
    errors, warnings = validate_timeline(
        args.audit,
        getattr(mod, "SHOTS", []),
        getattr(mod, "CAPTIONS", []),
        getattr(mod, "TOTAL_DURATION", 0.0),
        enable_captions=getattr(mod, "ENABLE_CAPTIONS", True),
    )
    print(f"\n🔍 Auditoría de {args.audit}: {len(getattr(mod, 'SHOTS', []))} planos, {len(getattr(mod, 'CAPTIONS', []))} subtítulos")
    for w in warnings:
        print(f"   ⚠️  {w}")
    for e in errors:
        print(f"   ❌ {e}")
    if not errors:
        print("   ✅ Estructura válida sin errores bloqueantes.\n")
    else:
        sys.exit(1)


if __name__ == "__main__":
    main()
