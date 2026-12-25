"""Piezas comunes. No hay nada que tocar aquí."""
import os, sys, json, shutil, subprocess
from fractions import Fraction
import numpy as np, cv2

RAIZ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, RAIZ)
import episodio as E

W, H = E.W, E.H
FPS = float(Fraction(str(E.FPS)))
SR = 48000
T = os.path.join(RAIZ, "trabajo")
EP = E.EPISODIO if os.path.isabs(E.EPISODIO) else os.path.join(RAIZ, E.EPISODIO)
FF = shutil.which("ffmpeg") or os.path.expanduser("~/.local/bin/ffmpeg")
RECORTA = os.path.join(RAIZ, "herr", "recorta")
# Procesos a la vez. NO subirlo a lo loco: con 8 procesos de imágenes 1080p un Mac de 16 GB se queda sin memoria, llena el disco de swap y se cuelga
NP = int(os.environ.get("NP", "3"))
JPG444 = [cv2.IMWRITE_JPEG_QUALITY, 96, cv2.IMWRITE_JPEG_SAMPLING_FACTOR, 0x111111]   # color a resolución completa: a media da dientes de sierra

def carpeta(*p):
    d = os.path.join(T, *p); os.makedirs(d, exist_ok=True); return d
def lee_json(n): return json.load(open(os.path.join(T, n)))
def guarda_json(n, x): os.makedirs(T, exist_ok=True); json.dump(x, open(os.path.join(T, n), "w"), ensure_ascii=False, indent=1)
def planos():
    """{id: {"desde": primer fotograma del episodio, "n": fotogramas, "margen": cuántos de esos van antes de la voz}}"""
    return lee_json("planos.json")
def camara(n): return E.CAMARA.get(n, next(iter(E.CAMARAS)))
def ficha(n):
    d = dict(pared="clara", no_pared=[], fijos=[], opaco=[], veto=[]); d.update(E.CAMARAS.get(camara(n), {})); return d
def elegidos():
    P = planos(); ids = [a for a in sys.argv[1:] if a in P]; return ids or list(P)

def audio(a=None, b=None, sr=SR, ruta=None):
    """voz del episodio en mono. first_pts=0 mantiene el desfase real del audio dentro del archivo"""
    c = [FF, "-v", "error"] + (["-ss", f"{a:.6f}"] if a is not None else []) + ["-i", ruta or EP] + (["-t", f"{b - a:.6f}"] if b is not None else [])
    c += ["-vn", "-af", "aresample=async=1:first_pts=0", "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(c, capture_output=True, check=True).stdout, np.float32).copy()
def db(x): return 20 * np.log10(np.sqrt(np.mean(np.square(x))) + 1e-9) if len(x) else -180.0

# --- cuentas de imagen
def escalon(a, b, x):
    u = np.clip((x - a) / (b - a), 0, 1); return (u * u * (3 - 2 * u)).astype(np.float32)
def G(x, s): return cv2.GaussianBlur(x.astype(np.float32), (0, 0), s)
def EL(n): return cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(n) | 1, int(n) | 1))
def norma(e): return np.sqrt((e * e).sum(-1))
def mezcla(a, b, u): return a + (b - a) * u
def poligonos(L, suave=0.7):
    """máscara 0-1 de una lista de polígonos, con el borde suavizado (se dibuja a 4× y se reduce)"""
    m = np.zeros((H * 4, W * 4), np.uint8)
    for p in L: cv2.fillPoly(m, [(np.array(p, np.float32) * 4).astype(np.int32)], 255)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_AREA).astype(np.float32) / 255
    return G(m, suave) if suave else m
def etalona(c):
    """color de cine, IGUAL para la pared y para las personas (0-1, BGR). Si se etalonan por separado, se nota el recorte"""
    c = np.clip(c, 0, 1); c = c + (c * c * (3 - 2 * c) - c) * .30
    l = (c * np.array([.11, .59, .30], np.float32)).sum(-1, keepdims=True); return np.clip(l + (c - l) * .97, 0, 1)
def hoja(imgs, ruta, col=4, ancho=480, textos=None):
    F = []
    for i, m in enumerate(imgs):
        q = cv2.resize(m, (ancho, int(ancho * m.shape[0] / m.shape[1])), interpolation=cv2.INTER_AREA)
        if q.ndim == 2: q = cv2.cvtColor(q, cv2.COLOR_GRAY2BGR)
        if textos: cv2.putText(q, str(textos[i]), (8, 24), 0, .7, (0, 0, 0), 4); cv2.putText(q, str(textos[i]), (8, 24), 0, .7, (0, 255, 255), 2)
        F.append(q)
    while len(F) % col: F.append(np.zeros_like(F[0]))
    os.makedirs(os.path.dirname(ruta), exist_ok=True); cv2.imwrite(ruta, np.vstack([np.hstack(F[i:i + col]) for i in range(0, len(F), col)]), [1, 88])
def recorta(modo, entrada, salida):
    if not os.path.exists(RECORTA): sys.exit("Falta herr/recorta: ejecuta ./instalar.sh (necesita macOS 14 o posterior)")
    subprocess.run([RECORTA, modo, entrada, salida], check=True, stdout=subprocess.DEVNULL)
