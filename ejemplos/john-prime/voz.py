"""Voz de la intro en orden → render/voz.f32 (48 kHz estéreo) y render/tiempos.json (inicio de cada escena en fotogramas).
v2: ningún final cortado. Lo que sigue a cada frase sale del audio completo del episodio (fuentes/audio.wav, 16 kHz), alineado a la muestra y con la misma ganancia; se funde en silencio real."""
import json,subprocess,wave,numpy as np
from planos import *
SR=48000; ESC=[("A",["A"]),("B",["B1","B2"]),("C",["C"]),("D",["D1","D2"]),("F",["F"]),("G",["G"]),("H",["H"]),("I",["I"]),("J",["J"]),("K",["K"]),("L",["L"]),("M",["M1","M2","M3"]),("N",["N"])]
FIN={"J":66,"N":84}   # fotogramas de archivo donde acaba la voz (el resto es margen de imagen)
INIV={"H":0}          # la voz de H empieza antes que su plano general
HUECO={"B":8,"H":8,"M":9,"N":35}   # respiro: tras «un euro» (moneda), «un drama» (telón), «un árbol» (follaje) y la pregunta final (fundido)
COLA={"B2":(.115,.045),"J":(.13,.05),"N":(.10,.06),"C":(.03,.03),"M3":(-.040,.050)}   # (segundos que sigue la voz tras el corte, fundido). M3 acaba ANTES del chasquido de boca que viene tras «árbol»
ENTRA={"D1":.028,"C":.016}   # fundido de entrada cuando la palabra anterior va pegada
C={}
def au(c):
    if c not in C: C[c]=np.frombuffer(subprocess.run([FF,"-v","error","-i",SRC(c),"-vn","-f","f32le","-ac","2","-ar",str(SR),"-"],capture_output=True).stdout,np.float32).reshape(-1,2)
    return C[c]
_w=wave.open(J+"fuentes/audio.wav")
def crudo(t0,t1):
    _w.setpos(int(t0*16000)); return np.frombuffer(subprocess.run([FF,"-v","error","-f","s16le","-ar","16000","-ac","1","-i","-","-f","f32le","-ac","1","-ar",str(SR),"-"],input=_w.readframes(int((t1-t0)*16000)),capture_output=True).stdout,np.float32)
def sigue(c,fin,extra):
    """muestras del episodio tras `fin` (muestra del archivo c), encajadas con las últimas 0,25 s conocidas"""
    w=au(c); n=int(.25*SR); fin=min(fin,len(w)-240); ref=w[fin-n:fin].mean(1); t=INI[c]+fin/SR; x=crudo(t-.6,t+extra+.6); N=1<<18; q=np.fft.irfft(np.fft.rfft(x,N)*np.conj(np.fft.rfft(ref,N)),N)[:int(.7*SR)]; k=int(q.argmax()); y=x[k:k+n]; g=float((y*ref).sum()/(y*y).sum()); r=float((y*ref).sum()/np.sqrt((y*y).sum()*(ref*ref).sum())); lr=w[fin-n:fin]; gl=[float((lr[:,i]*y).sum()/(y*y).sum()) for i in (0,1)]
    return fin,np.stack([x[k+n-480:k+n+int(extra*SR)]*gl[i] for i in (0,1)],1),r,g   # empieza 10 ms antes para fundir
s=lambda f:int(round(f/FPS*SR)); V=[]; T=[]; f0=0; colas=[]
for e,ps in ESC:
    x=[]; n=0; tr=[]
    for p in ps:
        c,a,b,_=P[p]; a=INIV.get(p,a); b=FIN.get(p,b); w=au(c)[s(a):s(b)]; m=s(b)-s(a); w=np.vstack([w,np.zeros((max(0,m-len(w)),2),np.float32)])[:m].copy()
        k=int(ENTRA.get(p,.012)*SR)
        if p not in("M2","D2"): w[:k]*=(.5-.5*np.cos(np.linspace(0,np.pi,k)))[:,None]
        if p in COLA:
            ex,fu=COLA[p]; fu=int(fu*SR); cos=(.5+.5*np.cos(np.linspace(0,np.pi,fu)))[:,None].astype(np.float32)
            if ex<=0: j=m+int(ex*SR); w[j-fu:j]*=cos; w[j:]=0
            else:
                fin,y,r,g=sigue(c,s(b),ex+.02); off=fin-s(a); q=np.linspace(0,1,480)[:,None].astype(np.float32); w[off-480:off]=w[off-480:off]*(1-q)+y[:480]*q; y=y[480:]; y=y[:int(ex*SR)]; y[-fu:]*=cos; en=m-off; w[off:]=y[:en]; colas.append([p,s(f0+n)+m,y[en:]]); print(p,"cola del episodio: encaje",round(r,3),"ganancia",round(g,2))
        elif p not in("M1","D1"): w[-k:]*=np.linspace(1,0,k)[:,None]
        tr.append([p,n]); x.append(w); n+=b-a
    if e in HUECO: x.append(np.zeros((s(n+HUECO[e])-s(n),2),np.float32)); n+=HUECO[e]
    v=np.vstack(x); V.append(v); m=v.mean(1); q=np.array([20*np.log10(np.sqrt((m[i*480:i*480+480]**2).mean())+1e-6) for i in range(len(m)//480)])<-42; z=[]; st=None
    for i,k in enumerate(list(q)+[False]):
        if k and st is None: st=i
        if not k and st is not None:
            if i-st>=8: z.append([st/100,i/100])
            st=None
    T.append(dict(id=e,f0=f0,n=n,tramos=tr,silencios=z)); f0+=n
v=np.vstack(V)
for p,i,y in colas: v[i:i+len(y)]+=y   # la cola sigue por debajo de lo que venga (siempre cae en silencio)
v.astype(np.float32).tofile("render/voz.f32"); json.dump(T,open("render/tiempos.json","w"),indent=0)
for t in T: print(t["id"],t["f0"],t["n"],t["tramos"],t["silencios"])
print("total",f0,round(f0/FPS,2))
