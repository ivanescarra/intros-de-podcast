"""Mate (máscara) de cada fotograma, hecho como un croma: la pared limpia de cada cámara es exacta, así que lo que no es pared es primer término.
- Pelo: clave de color frente a la pared azul en una banda ancha alrededor de la cabeza. Conserva los mechones sueltos.
- Ropa, manos y piel: proyección entre el color de dentro y el de la pared, en una banda estrecha. Donde se parecen demasiado, el recorte de Apple Vision suavizado en el tiempo.
- Brazos, postes, botella, vaso y mesa: UN solo mate por cámara, calculado sobre la media de muchos fotogramas (sin ruido). No pueden temblar.
- Salida: f = G(imagen) − (1−a)·G(pared), ya multiplicado. Sobre su propia pared devuelve el original exacto: sin filo, sin halo.
Uso: mate.py fijos | mate.py todo [ids] | mate.py prueba id:k …"""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
from planos import *
from capas import poli,EL,FIJO,ZONA,MESA,QUITA,PONE,MANDA
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)).astype(np.float32)
G=lambda x,s:cv2.GaussianBlur(x.astype(np.float32),(0,0),s)
def grado(c):   # el mismo color que aplica el motor a la pared (js/motor.js → GRADO), en 0-1 y BGR
    c=np.clip(c,0,1); c=c+(c*c*(3-2*c)-c)*.32; l=(c*np.array([.11,.59,.3],np.float32)).sum(-1,keepdims=True); return np.maximum(l+(c-l)*1.10,0)
D=lambda x:x[...,0]-np.maximum(x[...,1],x[...,2])   # cuánto azul de pared tiene
ALTO={"C":428,"M":234,"W":184}   # de la coronilla al cuello de la camisa, px
def guiado(I,p,r,eps):
    b=lambda x:cv2.boxFilter(x,-1,(2*r+1,2*r+1)); mI,mp=b(I),b(p); a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+eps); return b(a)*I+b(mp-a*mI)
