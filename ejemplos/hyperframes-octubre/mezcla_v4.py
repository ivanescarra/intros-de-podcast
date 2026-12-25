"""Intro Antonio Moar (plantilla v4) — voz + música + efectos sobre render/v4_video.mp4 → «Intro podcast Antonio Moar v1.mp4» a −14 LUFS.
Sin efectos con tono (ver sintetizar_sfx.py). Música (Mixkit #140, 132,5 BPM) alineada para que un golpe de compás caiga
en «POR 1 €?»; se corta en seco 0,5 s antes de «muere» y «quiero» y vuelve con el golpe.
"""
import json, os, subprocess
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
SFX = os.path.expanduser("~/.claude/skills/sound-effects/sfx")
OWN = lambda n: os.path.join(P, "audio", "sfx_propios", n)
SR = 48000
MUSIC = os.path.join(P, "audio", "mixkit-140.mp3")  # "Cyberpunk City", Alejandro Magaña (A. M.), Mixkit #140
BEAT = 3.421  # golpe de compás del archivo de música
MUSIC_DB, WHOOSH_DB, BOOM_DB, SUB_DB, SOFT_DB = -20, -14, -10, -13, -18
WHOOSHES = [OWN("whoosh_ruido.wav"), "whoosh/fs830856.ogg", "transition/fs-683096-woosh.ogg"]
BOOM, SUB, CLIC = OWN("boom.wav"), "impact/kenney-sci-lowfrequency-explosion-000.ogg", OWN("clic.wav")
SWISH, THUD = "whoosh/fs-683101-quick-woosh.ogg", "impact/kenney-impact-impactsoft-heavy-001.ogg"

def load(path, start=None, dur=None):
    cmd = ["ffmpeg", "-v", "error"] + (["-ss", str(start)] if start is not None else []) + ["-i", path]
    cmd += (["-t", str(dur)] if dur is not None else []) + ["-f", "f32le", "-ac", "2", "-ar", str(SR), "-"]
    raw = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL).stdout
    return np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()

