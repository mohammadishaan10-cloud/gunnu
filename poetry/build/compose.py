"""Lay the voice lines on a timeline, write an original ambient score
(tanpura-like drone + soft piano + pad), mix, and emit timeline.js for the page."""
import json, os, subprocess, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from poem import COUPLETS, TITLE

SR = 44100
INTRO, LEAD, GAP, HOLD, OUTRO = 5.0, 1.0, 1.5, 3.2, 7.0

def load(path, af=None):
    cmd = ["ffmpeg", "-v", "error", "-i", path] + (["-af", af] if af else []) + ["-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).astype(np.float64)

def speech_span(x, floor_db=-40):
    """First/last 10 ms frame within floor_db of the clip's loudest frame."""
    f = int(0.01 * SR); n = len(x) // f
    db = 10 * np.log10((x[: n * f].reshape(n, f) ** 2).mean(1) + 1e-12)
    on = np.nonzero(db > db.max() + floor_db)[0]
    return on[0] * f, (on[-1] + 1) * f, db, on

words = json.load(open(f"{ROOT}/audio/lines/words.json"))
clips, TARGET_DB = [], -18.0
for i in range(8):
    # high-pass removes DC and rumble; then trim the TTS padding and level every line alike
    x = load(f"{ROOT}/audio/lines/line{i}.mp3", "highpass=f=70:poles=2")
    a, b, db, on = speech_span(x)
    a0, b0 = max(0, a - int(.05 * SR)), min(len(x), b + int(.25 * SR))
    voiced = db[on]; rms_db = 10 * np.log10(np.mean(10 ** (voiced / 10)))
    clips.append(x[a0:b0] * 10 ** ((TARGET_DB - rms_db) / 20))
    # WordBoundary offsets run ahead of the sound: anchor the first word to the measured onset
    lag = a / SR - words[i][0]["t"]
    for w in words[i]:
        w["t"] = w["t"] + lag - a0 / SR
        w["d"] = max(.12, min(w["d"], (b - a0) / SR - w["t"] + .05))

# ---- timeline -------------------------------------------------------------
t, scenes, lines, li = INTRO, [], [], 0
for ci, c in enumerate(COUPLETS):
    s0 = t; t += LEAD
    for k, (roman, deva) in enumerate(c):
        dur = len(clips[li]) / SR
        rw = roman.split()
        wt = [{"w": rw[j], "t": round(t + w["t"], 3), "d": round(w["d"], 3)} for j, w in enumerate(words[li])]
        lines.append({"i": li, "couplet": ci, "start": round(t, 3), "end": round(t + dur, 3),
                      "roman": roman, "deva": deva, "words": wt})
        t += dur + (GAP if k == 0 else 0); li += 1
    t += HOLD
    scenes.append({"i": ci, "start": round(s0, 3), "end": round(t, 3)})
total = round(t + OUTRO, 3)
timeline = {"title": TITLE, "intro": INTRO, "outro": round(t, 3), "total": total, "scenes": scenes, "lines": lines}
with open(f"{ROOT}/timeline.js", "w") as f:
    f.write("window.TIMELINE = " + json.dumps(timeline, ensure_ascii=False, indent=1) + ";\n")

# ---- voice track ----------------------------------------------------------
N = int(total * SR) + SR
voice = np.zeros(N, np.float32)
for ln, clip in zip(lines, clips):
    a = int(ln["start"] * SR); voice[a:a + len(clip)] += clip

def reverb(x, secs, decay, mix, seed):
    rng = np.random.default_rng(seed); n = int(secs * SR)
    ir = rng.standard_normal(n) * np.exp(-np.arange(n) / (decay * SR)); ir[0] = 0; ir /= np.sqrt((ir ** 2).sum())
    L = 1 << int(np.ceil(np.log2(len(x) + n)))
    wet = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L)[:len(x)]
    return (1 - mix) * x + mix * wet

voice = reverb(voice, 1.4, 0.35, 0.18, 1)

# ---- score (key of D; Sa = D3) -------------------------------------------
tt = np.arange(N) / SR
def hz(semi, base=146.83): return base * 2 ** (semi / 12)
music = np.zeros(N)

