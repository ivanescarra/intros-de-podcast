"""PASO 2 · Monta la voz de la intro.
  p2_voz.py bordes   → energía cada 20 ms alrededor de cada corte y dónde hay silencio de verdad. Con esto se ajustan los tiempos de FRASES
  p2_voz.py limpiar  → trabajo/voz_para_limpiar.wav: solo los trozos elegidos, con margen, para pasarlos por Adobe Podcast
  p2_voz.py          → trabajo/voz.wav y trabajo/tiempos.json
Regla de oro: TODO va en fotogramas enteros. Si un trozo dura 2,317 s, el vídeo se redondea al fotograma y el audio no; encadenando 15 trozos la voz
acaba 0,4 s por delante de los labios. Aquí cada trozo dura un número exacto de fotogramas y empieza en el mismo instante que su imagen."""
from comun import *
import wave
MARGEN = 0.6   # s que se mandan de más a limpiar a cada lado
UMBRAL = -45   # dB: por debajo es silencio de verdad

def guarda_wav(ruta, x):
    with wave.open(ruta, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())

def bordes():
    for l, S in E.FRASES:
        for i, (a, b, _) in enumerate(S):
            x = audio(a - .5, b + .7); e = lambda t: db(x[int((t - a + .5) * SR):int((t - a + .52) * SR)])
            print(f"\n{l}{i + 1}  {a:.2f} → {b:.2f}")
            print("  entra  " + " ".join(f"{e(a + k * .02):.0f}" + ("|" if k == -1 else "") for k in range(-10, 8)) + "   (la barra es el corte)")
            print("  sale   " + " ".join(f"{e(b + k * .02):.0f}" + ("|" if k == -1 else "") for k in range(-10, 16)))
            f = lambda t0, t1: [round(t, 2) for t in np.arange(t0, t1, .01) if db(x[int((t - a + .5) * SR):int((t - a + .53) * SR)]) < UMBRAL]
            ent, sal = f(a - .4, a + .1), f(b - .12, b + .5)
            print("  silencio más cercano para entrar:", ent[-1] if ent else "NINGUNO: la palabra va pegada, busca otro corte", "· para salir:", sal[0] if sal else "NINGUNO: amplía la frase")

def ventanas():
    V = []
    for a, b in sorted((a - MARGEN, b + MARGEN) for _, S in E.FRASES for a, b, _ in S):
        if V and a <= V[-1][1]: V[-1][1] = max(V[-1][1], b)
        else: V.append([max(0, a), b])
    return V
def limpiar():
    x, m, n = [], [], 0
    for a, b in ventanas():
        y = audio(a, b); m.append([a, b, n]); x += [y, np.zeros(SR // 2, np.float32)]; n += len(y) + SR // 2
    guarda_wav(T + "/voz_para_limpiar.wav", np.concatenate(x)); guarda_json("mapa_voz.json", m)
    print("trabajo/voz_para_limpiar.wav", round(n / SR, 1), "s. Súbelo a podcast.adobe.com/enhance y pon la ruta de lo que devuelva en VOZ_LIMPIA")

def monta():
    if E.VOZ_LIMPIA:
        r = E.VOZ_LIMPIA if os.path.isabs(E.VOZ_LIMPIA) else os.path.join(RAIZ, E.VOZ_LIMPIA); L = audio(ruta=r); M = lee_json("mapa_voz.json")
        def voz(a, b):
            v0, _, n = next(m for m in M if m[0] <= a and b <= m[1]); i = n + int(round((a - v0) * SR)); return L[i:i + int(round((b - a) * SR))].copy()
    else: voz = lambda a, b: audio(a, b)
    V, TI, f0 = [], [], 0
    for l, S in E.FRASES:
        n, tr, x = 0, [], np.zeros(0, np.float32)
        for a, b, hueco in S:
            fa = int(round(a * FPS)); k = int(round((b - a) * FPS)); h = int(round(hueco * FPS))          # fotograma en que empieza, cuántos dura, hueco
            y = voz(fa / FPS, (fa + k) / FPS); largo = int(round((n + k) / FPS * SR)) - int(round(n / FPS * SR)); y = np.pad(y, (0, max(0, largo - len(y))))[:largo]
            z = int(.012 * SR); y[:z] *= np.linspace(0, 1, z); z = int(.025 * SR); y[-z:] *= np.linspace(1, 0, z)   # entrada 12 ms, salida 25 ms: con 40 suena cortado
            tr.append(dict(foto=fa, en=n, n=k)); n += k; x = np.concatenate([x, y, np.zeros(int(round((n + h) / FPS * SR)) - int(round(n / FPS * SR)), np.float32)]); n += h
        V.append(np.pad(x, (0, 9))[:int(round((f0 + n) / FPS * SR)) - int(round(f0 / FPS * SR))]); TI.append(dict(id=l, f0=f0, n=n, tramos=tr)); f0 += n
    v = np.concatenate(V); guarda_wav(T + "/voz.wav", v); guarda_json("tiempos.json", dict(fps=FPS, escenas=TI, fin=f0))
    for t in TI: print(t["id"], "empieza en", t["f0"], f"({t['f0'] / FPS:.2f} s), dura", t["n"], "fotogramas")
    if E.FRASES[-1][1][-1][2] < .65: print("OJO: deja 0,7 s de hueco tras la última frase. El fundido a negro dura 0,6 s y, si no, se come la última palabra")
    print(f"total {f0} fotogramas, {f0 / FPS:.1f} s de voz (lo que mejor funciona: 45-55 s)")
if __name__ == "__main__":
    os.makedirs(T, exist_ok=True); {"bordes": bordes, "limpiar": limpiar}.get(sys.argv[1] if len(sys.argv) > 1 else "", monta)()
