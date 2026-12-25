"""Piezas comunes de la intro de Antonio Moar (sustituye a build.py de la intro de John): fuente, tiempos y puntos de corte."""
import json, os, subprocess, wave
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
SRC = "~/Downloads/#08 - MOAR-003.mp4"
FPS = "24"  # la fuente es 24 fps: no se convierte a 29,97 para evitar tirones
FPS_N = 24.0
W, H = 1920, 1080

def s(h, m, x): return h * 3600 + m * 60 + x

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if r.returncode:
        raise SystemExit(r.stderr[-3000:])

words = [w for sg in json.load(open(os.path.join(P, "transcript.json")))["segments"] for w in sg.get("words", [])]
wv = wave.open(os.path.join(P, "fuentes", "audio.wav"))
SR = wv.getframerate()
AUD = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16).astype(np.float32) / 32768

def db_at(t, win=0.01):
    a = AUD[int(t * SR):int((t + win) * SR)]
    return 20 * np.log10(np.sqrt((a ** 2).mean()) + 1e-9)

def quietest(a, b):
    ts = np.arange(a, max(a + 0.011, b), 0.005)
    return float(ts[int(np.argmin([db_at(t) for t in ts]))])

def neighbours(t0, t1):
    prev_end = max([w["end"] for w in words if w["end"] <= t0 + 0.02] or [t0 - 1])
    next_start = min([w["start"] for w in words if w["start"] >= t1 - 0.02] or [t1 + 1])
    return prev_end, next_start

def cut_points(t0, t1):
    prev_end, next_start = neighbours(t0, t1)
    a = quietest(max(prev_end, t0 - 0.18), t0 - 0.01)
    b = quietest(t1 + 0.02, min(next_start - 0.01, t1 + 0.30))
    return a, b
