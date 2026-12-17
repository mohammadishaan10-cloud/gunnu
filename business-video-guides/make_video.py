#!/usr/bin/env python3
"""Render a narrated "<Platform> for Business" tutorial video.

    python3 make_video.py instagram   # 1080x1920 (Reel-ready)
    python3 make_video.py youtube     # 1920x1080 + thumbnail + chapter list

Slides and narration live in content_<name>.py. The voice-over comes from
Piper (offline neural TTS); frames are drawn with Pillow and encoded with
ffmpeg.

Requirements: pip install piper-tts pillow numpy, plus ffmpeg on PATH.
"""
import importlib
import io
import math
import os
import subprocess
import sys
import urllib.request
import wave

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
WORK = os.environ.get("WORK_DIR", os.path.join(HERE, ".build"))
VOICE_BASE = "https://huggingface.co/rhasspy/piper-voices/resolve/main/"

FPS = 30
LEAD, GAP, TAIL, XF, REVEAL = 0.55, 0.35, 0.7, 0.45, 0.45

FONT_DIR = "/usr/share/fonts/opentype/inter/"
def font(name, size):
    return ImageFont.truetype(FONT_DIR + name + ".otf", size)

F_CHIP = font("Inter-Bold", 32)
F_CARD = font("Inter-SemiBold", 44)
F_CARD_S = font("Inter-SemiBold", 40)
F_NUM = font("InterDisplay-Bold", 40)
F_EX_HEAD = font("Inter-Bold", 42)
F_EX = font("Inter-Regular", 38)
F_EX_HEAD_S = font("Inter-Bold", 34)
F_EX_S = font("Inter-Regular", 30)
F_HERO1 = font("InterDisplay-Black", 156)
F_HERO2 = font("InterDisplay-Bold", 112)
F_HERO_SUB = font("Inter-Medium", 46)

BG = (13, 12, 20)
CARD = (27, 26, 38)
CARD_ACTIVE = (38, 32, 56)
WHITE = (255, 255, 255)
MUTED = (196, 194, 210)

LAYOUTS = {
    "portrait": dict(
        W=1080, H=1920, title_font=font("InterDisplay-Bold", 86), title_w=940,
        card_w=940, compact_cards=False, sub_font=font("Inter-Medium", 38),
        sub_small=font("Inter-Medium", 34), sub_w=900, sub_lines=3, sub_bottom=1830,
        sub_margin=50, hero_y=760, content_limit=1640,
    ),
    "landscape": dict(
        W=1920, H=1080, title_font=font("InterDisplay-Bold", 76), title_w=600,
        card_w=1060, compact_cards=True, sub_font=font("Inter-Medium", 36),
        sub_small=font("Inter-Medium", 32), sub_w=1560, sub_lines=2, sub_bottom=1040,
        sub_margin=160, hero_y=300, content_limit=900, left_x=100, right_x=760,
    ),
}

# Set by configure()
C = None            # content module
L = None            # layout dict
W = H = 0
COLORS = None
GRAD_FULL = BACKGROUND = None


# ---------------------------------------------------------------- helpers
def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def gradient(w, h, diagonal=True):
    """Three-stop gradient in the theme colors."""
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    t = (xs * 0.75 + ys * 0.25) if diagonal else np.repeat(xs, h, 0)
    t = np.broadcast_to(t, (h, w))
    stops = np.array(COLORS, dtype=float)
    seg = np.clip(t * 2, 0, 2)
    i = np.minimum(seg.astype(int), 1)
    f = (seg - i)[..., None]
    rgb = stops[i] * (1 - f) + stops[i + 1] * f
    return Image.fromarray(rgb.astype(np.uint8), "RGB")


def wrap(text, fnt, max_w):
    lines = []
    for para in text.split("\n"):
        cur = ""
        for wd in para.split(" "):
            trial = (cur + " " + wd).strip()
            if fnt.getlength(trial) <= max_w or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = wd
        lines.append(cur)
    return lines


