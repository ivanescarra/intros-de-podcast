"""Enseña una máscara ampliada sobre cuatro fondos: el original, la sala a oscuras, negro y amarillo. Ahí se ve cualquier filo, halo o mechón cortado.
  p5_mascaras.py prueba A1:60   y luego   revisar/ver_mate.py salida.jpg A1:60:x:y:ancho:alto …      (coordenadas en píxeles del plano)
Con los fotogramas ya hechos:  revisar/ver_mate.py salida.jpg seguidos A1:60:x:y:ancho:alto          → seis fotogramas seguidos a oscuras: mira si el borde tiembla"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import *
def capas(n, k):
    f = f"{T}/mates/{n}_{k}.npy"
    if os.path.exists(f): t = np.load(f).astype(np.float32); return t[..., :3], t[..., 3:]
    return cv2.imread(f"{T}/capas/{n}/f_{k:04d}.jpg").astype(np.float32) / 255, cv2.imread(f"{T}/capas/{n}/a_{k:04d}.jpg", 0).astype(np.float32)[..., None] / 255
def amplia(o, x, y, w, h, an): return cv2.resize((np.clip(o, 0, 1)[y:y + h, x:x + w] * 255).astype(np.uint8), (an, int(an * h / w)), interpolation=cv2.INTER_CUBIC)
R, seg = [], sys.argv[2] == "seguidos"
for q in sys.argv[3 if seg else 2:]:
    n, k, x, y, w, h = q.split(":"); k, x, y, w, h = map(int, (k, x, y, w, h)); B = etalona(cv2.imread(f"{T}/pared/{n}.png").astype(np.float32) / 255)
    if seg: L = [capas(n, k + j) for j in range(6)]; R.append(np.hstack([amplia(Q + (1 - a) * B * .25, x, y, w, h, 520) for Q, a in L]))
    else:
        Q, a = capas(n, k); O = etalona(cv2.imread(f"{T}/planos/{n}/i/{k:04d}.jpg").astype(np.float32) / 255)
        R.append(np.hstack([amplia(o, x, y, w, h, 640) for o in [O] + [Q + (1 - a) * b for b in (B * .22, np.zeros_like(B) + .03, np.zeros_like(B) + np.array([.2, .75, .98], np.float32))]]))
an = min(r.shape[1] for r in R); cv2.imwrite(sys.argv[1], np.vstack([r[:, :an] for r in R]), [1, 90]); print("→", sys.argv[1])
