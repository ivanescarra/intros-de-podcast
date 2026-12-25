"""Trozo de un fotograma ampliado y con cuadrícula en píxeles del vídeo, para sacar a mano los puntos de «fijos», «no_pared» y «opaco».
  revisar/cuadricula.py A1:30 1400:700:520:380 [salida.jpg]      (plano:fotograma  x:y:ancho:alto)"""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from comun import *
n, k = sys.argv[1].split(":"); x, y, w, h = map(int, sys.argv[2].split(":")); I = cv2.imread(f"{T}/planos/{n}/i/{int(k):04d}.jpg")[y:y + h, x:x + w]; e = min(4, 1500 / I.shape[1]); I = cv2.resize(I, None, fx=e, fy=e, interpolation=cv2.INTER_CUBIC); p = next(q for q in (10, 20, 50, 100, 200) if q * e > 70)
for q in range(x + (-x) % p, x + w, p): c = int((q - x) * e); cv2.line(I, (c, 0), (c, I.shape[0]), (0, 255, 255), 1); cv2.putText(I, str(q), (c + 3, 14), 0, .5, (0, 0, 0), 3); cv2.putText(I, str(q), (c + 3, 14), 0, .5, (0, 255, 0), 1)
for q in range(y + (-y) % p, y + h, p): c = int((q - y) * e); cv2.line(I, (0, c), (I.shape[1], c), (0, 255, 255), 1); cv2.putText(I, str(q), (3, c + 14), 0, .5, (0, 0, 0), 3); cv2.putText(I, str(q), (3, c + 14), 0, .5, (0, 255, 0), 1)
f = sys.argv[3] if len(sys.argv) > 3 else T + "/hojas/cuadricula.jpg"; os.makedirs(os.path.dirname(os.path.abspath(f)), exist_ok=True); cv2.imwrite(f, I, [1, 90]); print("→", f)
