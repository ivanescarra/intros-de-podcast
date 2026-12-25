"""PASO 5 · La máscara de cada fotograma. Es lo que más se nota y lo que más se ha corregido.
Apple Vision solo dice DÓNDE hay alguien. El borde se saca como en un croma: ya se sabe cómo es la pared vacía, así que lo que no es pared es persona.
  p5_mascaras.py [ids]             todos los fotogramas → trabajo/capas/<id>/{pared.jpg, f_0000.jpg, a_0000.jpg}
  p5_mascaras.py prueba id:k …     unos pocos fotogramas, para mirarlos con revisar/ver_mate.py ANTES de lanzar todo
f = primer término YA multiplicado por su máscara · a = máscara. Se componen así:  resultado = f + (1 − a) · fondo
Ver guia/03-mascaras.md: explica cada trampa con su arreglo."""
from comun import *
from concurrent.futures import ProcessPoolExecutor
import pickle

_L = {}
def lee(n, k):
    """imagen, silueta de Vision, gris suave (para seguir el movimiento) y tono rojo-azul (para no mezclar piel con pared al promediar)"""
    if (n, k) not in _L:
        R = f"{T}/planos/{n}/"; I = cv2.imread(f"{R}i/{k:04d}.jpg"); s = cv2.imread(f"{R}s/{k:04d}.png", 0); p = cv2.imread(f"{R}p/{k:04d}.png", 0); z = np.zeros((H, W), np.uint8)
        s = z if s is None else s; p = z if p is None else p
        # Vision pierde trozos en fotogramas sueltos (una perilla blanca sobre pared blanca, una mano): se suman la silueta de la persona y las de los fotogramas vecinos
        v = [cv2.imread(q, 0) for q in (f"{R}s/{j:04d}.png" for j in (k - 1, k + 1)) if os.path.exists(q)]
        s = np.maximum(s, (escalon(.45, .90, p / 255.) * 255).astype(np.uint8))
        if len(v) == 2: s = np.maximum(s, np.minimum(v[0], v[1]))
        _L[(n, k)] = (I, s, G(cv2.cvtColor(I, cv2.COLOR_BGR2GRAY), 1.2), G(I[..., 2].astype(np.float32) - I[..., 0], 1.6))
        for q in [q for q in _L if q[0] != n or abs(q[1] - k) > 8]: del _L[q]
    return _L[(n, k)]
def guiado(I, p, r, eps):
    """pega el borde de la silueta a los bordes de la imagen"""
    b = lambda x: cv2.boxFilter(x, -1, (2 * r + 1, 2 * r + 1)); mI, mp = b(I), b(p); a = (b(I * p) - mI * mp) / (b(I * I) - mI * mI + eps); return b(a) * I + b(mp - a * mI)
