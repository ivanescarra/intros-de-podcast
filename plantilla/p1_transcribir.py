"""PASO 1 · Transcribe el episodio entero con el tiempo de cada palabra.
Salen trabajo/transcripcion.txt (para leerla ENTERA y elegir frases) y trabajo/palabras.json ([inicio, fin, palabra]).
También:  p1_transcribir.py busca "la risa es" "no eres tú"   → dónde está cada frase, al centisegundo, y cuánto silencio tiene a los lados."""
from comun import *
import re, unicodedata
MODELO = "mlx-community/whisper-large-v3-mlx"
hms = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
norm = lambda s: re.sub(r"[^a-z0-9ñ ]", "", unicodedata.normalize("NFKD", s.lower().replace("ñ", "~")).encode("ascii", "ignore").decode().replace("~", "ñ")).strip()

def transcribe():
    import mlx_whisper
    x = audio(sr=16000); print(f"{len(x) / 16000 / 60:.0f} min de audio. Tarda más o menos un cuarto de su duración en un Mac M4", flush=True)
    r = mlx_whisper.transcribe(x, path_or_hf_repo=MODELO, language=E.IDIOMA, word_timestamps=True, condition_on_previous_text=False)
    P = [[round(w["start"], 2), round(w["end"], 2), w["word"].strip()] for s in r["segments"] for w in s.get("words", [])]
    guarda_json("palabras.json", P)
    with open(T + "/transcripcion.txt", "w") as f:
        for s in r["segments"]: f.write(f"[{hms(s['start'])} · {s['start']:.2f}] {s['text'].strip()}\n")
    print("palabras", len(P), "→ trabajo/transcripcion.txt")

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
    busca(sys.argv[2:]) if len(sys.argv) > 2 and sys.argv[1] == "busca" else transcribe()
