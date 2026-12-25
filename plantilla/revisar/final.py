"""Control del vídeo ACABADO.  revisar/final.py video.mp4
1 · la mezcla transcrita frase a frase: ¿se entiende todo con la música puesta?   2 · labios y voz: desfase en ms de cada plano (menos de 20)
3 · trozos en los que la imagen se queda parada más de medio segundo              4 · último fotograma y duración"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import *
f = sys.argv[1]; TI = lee_json("tiempos.json"); P = planos(); m = audio(sr=16000, ruta=f); p = np.zeros(4000, np.float32)
try:
    import mlx_whisper
    for t in TI["escenas"]:
        a, b = t["f0"] / FPS, (t["f0"] + t["n"]) / FPS; r = mlx_whisper.transcribe(np.concatenate([p, m[int(a * 16000):int(b * 16000)], p]), path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language=E.IDIOMA, condition_on_previous_text=False); print(f"{t['id']} {a:6.2f}  " + " ".join(s["text"].strip() for s in r["segments"]), flush=True)
except ImportError: print("(sin mlx_whisper: no se transcribe)")
m8 = m[::2]; o = []
for t in TI["escenas"]:
    for q in t["planos"]:
        if q["n"] < 18: continue
        d = min(q["n"] / FPS, 3); s = (P[q["id"]]["desde"] + q["primero"]) / FPS; x = np.diff(audio(s, s + d, 16000)[::2]); j = int((t["f0"] + q["en"]) / FPS * 8000); b = 960; i = max(0, j - b); y = np.diff(m8[i:j + len(x) + b]); c = np.abs(np.correlate(y, x, "valid")); o.append((q["id"], round((int(c.argmax()) - (j - i)) / 8)))
print("desfase entre labios y voz, ms:", *[f"{n}:{v}" for n, v in o], "" if all(abs(v) < 20 for _, v in o) else "  ← MAL")
v = cv2.VideoCapture(f); ant = None; Q = []; nf = int(v.get(7))
while True:
    ok, a = v.read()
    if not ok: break
    g = cv2.cvtColor(cv2.resize(a, (320, 180), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY).astype(np.float32)
    if ant is not None: Q.append(float((np.abs(g - ant) > 6).mean() * 100))
    ant = g; ult = a
i = 0; par = []
while i < len(Q) and i < TI["fin"]:
    j = i
    while j < len(Q) and Q[j] < .6: j += 1
    if j - i >= FPS / 2: par.append(f"{i / FPS:.1f}-{j / FPS:.1f} s")
    i = max(j, i + 1)
print("imagen parada más de 0,5 s:", par or "no"); print(f"duración {nf / FPS:.2f} s · último fotograma, brillo {ult.mean():.1f} (0 = negro limpio)")