# tanpura-like drone: Pa, Sa', Sa', Sa plucked in a slow 4 s cycle, rich harmonics
pattern = [hz(-5), hz(12), hz(12), hz(0)]
step = 1.0
for n0 in np.arange(0.2, total, step):
    f0 = pattern[int(round(n0 / step)) % 4]
    a, L = int(n0 * SR), int(4.5 * SR)
    seg = tt[:min(L, N - a)]
    tone = sum((0.7 ** h) * np.sin(2 * np.pi * f0 * (h + 1) * seg * (1 + 0.0004 * h)) for h in range(9))
    env = (1 - np.exp(-seg / 0.02)) * np.exp(-seg / 1.8)
    music[a:a + len(seg)] += 0.035 * tone * env

# warm pad following a slow progression, one chord per 8 s
chords = [[0, 3, 7, 10], [-4, 0, 3, 8], [-2, 2, 5, 9], [-5, -1, 2, 7]]  # Dm7, Bbmaj7, Cmaj7(ish), Gm-ish
CH = 8.0
for k, c0 in enumerate(np.arange(0, total, CH)):
    seg = tt[: int((CH + 3) * SR)]; a = int(c0 * SR); seg = seg[: max(0, min(len(seg), N - a))]
    env = np.sin(np.pi * np.clip(seg / (CH + 3), 0, 1)) ** 2
    pad = sum(np.sin(2 * np.pi * hz(s) * seg + np.sin(2 * np.pi * 0.2 * seg) * 0.6) +
              0.5 * np.sin(2 * np.pi * hz(s) * 1.003 * seg) for s in chords[k % 4])
    music[a:a + len(seg)] += 0.012 * pad * env

# sparse soft piano: a gentle motif in D minor pentatonic-ish (Bhoopali-free, original)
motif = [(0, 14), (1.5, 12), (3, 10), (4, 9), (6, 7), (7.5, 9)]
def piano(f, L=3.5):
    s = tt[: int(L * SR)]
    tone = np.sin(2 * np.pi * f * s) + 0.35 * np.sin(4 * np.pi * f * s) + 0.12 * np.sin(6 * np.pi * f * s)
    return tone * (1 - np.exp(-s / 0.004)) * np.exp(-s / 0.9)
for bar, b0 in enumerate(np.arange(INTRO - 4.0, total - 4, 8.0)):
    for off, semi in motif:
        if bar % 2 and off > 5: continue
        a = int((b0 + off) * SR); p = piano(hz(semi)); p = p[: max(0, N - a)]
        music[a:a + len(p)] += 0.05 * p

music = reverb(music, 3.5, 1.1, 0.55, 2)

# duck music under each line: a gate over the speech spans, ~150 ms attack, ~600 ms release
gate = np.zeros(N)
for ln in lines:
    gate[int((ln["words"][0]["t"] - .3) * SR): int((ln["words"][-1]["t"] + ln["words"][-1]["d"] + .2) * SR)] = 1
# envelope follower at a 100 Hz control rate, then interpolated to audio rate
CR = 100; ctl = gate[:: SR // CR]; env, e = np.zeros(len(ctl)), 0.0
att, rel = 1 - np.exp(-1 / (.15 * CR)), 1 - np.exp(-1 / (.6 * CR))
for i, v in enumerate(ctl):
    e += (v - e) * (att if v > e else rel); env[i] = e
g = np.interp(np.arange(N), np.arange(len(ctl)) * (SR // CR), env)
duck = 1 - 0.6 * np.clip(g, 0, 1)
fade = np.clip(tt / 2.5, 0, 1) * np.clip((total - tt) / 4.0, 0, 1)
mix = voice / np.abs(voice).max() * 0.85 + music / np.abs(music).max() * 0.40 * duck * fade
mix = mix[: int(total * SR)]
mix = np.tanh(mix * 1.1) / np.tanh(1.1)
mix *= 0.9 / np.abs(mix).max()
pcm = (np.repeat(mix[:, None], 2, 1) * 32767).astype("<i2").tobytes()
raw = ["-f", "s16le", "-ar", str(SR), "-ac", "2", "-i", "-"]
# two-pass loudness normalisation to -15 LUFS / -1.5 dBTP
meas = subprocess.run(["ffmpeg", "-hide_banner", *raw, "-af", "loudnorm=I=-15:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                      input=pcm, capture_output=True, check=True).stderr.decode()
m = json.loads(meas[meas.rindex("{"):])
ln_af = (f"loudnorm=I=-15:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
         f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", *raw, "-af", ln_af, "-ar", str(SR),
                "-c:a", "libmp3lame", "-b:a", "192k", f"{ROOT}/audio/poem.mp3"], input=pcm, check=True)
print("total", total, "s;", len(lines), "lines")
