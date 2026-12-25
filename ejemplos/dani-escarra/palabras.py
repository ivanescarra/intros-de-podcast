"""Tiempo de cada palabra en la voz ya montada (segundos dentro de cada escena)."""
import json,numpy as np,mlx_whisper,os,sys
from scipy.signal import resample_poly
D=os.path.dirname(os.path.abspath(__file__));v=np.fromfile(D+"/render/voz.f32",np.float32).reshape(-1,2)[:,0];T=json.load(open(D+"/render/tiempos.json"));o={}
for t in T:
    x=v[int(t["f0"]/30*48000):int((t["f0"]+t["n"])/30*48000)];x=resample_poly(x,1,3).astype(np.float32);p=np.zeros(8000,np.float32)
    r=mlx_whisper.transcribe(np.concatenate([p,x*2,p]),path_or_hf_repo="mlx-community/whisper-large-v3-mlx",language="es",word_timestamps=True,condition_on_previous_text=False);o[t["id"]]=[(round(q["start"]-.5,2),q["word"].strip()) for s in r["segments"] for q in s["words"]]
    print(t["id"],' '.join(f"{w}[{a}]" for a,w in o[t["id"]]),flush=True)
json.dump(o,open(D+"/render/palabras.json","w"),ensure_ascii=False)