def interior(C, m, s):
    """color de lo que seguro es persona, llevado hacia fuera: de qué color sería el borde si no tuviera pared mezclada"""
    h, w = m.shape; X = cv2.resize(np.dstack([C * m[..., None], m]).astype(np.float32), (w // 4, h // 4), interpolation=cv2.INTER_AREA)
    Y = cv2.GaussianBlur(X, (0, 0), s / 4) + cv2.GaussianBlur(X, (0, 0), s) * .02; Y[..., -1] += 1e-5; Y = cv2.resize(Y, (w, h), interpolation=cv2.INTER_LINEAR); return Y[..., :-1] / Y[..., -1:]

def zonas(n, F, k0):
    """por cada cara: zona del pelo (mechones: ahí se ve pared entre medias) y zona de cara y barba (ahí nunca hay huecos)"""
    pelo = np.zeros((H, W), np.uint8); cara = np.zeros((H, W), np.uint8)
    for x, y, w, h in F:
        cv2.rectangle(pelo, (int(x - .75 * w), int(y - 1.0 * h)), (int(x + 1.75 * w), int(y + .22 * h)), 1, -1); cv2.ellipse(cara, (int(x + w / 2), int(y + .75 * h)), (int(.62 * w), int(.72 * h)), 0, 0, 360, 1, -1)
    return pelo, cara
def prepara(n):
    """lo que vale para todo el plano: pared, qué fondo es pared, caras, escala, objetos quietos y la máscara de lo que no se mueve"""
    cv2.setNumThreads(1); N = planos()[n]["n"]; f = ficha(n); B = cv2.imread(f"{T}/pared/{n}.png").astype(np.float32); vi = cv2.imread(f"{T}/pared/{n}_visto.png", 0); K = list(range(0, N, max(1, N // 14)))
    D = json.load(open(f"{T}/planos/{n}/caras.json")); caras = [D.get(f"{k:04d}", []) for k in range(N)]
    for k in range(N):                                                          # si en un fotograma no la encuentra, vale la del más cercano
        if not caras[k]: q = [j for j in range(N) if D.get(f"{j:04d}")]; caras[k] = D[f"{min(q, key=lambda j: abs(j - k)):04d}"] if q else []
    hs = [c[3] for L in caras for c in L]; z = float(np.clip(np.median(hs) / 275, .55, 1.7)) if hs else 1.                                   # tamaño de la cabeza: todos los grosores van con él
    m = np.zeros((H, W), np.uint8)
    for k in K: m |= (lee(n, k)[1] > 60).astype(np.uint8)
    ys, xs = np.where(m > 0); q = 80; y0, y1 = max(0, ys.min() - q) // 4 * 4, min(H, ys.max() + q + 4) // 4 * 4; x0, x1 = max(0, xs.min() - q) // 4 * 4, min(W, xs.max() + q + 4) // 4 * 4; c = lambda t: t[y0:y1, x0:x1]
    if f["pared"] == "clara": hsv = cv2.cvtColor(B.astype(np.uint8), cv2.COLOR_BGR2HSV); wa = ((hsv[..., 2] > 140) & (hsv[..., 1] < 60)).astype(np.uint8)
    else:                                                                       # pared de color: es pared lo que tiene su tono (el más repetido entre lo que se ha visto)
        l = G(B, 2); cr = l / (l.sum(-1, keepdims=True) + 3); v = vi > 40; med = np.median(cr[v], 0) if v.sum() > 5000 else np.median(cr.reshape(-1, 3), 0); wa = (norma(cr - med) < .10).astype(np.uint8)
    if f["no_pared"]: wa[poligonos(f["no_pared"], 0) > .5] = 0
    wa = G(cv2.morphologyEx(wa, cv2.MORPH_OPEN, EL(9)), 2)
    fj = poligonos(f["fijos"]) if f["fijos"] else np.zeros((H, W), np.float32)
    if f["opaco"]: fj = np.maximum(fj, poligonos(f["opaco"]))
    h = dict(R=(y0, y1, x0, x1), z=z, B=c(B), wa=c(wa), ok=(c(vi) > 14) & (c(wa) > .9), caras=caras, clara=f["pared"] == "clara", fj=fj, veto=f["veto"], N={}, n=N,
             gx=np.arange(x1 - x0, dtype=np.float32)[None].repeat(y1 - y0, 0), gy=np.arange(y1 - y0, dtype=np.float32)[:, None].repeat(x1 - x0, 1))
    if f["no_pared"]: h["mueble"] = c(G(poligonos(f["no_pared"], 0), 3) * (vi > 14))      # muebles de detrás que has declarado: lo que es igual que ellos es fondo, diga lo que diga Vision
    X = np.stack([G(c(lee(n, k)[0]), 1.2).round().astype(np.uint8) for k in K]); h["med"] = np.sort(X, axis=0)[len(K) // 2].astype(np.float32)
    A = np.stack([cruda(n, k, h)[0].astype(np.float16) for k in K]); qu = np.stack([G(norma(x.astype(np.float32) - h["med"]), 2.5) < 7 for x in X])       # quieto = igual que la mediana
    h["amed"] = np.where(qu.sum(0) >= max(3, len(K) // 3), (A * qu).sum(0, dtype=np.float32) / np.maximum(qu.sum(0), 1), A[len(K) // 2]).astype(np.float32); h["quieto"] = escalon(.62, .85, qu.mean(0))
    # mueble del fondo (escudo, cuadro, estantería) que Vision mete a ratos en la silueta: quieto, no es pared y casi siempre queda fuera → es fondo
    duda = (qu.mean(0) > .8) & (h["amed"] > .5) & (h["wa"] < .1) & (c(vi) > 40) & (c(fj) < .5) & (h.get("mueble", h["wa"] * 0) < .5)       # quieto, no es pared, y el resto del episodio Vision lo deja fuera
    _, _, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(duda.astype(np.uint8), cv2.MORPH_OPEN, EL(9)), connectivity=8); h["duda"] = [(int(q[0] + x0), int(q[1] + y0), int(q[0] + q[2] + x0), int(q[1] + q[3] + y0)) for q in st[1:] if q[4] > 5000]
    h["mueble"] = np.maximum(h.get("mueble", 0), G((qu.sum(0) >= 3) & (h["amed"] < .5), 2) * (1 - h["wa"])); h["amed"] = mezcla(h["amed"], escalon(.35, .65, h["amed"]), 1 - h["wa"]); _L.clear(); return h

def cruda(n, k, h):
    """máscara de un fotograma, sin mirar a los vecinos"""
    I, s, _, _ = lee(n, k); y0, y1, x0, x1 = h["R"]; c = lambda t: t[y0:y1, x0:x1]; z = h["z"]; C = c(I).astype(np.float32); B = h["B"]; wa = h["wa"]; s = c(s).astype(np.float32) / 255
    # 1 · la luz de la pared cambia un pelo de un fotograma a otro: se iguala entera y luego por zonas
    w = (cv2.dilate((s > .1).astype(np.uint8), EL(41 * z)) == 0) & h["ok"]; ga = np.array([np.median((C[..., q][w] + 1) / (B[..., q][w] + 1)) if w.sum() > 4000 else 1. for q in range(3)], np.float32); B = B * np.clip(ga, .90, 1.10)
    r = G(C, 2).sum(-1) / np.maximum(G(B, 2).sum(-1), 1); lej = ((cv2.dilate((s > .1).astype(np.uint8), EL(15 * z)) == 0) & (wa > .9) & (np.abs(r - 1) < .16)).astype(np.float32)
    B = B * np.where(wa[..., None] > .5, np.clip(interior(r[..., None].repeat(3, -1), lej, 22 * z), .84, 1.12), 1).astype(np.float32)
    # 2 · diferencia con la pared, y distancias al borde de la silueta (din = hacia dentro, dou = hacia fuera)
    Cs = cv2.bilateralFilter(C, 5, 11, 2); d = Cs - B; nd = norma(d); v = (s > .5).astype(np.uint8); din = cv2.distanceTransform(v, cv2.DIST_L2, 5); dou = cv2.distanceTransform(1 - v, cv2.DIST_L2, 5)
    Lc, Lb = Cs.mean(-1) + 1, B.mean(-1) + 1; rL = Lc / Lb; cr = norma(Cs / Lc[..., None] - B / Lb[..., None])                                       # rL = cuánto más clara u oscura que la pared; cr = cuánto cambia el tono
    pelo, cara = zonas(n, h["caras"][k], k); pelo = G(c(pelo), 8 * z); cara = G(c(cara), 6 * z)
    # 3 · clave: cuánto de cada punto es color de persona y cuánto es color de pared
    den = (din > 7 * z) & ~((nd < 16) & (din < 46 * z)); F = interior(C, den.astype(np.float32), 9 * z); e = F - B; ne = norma(e); clave = np.clip((np.clip((d * e).sum(-1) / np.maximum(ne * ne, 400), 0, 1.2) - .085) / .84, 0, 1)
    con = escalon(34, 62, ne) if h["clara"] else escalon(20, 42, ne)                                                                               # si persona y pared se parecen, la clave no vale y manda la silueta
    g = cv2.cvtColor(c(I), cv2.COLOR_BGR2GRAY).astype(np.float32) / 255; vis = escalon(.15, .88, np.clip(guiado(g, s, int(4 * z) + 1, 3e-4), 0, 1))
    a = np.where(din > 0, np.maximum(clave, escalon(5 * z, 13 * z, din)), clave * escalon(26 * z, 14 * z, dou) * (dou < 26 * z)); a = a * con + vis * (1 - con)
    if h["clara"]:
        # 4a · pelo contra pared clara: lo claro y neutro que se ve entre los rizos es pared, aunque Vision lo meta dentro
        #      Solo si el pelo es más oscuro que la pared. En pelo canoso se queda en el borde: si no, abre agujeros en la cabeza
        q = (pelo > .8) & (cara < .2) & (din > 14 * z) & (cr < .16); osc = 1 - escalon(.30, .46, np.float32(np.median(rL[q]) if q.sum() > 300 else .2)); hondo = 5 * z + 47 * z * float(osc)
        cl = escalon(.50, .80, rL) * (1 - escalon(.10, .20, cr)) * pelo * (1 - cara) * escalon(hondo, hondo * .7, din); a = mezcla(a, np.minimum(a, np.clip((1 - rL - .06) / .62, 0, 1)), cl)
        # 4b · el iPhone deja un filo MÁS claro que la pared alrededor de la ropa oscura; a oscuras parece un contorno blanco. Si toca el exterior, es pared
        fil = (rL > .885) & (cr < .115) & (wa > .3) & (din < np.where(F.mean(-1) < 75, 13 * z, 4.5 * z)) & (cara < .3); nl, lb = cv2.connectedComponents((fil | (din == 0)).astype(np.uint8), connectivity=8); fu = np.bincount(lb[din == 0], minlength=nl) > 400; fu[0] = False
        a = mezcla(a, np.minimum(a, clave), np.clip(G((fu[lb] & (din > 0)).astype(np.float32), .7) * 1.5, 0, 1))
    else:
        # 4c · pelo contra pared de color: clave de tono en una banda ancha alrededor de la cabeza. Conserva los mechones sueltos
        l3 = lambda x: x.mean(-1, keepdims=True); t = B - l3(B); t = t / np.maximum(norma(t)[..., None], 6); DC, DB = ((Cs - l3(Cs)) * t).sum(-1), np.maximum(((B - l3(B)) * t).sum(-1), 6)
        ti = interior(np.minimum(((C - l3(C)) * t).sum(-1), DB * .4)[..., None].repeat(3, -1), (din > 9 * z).astype(np.float32), 9 * z)[..., 0]; ke = np.clip(1 - (DC - np.minimum(ti, 0)) / np.maximum(DB - np.minimum(ti, 0), 6), 0, 1)
        mx = np.abs(d).max(-1); ke = np.maximum(ke, escalon(16, 70, mx) * .55); ke = np.clip((np.clip(guiado(g, ke.astype(np.float32), 2, 4e-5), 0, 1) - .10) / .70, 0, 1); ban = 1 - escalon(38 * z, 66 * z, dou)
        igual = (1 - escalon(9, 24, nd)) * (din < 40 * z); ca = np.where(din > 12 * z, np.maximum(ke, 1 - igual), ke * ban); a = mezcla(a, ca, pelo * (1 - cara) * escalon(10, 24, DB))
    # 5 · trozo grande y liso igual que la pared dentro de la silueta (hueco del brazo, entre los dedos): es pared. Nunca en la cara ni en la barba
    li = cv2.morphologyEx(((nd < (19 if h["clara"] else 11)) & (rL > .86) & (rL < 1.12)).astype(np.uint8), cv2.MORPH_OPEN, EL(max(3, 4 * z if h["clara"] else 11 * z))); li = G(cv2.dilate(li, EL(3)), .7) * wa * (1 - cara) * (din < 70 * z); a = mezcla(a, np.minimum(a, np.minimum(clave, .25)), np.clip(li * 1.4, 0, 1))
    if h["clara"]:  # 6 · la piel nunca se confunde con una pared neutra: manos borrosas por el movimiento, fuera de la silueta, y piel de dentro entera
        a = np.maximum(a, clave * escalon(.075, .14, cr) * escalon(70 * z, 40 * z, dou) * wa * (rL > .35)); a = np.maximum(a, escalon(.13, .21, cr) * escalon(1.5, 5 * z, din) * (rL > .30) * wa)
    # 7 · la cara y la barba van enteras · delante de un mueble no hay pared con la que comparar: manda la silueta · rótulos quemados fuera
    a = np.maximum(a, cara * escalon(1, 6 * z, din)); a = mezcla(vis, a, escalon(.15, .75, wa))
    if "mueble" in h: di = cv2.morphologyEx((G(nd, 1.2) > 20).astype(np.uint8), cv2.MORPH_CLOSE, EL(9)); a = mezcla(a, np.minimum(a, G(cv2.morphologyEx(di, cv2.MORPH_OPEN, EL(5)), 1)), h["mueble"])   # delante de él solo cuenta lo que lo tapa
    for vx0, vy0, vx1, vy1 in h["veto"]: a[max(0, vy0 - y0):max(0, vy1 - y0), max(0, vx0 - x0):max(0, vx1 - x0)] *= (dou <= 3)[max(0, vy0 - y0):max(0, vy1 - y0), max(0, vx0 - x0):max(0, vx1 - x0)]
    a = np.where(dou > 2.5 * z, a * escalon(.13, .30, a), a); return np.clip(a, 0, 1).astype(np.float32), B, F

_dis = None
def flujo(g0, g1):
    """dónde estaba cada punto en el fotograma vecino (movimiento real), a media resolución"""
    global _dis
    if _dis is None: _dis = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST)
    h, w = g0.shape; q = lambda g: cv2.resize(g, (w // 2, h // 2), interpolation=cv2.INTER_AREA).astype(np.uint8); return cv2.resize(_dis.calc(q(g0), q(g1), None), (w, h)) * 2
def fotograma(n, k, h):
    """máscara final: promedio con los vecinos SIGUIENDO el movimiento, y una sola máscara para lo que está quieto. Así no tiembla"""
    y0, y1, x0, x1 = h["R"]; c = lambda t: t[y0:y1, x0:x1]; M = h["N"]; z = h["z"]
    def al(j):
        if j not in M: a, b, f = cruda(n, j, h); M[j] = (a, np.clip(b, 0, 255).round().astype(np.uint8), np.clip(f, 0, 255).round().astype(np.uint8))
        return M[j]
    A0, B, F = al(k); B, F = B.astype(np.float32), F.astype(np.float32); g0, q0 = c(lee(n, k)[2]), c(lee(n, k)[3]); p0 = 1.2 if z < .7 else 2.0; S = A0 * p0; W_ = np.full_like(A0, p0)
    for d in (-3, -2, -1, 1, 2, 3):
        j = k + d
        if j < 0 or j >= h["n"]: continue
        g1 = c(lee(n, j)[2]); f = flujo(g0, g1); mx, my = h["gx"] + f[..., 0], h["gy"] + f[..., 1]; t = lambda q: cv2.remap(q, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        # el vecino solo pesa donde coincide de verdad en brillo Y en tono (en gris, la piel y la pared brillan igual: salían parches en las manos) y donde no hay movimiento rápido
        w = (1 - escalon(3, 11, np.abs(t(g1) - g0))) * (1 - escalon(4, 13, np.abs(t(c(lee(n, j)[3])) - q0))) * (1 - escalon(4, 12, np.hypot(f[..., 0], f[..., 1]))) * (1., 1., .8, .55)[abs(d)]; S += t(al(j)[0]) * w; W_ += w
    for q in [q for q in M if q < k - 3]: del M[q]
    a = S / W_; I = lee(n, k)[0]; qt = (1 - escalon(3.5, 7.5, G(norma(G(c(I), 1.2) - h["med"]), 2.5))) * h["quieto"]; a = mezcla(a, h["amed"], qt); a = np.where(a < .025, 0, np.where(a > .985, 1, a)).astype(np.float32)
    _, l, st, _ = cv2.connectedComponentsWithStats((a > .10).astype(np.uint8), connectivity=8); mo = st[:, 4] < 260; mo[0] = False                       # motas sueltas que titilarían
    if mo.any(): a = a * (1 - cv2.dilate(mo[l].astype(np.uint8), EL(5)))
    A = h["fj"].copy(); c(A)[:] = np.maximum(a, c(A)); m = A > 0; Q = np.zeros((H, W, 3), np.float32); C = I.astype(np.float32); C = C + (C - G(C, 1.0)) * .35 * escalon(.8, 1, A)[..., None]
    # color del borde, sin pared dentro. En pared clara, además, nunca más claro que la prenda (si no, queda un filo)
    BB = C.copy(); c(BB)[:] = B; e = np.maximum(A, .02)[..., None]; K = np.clip((C - (1 - e) * BB) / e, 0, 255)
    if h["clara"]:
        KK, aa = c(K), c(A)[..., None]; hi = F * 1.04 + 9; u = escalon(1.0, .86, aa); q = KK * (1 - u) + np.minimum(KK, hi) * u
        KK[:] = np.where(aa < .25, mezcla(F, q, escalon(.05, .25, aa)), q)
    else:   # pared de color: los mechones llevan su reflejo. Se les quita ese tono, solo en la zona del pelo; si no, al apagar la sala brillan en azul
        pe, ca = zonas(n, h["caras"][k], k); u = G(c(pe), 8 * z) * (1 - G(c(ca), 6 * z)); KK = c(K); t = G(B, 9) - G(B, 9).mean(-1, keepdims=True); t = t / np.maximum(norma(t)[..., None], 6); q = np.maximum(((KK - KK.mean(-1, keepdims=True)) * t).sum(-1) - 8, 0)
        KK[:] = np.clip(KK - t * (q * u * .85)[..., None], 0, 255)
    Q[m] = (etalona(K / 255) * A[..., None])[m]; return Q, A
def guarda(n, k, Q, A): cv2.imwrite(f"{T}/capas/{n}/f_{k:04d}.jpg", (Q * 255 + .5).clip(0, 255).astype(np.uint8), JPG444); cv2.imwrite(f"{T}/capas/{n}/a_{k:04d}.jpg", (A * 255 + .5).astype(np.uint8), [1, 97])
def base(n):
    h = prepara(n); pickle.dump(h, open(f"{T}/pared/{n}.pkl", "wb"), 4)
    for q in h["duda"]: print(f"  {n}: algo quieto en {q} (x0,y0,x1,y1) entra y sale de la silueta. Si está DETRÁS de la persona, decláralo en no_pared; si está DELANTE, en fijos", flush=True)
    return n
def trozo(t):
    n, k0, k1 = t; cv2.setNumThreads(1); h = pickle.load(open(f"{T}/pared/{n}.pkl", "rb"))
    for k in range(k0, k1): guarda(n, k, *fotograma(n, k, h))
    return n
def prueba(q):
    cv2.setNumThreads(1); n, k = q.split(":"); Q, A = fotograma(n, int(k), prepara(n)); carpeta("mates"); np.save(f"{T}/mates/{n}_{k}.npy", np.concatenate([Q, A[..., None]], -1).astype(np.float16)); return q
def trasera(n):
    """la pared que va detrás: sin lo que ya sale en primer término todo el rato (micro, portátil, cuerpo). Si no, al mover la cámara se ve doble"""
    N = planos()[n]["n"]; A = np.mean([cv2.imread(f"{T}/capas/{n}/a_{k:04d}.jpg", 0).astype(np.float32) / 255 for k in range(0, N, max(1, N // 12))], 0); m = cv2.dilate((A > .55).astype(np.uint8), EL(15))
    I = (etalona(cv2.imread(f"{T}/pared/{n}.png").astype(np.float32) / 255) * 255).astype(np.uint8); s = cv2.resize(I, (W // 3, H // 3), interpolation=cv2.INTER_AREA); ms = (cv2.resize(m.astype(np.float32), (W // 3, H // 3)) > .02).astype(np.uint8)
    r = cv2.resize(cv2.inpaint(s, ms, 5, cv2.INPAINT_TELEA), (W, H), interpolation=cv2.INTER_CUBIC); w = G(m, 3)[..., None]; cv2.imwrite(f"{T}/capas/{n}/pared.jpg", (I * (1 - w) + r * w).astype(np.uint8), [1, 97]); return n
if __name__ == "__main__":
    if sys.argv[1:2] == ["prueba"]:
        with ProcessPoolExecutor(NP) as ex: print(*ex.map(prueba, sys.argv[2:]))
    else:
        L = elegidos(); P = planos(); [carpeta("capas", n) for n in L]
        with ProcessPoolExecutor(NP) as ex:
            print("bases", len(list(ex.map(base, L))), flush=True); Z = [(n, k, min(k + 24, P[n]["n"])) for n in L for k in range(0, P[n]["n"], 24)]
            for i, n in enumerate(ex.map(trozo, Z)): print(i + 1, "/", len(Z), n, flush=True)
            print("paredes", len(list(ex.map(trasera, L))))
        print("Ahora, sin falta: revisar/consistencia.py (por debajo de 2,6) y revisar/ver_mate.py en pelo, micro y manos")
