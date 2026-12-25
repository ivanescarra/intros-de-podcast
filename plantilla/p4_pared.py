"""PASO 4 · La pared VACÍA de cada plano: es la pieza de la que depende que las máscaras salgan bien.
Idea: en una hora de episodio la gente se mueve, así que cada trozo de pared se ve en algún momento. Se cogen cientos de fotogramas repartidos por
todo el episodio, se tapan las personas, se alinean con el plano y, punto por punto, se saca el valor de en medio de las veces que se vio la pared.
Salen trabajo/pared/<id>.png, <id>_visto.png (cuántas veces se vio cada punto) y la hoja trabajo/hojas/paredes.jpg.  p4_pared.py [ids]
CLAVES=400 (cuántos fotogramas del episodio se miran) · NP=3 (procesos; no subir de 3 con 16 GB de memoria)"""
from comun import *
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
CLAVES = int(os.environ.get("CLAVES", "400")); USA = 44     # USA = los que entran en la media de cada plano
C = T + "/claves"

def duracion():
    t = subprocess.run([FF, "-i", EP], capture_output=True, text=True).stderr.split("Duration:")[1].split(",")[0].strip().split(":"); return int(t[0]) * 3600 + int(t[1]) * 60 + float(t[2])
def saca_claves():
    d = carpeta("claves", "i")
    if len(os.listdir(d)) >= CLAVES * .9: return
    dur = duracion(); P = planos(); cen = [p["desde"] / FPS for p in P.values()]; rng = np.random.default_rng(1)
    ts = list(np.linspace(2, dur - 3, int(CLAVES * .6)))                                # 60 % repartidos por todo el episodio
    ts += [float(np.clip(c + rng.uniform(-240, 240), 1, dur - 2)) for c in np.resize(cen, CLAVES - len(ts))]   # 40 % cerca de cada frase: misma luz y mismos trastos
    def u(t): subprocess.run([FF, "-y", "-v", "error", "-ss", f"{t:.3f}", "-i", EP, "-frames:v", "1", "-vf", f"scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:out_color_matrix=bt601:out_range=pc,format=yuvj444p", "-q:v", "2", f"{d}/{int(t * 100):07d}.jpg"])
    with ThreadPoolExecutor(5) as ex: list(ex.map(u, ts))
    print("fotogramas del episodio:", len(os.listdir(d)), flush=True)
    for m, o in (("persona", "p"), ("sujeto", "s")): recorta(m, d, f"{C}/{o}")
    print("personas localizadas", flush=True)

def tapa(p, s, d):
    """1 donde hay (o puede haber) alguien o algo que sostiene. Se dilata: si se queda corto, en la pared aparece un humo con la forma de las manos"""
    m = np.zeros((H, W), np.uint8)
    for x in (p, s):
        if x is not None: m = np.maximum(m, x if x.shape == (H, W) else cv2.resize(x, (W, H)))
    return cv2.dilate((m > 40).astype(np.uint8), EL(d))
def rasgos(g, m): return cv2.SIFT_create(1800, contrastThreshold=.02).detectAndCompute(g, m)
def encaja(a, b):
    if a[1] is None or b[1] is None or len(a[0]) < 8 or len(b[0]) < 8: return None, 0
    q = [x[0] for x in cv2.FlannBasedMatcher(dict(algorithm=1, trees=4), dict(checks=40)).knnMatch(a[1], b[1], k=2) if len(x) == 2 and x[0].distance < .72 * x[1].distance]
    if len(q) < 10: return None, 0
    M, i = cv2.estimateAffinePartial2D(np.float32([a[0][x.queryIdx].pt for x in q]), np.float32([b[0][x.trainIdx].pt for x in q]), method=cv2.RANSAC, ransacReprojThreshold=1.6, maxIters=4000)
    return (M, int(i.sum())) if M is not None else (None, 0)