def text_h(fnt):
    a, d = fnt.getmetrics()
    return a + d


def make_background():
    small = Image.new("RGB", (W // 8, H // 8), BG)
    d = ImageDraw.Draw(small)
    r0 = min(small.width, small.height) * 0.55
    for (cx, cy, r, c) in [(0.05, 0.08, r0, COLORS[0]), (1.0, 0.45, r0 * 1.15, COLORS[1]),
                           (0.1, 0.95, r0, COLORS[2])]:
        x, y = cx * small.width, cy * small.height
        d.ellipse([x - r, y - r, x + r, y + r],
                  fill=tuple(int(v * 0.45 + b * 0.55) for v, b in zip(c, BG)))
    small = small.filter(ImageFilter.GaussianBlur(r0 * 0.4))
    return small.resize((W, H), Image.BICUBIC)


def configure(name):
    global C, L, W, H, COLORS, GRAD_FULL, BACKGROUND
    C = importlib.import_module("content_" + name)
    L = LAYOUTS[C.THEME["orientation"]]
    W, H = L["W"], L["H"]
    COLORS = C.THEME["colors"]
    GRAD_FULL = gradient(W, H)
    BACKGROUND = make_background()
    _layer_cache.clear()


def paste_layer(base, layer, x, y, alpha):
    if alpha <= 0:
        return
    if alpha < 1:
        a = layer.getchannel("A").point(lambda v: int(v * alpha))
        layer = layer.copy()
        layer.putalpha(a)
    base.alpha_composite(layer, (int(x), int(y)))


# ---------------------------------------------------------------- pieces
def chip(text):
    pad_x, h = 30, 64
    w = int(F_CHIP.getlength(text)) + pad_x * 2
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    mask = Image.new("L", (w, h), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, w - 1, h - 1], radius=h // 2, fill=255)
    layer.paste(gradient(w, h, False), (0, 0), mask)
    ImageDraw.Draw(layer).text((w / 2, h / 2 + 1), text, font=F_CHIP, fill=WHITE, anchor="mm")
    return layer


def framed(cw, ch, active, fill, outline=None):
    layer = Image.new("RGBA", (cw, ch), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    if active:
        m = Image.new("L", (cw, ch), 0)
        ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=30, fill=255)
        layer.paste(gradient(cw, ch, False), (0, 0), m)
        d.rounded_rectangle([3, 3, cw - 4, ch - 4], radius=27, fill=fill)
    else:
        d.rounded_rectangle([0, 0, cw - 1, ch - 1], radius=30, fill=fill,
                            outline=outline, width=2 if outline else 0)
    return layer, d


def card_layer(text, badge, active, cw, compact=False):
    """badge: an int for a numbered circle, or 'check'."""
    fnt = F_CARD_S if compact else F_CARD
    circle = 66 if compact else 76
    pad_y = 22 if compact else 30
    tx = 36 + circle + 30
    lines = wrap(text, fnt, cw - tx - 36)
    lh = int(text_h(fnt) * 1.12)
    ch = max(circle + pad_y * 2, len(lines) * lh + pad_y * 2)
    layer, d = framed(cw, ch, active, CARD_ACTIVE if active else CARD)
    cy = ch // 2
    bx0, by0 = 36, cy - circle // 2
    m = Image.new("L", (circle, circle), 0)
    ImageDraw.Draw(m).ellipse([0, 0, circle - 1, circle - 1], fill=255)
    layer.paste(gradient(circle, circle), (bx0, by0), m)
    if badge == "check":
        s = circle
        pts = [(bx0 + s * 0.28, by0 + s * 0.52), (bx0 + s * 0.44, by0 + s * 0.67),
               (bx0 + s * 0.73, by0 + s * 0.35)]
        d.line(pts, fill=WHITE, width=7, joint="curve")
    else:
        d.text((bx0 + circle / 2, cy + 1), str(badge), font=F_NUM, fill=WHITE, anchor="mm")
    y = (ch - len(lines) * lh) / 2
    for ln in lines:
        d.text((tx, y), ln, font=fnt, fill=WHITE if active else MUTED)
        y += lh
    return layer


def example_layer(label, body, active, cw, small=False):
    head, reg = (F_EX_HEAD_S, F_EX_S) if small else (F_EX_HEAD, F_EX)
    top = 86 if small else 100
    lines = []
    for i, para in enumerate(body.split("\n")):
        f = head if i == 0 else reg
        for ln in wrap(para, f, cw - (80 if small else 100)):
            lines.append((ln, f))
    ch = top + sum(int(text_h(f) * 1.2) for _, f in lines) + (28 if small else 36)
    layer, d = framed(cw, ch, active, (20, 19, 30), outline=(60, 58, 80))
    m = Image.new("L", (cw, ch), 0)
    lx = 40 if small else 50
    ImageDraw.Draw(m).text((lx, 34 if small else 40), label.upper(), font=F_CHIP, fill=255)
    layer.paste(gradient(cw, ch, False), (0, 0), m)
    y = top
    for ln, f in lines:
        d.text((lx, y), ln, font=f, fill=WHITE if f is head else (220, 218, 232))
        y += int(text_h(f) * 1.2)
    return layer


def draw_subtitle(img, text):
    if not text:
        return
    fnt = L["sub_font"]
    lines = wrap(text, fnt, L["sub_w"])
    if len(lines) > L["sub_lines"]:
        fnt = L["sub_small"]
        lines = wrap(text, fnt, L["sub_w"] + 20)
    lh = int(text_h(fnt) * 1.2)
    bottom = L["sub_bottom"]
    y0 = bottom - (len(lines) * lh + 44)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.rounded_rectangle([L["sub_margin"], y0, W - L["sub_margin"], bottom], radius=28,
                         fill=(0, 0, 0, 165))
    y = y0 + 22
    for ln in lines:
        od.text((W / 2, y), ln, font=fnt, fill=(240, 240, 245, 255), anchor="ma")
        y += lh
    img.alpha_composite(overlay)


# ---------------------------------------------------------------- narration
def synthesize(lines):
    os.makedirs(WORK, exist_ok=True)
    vname = C.THEME.get("voice", "en_US-lessac-medium")    # Piper voice, e.g. hi_IN-priyamvada-medium
    locale, speaker, quality = vname.split("-")
    voice_path = os.path.join(WORK, vname + ".onnx")
    url = f"{VOICE_BASE}{locale.split('_')[0]}/{locale}/{speaker}/{quality}/{vname}.onnx"
    if not os.path.exists(voice_path):
        for ext in ("", ".json"):
            print("downloading voice", vname + ext)
            urllib.request.urlretrieve(url + ext, voice_path + ext)
    from piper_tts import PiperVoice
    from piper_tts.config import SynthesisConfig
    voice = PiperVoice.load(voice_path)
    cfg = SynthesisConfig(length_scale=1.02)
    clips, rate = [], 22050
    for text in lines:
        buf = io.BytesIO()
        with wave.open(buf, "wb") as wf:
            voice.synthesize_wav(text, wf, syn_config=cfg)
        buf.seek(0)
        with wave.open(buf, "rb") as wf:
            rate = wf.getframerate()
            data = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
        clips.append(data.astype(np.float32) / 32768.0)
    return clips, rate


# ---------------------------------------------------------------- timeline
def build_scenes():
    scenes = [{"kind": "hero", "data": C.TITLE, "beats": [C.TITLE["narration"]]}]
    for i, s in enumerate(C.SLIDES):
        scenes.append({"kind": "slide", "num": i + 1, "data": s,
                       "beats": [b[-1] for b in s["beats"]]})
    scenes.append({"kind": "recap", "data": C.RECAP, "beats": [n for _, n in C.RECAP["items"]]})
    scenes.append({"kind": "outro", "data": C.OUTRO, "beats": [C.OUTRO["narration"]]})
    return scenes


def layout_timeline(scenes, clips, rate):
    it = iter(clips)
    t = 0.0
    for sc in scenes:
        sc["start"] = t
        cur = LEAD
        sc["beat_t"], sc["clips"] = [], []
        gap = 0.2 if sc["kind"] == "recap" else GAP
        for _ in sc["beats"]:
            clip = next(it)
            sc["beat_t"].append(cur)
            sc["clips"].append(clip)
            cur += len(clip) / rate + gap
        sc["dur"] = cur + TAIL + (0.8 if sc["kind"] == "outro" else 0)
        t += sc["dur"]
    return t


def build_audio(scenes, total, rate):
    audio = np.zeros(int(math.ceil(total * rate)) + rate, dtype=np.float32)
    for sc in scenes:
        for bt, clip in zip(sc["beat_t"], sc["clips"]):
            s = int((sc["start"] + bt) * rate)
            audio[s:s + len(clip)] += clip
    audio = audio / (np.abs(audio).max() or 1) * 0.89
    path = os.path.join(WORK, "narration.wav")
    with wave.open(path, "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(rate)
        wf.writeframes((audio * 32767).astype(np.int16).tobytes())
    return path


def write_chapters(scenes, path):
    out = []
    for sc in scenes:
        if sc["kind"] == "outro":
            continue
        name = {"hero": "Intro", "recap": "Recap: launch checklist"}.get(sc["kind"])
        if name is None:
            name = f"Step {sc['num']}: {sc['data']['title']}"
        s = int(sc["start"])
        out.append(f"{s // 60}:{s % 60:02d} {name}")
    with open(path, "w") as f:
        f.write("\n".join(out) + "\n")


# ---------------------------------------------------------------- scenes
_layer_cache = {}
def cached(key, fn):
    if key not in _layer_cache:
        _layer_cache[key] = fn()
    return _layer_cache[key]


def current_beat(sc, lt):
    idx = -1
    for i, bt in enumerate(sc["beat_t"]):
        if lt >= bt - 0.05:
            idx = i
    return idx


def render_hero(sc, lt, top_text, big, second, sub, idx):
    img = BACKGROUND.convert("RGBA")
    def a(delay):
        return ease((lt - delay) / 0.6)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    y_mid = L["hero_y"]
    if top_text:
        c = chip(top_text)
        paste_layer(layer, c, (W - c.width) / 2, y_mid - 200 + 30 * (1 - a(0.0)), a(0.0))
    t1 = Image.new("RGBA", (W, 200), (0, 0, 0, 0))
    m = Image.new("L", (W, 200), 0)
    ImageDraw.Draw(m).text((W / 2, 100), big, font=F_HERO1 if len(big) < 12 else F_HERO2,
                           fill=255, anchor="mm")
    t1.paste(gradient(W, 200, False), (0, 0), m)
    paste_layer(layer, t1, 0, y_mid - 60 + 40 * (1 - a(0.15)), a(0.15))
    t2 = Image.new("RGBA", (W, 160), (0, 0, 0, 0))
    ImageDraw.Draw(t2).text((W / 2, 80), second, font=F_HERO2, fill=WHITE, anchor="mm")
    paste_layer(layer, t2, 0, y_mid + 130 + 40 * (1 - a(0.3)), a(0.3))
    lines = wrap(sub, F_HERO_SUB, min(860, W - 220) if W < H else 1200)
    t3 = Image.new("RGBA", (W, 70 * len(lines) + 20), (0, 0, 0, 0))
    for i, ln in enumerate(lines):
        ImageDraw.Draw(t3).text((W / 2, 10 + i * 66), ln, font=F_HERO_SUB, fill=MUTED, anchor="ma")
    paste_layer(layer, t3, 0, y_mid + 340 + 30 * (1 - a(0.45)), a(0.45))
    img.alpha_composite(layer)
    draw_subtitle(img, sc["beats"][idx] if idx >= 0 else "")
    return img


def draw_title(img, x, y, text, width=None):
    d = ImageDraw.Draw(img)
    f = L["title_font"]
    for ln in wrap(text, f, width or L["title_w"]):
        d.text((x, y), ln, font=f, fill=WHITE)
        y += int(text_h(f) * 1.05)
    return y


def render_slide(sc, lt, idx):
    img = BACKGROUND.convert("RGBA")
    s = sc["data"]
    landscape = W > H
    x0 = L["left_x"] if landscape else 70
    c = cached(("chip", sc["num"]), lambda: chip(f"STEP {sc['num']} OF {len(C.SLIDES)}"))
    img.alpha_composite(c, (x0, 130 if landscape else 150))
    y_title_end = draw_title(img, x0, 225 if landscape else 250, s["title"])
    # landscape: cards in the right column, examples under the title
    y = 130 if landscape else y_title_end + 46
    y_ex = y_title_end + 30
    cx = L["right_x"] if landscape else 70
    n = 0
    for i, beat in enumerate(s["beats"]):
        if i > idx:
            break
        active = i == idx
        p = ease((lt - sc["beat_t"][i] + 0.05) / REVEAL)
        if beat[0] == "example":
            ew = L["title_w"] if landscape else L["card_w"]
            lay = cached(("ex", sc["num"], i, active),
                         lambda: example_layer(beat[1], beat[2], active, ew, landscape))
            if landscape:
                paste_layer(img, lay, x0, y_ex + 50 * (1 - p), p)
                bottom = y_ex + lay.height
            else:
                y += 10
                paste_layer(img, lay, cx, y + 50 * (1 - p), p)
                y += lay.height + 24
                bottom = y
        else:
            n += 1
            lay = cached(("card", sc["num"], i, active),
                         lambda: card_layer(beat[0], n, active, L["card_w"], L["compact_cards"]))
            paste_layer(img, lay, cx, y + 50 * (1 - p), p)
            y += lay.height + (18 if landscape else 24)
            bottom = y
        if bottom > L["content_limit"]:
            print(f"WARNING: slide {sc['num']} content reaches y={bottom}", file=sys.stderr)
    draw_subtitle(img, sc["beats"][idx] if idx >= 0 else "")
    return img


def render_recap(sc, lt, idx):
    img = BACKGROUND.convert("RGBA")
    landscape = W > H
    x0 = L["left_x"] if landscape else 70
    img.alpha_composite(cached(("chip", "recap"), lambda: chip("RECAP")), (x0, 130 if landscape else 150))
    draw_title(img, x0, 225 if landscape else 250, C.RECAP["title"], W - 2 * x0)
    items = C.RECAP["items"]
    rows = math.ceil(len(items) / 2)
    cw = (W - 2 * x0 - 40) // 2 if landscape else 940
    y = 360 if landscape else 400
    yy = y
    for i, (text, _) in enumerate(items):
        if i > idx:
            break
        active = i == idx
        p = ease((lt - sc["beat_t"][i] + 0.05) / 0.35)
        lay = cached(("recap", i, active), lambda: card_layer(text, "check", active, cw, compact=True))
        if landscape:
            col, row = divmod(i, rows)
            px, py = x0 + col * (cw + 40), y + row * 132
        else:
            px, py = 70, yy
            yy += lay.height + 16
        paste_layer(img, lay, px, py + 40 * (1 - p), p)
    draw_subtitle(img, sc["beats"][idx] if idx >= 0 else "")
    return img


def render_scene(sc, lt, idx=None):
    if idx is None:
        idx = current_beat(sc, lt)
    k, d = sc["kind"], sc["data"]
    if k == "hero":
        return render_hero(sc, lt, d["kicker"], d["line1"], d["line2"], d["sub"], idx)
    if k == "outro":
        return render_hero(sc, lt, None, d["line1"], d["line2"], d["sub"], idx)
    if k == "recap":
        return render_recap(sc, lt, idx)
    return render_slide(sc, lt, idx)


def state_key(sc, lt):
    """Frames with the same key look identical (ignoring the progress bar)."""
    idx = current_beat(sc, lt)
    if sc["kind"] in ("hero", "outro"):
        return (id(sc), idx, min(int(lt * FPS), int(1.1 * FPS)))
    if idx < 0:
        return (id(sc), idx, 0)
    q = min(int((lt - sc["beat_t"][idx] + 0.05) * FPS), int(REVEAL * FPS) + 1)
    return (id(sc), idx, q)


# ---------------------------------------------------------------- main
def main(name):
    configure(name)
    out = os.path.join(HERE, C.THEME["out"])
    scenes = build_scenes()
    lines = [b for sc in scenes for b in sc["beats"]]
    # A content file may supply AUDIO: the spoken lines (e.g. Hindi), one per beat.
    # The screen and subtitles keep showing the beats' own text.
    spoken = getattr(C, "AUDIO", lines)
    if len(spoken) != len(lines):
        sys.exit(f"AUDIO has {len(spoken)} lines but the video has {len(lines)} beats")
    print(f"[{name}] synthesizing {len(spoken)} narration lines…")
    clips, rate = synthesize(spoken)
    total = layout_timeline(scenes, clips, rate)
    print(f"video length: {total:.1f}s")
    wav = build_audio(scenes, total, rate)

    if C.THEME.get("chapters"):
        write_chapters(scenes, os.path.join(HERE, C.THEME["chapters"]))
    if C.THEME.get("thumbnail"):
        thumb = render_scene(scenes[0], 5.0, idx=-1).convert("RGB").resize((1280, 720), Image.LANCZOS)
        thumb.save(os.path.join(HERE, C.THEME["thumbnail"]))

    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "160k", "-ar", "44100", "-movflags", "+faststart", "-shortest", out]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    grad_bar = gradient(W, 10, False)
    last_key, last_bytes, frame_cache, prev_final = None, None, {}, {}
    si = 0
    for f in range(int(math.ceil(total * FPS))):
        t = f / FPS
        while si < len(scenes) - 1 and t >= scenes[si + 1]["start"]:
            si += 1
        sc = scenes[si]
        lt = t - sc["start"]
        fade = si > 0 and lt < XF
        key = state_key(sc, lt)
        bar = int(W * t / total)
        full_key = (key, bar, int(lt * FPS) if fade else -1)
        if full_key == last_key:
            ff.stdin.write(last_bytes)
            continue
        if key not in frame_cache:
            if len(frame_cache) > 40:
                frame_cache.clear()
            frame_cache[key] = render_scene(sc, lt).convert("RGB")
        img = frame_cache[key]
        if fade:
            prev = scenes[si - 1]
            if si not in prev_final:
                prev_final[si] = render_scene(prev, prev["dur"]).convert("RGB")
            img = Image.blend(prev_final[si], img, ease(lt / XF))
        else:
            img = img.copy()
        ImageDraw.Draw(img).rectangle([0, 0, W, 9], fill=(40, 38, 52))
        img.paste(grad_bar.crop((0, 0, max(bar, 1), 10)), (0, 0))
        last_key, last_bytes = full_key, img.tobytes()
        ff.stdin.write(last_bytes)
    ff.stdin.close()
    ff.wait()
    if ff.returncode:
        sys.exit("ffmpeg failed")
    print("wrote", out)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not os.path.exists(os.path.join(HERE, f"content_{sys.argv[1]}.py")):
        sys.exit("usage: make_video.py instagram|youtube|instagram_hi|youtube_hi")
    main(sys.argv[1])
