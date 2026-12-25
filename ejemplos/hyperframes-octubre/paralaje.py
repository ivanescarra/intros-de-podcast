"""v2 — 2,5D sobre la base: separa a las personas del fondo (silueta de Apple Vision) y empuja cada capa a distinta velocidad.
- No se recortan capas (el brazo del micro cruza por delante de Antonio y se partía): se deforma la imagen con un campo
  de desplazamiento suave. Cerca de la persona manda la transformación de primer plano (escala 1 → 1+FG_GROW, anclada
  en la cara); lejos, la del fondo (1 → 1+BG_GROW, con deriva lateral). Transición de ~150 px: sin huecos ni cortes.
- Planos: cada tramo, o trozo de tramo si la multicámara cambia de cámara dentro.
- El fondo lleva un desenfoque leve que crece con el empuje (profundidad de campo).
Entrada: assets/base_v4.mp4, render/base_mascara.gray (960×540), render/timeline_v4.json, render/caras_v4.json
Salida: assets/base_v5.mp4 (mudo). Uso: python -I paralaje.py
"""
import json, os, subprocess
import cv2
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
R = lambda *a: os.path.join(P, *a)
W, H, MW, MH, FPS = 1920, 1080, 960, 540, 24
BG_GROW, FG_GROW, DRIFT, BLUR = 0.025, 0.075, 18, 2.2

def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)

small = np.stack([cv2.resize(f, (96, 54), interpolation=cv2.INTER_AREA) for f in frames(R("assets", "base_v4.mp4"))]).astype(np.float32)
N = len(small)
M = np.fromfile(R("render", "base_mascara.gray"), np.uint8).reshape(-1, MH, MW)[:N]
TL = json.load(open(R("render", "timeline_v4.json")))
CARAS = [q for q in json.load(open(R("render", "caras_v4.json")))["muestras"] if "x" in q]

# planos: cortes de tramo + cambios de cámara dentro de un tramo
diff = np.abs(np.diff(small, axis=0)).mean(axis=(1, 2, 3))
cuts = {0, N}
for c in TL:
    cuts.add(int(round(c["t"] * FPS)))
cuts |= {i + 1 for i, d in enumerate(diff) if d > 18}
cuts = sorted(c for c in cuts if 0 <= c <= N)
shots = [(a, b) for a, b in zip(cuts, cuts[1:]) if b - a > 0]
json.dump({"cambios_de_camara": [c / FPS for c in cuts[1:-1]]}, open(R("render", "planos.json"), "w"))  # lo usa construir_v4.py
print("planos", len(shots), "· cambios de cámara dentro de tramo:", sorted({i + 1 for i, d in enumerate(diff) if d > 18} - {int(round(c['t'] * FPS)) for c in TL}))

def anchor(a, b):
    s = [q for q in CARAS if a / FPS <= q["t"] < b / FPS]
    s = [q for q in s if q["x"] + q["w"] / 2 > 0.4] or s
    if not s:
        return W / 2, H / 2
    return float(np.median([(q["x"] + q["w"] / 2) * W for q in s])), float(np.median([(q["y"] + q["h"] / 2) * H for q in s]))

def M_full(i):
    m = cv2.resize(M[i], (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
    return m

def warp(img, s, cx, cy, dx, interp=cv2.INTER_LINEAR):
    A = np.float32([[s, 0, cx - s * cx + dx], [0, s, cy - s * cy]])
    return cv2.warpAffine(img, A, (W, H), flags=interp, borderMode=cv2.BORDER_REFLECT)

out = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                        "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-g", "12", "-movflags", "+faststart",
                        R("assets", "base_v5.mp4")], stdin=subprocess.PIPE)
# rejilla de coordenadas de salida (se reutiliza en todos los fotogramas)
GX, GY = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
src = frames(R("assets", "base_v4.mp4"))
for k, (a, b) in enumerate(shots):
    cx, cy = anchor(a, b)
    side = -1 if cx > W / 2 else 1          # el fondo deriva hacia el lado libre
    n = b - a
    for i in range(a, b):
        f = next(src)
        p = (i - a) / max(1, n - 1)
        e = p * p * (3 - 2 * p) * 0.35 + p * 0.65   # casi lineal, con arranque y final suaves
        sb, sf, dx = 1 + BG_GROW * e, 1 + FG_GROW * e, side * DRIFT * e
        # peso «primer plano»: silueta dilatada y muy suavizada (transición de ~150 px), en coordenadas de salida
        m = cv2.dilate(M[i], np.ones((9, 9), np.uint8)).astype(np.float32) / 255
        m = cv2.GaussianBlur(m, (0, 0), 28)
        m = np.clip(m * 1.6, 0, 1)
        m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR)
        Af = np.float32([[sf, 0, cx - sf * cx], [0, sf, cy - sf * cy]])
        wgt = cv2.warpAffine(m, Af, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # mapa inverso: de cada píxel de salida al píxel de origen, mezclando las dos transformaciones
        fxs, fys = cx + (GX - cx) / sf, cy + (GY - cy) / sf
        bxs, bys = cx + (GX - cx - dx) / sb, cy + (GY - cy) / sb
        mx = wgt * fxs + (1 - wgt) * bxs
        my = wgt * fys + (1 - wgt) * bys
        sharp = cv2.remap(f, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        r = BLUR * e
        if r > 0.3:
            soft = cv2.GaussianBlur(sharp, (0, 0), r)
            comp = (sharp * wgt[..., None] + soft * (1 - wgt[..., None])).astype(np.uint8)
        else:
            comp = sharp
        out.stdin.write(comp.tobytes())
    print(f"plano {k:02d} {a / FPS:6.2f}-{b / FPS:6.2f} s · ancla {cx:.0f},{cy:.0f}")
out.stdin.close(); out.wait()
print("ok", R("assets", "base_v5.mp4"))
