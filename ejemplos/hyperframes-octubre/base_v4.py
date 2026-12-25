"""Intro Antonio Moar (plantilla v4 de John) — base con más ritmo y etalonaje.
- Recortes: «que dirían, simbólicamente» (2), «un Venture CEO de» (4), «se ha acabado la discusión» (10), «y trepar un árbol» (13).
- Pausas internas de más de 0,40 s se dejan en 0,24 s (salto que construir_v4 tapa con un golpe de zoom).
- Etalonaje 1 (piel cálida, contraste de cine, morado contenido).
Sale assets/base_v4.mp4 (mudo), render/base_v4_voz.mov y render/timeline_v4.json.
"""
import json, os, subprocess, wave, importlib.util
import numpy as np

P = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("comun", os.path.join(P, "comun.py"))
B = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(B)
GRADE = ("eq=contrast=1.10:saturation=0.86:gamma=0.97,colorbalance=rs=-0.04:bs=0.05:rh=0.04:gh=0.01:bh=-0.03,"
         "curves=all='0/0.02 0.25/0.21 0.75/0.79 1/0.98'")
s = B.s
# (clip, [(palabra_ini, palabra_fin, entrada_fija, salida_fija)])
CLIPS = [
    (1, [(s(0,27,45.92), s(0,27,48.62), None, None)]),                       # 3.600 conferencias
    (2, [(s(0,0,19.64), s(0,0,22.74), None, s(0,0,22.96))]),                         # cuatro hijos
    (3, [(s(0,1,55.94), s(0,1,59.48), None, None)]),                         # cambiar sin manipular
    (4, [(s(0,17,21.92), s(0,17,24.70), s(0,17,21.91), None)]),              # lo que somos (entrada sin aire)
    (5, [(s(0,35,15.88), s(0,35,19.30), None, None)]),                       # la IA nunca ha tenido un hijo
    (6, [(s(0,34,50.00), s(0,34,50.70), None, None), (s(0,34,51.12), s(0,34,55.36), None, None)]),  # sin «atención»
    (7, [(s(0,31,28.98), s(0,31,30.72), None, None)]),                       # los años que te quedan
    (8, [(s(1,14,12.72), s(1,14,13.62), s(1,14,12.69), s(1,14,13.77)), (s(1,14,14.08), s(1,14,14.46), s(1,14,14.05), s(1,14,14.49)),
         (s(1,14,15.82), s(1,14,17.74), s(1,14,15.79), None)]),              # «18 gastados… y tienes 82 por delante» (el primero va tapado por risas)
    (9, [(s(1,5,29.26), s(1,5,30.84), None, None), (s(1,5,33.24), s(1,5,34.46), None, None)]),  # fracaso vale oro
    (10, [(s(1,5,50.24), s(1,5,53.88), s(1,5,50.21), None)]),                        # guardaespaldas
    (11, [(s(1,1,9.96), s(1,1,13.44), None, s(1,1,13.80))]),                         # avión y turbulencias
    (12, [(s(1,10,18.02), s(1,10,22.32), s(1,10,18.00), None)]),             # 5 % de decisiones
    (13, [(s(1,24,31.62), s(1,24,34.96), None, None)]),                      # músculo
    (14, [(s(1,23,21.26), s(1,23,22.74), None, None)]),                      # me gustaría / quiero
    (15, [(s(1,16,23.54), s(1,16,26.12), None, None)]),                      # entierro (cierre)
]
MAX_PAUSA, DEJAR = 0.40, 0.12  # se deja 0,12 s a cada lado: 0,24 s de pausa

wv = wave.open(os.path.join(P, "fuentes", "audio.wav"))
SR = wv.getframerate()
A = np.frombuffer(wv.readframes(wv.getnframes()), dtype=np.int16).astype(np.float32) / 32768

def db(t):
    x = A[int(t * SR):int((t + 0.01) * SR)]
    return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)

