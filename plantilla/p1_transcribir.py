"""PASO 1 · Transcribe el episodio entero con el tiempo de cada palabra.
Salen trabajo/transcripcion.txt (para leerla ENTERA y elegir frases) y trabajo/palabras.json ([inicio, fin, palabra]).
Solo un trozo, en segundos (lo rápido en un Mac Intel):  p1_transcribir.py tramo 900 960
También:  p1_transcribir.py busca "la risa es" "no eres tú"   → dónde está cada frase, al centisegundo, y cuánto silencio tiene a los lados."""
from comun import *
import re, time, unicodedata
hms = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
norm = lambda s: re.sub(r"[^a-z0-9ñ ]", "", unicodedata.normalize("NFKD", s.lower().replace("ñ", "~")).encode("ascii", "ignore").decode().replace("~", "ñ")).strip()

def episodio():
    x = audio(sr=16000); print(f"{len(x) / 16000 / 60:.0f} min de audio." + (" En un Mac M4 tarda más o menos un cuarto de su duración" if CHIP_M else " En un Mac Intel puede tardar tanto como dura, o más. Déjalo en segundo plano"), flush=True)
    t0 = time.time(); r = transcribe(x, largo=True); P = [[round(w["start"], 2), round(w["end"], 2), w["word"].strip()] for s in r for w in s.get("words", [])]
    guarda_json("palabras.json", P)
    L, c = [], []                                                                 # una línea por frase, con su segundo exacto: así se leen y se copian los tiempos
    for i, w in enumerate(P):
        c.append(w); fin = i + 1 == len(P)
        if fin or w[2][-1:] in ".?!…" or P[i + 1][0] - w[1] > .7 or w[1] - c[0][0] > 14: L.append(f"[{hms(c[0][0])} · {c[0][0]:.2f} → {w[1]:.2f}] " + " ".join(q[2] for q in c)); c = []
    open(T + "/transcripcion.txt", "w").write("\n".join(L) + "\n")
    print(f"{len(P)} palabras en {(time.time() - t0) / 60:.1f} min → trabajo/transcripcion.txt")

def tramo(a, b):
    print("  ".join(f"{a - .5 + w['start']:.2f} {w['word'].strip()}" for s in transcribe(np.concatenate([np.zeros(8000, np.float32), audio(a, b, 16000)])) for w in s["words"]))

def busca(frases):
    P = lee_json("palabras.json"); N = [norm(p[2]) for p in P]
    for q in frases:
        k = norm(q).split(); hay = False
        for i in range(len(N) - len(k) + 1):
            if N[i:i + len(k)] == k:
                hay = True; j = i + len(k) - 1; antes = P[i][0] - P[i - 1][1] if i else 9; tras = P[j + 1][0] - P[j][1] if j + 1 < len(P) else 9
                print(f"{P[i][0]:.2f} → {P[j][1]:.2f}  ({hms(P[i][0])})  aire {antes:.2f} / {tras:.2f} s   …{' '.join(p[2] for p in P[max(0, i - 8):i])} «{' '.join(p[2] for p in P[i:j + 1])}» {' '.join(p[2] for p in P[j + 1:j + 13])}…")
        if not hay: print("no está tal cual:", q)
if __name__ == "__main__":
    if sys.argv[1:2] == ["busca"]: busca(sys.argv[2:])
    elif sys.argv[1:2] == ["tramo"]: tramo(float(sys.argv[2]), float(sys.argv[3]))
    else: episodio()
