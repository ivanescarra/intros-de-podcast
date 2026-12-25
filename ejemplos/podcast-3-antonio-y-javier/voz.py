"""Voz de la intro (tramos validados de la v1) en el orden nuevo → render/voz.f32 y render/tiempos.json con el inicio de cada palabra ajustado a la energía."""
import json,os,numpy as np
V1=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-calvo/render/"); SR=48000
TL=json.load(open(V1+"timeline_v4.json")); PA=json.load(open(V1+"palabras.json")); V=np.fromfile(V1+"voz_v4.f32",np.float32).reshape(-1,2)
E=[("A",1),("B",2),("C",5),("D",6),("E",7),("F",3),("G",9),("H",10),("I",11),("J",13)]; out=[]; T=[]; f=0
for n,c in E:
    tr=[x for x in TL if x["clip"]==c][:1 if c==7 else 9]; a=round(tr[0]["t"]*24); b=round((tr[-1]["t"]+tr[-1]["dur"])*24); b=a+64 if c==6 else b; v=V[a*2000:b*2000]; out.append(v)
    m=v.mean(1); e=np.array([20*np.log10(np.sqrt((m[i*480:i*480+960]**2).mean())+1e-6) for i in range(len(m)//480)]); W=[]
    for w in PA[str(c)]:
        t=w["t"]-tr[0]["t"]
        if t>=(b-a)/24-.03: continue
        W.append([w["w"],round(t,2)])
    T.append(dict(id=n,f0=f,n=b-a,palabras=W,silencios=[[round(i/100,2),round(j/100,2)] for i,j in (lambda z:[(z[k][0],z[k][-1]) for k in range(len(z)) if len(z[k])>=7])(np.split(np.where(e<-42)[0],np.where(np.diff(np.where(e<-42)[0])!=1)[0]+1))])); f+=b-a
np.concatenate(out).tofile("render/voz.f32"); json.dump(T,open("render/tiempos.json","w"),ensure_ascii=False,indent=0)
for t in T: print(t["id"],t["f0"],t["n"]," ".join(f"{w}@{x}" for w,x in t["palabras"]),"| silencios",t["silencios"])
print("total",f,f/24)
