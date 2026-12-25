"""Voz de la intro (Adobe Podcast) en orden → render/voz.f32 (48 kHz estéreo) y render/tiempos.json. Cada escena: f0, n y tramos [plano, primer fotograma del plano, posición dentro de la escena, duración]."""
import json,wave,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from edl import ESC
SR=48000;w=wave.open(D+"/adobe/voz_adobe.wav");A=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768;A=A.reshape(-1,w.getnchannels()).mean(1);M=json.load(open(D+"/adobe/mapa.json"))
def voz(a,b):
    v0,v1,n=[m for m in M if m[0]<=a and b<=m[1]][0];i=n+int(round((a-v0)*SR));return A[i:i+int(round((b-a)*SR))].copy()
# de qué fotograma del vídeo sale la imagen de cada segundo de voz (el avance lleva a Miguel Ángel en la primera frase)
AV=[(1426.70,1428.06,1424.900),(1429.58,1430.88,1426.467),(1431.95,1435.42,1427.567)]
def img(t):
    for a,b,d in AV:
        if a<=t<=b:return t-d
    return t
fund={3376.385:.03,692.39:.05,3095.76:.05,1435.36:.05}
V=[];T=[];f0=0
for e,S in ESC:
    x=[];n=0;tr=[]
    for a,b,g in S:
        # todo en fotogramas enteros: voz y labios no pueden separarse
        fa=int(round(img(a)*FPS));k=int(round((b-a)*FPS));a2=a+(fa/FPS-img(a));y=voz(a2,a2+k/FPS);y=y[:int(round(k/FPS*SR))]
        z=int(.012*SR);y[:z]*=np.linspace(0,1,z);z=int(fund.get(b,.025)*SR);y[-z:]*=np.linspace(1,0,z);h=int(round(g*FPS))
        j=0
        while j<k:
            f=fa+j;p=[q for q,(u,v,c) in P.items() if u<=f<v]
            if not p:print("SIN PLANO",e,f);break
            u,v,c=P[p[0]];r=min(k-j,v-f);tr.append([p[0],f-u,n+j,r]);j+=r
        x+=[y,np.zeros(int(round((n+k+h)/FPS*SR))-int(round((n+k)/FPS*SR)),np.float32)];n+=k+h
    y=np.concatenate(x);N=int(round((f0+n)/FPS*SR))-int(round(f0/FPS*SR));y=np.pad(y,(0,max(0,N-len(y))))[:N];V.append(y);T.append(dict(id=e,f0=f0,n=n,tramos=tr));f0+=n
v=np.concatenate(V);np.stack([v,v],1).astype(np.float32).tofile(D+"/render/voz.f32");json.dump(T,open(D+"/render/tiempos.json","w"),indent=0)
for t in T:print(t["id"],t["f0"],t["n"],round(t["f0"]/FPS,2),t["tramos"])
print("total",f0,round(f0/FPS,2))
