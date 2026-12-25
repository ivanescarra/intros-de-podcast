"""Capas. capas.py pared → render/m/<cámara>_{pared.png,fijo.npy}: sala vacía (mediana de todos los tramos donde se ve pared, lo demás rellenado) y máscara única de lo que no se mueve (brazos, postes, botella, mesa).
capas.py todo [ids] → render/capas/<id>/: pared.jpg, f_####.jpg (color del primer término, extendido hacia fuera) y a_####.jpg (alfa)."""
import cv2,sys,os,numpy as np,warnings
from concurrent.futures import ProcessPoolExecutor
from planos import *
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)).astype(np.float32); G=lambda x,s:cv2.GaussianBlur(x.astype(np.float32),(0,0),s)
def poli(L,suave=True):   # polígonos en px de 1920, con borde suavizado
    m=np.zeros((H*4,W*4),np.uint8) if suave else np.zeros((H,W),np.uint8); k=4 if suave else 1
    for p in L: cv2.fillPoly(m,[(np.array(p,np.float32)*k).astype(np.int32)],255)
    m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; return G(m,.7) if suave else m>0
# zona donde vive el brazo del micro (ahí manda la media de los recortes) y piezas que Vision no ve
ZONA={"C":[[(0,120),(70,130),(330,560),(745,880),(700,960),(430,850),(0,330)]],"M":[[(340,150),(470,150),(772,560),(772,640),(690,640),(620,600),(340,300)]],"W":[]}
FIJO={"C":[[(0,150),(40,152),(66,188),(62,220),(36,240),(30,256),(28,300),(14,350),(0,362)]],"M":[[(357,212),(364,192),(382,182),(404,181),(420,188),(414,226),(404,252),(400,264),(383,330),(345,470),(300,640),(288,702),(298,712),(299,742),(286,752),(283,850),(290,862),(288,887),(218,887),(218,858),(228,850),(229,757),(219,742),(219,715),(228,703),(240,703),(262,610),(300,480),(345,320),(365,250),(358,232)],[(283,802),(292,793),(340,789),(386,793),(394,802),(384,905),(300,905)]],
"W":[[(607,226),(612,219),(628,219),(630,214),(636,214),(637,220),(655,222),(655,250),(650,252),(654,340),(659,500),(661,550),(670,553),(669,574),(661,577),(662,640),(628,640),(627,576),(624,573),(624,552),(626,549),(621,400),(620,372),(604,452),(604,480),(596,484),(578,484),(572,496),(576,522),(568,533),(560,520),(552,508),(546,502),(549,494),(538,489),(541,475),(556,440),(566,412),(574,396),(600,270)],
[(1241,230),(1245,222),(1262,222),(1264,218),(1271,218),(1273,222),(1284,223),(1286,240),(1300,300),(1322,376),(1336,404),(1349,452),(1351,474),(1344,476),(1352,490),(1340,510),(1330,498),(1318,495),(1312,476),(1304,466),(1294,468),(1291,430),(1286,424),(1267,345),(1262,400),(1254,550),(1255,574),(1247,578),(1245,625),(1218,628),(1219,576),(1216,572),(1217,552),(1220,548),(1230,400),(1241,262)],
[(0,370),(96,372),(88,440),(66,560),(52,700),(0,720)],[(720,505),(744,505),(745,519),(757,540),(758,575),(752,600),(758,625),(757,652),(708,652),(708,620),(713,600),(708,575),(708,540),(719,520)]]}
MESA={"M":[[(0,885),(360,888),(1920,1064),(1920,1080),(0,1080)]]}
NOPARED={"C":[],"M":[[(1590,0),(1920,0),(1920,620),(1590,600)],[(0,868),(210,868),(500,842),(1920,1036),(1920,1080),(0,1080)],[(195,740),(300,690),(300,900),(190,900)],[(280,770),(410,770),(410,1000),(280,1000)],[(1400,780),(1600,780),(1600,1080),(1400,1080)]],"W":[[(0,655),(1920,655),(1920,1080),(0,1080)],[(690,495),(775,495),(775,660),(690,660)],[(1100,575),(1260,575),(1260,660),(1100,660)]]}
# hueco entre el brazo del micro y su cable: ahí se ve pared, así que debe ser transparente
HUECO={"C":[[(330,430),(400,470),(560,640),(730,870),(690,900),(470,760),(320,540)]],"M":[[(520,380),(600,390),(730,560),(700,590),(620,560),(520,420)]]}
# zonas donde Vision duda: decide la diferencia con la pared limpia. quita = lo que es igual que la pared es pared; pone = lo que es distinto es primer término
QUITA={"W":[[(290,345),(470,345),(560,420),(800,470),(800,652),(470,652),(290,560)]]}; PONE={"W":[[(1130,575),(1265,575),(1265,662),(1130,662)]]}; MANDA={"M":[[(0,430),(120,430),(120,890),(0,890)]]}
def rellena(img,ok,esc=(4,8,16,32,64,128,256)):
    h,w=ok.shape; out=None
    for s in reversed(esc):
        a_,b_=max(4,w//s),max(3,h//s); k=ok.astype(np.float32); a=cv2.resize(k,(a_,b_),interpolation=cv2.INTER_AREA); c=cv2.resize(img*k[...,None],(a_,b_),interpolation=cv2.INTER_AREA)
        if out is None:
            A=a.copy(); C=c.copy()
            for _ in range(40): A=cv2.GaussianBlur(A,(0,0),1.2)+a*4; C=cv2.GaussianBlur(C,(0,0),1.2)+c*4; m=A.max(); A/=m; C/=m
            out=C/np.maximum(A,1e-6)[...,None]
        else:
            up=cv2.resize(out,(a_,b_),interpolation=cv2.INTER_CUBIC); v=c/np.maximum(a,1e-3)[...,None]; g=np.clip(a*1.5-.4,0,1)[...,None]; cur=up*(1-g)+v*g
            for _ in range(60 if s>=16 else 30): cur=cv2.GaussianBlur(cur,(0,0),1.0)*(1-g)+v*g
            out=cur
    return cv2.resize(out,(w,h),interpolation=cv2.INTER_CUBIC)
IM=lambda c,k:cv2.imread(f"render/r/{c}/i/{k:04d}.jpg")
def MA(c,k):
    s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0); p=cv2.imread(f"render/r/{c}/p/{k:04d}.png",0); return s if p is None else np.maximum(s,p)
