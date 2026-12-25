"""PASO 3 · Planos, fotogramas y primer recorte.
Mira dónde cambia de cámara el episodio DENTRO de cada frase (pasa mucho a media palabra) y hace un plano por trozo: A1, A2, B1…
Salen trabajo/planos.json, trabajo/planos/<id>/{i,s,p} (imagen, sujeto, persona), trabajo/planos/<id>/caras.json y la hoja trabajo/hojas/planos.jpg.
Añade ids al final para rehacer solo esos."""
from comun import *
from concurrent.futures import ThreadPoolExecutor
MARGEN = 10   # fotogramas de más a cada lado (si no hay corte): las transiciones necesitan imagen real y así ninguna cara se congela

def mini(f, n):
    r = subprocess.run([FF, "-v", "error", "-ss", f"{max(0, (f - .5) / FPS):.5f}", "-i", EP, "-frames:v", str(n), "-vf", "scale=320:180", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, 180, 320, 3)
def cortes(X):
    d = np.abs(np.diff(X.astype(np.int16).mean(-1), axis=0)).mean((1, 2)); return [i + 1 for i in range(len(d)) if d[i] > 9 and d[i] > 4 * np.median(d[max(0, i - 8):i + 9])]
def parte():
    TI = lee_json("tiempos.json"); P = {}
    for t in TI["escenas"]:
        k = 0; t["planos"] = []
        for tr in t["tramos"]:
            ini = max(0, tr["foto"] - MARGEN); X = mini(ini, tr["foto"] + tr["n"] + MARGEN - ini); a, b = tr["foto"] - ini, tr["foto"] - ini + tr["n"]
            c = [0] + cortes(X) + [len(X)]; ult = None
            for u, v in zip(c, c[1:]):
                x, y = max(u, a), min(v, b)      # parte del plano que suena
                if y - x <= 0: continue
                if y - x < 4:                    # 1-3 fotogramas sueltos de otra cámara: se tapan con el plano de al lado (el motor va y vuelve, no congela)
                    print(f"  {t['id']}: {y - x} fotogramas sueltos de otra cámara {'al final' if ult else 'al entrar'} de un trozo. Si puedes, mueve ese corte")
                    if ult: t["planos"][-1]["n"] += y - x
                    continue
                k += 1; n = f"{t['id']}{k}"; P[n] = dict(desde=ini + u, n=v - u, margen=x - u); ult = n
                t["planos"].append(dict(id=n, en=tr["en"] + x - (tr["foto"] - ini), n=y - x, primero=x - u))
        print(t["id"], [f"{q['id']} ({q['n']} f)" for q in t["planos"]])
    guarda_json("planos.json", P); guarda_json("tiempos.json", TI); return P
def saca(n):
    p = P[n]; d = carpeta("planos", n, "i")
    for f in os.listdir(d): os.remove(d + "/" + f)
    subprocess.run([FF, "-y", "-v", "error", "-ss", f"{max(0, (p['desde'] - .5) / FPS):.5f}", "-i", EP, "-frames:v", str(p["n"]), "-vf",
        f"scale={W}:{H}:flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:in_color_matrix=bt709:out_color_matrix=bt601:out_range=pc,format=yuvj444p", "-q:v", "1", "-qmin", "1", "-start_number", "0", d + "/%04d.jpg"], check=True); return n
def vision(q): n, m, o = q; recorta(m, f"{T}/planos/{n}/i", f"{T}/planos/{n}/{o}"); return n
if __name__ == "__main__":
    P = planos() if len(sys.argv) > 1 else parte(); L = elegidos()
    with ThreadPoolExecutor(3) as ex: print("fotogramas de", len(list(ex.map(saca, L))), "planos", flush=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(vision, [(n, m, o) for n in L for m, o in (("sujeto", "s"), ("persona", "p"), ("caras", "caras.json"))]))
    P = planos(); hoja([cv2.imread(f"{T}/planos/{n}/i/{P[n]['n'] // 2:04d}.jpg") for n in P], T + "/hojas/planos.jpg", textos=list(P))
    print("Mira trabajo/hojas/planos.jpg y pon en episodio.py qué cámara es cada plano (CAMARA) y cómo es cada una (CAMARAS)")
