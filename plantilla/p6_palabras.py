"""PASO 6 · En qué segundo de su frase se dice cada palabra, medido sobre la voz YA montada → trabajo/palabras.txt. Con esto se ponen las entradas de los textos en escenas.js.
Sirve también de primer control: si aquí falta una palabra o sale cortada, el corte de voz está mal."""
from comun import *
import mlx_whisper
v = audio(sr=16000, ruta=T + "/voz.wav"); TI = lee_json("tiempos.json"); L = []; p = np.zeros(8000, np.float32)
for t in TI["escenas"]:
    x = v[int(t["f0"] / FPS * 16000):int((t["f0"] + t["n"]) / FPS * 16000)]      # medio segundo de silencio a cada lado: sin él, Whisper se come o se inventa la primera palabra
    r = mlx_whisper.transcribe(np.concatenate([p, x, p]), path_or_hf_repo="mlx-community/whisper-large-v3-mlx", language=E.IDIOMA, word_timestamps=True, condition_on_previous_text=False)
    L.append(f"{t['id']}  " + "  ".join(f"{w['start'] - .5:.2f} {w['word'].strip()}" for s in r["segments"] for w in s["words"])); print(L[-1], flush=True)
open(T + "/palabras.txt", "w").write("\n".join(L) + "\n")
