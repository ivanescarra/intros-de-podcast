"""Piezas comunes. No hay nada que tocar aquí."""
import os, sys, json, shutil, subprocess, platform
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
CHIP_M = platform.machine() == "arm64" and os.environ.get("INTEL") != "1"        # INTEL=1 obliga a usar el camino de los Mac Intel, para probarlo
# Procesos a la vez, según la memoria: 3 con 16 GB, 6 con 32. NO subirlo a lo loco: con 8 procesos de imágenes 1080p un Mac de 16 GB se queda sin memoria, llena el disco y se cuelga
GB = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**30
NP = int(os.environ.get("NP", max(2, min(6, int(GB // 5), os.cpu_count() // 2))))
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
    """modo: persona | sujeto | caras. Con Apple Vision; si en este Mac no funciona, instalar.sh deja herr/usar_onnx y se usa la red de recorta_onnx.py"""
    if modo != "caras" and (os.environ.get("RECORTE") == "onnx" or os.path.exists(RAIZ + "/herr/usar_onnx")):
        import runpy; runpy.run_path(RAIZ + "/herr/recorta_onnx.py")["recorta"](entrada, salida); return
    if not os.path.exists(RECORTA): sys.exit("Falta herr/recorta: ejecuta ./instalar.sh (necesita macOS 14 o posterior)")
    r = subprocess.run([RECORTA, modo, entrada, salida], capture_output=True, text=True)
    if r.returncode and modo == "caras": open(salida, "w").write("{}"); print("  sin detector de caras: rellena a mano", salida, "(guia/09-mac-intel.md)", flush=True); return
    if r.returncode: sys.exit(f"Apple Vision no funciona en este Mac ({r.stdout.strip() or r.stderr.strip()[-200:]}). Ejecuta ./instalar.sh otra vez: pone la alternativa")
    if "AVISO" in r.stdout: print("  " + r.stdout.strip().splitlines()[-1], "→ declara el micro y el portátil en «fijos»", flush=True)

# --- transcripción: mlx en los Mac con chip M, faster-whisper (procesador) en los Intel. Devuelven lo mismo
_whisper = None
def transcribe(x, palabras=True, largo=False):
    """x = audio mono a 16 kHz → [{"start", "end", "text", "words": [{"start", "end", "word"}]}]. largo = episodio entero"""
    global _whisper
    if CHIP_M:
        import mlx_whisper
        return mlx_whisper.transcribe(x, path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language=E.IDIOMA, word_timestamps=palabras, condition_on_previous_text=False)["segments"]
    import types; sys.modules.setdefault("av", types.ModuleType("av"))      # trae otra copia de ffmpeg que choca con la de OpenCV. No hace falta: el audio ya va leído
    from faster_whisper import WhisperModel, BatchedInferencePipeline
    if _whisper is None: _whisper = WhisperModel(os.environ.get("WHISPER", "large-v3-turbo"), device="cpu", compute_type="int8", cpu_threads=max(4, os.cpu_count() // 2))
    if largo: g, _ = BatchedInferencePipeline(_whisper).transcribe(x, language=E.IDIOMA, word_timestamps=True, batch_size=8)
    else: g, _ = _whisper.transcribe(x, language=E.IDIOMA, word_timestamps=palabras, condition_on_previous_text=False)
    S = []
    for s in g:
        S.append(dict(start=s.start, end=s.end, text=s.text, words=[dict(start=w.start, end=w.end, word=w.word) for w in s.words or []]))
        if largo and len(S) % 40 == 0: print(f"  {s.end / 60:.0f} min transcritos", flush=True)
    return S
