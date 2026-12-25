"""¿TIEMBLA la máscara? Lleva la del fotograma anterior al actual siguiendo el movimiento real del vídeo; lo que no coincide en el borde es temblor.
  revisar/consistencia.py [ids]   → % de píxeles del borde que saltan. POR DEBAJO DE 2,6 está bien. Por encima, mira trabajo/hojas/temblor_<id>.jpg (naranja = dónde salta)
No te fíes de mirar hojas en pequeño: así dimos por buena una máscara que temblaba y nos la devolvieron."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import *
from concurrent.futures import ProcessPoolExecutor
def uno(n):
    cv2.setNumThreads(1); N = planos()[n]["n"]; dis = cv2.DISOpticalFlow_create(1); gx, gy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); r = []; A0 = g0 = None; S = np.zeros((H, W), np.float32); K = range(max(0, N // 2 - 13), min(N, N // 2 + 13))
    for k in K:
        A = cv2.imread(f"{T}/capas/{n}/a_{k:04d}.jpg", 0).astype(np.float32) / 255; g = cv2.GaussianBlur(cv2.imread(f"{T}/planos/{n}/i/{k:04d}.jpg", 0), (0, 0), 1)
        if A0 is not None:
            f = dis.calc(g, g0, None); mx, my = gx + f[..., 0], gy + f[..., 1]; w = np.abs(cv2.remap(A0, mx, my, cv2.INTER_LINEAR) - A) > .15; b = cv2.dilate(((A > .08) & (A < .92)).astype(np.uint8), np.ones((3, 3), np.uint8)) > 0
            m = b & (cv2.absdiff(cv2.remap(g0, mx, my, cv2.INTER_LINEAR), g) < 5) & (np.hypot(f[..., 0], f[..., 1]) < 5); r.append(float(w[m].mean() * 100) if m.sum() else 0.); S += w & m
        A0, g0 = A, g
    I = cv2.imread(f"{T}/planos/{n}/i/{N // 2:04d}.jpg").astype(np.float32) * .7; u = np.clip(cv2.GaussianBlur(S, (0, 0), 1.5) / 2, 0, 1)[..., None]; os.makedirs(T + "/hojas", exist_ok=True); cv2.imwrite(f"{T}/hojas/temblor_{n}.jpg", (I * (1 - u) + np.array([0, 130, 255]) * u).astype(np.uint8), [1, 85]); return n, round(float(np.mean(r)), 2)
if __name__ == "__main__":
    with ProcessPoolExecutor(NP) as ex:
        for n, v in ex.map(uno, elegidos()): print(n, v, "" if v < 2.6 else "  ← tiembla: mira trabajo/hojas/temblor_" + n + ".jpg", flush=True)