def pared(n):
    cv2.setNumThreads(1); P = planos(); p = P[n]; N = p["n"]; R = f"{T}/planos/{n}/"; f = ficha(n); I = lambda k: cv2.imread(f"{R}i/{k:04d}.jpg"); S = lambda x, k: cv2.imread(f"{R}{x}/{k:04d}.png", 0)
    no = poligonos(f["fijos"] + f["opaco"], 0) > .02 if f["fijos"] or f["opaco"] else np.zeros((H, W), bool); no = cv2.dilate(no.astype(np.uint8), EL(13)) > 0
    for x0, y0, x1, y1 in f["veto"]: no[y0:y1, x0:x1] = True
    ref = I(N // 2); lib = (tapa(S("p", N // 2), S("s", N // 2), 41) == 0) & ~no; fr = rasgos(cv2.cvtColor(ref, cv2.COLOR_BGR2GRAY), lib.astype(np.uint8) * 255); rb = G(ref, 2)
    X, V, modo = [], [], dict(igual=0, sift=0); destapa = np.zeros((H, W), bool)
    for k in range(0, N, max(1, N // 8)): X.append(I(k)); V.append((tapa(S("p", k), S("s", k), 41) == 0) & ~no); destapa |= tapa(S("p", k), S("s", k), 3) == 0   # del propio plano
    t0 = p["desde"] / FPS
    for a in sorted(os.listdir(C + "/i"), key=lambda a: abs(int(a[:-4]) / 100 - t0)):                                     # los más cercanos en el tiempo, primero
        if len(X) >= USA: break
        J = cv2.imread(f"{C}/i/{a}"); q = a[:-4] + ".png"; ok = tapa(cv2.imread(f"{C}/p/{q}", 0), cv2.imread(f"{C}/s/{q}", 0), 41) == 0; c = ok & lib
        if c.sum() < 20000: continue
        def ganancia(J, c): return np.array([np.median((ref[..., z][c].astype(np.float32) + 1) / (J[..., z][c].astype(np.float32) + 1)) for z in range(3)])
        ga = ganancia(J, c); d = np.abs(G(J, 2)[c] * ga - rb[c]).mean(-1)
        if np.abs(ga - 1).max() < .15 and np.median(d) < 4 and np.percentile(d, 92) < 16: modo["igual"] += 1               # misma cámara sin mover: no hay que alinear (paredes lisas sin puntos de referencia)
        else:
            M, i = encaja(rasgos(cv2.cvtColor(J, cv2.COLOR_BGR2GRAY), ok.astype(np.uint8) * 255), fr)
            if M is None or i < 18: continue
            e = float(np.hypot(M[0, 0], M[1, 0])); g = abs(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
            if not .5 < e < 1.45 or g > 1: continue                                                                        # otro plano, o uno con menos detalle
            J = cv2.warpAffine(J, M, (W, H), flags=cv2.INTER_CUBIC if e >= .9 else cv2.INTER_AREA); ok = cv2.erode(cv2.warpAffine(ok.astype(np.uint8), M, (W, H), flags=cv2.INTER_NEAREST), EL(5)) > 0
            c = ok & lib
            if c.sum() < 8000: continue
            ga = ganancia(J, c)
            if np.abs(ga - 1).max() > .15 or np.median(np.abs(G(J, 2)[c] * ga - rb[c]).mean(-1)) > 8: continue
            modo["sift"] += 1
        X.append(np.clip(J.astype(np.float32) * ga, 0, 255).astype(np.uint8)); V.append(ok & ~no)
    X, V = np.stack(X), np.stack(V); cnt = V.sum(0); o = np.zeros((H, W, 3), np.uint8)
    for y in range(0, H, 60):                                                                                              # mediana solo de las veces que se vio, por franjas para no llenar la memoria
        x, v = X[:, y:y + 60].copy(), V[:, y:y + 60]; x[~v] = 255; x.sort(axis=0); i = np.maximum(0, (v.sum(0) - 1) // 2); o[y:y + 60] = np.take_along_axis(x, i[None, ..., None].repeat(3, -1), 0)[0]
    falta = (cnt < 3).astype(np.uint8); s = cv2.inpaint(cv2.resize(o, (W // 3, H // 3), interpolation=cv2.INTER_AREA), (cv2.resize(cv2.dilate(falta, EL(7)).astype(np.float32), (W // 3, H // 3)) > .02).astype(np.uint8), 5, cv2.INPAINT_TELEA)
    w = G(cv2.dilate(falta, EL(5)), 2)[..., None]; o = (o * (1 - w) + cv2.resize(s, (W, H), interpolation=cv2.INTER_CUBIC) * w).clip(0, 255).astype(np.uint8)
    d = carpeta("pared"); cv2.imwrite(f"{d}/{n}.png", o); cv2.imwrite(f"{d}/{n}_visto.png", np.clip(cnt * 5, 0, 255).astype(np.uint8)); return n, len(X), modo, round(float((falta.astype(bool) & destapa & ~no)[:int(H * .75)].mean() * 100), 1)   # solo cuenta lo que este plano llega a enseñar
if __name__ == "__main__":
    saca_claves()
    with ProcessPoolExecutor(min(NP, 3)) as ex:
        for n, k, m, f in ex.map(pared, elegidos()): print(f"{n}: {k} imágenes {m}, pared inventada a la vista: {f} %" + ("   ← POCO MATERIAL: sube CLAVES o no apoyes texto ahí" if k < 14 or f > 4 else ""), flush=True)
    L = [n for n in planos() if os.path.exists(f"{T}/pared/{n}.png")]; hoja([cv2.imread(f"{T}/pared/{n}.png") for n in L], T + "/hojas/paredes.jpg", col=3, ancho=640, textos=L)
    print("MIRA trabajo/hojas/paredes.jpg antes de seguir: ni manchas, ni restos de pelo, ni humo con forma de manos")
