"""Energía (dB) de los primeros 160 ms y los últimos 240 ms de cada tramo, y 200 ms de lo que sigue en el original."""
import subprocess,json,wave,numpy as np
from planos import *
w=wave.open(J+"fuentes/audio.wav"); SR=16000; A=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
T={f"c{t['clip']:02d}_{t['tramo']}":t for t in json.load(open(J+"render/timeline_v4.json"))}
e=lambda t:round(20*np.log10(np.sqrt((A[int(t*SR):int((t+.02)*SR)]**2).mean())+1e-6))
for c in CL:
    a=T[c]["src_in"]; b=a+T[c]["dur"]; print(c,"ini",*[e(a+i*.02) for i in range(8)],"| fin",*[e(b-.24+i*.02) for i in range(12)],"| sigue",*[e(b+i*.02) for i in range(10)])
print("--- antes de entrar")
for c in ("c01_0","c11_0","c04_0","c07_0","c10_0"): a=T[c]["src_in"]; print(c,*[e(a-.3+i*.02) for i in range(15)],"|",*[e(a+i*.02) for i in range(4)])
import mlx_whisper
def tz(a,b,n):
    p=np.zeros(8000,np.float32); r=mlx_whisper.transcribe(np.concatenate([p,A[int(a*SR):int(b*SR)],p]),path_or_hf_repo="mlx-community/whisper-large-v3-mlx",language="es",condition_on_previous_text=False,word_timestamps=True); print(n," ".join(f"{x['word'].strip()}@{a-.5+x['start']:.2f}" for s in r["segments"] for x in s["words"]))
tz(1665.0,1669.2,"A:"); tz(3669.2,3672.2,"K:"); tz(3949.2,3952.4,"J:"); tz(3929.0,3931.6,"I:")
