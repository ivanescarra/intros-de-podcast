"""Recorte sin Apple Vision, para los Mac en los que no funcione. Red U²-Net entrenada con personas (Apache 2.0), con onnxruntime en el procesador.
Es más basta que la de Apple (320 px) y solo ve personas: el micro, el portátil y los vasos hay que declararlos en «fijos». El borde bueno lo saca p5 igualmente.
  python recorta_onnx.py <carpeta con .jpg> <carpeta de salida>"""
import os, sys, hashlib, urllib.request
from concurrent.futures import ThreadPoolExecutor
import numpy as np, cv2
URL = "https://github.com/danielgatis/rembg/releases/download/v0.0.0/u2net_human_seg.onnx"; MODELO = os.path.expanduser("~/.cache/intros-de-podcast/u2net_human_seg.onnx")
def modelo():
    if not os.path.exists(MODELO): os.makedirs(os.path.dirname(MODELO), exist_ok=True); print("descargando la red de recorte (168 MB)…", flush=True); urllib.request.urlretrieve(URL, MODELO + ".parte"); os.replace(MODELO + ".parte", MODELO)
    return MODELO
def recorta(entrada, salida):
    import onnxruntime as ort
    o = ort.SessionOptions(); o.intra_op_num_threads = 2; o.log_severity_level = 3; S = ort.InferenceSession(modelo(), o, providers=["CPUExecutionProvider"]); en = S.get_inputs()[0].name; os.makedirs(salida, exist_ok=True)
    def uno(f):
        I = cv2.imread(f"{entrada}/{f}"); h, w = I.shape[:2]; x = cv2.resize(I, (320, 320), interpolation=cv2.INTER_AREA)[..., ::-1].astype(np.float32); x = (x / max(x.max(), 1e-6) - np.array([.485, .456, .406], np.float32)) / np.array([.229, .224, .225], np.float32)
        m = S.run(None, {en: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0, 0]; m = np.clip((m - m.min()) / max(m.max() - m.min(), 1e-6), 0, 1) if m.max() > .3 else m * 0
        m = cv2.resize(m.astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC); cv2.imwrite(f"{salida}/{os.path.splitext(f)[0]}.png", (np.clip(m, 0, 1) * 255).astype(np.uint8))
    with ThreadPoolExecutor(max(2, os.cpu_count() // 3)) as ex: list(ex.map(uno, sorted(f for f in os.listdir(entrada) if f.endswith((".jpg", ".png")))))
if __name__ == "__main__": modelo() if sys.argv[1:] == ["modelo"] else recorta(*sys.argv[1:3])
