"""Fotogramas seguidos del vídeo acabado, para mirar cortes y transiciones uno a uno.
  revisar/tira.py video.mp4 salida.jpg 160:176:1 340:360:2      (desde:hasta:paso, 8 por fila)     ·     revisar/tira.py video.mp4 salida.jpg todo → uno cada medio segundo"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import *
v = cv2.VideoCapture(sys.argv[1]); N = int(v.get(7)); L = []
for r in ([f"0:{N}:{int(FPS / 2)}"] if sys.argv[3] == "todo" else sys.argv[3:]):
    a, b, p = map(int, r.split(":")); q = [k for k in range(a, min(b, N), p)]
    L += q + [None] * (-len(q) % 8)
F = []
for k in L:
    if k is None: F.append(np.zeros((270, 480, 3), np.uint8)); continue
    v.set(1, k); ok, f = v.read(); f = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA); cv2.putText(f, f"{k} · {k / FPS:.2f}s".replace("·", "-"), (6, 20), 0, .55, (0, 255, 255), 2); F.append(f)
cv2.imwrite(sys.argv[2], np.vstack([np.hstack(F[i:i + 8]) for i in range(0, len(F), 8)]), [1, 85]); print("→", sys.argv[2])
