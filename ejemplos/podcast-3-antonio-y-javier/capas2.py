"""Capas v2 (estables). Pared del plano + primer término premultiplicado + alfa, sin temblores:
 - recorte «sujeto» de Apple Vision (personas, micro, portátil, vasos, mesa) + persona por persona para quitar a uno de los dos
 - objetos fijos = UNA máscara para todo el plano (mediana temporal + polígonos de objetos.py): no puede parpadear
 - personas: máscara suavizada en el tiempo solo donde la imagen está quieta, y borde afinado con la imagen
 - la pared se iguala con la que se ve en el propio plano
Uso: capas2.py [ids]"""
import cv2,sys,os,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
from planos import *
from placa import rellena,poly
from capas import mide,guiado,EL,ss,LADO
from objetos import BRAZOS,PLANO,pol
cv2.setNumThreads(1); H,W=1440,2560; h2,w2=720,1280
CAM=lambda c:"W" if c[0]=="W" else c
gb=lambda x,s:cv2.GaussianBlur(x,(0,0),s)
def lee(n,q,k): m=cv2.imread(f"render/r/{n}/{q}/{k:04d}.png",0); return np.zeros((H,W),np.uint8) if m is None else m
def lados(n,k):
    """máscaras de la persona de la izquierda y de la derecha (por el centro de cada una; las muy pequeñas no cuentan)"""
    L=[]
    for f in sorted(glob.glob(f"render/r/{n}/p/{k:04d}_p*.png")):
        m=cv2.imread(f,0); s=(m>128).sum()
        if s>60000: L.append((float((m>128).sum(0)@np.arange(W))/s,m))
    L.sort(key=lambda x:x[0]); return (L[0][1],L[-1][1]) if len(L)>1 else (None,None)
