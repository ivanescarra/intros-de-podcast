"""Voz de la intro en orden → render/voz.f32 (48 kHz estéreo) y render/tiempos.json (inicio de cada escena en fotogramas)."""
import json,subprocess,numpy as np
from planos import *
SR=48000; ESC=[("A",["c01_0"]),("B",["c02_0"]),("C",["c03_0","c03_1"]),("D",["c04_0"]),("E",["c05_0"]),("F",["c06_0","c06_1"]),("G",["c07_0"]),("H",["c08_0","c08_1","c08_2"]),("I",["c09_0","c09_1"]),("J",["c10_0"]),("K",["c11_0"]),("L",["c12_1"]),("M",["c13_0"]),("N",["c14_0"]),("O",["c15_0"])]
HUECO={"A":4,"D":8,"E":4,"F":6,"G":5,"H":4,"I":4,"J":2,"L":4,"M":5,"N":9,"O":16}   # respiros (fotogramas) tras cada frase
ENTRA={"c01_0":11,"c07_0":4,"c11_0":8}   # primer fotograma: quita medio «yo» y restos de la palabra anterior; todos caen en silencio
SALE={"c09_0":.050}   # s que se apagan al final (empezaba otra palabra)
import wave
_w=wave.open(J+"fuentes/audio.wav"); _A=np.frombuffer(_w.readframes(_w.getnframes()),np.int16).astype(np.float32)/32768
def previo(a,b,g):   # trozo del original a 16 kHz para completar la «E» de «Es más»
    from scipy.signal import resample_poly
    x=resample_poly(_A[int(a*16000):int(b*16000)],3,1).astype(np.float32); k=int(.012*SR); x[:k]*=np.linspace(0,1,k); return np.stack([x,x],1)*g
s=lambda f:int(round(f/FPS*SR)); V=[]; T=[]; f0=0
for e,cs in ESC:
    x=[]; n=0; tr=[]
    for c in cs:
        w=np.frombuffer(subprocess.run([FF,"-v","error","-i",SRC(c),"-vn","-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).reshape(-1,2).copy(); a=ENTRA.get(c,0); k=len(os.listdir(f"render/r/{c}/i"))-a; w=w[s(a):s(a)+s(k)]; w=np.vstack([w,np.zeros((s(k)-len(w),2),np.float32)]); 
        if a: z=int(.012*SR); w[:z]*=np.linspace(0,1,z)[:,None]
        if c in SALE: z=int(SALE[c]*SR); y=int(.03*SR); w[-z:]=0; w[-z-y:-z]*=np.linspace(1,0,y)[:,None]
        tr.append([c,n,k]); x.append(w); n+=k
    if e in HUECO: x.append(np.zeros((s(n+HUECO[e])-s(n),2),np.float32)); n+=HUECO[e]
    V.append(np.vstack(x)); T.append(dict(id=e,f0=f0,n=n,tramos=tr)); f0+=n
v=np.vstack(V); i=[t["f0"] for t in T if t["id"]=="I"][0]; A0=3929.23; q=previo(A0-.10,A0+.02,1.0); r=lambda x:np.sqrt((x**2).mean()); j=s(i); q*=r(v[j+int(.015*SR):j+int(.045*SR)])/max(1e-6,r(_A[int((A0+.015)*16000):int((A0+.045)*16000)])); m=int(.02*SR); q[-m:]*=np.linspace(1,0,m)[:,None]; v[j-len(q)+m:j+m]+=q   # «Es»
v.astype(np.float32).tofile("render/voz.f32"); json.dump(T,open("render/tiempos.json","w"),indent=0)
for t in T: print(t["id"],t["f0"],t["n"],t["tramos"])
print("total",f0,round(f0/FPS,2),"muestras",len(v)/SR)
