"""Adobe frente al original: desfase, ruido en silencios y transcripción de cada ventana."""
import sys,json,wave,numpy as np,mlx_whisper
from scipy.signal import resample_poly,correlate
D=sys.argv[1]
def R(p):
    w=wave.open(p);x=np.frombuffer(w.readframes(w.getnframes()),np.int16 if w.getsampwidth()==2 else np.int32).astype(np.float32)/(32768 if w.getsampwidth()==2 else 2**31);return x.reshape(-1,w.getnchannels()).mean(1),w.getframerate()
o,s1=R(D+'/adobe/voz_intro.wav');a,s2=R(D+'/adobe/voz_adobe.wav');print(len(o)/s1,s1,len(a)/s2,s2)
M=json.load(open(D+'/adobe/mapa.json'));f=lambda x:20*np.log10(np.sqrt((x[:len(x)//960*960].reshape(-1,960)**2).mean(1))+1e-6)
def t(x):
    p=np.zeros(8000,np.float32);r=mlx_whisper.transcribe(np.concatenate([p,resample_poly(x,1,3).astype(np.float32),p]),path_or_hf_repo="mlx-community/whisper-large-v3-mlx",language="es",condition_on_previous_text=False);return ' '.join(s['text'].strip() for s in r['segments'])
for q,(b,e,n) in enumerate(M):
    k=slice(n,n+int((e-b)*48000));x,y=o[k],a[k];c=correlate(y[:240000],x[:240000],'full',method='fft');d=(int(np.argmax(np.abs(c)))-(min(len(x),240000)-1))/48
    print(f"\n[{b}] desfase {d:.1f} ms · silencio p5 {np.percentile(f(x),5):.0f} → {np.percentile(f(y),5):.0f} dB · nivel p90 {np.percentile(f(x),90):.0f} → {np.percentile(f(y),90):.0f}\n  O: {t(x)}\n  A: {t(y)}",flush=True)