def pared(cam):
    L=[(c,k) for c,a,b,q in P.values() if q==cam for k in range(a+1,b,max(2,(b-a)//7))]; F=np.stack([IM(*x) for x in L]); Q=np.stack([cv2.dilate((MA(*x)>10).astype(np.uint8),EL(19))>0 for x in L]); S=np.mean([cv2.imread(f"render/r/{c}/s/{k:04d}.png",0).astype(np.float32)/255 for c,k in L],axis=0)
    fj=poli(FIJO[cam]) if FIJO[cam] else np.zeros((H,W),np.float32); no=cv2.dilate((fj>.02).astype(np.uint8),EL(13))>0
    if ZONA[cam]: fj=np.maximum(fj,ss(.40,.72,S)*poli(ZONA[cam],False))
    if cam in NOPARED and NOPARED[cam]: no|=poli(NOPARED[cam],False)
    med=np.zeros((H,W,3),np.float32); vis=np.zeros((H,W),np.float32)
    for y in range(0,H,60):
        X=F[:,y:y+60].astype(np.float32); X[Q[:,y:y+60]]=np.nan
        with warnings.catch_warnings(): warnings.simplefilter("ignore"); med[y:y+60]=np.nan_to_num(np.nanmedian(X,axis=0)); vis[y:y+60]=(~Q[:,y:y+60]).mean(0)
    if cam=="W": no|=poli([[(0,560),(250,560),(250,1080),(0,1080)],[(1700,560),(1920,560),(1920,1080),(1700,1080)]],False)&False
    ok=cv2.erode(((vis>.10)&~no).astype(np.uint8),EL(7))>0; fill=rellena(med,ok); s=np.clip(G(cv2.erode(ok.astype(np.uint8),EL(7)),4)*2-1,0,1)[...,None]; w=med*s+fill*(1-s)
    y=np.arange(H)[:,None].astype(np.float32); x=np.arange(W)[None].astype(np.float32)
    if cam=="M": fj=np.maximum(fj,poli(MESA["M"]))
    if cam=="W": bo=ss(260,60,np.minimum(x,W-x)); fj=np.maximum(fj,ss(657,664,y)*(1-bo)+ss(560,740,y)*bo)
    r=np.random.default_rng(5).normal(0,.8,(H,W,1)); cv2.imwrite(f"render/m/{cam}_pared.png",np.clip(w+r,0,255).astype(np.uint8)); np.save(f"render/m/{cam}_fijo.npy",fj.astype(np.float16)); cv2.imwrite(f"render/m/{cam}_fijo.jpg",(fj*255).astype(np.uint8)); cv2.imwrite(f"render/m/{cam}_ok.jpg",(ok*255).astype(np.uint8))
    d=[]
    for n,(c,a,b,q) in P.items():   # ¿cambia la luz de un tramo a otro?
        if q==cam: k=(a+b)//2; m=ok&~(cv2.dilate((MA(c,k)>10).astype(np.uint8),EL(19))>0); d.append(n+" "+" ".join(f"{v:+.1f}" for v in (IM(c,k)[m].astype(np.float32)-w[m]).mean(0)))
    return cam,len(L),round(float(ok.mean()),2),d
def guiado(I,p,r,eps):
    b=lambda x:cv2.boxFilter(x,-1,(2*r+1,2*r+1)); mI,mp=b(I),b(p); a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+eps); return b(a)*I+b(mp-a*mI)
def bruta(c,k,cam):
    I=IM(c,k); s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0).astype(np.float32)/255; p=cv2.imread(f"render/r/{c}/p/{k:04d}.png",0)
    if p is not None: s=np.maximum(s,ss(.45,.92,p.astype(np.float32)/255))
    g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; q=np.clip(guiado(g,s,4,2e-4),0,1); return I,np.clip(ss(.16,.88,q),0,1),g
def trozo(t):
    n,k0,k1=t; c,a,b,cam=P[n]; fijo=np.load(f"render/m/{cam}_fijo.npy").astype(np.float32); C={}; zh=G(poli(HUECO[cam],False),2) if cam in HUECO else 0; Z=[G(poli(d[cam],False),3) if cam in d else None for d in (QUITA,PONE,MANDA)]; PA=cv2.imread(f"render/m/{cam}_pared.png").astype(np.float32)
    def q(k): k=min(max(k,a),b-1); C.setdefault(k,None); C[k]=C[k] or bruta(c,k,cam); return C[k]
    for k in range(k0,k1):
        (_,am,gm),(I,ao,g),(_,ap,gp)=q(k-1),q(k),q(k+1); m1=ss(.012,.045,G(np.abs(g-gm),1.6)); m2=ss(.012,.045,G(np.abs(g-gp),1.6)); al=(ao*2+am*(1-m1)+ap*(1-m2))/(4-m1-m2); al=np.maximum(al,fijo)
        h=(al<.5).astype(np.uint8); m,l,st,_=cv2.connectedComponentsWithStats(h,connectivity=4)
        for i in range(1,m):
            if st[i,4]<500: x,y,w_,h_=st[i,:4]; s=(slice(max(0,y-3),y+h_+3),slice(max(0,x-3),x+w_+3)); al[s]=np.maximum(al[s],G(cv2.dilate((l[s]==i).astype(np.uint8),EL(5)),1.2))
        m,l,st,_=cv2.connectedComponentsWithStats((al>.5).astype(np.uint8),connectivity=4)   # motas sueltas fuera
        for i in range(1,m):
            if st[i,4]<350: x,y,w_,h_=st[i,:4]; s=(slice(max(0,y-4),y+h_+4),slice(max(0,x-4),x+w_+4)); al[s]*=1-np.clip(G(cv2.dilate((l[s]==i).astype(np.uint8),EL(9)),1.5)*1.3,0,1)
        if any(z is not None for z in Z):
            d=np.sqrt(((cv2.GaussianBlur(I,(0,0),2.0).astype(np.float32)-cv2.GaussianBlur(PA,(0,0),2.0))**2).sum(2))
            wl=(d<9).astype(np.uint8); op=cv2.morphologyEx(wl,cv2.MORPH_OPEN,EL(35)); lisa=G(cv2.dilate(op,EL(15))&wl,1.6)   # solo zonas grandes y lisas de pared, no pliegues
            if Z[0] is not None: al=al*(1-Z[0]*lisa)
            if Z[1] is not None: al=np.maximum(al,Z[1]*ss(16,34,d))
            if Z[2] is not None: al=al*(1-Z[2])+np.maximum(al,ss(7,17,d))*(1-lisa)*Z[2]
            al=np.maximum(al,fijo)
        if cam in HUECO: f=cv2.GaussianBlur(I,(0,0),1).astype(np.float32); mx=np.maximum(np.maximum(f[...,1],f[...,2]),8); al=al*(1-ss(1.55,2.1,f[...,0]/mx)*ss(40,66,f[...,0])*zh)
        al=np.clip(al,0,1); J=I.astype(np.float32); A=al[...,None]; F=J
        for r in (61,11):
            bA=cv2.blur(al,(r,r))[...,None]+1e-4; Fh=cv2.blur(F*A,(r,r))/bA; Bh=cv2.blur(J*(1-A),(r,r))/(1-bA+1.1e-4+1e-3); F=np.clip(Fh+A*(J-A*Fh-(1-A)*Bh),0,255)
        F=np.where(A>.985,J,F); cv2.imwrite(f"render/capas/{n}/f_{k-a:04d}.jpg",F.astype(np.uint8),[1,93]); cv2.imwrite(f"render/capas/{n}/a_{k-a:04d}.jpg",(al*255).astype(np.uint8),[1,92])
        for z in [z for z in C if z<k-1]: del C[z]
    return n
if __name__=="__main__":
    cv2.setNumThreads(1); os.makedirs("render/m",exist_ok=True)
    if sys.argv[1]=="pared":
        with ProcessPoolExecutor(3) as ex:
            for r in ex.map(pared,"CMW"): print(*r)
    else:
        L=[n for n in P if len(sys.argv)<3 or n in sys.argv[2:]]
        for n in L: os.makedirs(f"render/capas/{n}",exist_ok=True); cv2.imwrite(f"render/capas/{n}/pared.jpg",cv2.imread(f"render/m/{P[n][3]}_pared.png"),[1,97])
        with ProcessPoolExecutor(8) as ex: T=[(n,z,min(z+14,P[n][2])) for n in L for z in range(P[n][1],P[n][2],14)]; print(len(list(ex.map(trozo,T))),"trozos")
