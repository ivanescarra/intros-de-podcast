"""Saca un plano en dos archivos para montarlo en HyperFrames en vez de en el motor de esta plantilla:
  extra_hyperframes.py A1  →  trabajo/hyperframes/A1_pared.jpg (la sala vacía) y A1_gente.webm (la persona y el micro, con transparencia)
En HyperFrames:  z=1 la imagen de la pared · z=2 el texto y los gráficos · z=3 el .webm. Mismo tamaño y mismo data-start los tres. Ver guia/08-hyperframes.md"""
from comun import *
P = planos(); d = carpeta("hyperframes")
for n in elegidos():
    c = subprocess.Popen([FF, "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", f"{W}x{H}", "-r", str(E.FPS), "-i", "-", "-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "18", "-row-mt", "1", "-deadline", "good", "-cpu-used", "4", "-auto-alt-ref", "0", f"{d}/{n}_gente.webm"], stdin=subprocess.PIPE)
    for k in range(P[n]["n"]):
        f = cv2.imread(f"{T}/capas/{n}/f_{k:04d}.jpg").astype(np.float32); a = cv2.imread(f"{T}/capas/{n}/a_{k:04d}.jpg", 0); A = np.maximum(a.astype(np.float32) / 255, .02)[..., None]     # f va multiplicada por la máscara; el webm la quiere sin multiplicar
        c.stdin.write(np.dstack([np.clip(f / A, 0, 255).astype(np.uint8), a]).tobytes())
    c.stdin.close(); c.wait(); shutil.copy(f"{T}/capas/{n}/pared.jpg", f"{d}/{n}_pared.jpg"); print(n, P[n]["n"], "fotogramas →", f"trabajo/hyperframes/{n}_gente.webm")