def interior(C,m,s):   # color medio de lo que seguro es primer término, llevado hacia fuera (a un cuarto de tamaño: es un promedio)
    h,w_=m.shape; m=m.astype(np.float32); X=np.dstack([C*m[...,None],m]) if C.ndim==3 else np.dstack([C*m,m]); X=cv2.resize(X,(w_//4,h//4),interpolation=cv2.INTER_AREA); Y=cv2.GaussianBlur(X,(0,0),s/4)+cv2.GaussianBlur(X,(0,0),s*.75)*.02; Y[...,-1]+=1e-5; Y=cv2.resize(Y,(w_,h),interpolation=cv2.INTER_LINEAR); return Y[...,:-1]/Y[...,-1:] if C.ndim==3 else Y[...,0]/Y[...,1]
def proyecta(C,B,F):
    d=F-B; e=C-B; s3=lambda x:x[...,0]+x[...,1]+x[...,2]; n=s3(d*d); return np.clip(s3(e*d)/np.maximum(n,60),0,1),ss(17,36,np.sqrt(n))
MICROS={"W":[[(465,470),(502,450),(508,450),(514,454),(530,480),(548,513),(556,522),(562,522),(570,526),(569,533),(561,540),(563,556),(578,572),(594,590),(597,610),(594,623),(560,643),(555,644),(548,632),(512,571),(499,576),(492,573),(490,563),(497,556),(501,552),(484,516),(467,483)],
[(1368,440),(1377,437),(1386,438),(1414,449),(1421,460),(1420,466),(1402,500),(1383,541),(1391,552),(1387,562),(1380,566),(1370,562),(1366,565),(1325,628),(1320,630),(1280,606),(1277,602),(1318,534),(1311,526),(1305,520),(1306,511),(1313,507),(1318,508),(1326,500),(1334,497),(1340,490)]]}   # siluetas a mano: están quietos y son del tono de la pared
def fijos(cam):
    """mate de lo que no se mueve, sobre la media de los fotogramas en que no lo tapa nadie"""
    B=cv2.imread(f"render/m/{cam}_pared.png").astype(np.float32); L=[(c,k) for c,a,b,q in P.values() if q==cam for k in range(a,b,4)]; X=np.stack([cv2.imread(f"render/r/{c}/i/{k:04d}.jpg") for c,k in L]); M_=np.zeros_like(B)
    for y in range(0,H,90): M_[y:y+90]=np.median(X[:,y:y+90],axis=0)
    a=np.zeros((H,W),np.float32)
    if ZONA[cam]:   # brazo gris sobre pared azul: clave de color pura; cable y pinzas incluidos, hueco del cable transparente
        z=G(cv2.dilate(poli(ZONA[cam],False).astype(np.uint8),EL(9)).astype(np.float32),2); k=1-(D(M_)-2)/np.maximum(D(B)-2,14); a=np.maximum(a,ss(.10,.86,k)*z)
    FJ=[p for i,p in enumerate(FIJO[cam]) if not(cam=="W" and i==2)]; pol=poli(FJ) if FJ else a*0
    if FIJO[cam]:   # postes con reflejo azul y piezas sin contraste: silueta a mano, con el borde afinado por la imagen
        F=interior(M_,cv2.erode((pol>.98).astype(np.uint8),EL(3)),3); q,w=proyecta(M_,B,F); ba=np.clip(cv2.dilate(pol,EL(5))-cv2.erode(pol,EL(5)),0,1); a=np.maximum(a,pol*(1-w*ba)+q*w*ba)
    if cam in MICROS: a=np.maximum(a,poli(MICROS[cam])); a=np.maximum(a,poli([[(790,651),(897,651),(897,668),(790,668)]]))
    if cam=="M": a=np.maximum(a,poli(MESA["M"]))
    if cam=="W": y=np.arange(H)[:,None].astype(np.float32); x=np.arange(W)[None].astype(np.float32); bo=ss(260,60,np.minimum(x,W-x)); a=np.maximum(a,ss(657,664,y)*(1-bo)+ss(560,740,y)*bo)
    np.save(f"render/m/{cam}_mfijo.npy",a.astype(np.float32)); y=np.arange(H)[:,None].astype(np.float32)
    met=poli(ZONA[cam],False).astype(np.float32) if ZONA[cam] else a*0   # metal con reflejo azul: el motor le quita el azul cuando la pared cambia de color
    if FIJO[cam]: met=np.maximum(met,poli(FIJO[cam][:2] if cam=="W" else FIJO[cam][:1])*(1-ss(548,572,y) if cam=="W" else 1))
    np.save(f"render/m/{cam}_metal.npy",G(cv2.dilate(met,EL(9)),1.5)); cv2.imwrite(f"render/m/{cam}_mfijo.png",(a*255).astype(np.uint8)); cv2.imwrite(f"render/m/{cam}_media.png",M_.astype(np.uint8)); return cam
PLANTA=G(poli([[(0,300),(150,300),(150,400),(110,470),(110,730),(0,730)]],False),3)
NUCA=.75*(1-ss(W*.13,W*.17,np.arange(W,dtype=np.float32)))[None]*(1-ss(H*.36,H*.42,np.arange(H,dtype=np.float32)))[:,None]   # luz azul en la nuca de Iván
BISAGRA={"M":[[(690,540),(800,560),(905,650),(890,770),(770,750),(690,650)]],"C":[[(540,600),(720,740),(830,860),(790,980),(650,900),(540,740)]]}   # entre la bisagra y el micro se ve pared
FIL={"C":890,"M":880,"W":700}   # filas del bruto que llegan a verse
_L={}
def lee(c,k,R):
    if (c,k) not in _L:
        y0,y1,x0,x1=R; I=cv2.imread(f"render/r/{c}/i/{k:04d}.jpg"); s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0)[y0:y1,x0:x1].astype(np.float32)/255; f=f"render/r/{c}/p/{k:04d}.png"; p=cv2.imread(f,0) if os.path.exists(f) else None
        if p is not None: s=np.maximum(s,ss(.45,.92,p[y0:y1,x0:x1].astype(np.float32)/255))
        z=I[y0:y1,x0:x1]; _L[(c,k)]=(I,s,z,G(cv2.cvtColor(z,cv2.COLOR_BGR2GRAY),1.2))
        for q in [q for q in _L if q[0]!=c or q[1]<k-7]: del _L[q]
    return _L[(c,k)]
norma=lambda e:np.sqrt(e[...,0]**2+e[...,1]**2+e[...,2]**2)
_dis=None
def trae(g0,g1):   # dónde estaba cada punto en el fotograma vecino (movimiento real), a media resolución
    global _dis
    if _dis is None: _dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST)
    h,w=g0.shape; q=lambda g:cv2.resize(g,(w//2,h//2),interpolation=cv2.INTER_AREA).astype(np.uint8); return cv2.resize(_dis.calc(q(g0),q(g1),None),(w,h))*2
def cache(n):
    c,a,b,cam=P[n]; m=np.zeros((H,W),np.uint8); ys=[]
    for k in range(a,b,max(1,(b-a)//8)):
        s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0); f=f"render/r/{c}/p/{k:04d}.png"; s=np.maximum(s,cv2.imread(f,0)) if os.path.exists(f) else s; m|=(s>90).astype(np.uint8)
        v=(s>127).copy(); v[:,:int(W*{"C":.36,"M":.36,"W":.66}[cam])]=False; v[:,int(W*(.90 if cam=="W" else 1)):]=False; q=np.where(v.sum(1)>25)[0]; ys.append(int(q[0]) if len(q) else 0)
    q=np.where(m[:FIL[cam]].any(0))[0]; x0,x1=max(0,q[0]-90)//4*4,min(W,(q[-1]+94)//4*4); q=np.where(m[:FIL[cam]].any(1))[0]; y0,y1=max(0,q[0]-70)//4*4,FIL[cam]//4*4; R=(y0,y1,x0,x1); cor=lambda z:z[y0:y1,x0:x1]
    B=cv2.imread(f"render/m/{cam}_pared.png").astype(np.float32); fijo=np.load(f"render/m/{cam}_mfijo.npy"); y=np.arange(H,dtype=np.float32)[:,None]; x=np.arange(W,dtype=np.float32)[None]; yc=float(np.median(ys)); al=ALTO[cam]+(24 if n=="I2" else 0)   # en «vale oro» la nuca baja un poco más
    hz=(1-ss(yc+al-34,yc+al,y))*ss(*((W*.62,W*.66) if cam=="W" else (W*.28,W*.33)),x); met=np.load(f"render/m/{cam}_metal.npy"); met=np.maximum(met,NUCA) if cam=="W" else met
    Z=[cor(G(poli(d[cam],False),3)) if cam in d else None for d in (QUITA,PONE,MANDA)]
    nu=ss(yc+al-60,yc+al-34,y)*(1-ss(yc+al+{"C":52,"M":36,"W":26}[cam],yc+al+{"C":80,"M":58,"W":42}[cam],y))*ss(*((W*.72,W*.75) if cam=="W" else (W*.52,W*.56)),x)
    sol=poli([p for i,p in enumerate(FIJO[cam]) if not(cam=="W" and i==2)]+MICROS.get(cam,[]),False) if (FIJO[cam] or cam in MICROS) else np.zeros((H,W),bool)
    if ZONA[cam]: sol=sol|(fijo>.5)
    an=G((cv2.dilate(sol.astype(np.uint8),EL(19))>0)&~(cv2.erode(sol.astype(np.uint8),EL(3))>0),1.5); an[int(H*.80):]=0
    h=dict(cam=cam,R=R,nu=cor(nu),B=cor(B),B2=G(cor(B),2),fijo=fijo,fj=cor(fijo),GB=grado(B/255),hz=cor(hz),met=met,Z=Z,bi=cor(G(poli(BISAGRA[cam],False),3)) if cam in BISAGRA else None,pl=cor(PLANTA) if cam=="W" else None,N={},gx=np.arange(x1-x0,dtype=np.float32)[None].repeat(y1-y0,0),gy=np.arange(y1-y0,dtype=np.float32)[:,None].repeat(x1-x0,1),an=cor(an),si=cor(G(poli([[(1848,600),(1920,600),(1920,1080),(1848,1080)]],False),4)) if cam=="W" else None)
    if cam=="W": h["pf"]=np.mean([crudo(c,k,h)[0] for k in range(a,b,max(1,(b-a)//9))],axis=0); h["pf"]=G(ss(.30,.75,h["pf"]),1.2); _L.clear()
    return h
def crudo(c,k,h):
    """alfa de un fotograma, sin promediar en el tiempo (solo en el recuadro donde hay persona)"""
    cam=h["cam"]; B=h["B"]; _,s,I,_g=lee(c,k,h["R"]); C=I.astype(np.float32); Cs=cv2.bilateralFilter(C,5,9,2); g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; v=(s>.5).astype(np.uint8)
    # --- cuerpo: banda estrecha
    den=cv2.erode(v,EL(9)); fue=cv2.dilate(v,EL(11)); F=interior(C,den,7); q,w=proyecta(Cs,B,F); vis=ss(.12,.90,np.clip(guiado(g,s,4,2e-4),0,1)); cu=np.where(den>0,1,np.where(fue>0,q*w+vis*(1-w),0)).astype(np.float32)
    # --- cabeza: clave de color en banda ancha
    e={"C":25,"M":17,"W":7}[cam]; an={"C":121,"M":81,"W":61}[cam]; dh=cv2.erode(v,np.ones((e,e),np.uint8)); fh=cv2.resize(cv2.GaussianBlur(cv2.dilate(cv2.resize(v,(v.shape[1]//4,v.shape[0]//4),interpolation=cv2.INTER_AREA),EL(an//4|1)).astype(np.float32),(0,0),1.6),(v.shape[1],v.shape[0])); DC,DB=D(Cs),np.maximum(D(B),18); FD=np.minimum(interior(np.minimum(D(C),6),dh,9),0)*.55
    rg=lambda x:(x[...,1]+x[...,2])*.5; df=Cs-B; nd=norma(df); k_=1-(DC-FD)/np.maximum(DB-FD,16); k_=np.maximum(k_,1-(Cs[...,0]-.66*rg(Cs))/np.maximum(B[...,0]-.66*rg(B),16)); mx=np.maximum(np.maximum(np.abs(df[...,0]),np.abs(df[...,1])),np.abs(df[...,2])); k_=np.maximum(k_,ss(16,70,mx)*.55)
    igual=(1-ss(9,24,nd))*ss(.45,.7,DC/DB)   # pared vista entre el pelo
    if cam=="W": igual=igual*0   # ahí el pelo lleva luz azul: dentro de la silueta no se abren huecos
    k_=np.clip(guiado(g,k_.astype(np.float32),2,4e-5),0,1); ca=np.clip((k_-.075)/.725,0,1)*np.clip(fh*1.4-.2,0,1); ca=np.where(dh>0,np.maximum(ca,1-igual),ca).astype(np.float32)
    # --- donde Vision duda manda la diferencia con la pared (solo zonas grandes y lisas, nunca pliegues)
    zz=h["Z"]
    if any(z is not None for z in zz):
        d=norma(G(C,2)-h["B2"]); wl=(d<9).astype(np.uint8); op=cv2.morphologyEx(wl,cv2.MORPH_OPEN,np.ones((31,31),np.uint8)); lisa=G(cv2.morphologyEx(cv2.dilate(op,np.ones((13,13),np.uint8))&wl,cv2.MORPH_OPEN,EL(13)),2)
        if zz[0] is not None: cu=cu*(1-zz[0]*lisa)
        if zz[1] is not None: cu=np.maximum(cu,zz[1]*ss(16,34,d))
        if zz[2] is not None: cu=cu*(1-zz[2])+np.maximum(cu,ss(7,17,d))*(1-lisa)*zz[2]
    cu=cu*(1-h["an"]*(1-ss(9,20,nd)))   # alrededor de lo que no se mueve, lo que es igual que la pared es pared
    if h["si"] is not None: cu=cu*(1-h["si"])
    if h.get("pf") is not None: cu=cu*(1-h["pl"])+h["pf"]*h["pl"]   # hombro y planta: un solo mate para todo el plano
    if h["bi"] is not None: cu=cu*(1-h["bi"]*(1-ss(8,19,nd))*ss(.6,.8,DC/DB))
    return np.clip(np.maximum(ca*h["hz"]+cu*(1-h["hz"]),h["fj"]),0,1),np.clip(fh*1.2,0,1)
def fotograma(n,k,h):
    c,a,b,cam=P[n]; k=min(max(k,a),b-1); N=h["N"]
    def al_(j):
        if j not in N: N[j]=crudo(c,j,h)
        return N[j]
    A0,fh=al_(k); g0=lee(c,k,h["R"])[3]
    # --- promedio siguiendo el movimiento: solo pesa el vecino que de verdad coincide; en manos rápidas manda el fotograma
    p0=1.3 if cam=="W" else 2.2; S=A0*p0; T=np.full_like(A0,p0)
    for d in ((-3,-2,-1,1,2,3) if cam=="W" else (-2,-1,1,2)):
        j=k+d
        if j<a or j>=b: continue
        A1=al_(j)[0]; g1=lee(c,j,h["R"])[3]; f=trae(g0,g1); mx,my=h["gx"]+f[...,0],h["gy"]+f[...,1]; A1=cv2.remap(A1,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); g1=cv2.remap(g1,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        v_=np.hypot(f[...,0],f[...,1]); w=(1-ss(3,11,np.abs(g1-g0)))*np.maximum(1-ss(1.5,4,v_),1-ss(.10,.32,np.abs(A1-A0)))*(1-ss(4,11,v_))*(1.,1.,.75,.5)[abs(d)]; S+=A1*w; T+=w
    for q in [q for q in N if q<k-3]: del N[q]
    y0,y1,x0,x1=h["R"]; al=h["fijo"].copy(); al[y0:y1,x0:x1]=np.maximum(S/T,h["fj"]); al=np.where(al<.02,0,np.where(al>.985,1,al)).astype(np.float32)
    m_,l_,st,_=cv2.connectedComponentsWithStats((al[y0:y1,x0:x1]>.10).astype(np.uint8),connectivity=8); sue=st[:,4]<30; sue[0]=False   # motas sueltas que titilarían
    if sue.any(): z=al[y0:y1,x0:x1]; z[cv2.dilate(sue[l_].astype(np.uint8),EL(5))>0]*=0
    C=lee(c,k,h["R"])[0].astype(np.float32); C=C+(C-G(C,1.1))*.55*ss(.7,1,al)[...,None]
    Q=np.zeros((H,W,3),np.float32); m=al>0; A=al[m][:,None]; Q[m]=np.clip(grado(C[m]/255)-(1-A)*h["GB"][m],0,1); hz=h["met"].copy(); z=C[y0:y1,x0:x1]; ra=G(ss(1.9,2.5,z[...,0]/np.maximum(np.maximum(z[...,1],z[...,2]),6)),1.5)*h["nu"]   # nuca: mechones con luz azul que caen sobre el cuello
    hz[y0:y1,x0:x1]=np.maximum(np.maximum(hz[y0:y1,x0:x1],h["hz"]*fh),ra); return Q,al,hz
J4=[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]
def trozo(t):
    n,k0,k1=t; cv2.setNumThreads(1); h=cache(n); a=P[n][1]
    for k in range(k0,k1):
        Q,al,hz=fotograma(n,k,h); cv2.imwrite(f"render/capas/{n}/f_{k-a:04d}.jpg",(Q*255+.5).astype(np.uint8),J4); cv2.imwrite(f"render/capas/{n}/a_{k-a:04d}.jpg",np.dstack([hz*0,hz*255,al*255]).astype(np.uint8),J4)
    return n
if __name__=="__main__":
    os.makedirs("render/m",exist_ok=True)
    if sys.argv[1]=="fijos":
        with ProcessPoolExecutor(3) as ex: print(*ex.map(fijos,"CMW"))
    elif sys.argv[1]=="prueba":
        for q in sys.argv[2:]:
            n,k=q.split(":"); Q,al,hz=fotograma(n,int(k)+P[n][1],cache(n)); np.save(f"render/m/t_{n}_{k}.npy",np.concatenate([Q,al[...,None],hz[...,None]],-1)); print(q,"ok",flush=True)
    else:
        L=[n for n in P if len(sys.argv)<3 or n in sys.argv[2:]]
        for n in L: os.makedirs(f"render/capas/{n}",exist_ok=True); cv2.imwrite(f"render/capas/{n}/pared.jpg",cv2.imread(f"render/m/{P[n][3]}_pared.png"),[1,97])
        T=[(n,z,min(z+18,P[n][2])) for n in L for z in range(P[n][1],P[n][2],18)]
        with ProcessPoolExecutor(6) as ex: print(len(list(ex.map(trozo,T))),"trozos")