def rms_db(x, floor_db=-45):
    m = x.mean(1); n = int(SR * 0.05)
    r = 20 * np.log10(np.sqrt((m[: len(m) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9)
    act = r[r > floor_db]
    return float(10 * np.log10(np.mean(10 ** (act / 10)))) if len(act) else -99.0

def peak_time(x):
    return int(np.argmax(np.convolve(np.abs(x.mean(1)), np.ones(480) / 480, mode="same"))) / SR

ev = json.load(open(os.path.join(P, "render", "eventos_v4.json")))
OFF, D = ev["off"], ev["duracion"]
# el golpe de compás cae en el rótulo (0,84 s) o, sin rótulo, en «3.600»
MUSIC_START = BEAT - (0.84 if OFF > 0 else ev["golpes"]["3600"])
N = int(D * SR)
voice = np.zeros((N, 2), np.float32)
v = np.fromfile(os.path.join(P, "render", "voz_v4.f32"), dtype=np.float32).reshape(-1, 2)
i0 = int(round(OFF * SR)); voice[i0:i0 + len(v)] = v[: N - i0]
V = rms_db(voice[i0:int(ev["voz_end"] * SR)])
sfx = np.zeros_like(voice)
cache = {}

def S(name):
    if name not in cache:
        x = load(name if name.startswith("/") else os.path.join(SFX, name)); cache[name] = (x, rms_db(x), peak_time(x))
    return cache[name]

def place(name, t, rel_db, align_peak=False, reverse=False, peak_dbfs=None):
    x, r, pk = S(name)
    if reverse:
        x = x[::-1].copy(); pk = len(x) / SR - pk
    if peak_dbfs is not None:
        r = 20 * np.log10(np.abs(x).max() + 1e-9) - peak_dbfs + rel_db + V
    i = int(round((t - (pk if align_peak else 0)) * SR))
    g = 10 ** ((rel_db - r + V) / 20)
    if i < 0:
        x, i = x[-i:], 0
    j = min(N, i + len(x)); sfx[i:j] += x[: j - i] * g

# transiciones: whoosh en destellos y barridos (no en los saltos de pausa, que se tapan solo con el zoom)
marks = [float(t) for t in ev["trans"]] + ([OFF] if OFF > 0 else [])
for n, t in enumerate(sorted(marks)):
    place(WHOOSHES[n % 3], t, WHOOSH_DB, align_peak=True)
# avión que entra en cuadro: whoosh largo de ruido
place(OWN("whoosh_ruido.wav"), ev["avion"] + 0.3, WHOOSH_DB + 2, align_peak=True)

# golpes graves
for k, t in ev["golpes"].items():
    place(BOOM, t - 0.02, BOOM_DB); place(SUB, t - 0.02, SUB_DB)

# clics sin tono en los contadores (3.600 y 5 %)
a = ev["tic_conf"]
for k in range(14):
    place(CLIC, a + 0.95 * (1 - (1 - k / 14) ** 2), 0, peak_dbfs=-25)
for k in range(5):
    place(CLIC, ev["tic_curva"] - 0.06 + 0.07 * k, 0, peak_dbfs=-24)
# tiros 2 y 3 (el primero lleva el golpe), lápidas que caen, barra de vida y tachados
for t in ev["tiros"][1:]:
    place(THUD, t, SOFT_DB + 2)
for t in ev["lapidas_in"]:
    place(THUD, t + 0.38, SOFT_DB)            # la lápida aterriza al final de su subida
place(SWISH, ev["diana"] + 0.1, SOFT_DB, align_peak=True)   # la mira se cierra sobre Antonio
for t in ev["barra"] + ev["tachados"]:
    place(SWISH, t, SOFT_DB, align_peak=True)

# golpe grave al revés que muere en el corte a negro, silencio, golpe de la tarjeta
x, r, pk = S(BOOM)
place(BOOM, ev["voz_end"] - len(x) / SR, BOOM_DB - 4, reverse=True)
place(BOOM, ev["tarjeta"] - 0.02, BOOM_DB); place(SUB, ev["tarjeta"] - 0.02, SUB_DB)
cut = int(ev["voz_end"] * SR)
sfx[cut: int(ev["tarjeta"] * SR) - 2000] = 0

# música: desde el rótulo hasta el corte a negro, con dos cortes en seco antes de las frases fuertes
m = load(MUSIC, start=MUSIC_START, dur=ev["voz_end"] + 0.5)
music = np.zeros_like(voice)
L = min(cut, len(m))
music[:L] = m[:L] * 10 ** ((MUSIC_DB - rms_db(m) + V) / 20)
for t in ev["huecos_musica"]:
    a_, b_ = int((t - 0.5) * SR), int((t - 0.02) * SR)
    f = int(0.03 * SR)
    music[a_ - f:a_] *= np.linspace(1, 0, f)[:, None]; music[a_:b_] = 0
    music[b_:b_ + f] *= np.linspace(0, 1, f)[:, None]
fo = int(0.12 * SR); music[cut - fo: cut] *= np.linspace(1, 0, fo)[:, None]
fi = int(0.25 * SR); music[:fi] *= np.linspace(0, 1, fi)[:, None]

mix = voice + music + sfx
mix /= max(1.0, np.abs(mix).max() / 0.95)
raw = os.path.join(P, "render", "mezcla_v4.f32")
mix.astype(np.float32).tofile(raw)
for name, bus in [("voz", voice), ("musica", music), ("sfx", sfx)]:
    bus.astype(np.float32).tofile(os.path.join(P, "render", f"bus4_{name}.f32"))

out = os.path.join(P, "Intro podcast Antonio Moar v2.mp4")
fmt = ["-f", "f32le", "-ar", str(SR), "-ch_layout", "stereo", "-i", raw]
meas = subprocess.run(["ffmpeg", "-v", "info", *fmt, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                      capture_output=True, text=True).stderr
js = json.loads(meas[meas.rfind("{"): meas.rfind("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
      f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(P, "render", "v4_video.mp4"), *fmt, "-map", "0:v", "-map", "1:a",
                "-af", ln + ",aresample=48000,aformat=channel_layouts=stereo", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                "-shortest", "-movflags", "+faststart", out], check=True, stdin=subprocess.DEVNULL)
print("voz", round(V, 1), "dB · salida", out)
