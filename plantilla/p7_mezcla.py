"""PASO 7 · Sonido final: voz + música a nivel fijo + pocos efectos → −14 LUFS.
  p7_mezcla.py musica pista.mp3        → dónde rompe la pista (candidatos para PULSO), tempo y nivel cada 5 s, para elegir sin oírla
  p7_mezcla.py mudo.mp4 salida.mp4     → mezcla, y comprueba nivel, voz sobre música por frase y que no haya tonos de alarma"""
from comun import *
import sonido as S
from scipy.signal import stft
LEE = lambda *a, ent=None: np.frombuffer(subprocess.run([FF, "-v", "error", *a, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], input=ent, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()
def rms(x, suelo=-45):
    """nivel medio sin contar los silencios"""
    m = x.mean(1); n = 2400; r = 20 * np.log10(np.sqrt((m[:len(m) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-9); a = r[r > suelo]; return float(10 * np.log10(np.mean(10 ** (a / 10)))) if len(a) else -99.
def lufs(y): return float(subprocess.run([FF, "-v", "info", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128=peak=true", "-f", "null", "-"], input=y.astype(np.float32).tobytes(), capture_output=True).stderr.decode().rsplit("I:", 1)[1].split()[0])
def tonos(x):
    """tonos sostenidos (400 Hz-6 kHz, más de 0,15 s) en la pista de efectos: suenan a alarma"""
    f, t, Z = stft(x.mean(1), SR, nperseg=4096, noverlap=3072); A = 20 * np.log10(np.abs(Z) + 1e-9); b = (f > 400) & (f < 6000); R, cur = [], []
    for j in range(A.shape[1]):
        s = A[b, j]; k = int(s.argmax()); ok = A[:, j].max() > -70 and s[k] - np.median(s[max(0, k - 25):k + 25]) > 18 and s[k] > A[:, j].max() - 30
        if ok and cur and t[j] - cur[-1][0] < .03 and abs(f[b][k] - cur[-1][1]) < 60: cur.append((t[j], f[b][k]))
        else: R.append(cur); cur = [(t[j], f[b][k])] if ok else []
    return [(round(r[0][0], 2), int(np.median([q[1] for q in r]))) for r in R + [cur] if len(r) * .0213 > .15]
def pista(p):
    x = LEE("-i", p).mean(1); n = SR // 20; e = 20 * np.log10(np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)) + 1e-6); print(f"{len(x) / SR:.0f} s · nivel cada 5 s:", *[int(e[i:i + 100].mean()) for i in range(0, len(e) - 99, 100)])
    s = [(e[i:i + 8].mean() - e[i - 16:i - 1].mean(), i / 20) for i in range(20, len(e) - 100) if e[i - 16:i - 1].mean() > -50]; s.sort(reverse=True); q = []
    for d, t in s:
        if all(abs(t - u) > 4 for _, u in q): q.append((d, t))
        if len(q) == 8: break
    print("dónde rompe (segundo: cuánto sube de golpe). Que tenga por delante 5 s fuertes y por detrás la duración de la intro:", *[f"{t:.2f}: +{d:.0f} dB" for d, t in q])
def mezcla_final(mudo, sal):
    TI = lee_json("tiempos.json"); D = {t["id"]: t["f0"] / FPS for t in TI["escenas"]}; FIN = TI["fin"] / FPS; G = (TI["fin"] + round(.30 * FPS)) / FPS; dur = float(cv2.VideoCapture(mudo).get(7)) / FPS; N = int(round(dur * SR)); K = sorted(D.values()) + [FIN]
    # voz: cada frase al mismo nivel, y compresor y limitador SOLO en ella
    v = audio(ruta=T + "/voz.wav"); v = np.stack([v, v], 1)
    for a, b in zip(K, K[1:]): s = slice(int(a * SR), int(b * SR)); v[s] *= 10 ** (np.clip(-20 - rms(v[s]), -10, 10) / 20)
    v = LEE("-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:knee=4,alimiter=limit=0.6:attack=5:release=80:level=0", ent=v.tobytes()); voz = np.zeros((N, 2), np.float32); k = min(len(v), N); voz[:k] = v[:k]; V = rms(voz)
    # música: ganancia fija; en el cierre se va con el fundido y vuelve entera, más alta, en el golpe del nombre
    mus = np.zeros_like(voz)
    if S.MUSICA:
        P = LEE("-i", S.MUSICA if os.path.isabs(S.MUSICA) else os.path.join(RAIZ, S.MUSICA)); i0 = int((S.PULSO - G) * SR)
        if i0 < 0: print(f"OJO: la pista rompe en {S.PULSO} s y la intro dura {G:.1f} s hasta el nombre: la música entrará {-i0 / SR:.1f} s tarde. Elige otro PULSO")
        m = P[max(0, i0):i0 + N]; a = max(0, -i0); mus[a:a + len(m)] = m[:N - a]; mus *= 10 ** ((S.MUSICA_DB - rms(mus[:int(FIN * SR)]) + V) / 20)
        pt = [(0, -6), (.25, 0), (FIN - .62, 0), (FIN - .05, -11), (G - .012, -14), (G, 6), (dur - 1.6, 6), (dur - .05, -60)]; mus *= 10 ** (np.interp(np.arange(N) / SR, *zip(*pt)) / 20)[:, None].astype(np.float32)
    sfx = np.zeros_like(voz); C = {}
    def pon(s, t, d):
        r = s if os.path.exists(s) else f"{RAIZ}/sfx/{s}.wav"
        if r not in C: x = LEE("-i", r); C[r] = (x, float(20 * np.log10(np.sort(np.abs(x.mean(1)))[-480:].mean() + 1e-9)), int(np.argmax(np.convolve(np.abs(x.mean(1)), np.ones(480) / 480, "same"))))   # cortos: se ajustan por PICO, no por nivel medio
        x, p, k = C[r]; j = int(t * SR) - k; g = 10 ** ((V + 12 + d - p) / 20); x = x[max(0, -j):]; j = max(0, j); e = min(N, j + len(x)); sfx[j:e] += x[:e - j] * g
    for l, t, s, d in S.EVENTOS:
        if l in D: pon(s, D[l] + t, d)
        else: print(f"efecto de una frase que no existe: {l} {t}. ¿Has borrado los del ejemplo en sonido.py?")
    pon("golpe", G, -2); mix = voz + mus + sfx; mix *= 10 ** ((-14 - lufs(mix)) / 20)
    subprocess.run([FF, "-y", "-v", "error", "-i", mudo, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-map", "0:v", "-map", "1:a", "-af", "alimiter=limit=0.84:attack=3:release=60:level=0", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", sal], input=mix.astype(np.float32).tobytes(), check=True)
    y = LEE("-i", sal); print(f"{sal}: {lufs(y):.1f} LUFS (−14 ± 0,5) · pico {20 * np.log10(np.abs(y).max()):.1f} dB (por debajo de −1)"); print("tonos de alarma en los efectos:", tonos(sfx) or "ninguno")
    if S.MUSICA: print("voz sobre música por frase (9 dB o más):", *[f"{q}:{rms(voz[int(a * SR):int(b * SR)]) - rms(mus[int(a * SR):int(b * SR)], -70):.0f}" for q, a, b in zip(sorted(D, key=D.get), K, K[1:])])
if __name__ == "__main__": pista(sys.argv[2]) if sys.argv[1] == "musica" else mezcla_final(*sys.argv[1:3])