def split_pauses(a, b):
    # bordes por energía: Whisper adelanta algunas palabras hasta 0,4 s
    ts = np.arange(a, b, 0.01)
    voz = [t for t in ts if db(t) > -38]
    if voz:
        a = max(a, voz[0] - 0.07)
        b = min(b, voz[-1] + 0.13)
    ts = np.arange(a + 0.05, b - 0.05, 0.01)
    q = [db(t) < -42 for t in ts]
    out, cur, st = [], a, None
    for i, v in enumerate(q + [False]):
        if v and st is None:
            st = i
        elif not v and st is not None:
            if (i - st) * 0.01 > MAX_PAUSA:
                out.append((cur, ts[st] + DEJAR)); cur = ts[i - 1] - DEJAR
            st = None
    out.append((cur, b))
    return out

os.makedirs(os.path.join(P, "render", "base4"), exist_ok=True)
parts, tl, t_out, voz_parts = [], [], 0.0, []
for cid, segs in CLIPS:
    tramo = 0
    for w0, w1, fa, fb in segs:
        a, b = B.cut_points(w0, w1)
        a = fa if fa is not None else a
        b = fb if fb is not None else b
        for sa, sb in split_pauses(a, b):
            nf = max(1, round((sb - sa) * B.FPS_N))
            dur = nf / B.FPS_N  # número exacto de fotogramas: audio y vídeo iguales, sin deriva al encadenar
            out = os.path.join(P, "render", "base4", f"c{cid:02d}_{tramo}.mov")
            B.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{sa:.3f}", "-t", f"{dur:.3f}", "-i", B.SRC,
                   "-vf", f"scale={B.W}:{B.H}:flags=lanczos,setsar=1,{GRADE}",
                   "-af", f"afade=t=in:d=0.015,afade=t=out:st={dur - 0.04:.3f}:d=0.04,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={dur:.6f},atrim=0:{dur:.6f}",
                   "-frames:v", str(nf), "-r", B.FPS, "-c:v", "libx264", "-crf", "14", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", out])
            real = dur  # posición exacta por fotogramas (la voz se monta aparte, muestra a muestra)
            raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sa:.4f}", "-i", B.SRC, "-t", f"{dur:.6f}", "-vn",
                                  "-f", "f32le", "-ac", "2", "-ar", "48000", "-"], capture_output=True, stdin=subprocess.DEVNULL).stdout
            seg = np.frombuffer(raw, dtype=np.float32).reshape(-1, 2).copy()
            nfi, nfo = int(0.015 * 48000), int(0.02 * 48000)  # 20 ms: con 40 ms «mono» sonaba cortado
            seg[:nfi] *= np.linspace(0, 1, nfi)[:, None]; seg[-nfo:] *= np.linspace(1, 0, nfo)[:, None]
            voz_parts.append((t_out, seg))
            ws = [{"w": w["word"].strip(), "t": round(t_out + w["start"] - sa, 3), "e": round(t_out + w["end"] - sa, 3)}
                  for w in B.words if sa - 0.02 <= w["start"] < sb - 0.03]
            tl.append({"clip": cid, "tramo": tramo, "src_in": round(sa, 3), "t": round(t_out, 3), "dur": round(real, 3), "palabras": ws})
            parts.append(out); t_out += real; tramo += 1

lst = os.path.join(P, "render", "base4", "lista.txt")
open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
B.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(P, "render", "base_v4_voz.mov")])
B.run(["ffmpeg", "-y", "-v", "error", "-i", os.path.join(P, "render", "base_v4_voz.mov"), "-an", "-c:v", "libx264", "-crf", "16",
       "-preset", "fast", "-pix_fmt", "yuv420p", "-g", "15", "-movflags", "+faststart", os.path.join(P, "assets", "base_v4.mp4")])
json.dump(tl, open(os.path.join(P, "render", "timeline_v4.json"), "w"), indent=1, ensure_ascii=False)
VZ = np.zeros((int(round(t_out * 48000)) + 48000, 2), np.float32)
for t, seg in voz_parts:
    i = int(round(t * 48000)); VZ[i:i + len(seg)] += seg[: len(VZ) - i]
VZ[: int(round(t_out * 48000))].tofile(os.path.join(P, "render", "voz_v4.f32"))
print("tramos", len(tl), "· voz", round(t_out, 2), "s")
for c in tl:
    print(c["clip"], c["tramo"], c["t"], c["dur"], " ".join(w["w"] for w in c["palabras"]))