def prep(p):
    n,t,N,c,_=p; cam=CAM(c); d=f"render/capas/{n}"; os.makedirs(d,exist_ok=True); r=np.load(f"render/p/{n}/raw.npy",mmap_mode="r"); K=range(0,N,max(1,N//14))
    M=mide(n,cam); w=lambda x:cv2.warpAffine(x,M.astype(np.float32),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    lado=LADO.get(n); B=w(np.load(f"render/m/{cam}_pared{'_lisa' if lado=='izq' else ''}.npy"))
    S=np.stack([lee(n,'s',k) for k in K]); Pm=np.stack([lee(n,'p',k) for k in K]); X=np.stack([r[k] for k in K]).astype(np.float32)
    cerca=np.stack([cv2.dilate((q>60).astype(np.uint8),EL(25)) for q in Pm])>0
    # objetos fijos: lo que está delante cuando no hay nadie encima
    lib=(~cerca).sum(0); s=np.where(cerca,0,S).astype(np.float32)/255; fr=(s>.5).sum(0)/np.maximum(lib,1); med=s.sum(0)/np.maximum(lib,1); O=np.where((lib>=2)&(fr>.34),np.maximum(med,ss(.3,.6,fr)*(fr>.5)),0).astype(np.float32); O=ss(.25,.75,gb(O,1.1))
    # pared igualada con la que se ve en este plano
    br=pol(BRAZOS.get(cam,[])+PLANO.get(n,[])); m2=br.astype(np.float32); m2=w(m2) if cam!="W" else m2
    libre=(cv2.dilate((S.max(0)>12).astype(np.uint8),EL(21))==0)&(cv2.dilate((m2>.3).astype(np.uint8),EL(21))==0)&(cv2.dilate((O>.05).astype(np.uint8),EL(15))==0)
    if cam=="I": libre&=~poly((0,.90),(1,.70),(1,1),(0,1))
    if cam=="W": libre[790:]=False
    if cam[0]=="G":
        libre[int(.62*H):]=False
        if lado=="izq": libre&=~cv2.dilate(poly(*([(.765,0),(1,0),(1,.64),(.765,.64)] if cam=="G1" else [(.69,0),(.94,0),(.94,.55),(.69,.55)])).astype(np.uint8),EL(31)).astype(bool)
    vm=np.median(X,axis=0); corr=rellena(vm-B,libre,esc=(8,16,32,64,128,256)); corr=np.clip(corr,-26,26); s_=np.clip(gb(cv2.erode(libre.astype(np.uint8),EL(9)).astype(np.float32),4)[...,None]*2-1,0,1); peso=np.clip(gb(cv2.dilate(libre.astype(np.uint8),EL(3)).astype(np.float32),60)[...,None]*2.2,0,1)
    B=np.clip(B+corr*peso,0,255)*(1-s_)+vm*s_
    # filos brillantes de objetos fijos (canto del portátil, borde del vaso): dentro enteros, si no salen a trozos
    O=np.maximum(O,gb(cv2.dilate((O>.4).astype(np.uint8),EL(17)).astype(np.float32),1.5)*ss(8,22,gb((vm-B).mean(2),.8)))
    # brazos y portátil: polígono ajustado al borde por diferencia con la pared
    if m2.max()>0:
        q=(m2>.5).astype(np.uint8); dif=gb(np.sqrt(((vm-B)**2).sum(2)),.9); A=np.maximum(gb(cv2.erode(q,EL(7)).astype(np.float32),1.2),gb(cv2.dilate(q,EL(11)).astype(np.float32),2)*ss(9,24,dif)); O=np.maximum(O,A)
    if cam=="W": O[1290:]=1; O=np.maximum(O,poly((0,.80),(.05,.80),(.11,.9),(.11,1),(0,1)).astype(np.float32))
    if lado in("der","mano"): O[:]=0
    g=np.random.default_rng(5).normal(0,1.0,(H,W,1)); cv2.imwrite(f"{d}/pared.jpg",np.clip(B+g,0,255).astype(np.uint8),[1,97]); np.save(f"render/p/{n}/B.npy",B.astype(np.float32)); np.save(f"render/p/{n}/O.npy",O.astype(np.float32)); return n,"objetos fijos %.1f %%"%(100*(O>.5).mean()),"pared vista %.0f %%"%(100*libre.mean())
def tramo(a):
    n,k0,k1,N=a; r=np.load(f"render/p/{n}/raw.npy",mmap_mode="r"); B=np.load(f"render/p/{n}/B.npy"); O=np.load(f"render/p/{n}/O.npy"); lado=LADO.get(n); d=f"render/capas/{n}"; C={}
    def dat(k):
        if k not in C:
            I=r[k]; s=lee(n,'s',k).astype(np.float32)/255; p=lee(n,'p',k)
            # lo que Vision marca como persona con seguridad entra aunque el recorte de sujeto lo pierda
            s=np.maximum(s,ss(.75,.97,p.astype(np.float32)/255)*(cv2.erode((p>200).astype(np.uint8),EL(5))))
            q=None
            if lado:
                iz,de=lados(n,k)
                if iz is not None:
                    a_,b_=iz.astype(np.float32)/255,de.astype(np.float32)/255
                    if lado=="izq": q=1-ss(.35,.65,gb(np.clip(b_-a_*.6,0,1),1.0)); q=np.minimum(q,1-gb((cv2.dilate((b_>.5).astype(np.uint8),EL(9))*(a_<.4)*(s<.98)).astype(np.float32),1.2)); 
                    else: z=cv2.dilate((b_>.35).astype(np.uint8),EL(9)).astype(np.float32)*(a_<=b_+.05); q=ss(.35,.65,gb(z,1.0))
            C[k]=(cv2.resize(cv2.GaussianBlur(I,(0,0),2.2),(w2,h2),interpolation=cv2.INTER_AREA).astype(np.int16),s if q is None else s*q)
            for j in [j for j in C if j<k-7]: del C[j]
        return C[k]
    for k in range(k0,k1):
        i0,s0=dat(k); num=s0.copy(); den=np.ones((H,W),np.float32)
        for j in range(max(0,k-3),min(N,k+4)):
            if j==k: continue
            ij,sj=dat(j); e=np.abs(i0-ij).max(2).astype(np.float32); e=cv2.dilate(e,np.ones((5,5))); w=cv2.resize(np.exp(-(e/7.)**2),(W,H)); num+=sj*w; den+=w
        a=num/den; I=r[k].astype(np.float32); gris=I@np.float32([.114,.587,.299])/255
        g=np.clip(guiado(gris,a,5,2e-4),0,1); bor=(a>.02)&(a<.98); bor=gb(cv2.dilate(bor.astype(np.uint8),EL(5)).astype(np.float32),1.5); a=a*(1-bor*.6)+g*bor*.6; a=ss(.30,.98,a) if lado in("der","mano") else np.maximum(ss(.12,.88,a),O)
        if lado:      # restos sueltos de la persona o el vaso quitados
            c_,l,st,_=cv2.connectedComponentsWithStats((a>.04).astype(np.uint8)); a=a*np.isin(l,[i for i in range(1,c_) if st[i,4]>9000])
        h=(a<.5).astype(np.uint8); c_,l,st,_=cv2.connectedComponentsWithStats(h,connectivity=4)
        for i in range(1,c_):
            if st[i,4]<500: x,y,q1,q2=st[i,:4]; z=(slice(max(0,y-3),y+q2+3),slice(max(0,x-3),x+q1+3)); a[z]=np.maximum(a[z],gb((l[z]==i).astype(np.uint8).astype(np.float32)*1.6,1.2).clip(0,1))
        A=a[...,None]; f=np.clip(I-(1-A)*B,0,A*255)
        # el borde no puede ser más claro ni más azul que el fotograma original
        f=np.minimum(f,I*np.clip(A*1.35,0,1)+2*(A>0)); f*=ss(0,.05,a)[...,None]
        cv2.imwrite(f"{d}/f_{k:04d}.jpg",f.astype(np.uint8),[1,93]); cv2.imwrite(f"{d}/a_{k:04d}.jpg",(a*255).astype(np.uint8),[1,95])
    return n,k0
if __name__=="__main__":
    L=[p for p in P if len(sys.argv)<2 or p[0] in sys.argv[1:]]
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(prep,L): print(*r,flush=True)
        T=[(p[0],a,min(p[2],a+12),p[2]) for p in L for a in range(0,p[2],12)]
        for r in ex.map(tramo,T): print(r[0],r[1],end=" · ",flush=True)
    print("CAPAS LISTAS")
