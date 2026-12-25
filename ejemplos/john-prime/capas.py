"""Capas de cada plano → render/capas/<id>/: pared.jpg (sala vacía), f_####.jpg (color del primer término SIN multiplicar, extendido hacia fuera) y a_####.jpg (alfa).
Contra el temblor: 1) lo que no se mueve (micros, portátil, vasos, mesa) lleva UNA máscara fija por plano; 2) la persona, recorte de Apple Vision afinado con la imagen y suavizado en el tiempo solo donde no hay movimiento; 3) el color del borde se calcula hacia dentro (sin halo azul de la pared).
Uso: capas.py pared|todo [ids]"""
import cv2,sys,os,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
from planos import *
from placas import poly,rellena,EL
import micros
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)).astype(np.float32); G=lambda x,s:cv2.GaussianBlur(x.astype(np.float32),(0,0),s)
BRAZO={"C":[[(0,.27),(.06,.35),(.09,.45),(.18,.46),(.235,.58),(.35,.90),(.35,1),(.25,1),(.13,.82),(0,.46)]],
"M":[[(.075,.13),(.13,.13),(.24,.32),(.30,.36),(.39,.62),(.35,.68),(.27,.56),(.08,.23)],[(.08,.18),(.13,.18),(.035,.84),(0,.84),(0,.52)]],
"W":[[(.40,.43),(.54,.43),(.54,.66),(.40,.66)]]}   # en el general, solo el portátil: micros y vasos van dibujados en micros.py
VASO={"H":[(645,703),(1110,1179)],"K":[(629,689),(1062,1128)],"M2":[(623,684),(1079,1144)],"M3":[(623,684),(1079,1144)]}   # bordes del vaso en y=612
PIE=[(213,240),(121,480),(39,730),(41,800),(33,818),(31,930),(0,930),(0,600),(150,240)]   # pie de micro de la izquierda en el plano medio (lleva reflejo azul propio)
def vasos(n):
    z=np.zeros((H,W),np.uint8)
    for a,b in VASO[n]: cv2.fillPoly(z,[np.array([(a-3,596),(b+3,596),(b+2,612),(b-7,680),(a+7,680),(a-2,612)],np.int32)],255)
    return z>0
TAPA={"H":[(828,500),(1010,490),(955,690),(785,690),(792,640)],"K":[(838,500),(1000,490),(944,690),(772,690),(786,640)],"M2":[(826,513),(970,496),(896,694),(760,694),(766,660)],"M3":[(826,513),(970,496),(896,694),(760,694),(766,660)]}   # tapa del portátil
MESA={"H":660,"K":660,"M2":665,"M3":665}
def azul(I): f=I.astype(np.float32); m=f.max(2); return ss(.50,.68,(m-np.minimum(f[...,1],f[...,2]))/(m+1))*ss(48,78,f[...,0])*(f[...,0]>=m)
def pared(n):
    c,a,b,cam=P[n]; med=cv2.imread(f"render/m/{n}_med.png").astype(np.float32); vis=np.load(f"render/m/{n}_vis.npy"); ok=cv2.erode((vis>.18).astype(np.uint8),EL(9))>0; br=np.zeros((H,W),bool)
    for q in BRAZO[cam]: br|=poly(*q)
    if cam=="W": mic=micros.mascara(n); mb=cv2.dilate((mic>.02).astype(np.uint8),EL(9))>0; vb=cv2.dilate(vasos(n).astype(np.uint8),EL(9))>0; br|=mb|vb
    ok&=~br
    if cam=="M": mesa=poly((0,.835),(1,.965),(1,1),(0,1)); ok&=~mesa&~poly((.735,.05),(.965,.05),(.965,.60),(.735,.60)); ok&=~poly((0,.70),(.09,.70),(.09,1),(0,1))
    if cam=="W": mesa=poly((0,.60),(1,.60),(1,1),(0,1)); ok&=~mesa
    K=range(a,b,max(1,(b-a)//12)); crudo=np.median(np.stack([cv2.imread(f"render/r/{c}/i/{k:04d}.jpg") for k in K]),axis=0).astype(np.float32); med=np.where(br[...,None],crudo,med); vis=np.where(br,1,vis)
    if cam=="W":
        gr=cv2.cvtColor(np.clip(crudo,0,255).astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32); tex=G(np.abs(gr-G(gr,3)),1.6); gen=G(np.load(f"render/m/{n}_vis.npy"),2)>.9
        for _ in range(14):
            f=rellena(crudo,ok); d=G(np.sqrt(((crudo-f)**2).sum(2)),1.0); y=(np.arange(H)/H)[:,None]; c_=br&gen&(d<8.5)&(tex<1.5)&(y<.60)&(cv2.dilate(ok.astype(np.uint8),EL(45))>0); c_=cv2.morphologyEx(c_.astype(np.uint8),cv2.MORPH_OPEN,EL(7))>0
            if (c_&~ok).sum()<300: break
            ok=ok|c_
    fill=rellena(med,ok); s=np.clip(G(cv2.erode(ok.astype(np.uint8),EL(7)),4)*2-1,0,1)[...,None]; w=med*s+fill*(1-s)
    d=np.sqrt(((med-w)**2).sum(2)); d=G(d,.8); vi=(vis>.18); fijo=np.zeros((H,W),np.float32)
    if cam in"CM":
        q=ss(10,30,d)*G(br,2)*vi; k=cv2.morphologyEx((q>.4).astype(np.uint8),cv2.MORPH_CLOSE,EL(9)); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,EL(5)); fijo=np.maximum(q*(cv2.dilate(k,EL(5))>0),G(cv2.erode(k,EL(3)),1.0))
        pie=np.zeros((H,W),np.uint8); cam=="M" and cv2.fillPoly(pie,[np.array(PIE,np.int32)],1); az=azul(crudo)*(1-G(pie,.8)); fijo*=1-G(az,.6); x=(np.arange(W)/W)[None]
        if cam=="M": fijo=np.where((x<.115)&(pie==0)&((np.arange(H)/H)[:,None]>.30),0,fijo)
        m,l,st,_=cv2.connectedComponentsWithStats((fijo>.4).astype(np.uint8)); bien=np.isin(l,[i for i in range(1,m) if st[i,4]>6000]).astype(np.uint8); fijo*=G(cv2.dilate(bien,EL(5)),1)
    if cam=="M":
        y=np.arange(H)[:,None].astype(np.float32); xp=np.arange(W)[None]; linea=ss(-1.5,1.5,y-(923+xp*.0858)); fijo=np.maximum(fijo,linea)   # la mesa es una recta: nada de sombra azul pegada por encima
        cr=crudo; blanco=ss(70,115,np.minimum(cr[...,1],cr[...,2]))*((xp<300)&(y>805)); fijo=np.maximum(fijo,blanco*(vi>0))   # vaso
    if cam=="W":
        q=ss(7,17,d)*G(br,2)*vi; k=cv2.morphologyEx((q>.5).astype(np.uint8),cv2.MORPH_OPEN,EL(3)); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,EL(13)); m,l,st,_=cv2.connectedComponentsWithStats(k); k=np.isin(l,[i for i in range(1,m) if st[i,4]>900]).astype(np.uint8); fijo=np.maximum(np.maximum(q*(cv2.dilate(k,EL(3))>0),G(cv2.erode(k,EL(3)),.9))*(~mb&~vb),mic)
        t_=np.zeros((H,W),np.uint8); cv2.fillPoly(t_,[np.array(TAPA[n],np.int32)],1); fijo*=np.maximum(G(t_,.8),mic); ym=MESA[n]; t_=np.zeros((H,W),np.uint8); cv2.fillPoly(t_,[np.array([(560,ym),(1290,ym),(1350,698),(500,698)],np.int32)],1); fijo=np.maximum(fijo,G(t_,.8))
        y=(np.arange(H)/H)[:,None]; x=(np.arange(W)/W)[None]; borde=ss(.12,.02,np.minimum(x,1-x)); fijo=np.maximum(fijo,np.maximum(ss(.632,.645,y)*(1-borde),ss(.50,.70,y)*borde)); fijo=np.maximum(fijo,ss(14,40,d)*ss(.595,.61,y))
    os.makedirs(f"render/capas/{n}",exist_ok=True); g=np.random.default_rng(5).normal(0,.8,(H,W,1)); cv2.imwrite(f"render/capas/{n}/pared.jpg",np.clip(w+g,0,255).astype(np.uint8),[1,97]); np.save(f"render/m/{n}_fijo.npy",fijo.astype(np.float16)); cv2.imwrite(f"render/m/{n}_fijo.jpg",(fijo*255).astype(np.uint8)); return n
def guiado(I,p,r,eps):
    b=lambda x:cv2.boxFilter(x,-1,(2*r+1,2*r+1)); mI,mp=b(I),b(p); a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+eps); return b(a)*I+b(mp-a*mI)
def bruta(c,k,cam,n):
    mez=des=pz=None
    I=cv2.imread(f"render/r/{c}/i/{k:04d}.jpg"); s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0).astype(np.float32)/255
    if c=="c04_0" and k>=54:
        f=I.astype(np.float32); az=ss(70,120,f[...,0]-f[...,2])*ss(80,120,f[...,0]); z=np.zeros((H,W),np.float32); z[int(.20*H):int(.62*H),int(.555*W):int(.86*W)]=1; z[:int(.42*H),:int(.60*W)]=0; s=s*(1-G(az,.8)*G(z,3))
    if n=="J":   # solo aquí la mano pasa rápida sobre la pared y lejos del cuerpo: el morado de la mezcla se cuenta como pared, no como piel (sobre el chaleco dejaría halo)
        f=I.astype(np.float32); wl=pw(n); B,Gc,R=f[...,0],f[...,1],f[...,2]; yy=np.arange(H)[:,None]; xx=np.arange(W)[None]; fuera=(yy>915+xx*.0858)|((yy>.76*H)&(xx<.17*W))|(xx>.31*W)
        limpia_=(R>105)&(R-B>26)&(R-Gc>14)&~fuera; piel=cv2.morphologyEx(limpia_.astype(np.uint8),cv2.MORPH_OPEN,EL(9)); zona=G(cv2.dilate(piel,EL(71)),6)*(~fuera)
        den=np.maximum(wl[...,0]-.9*wl[...,2],30); be=np.clip((B-.9*R)/den,0,1); cam_=ss(60,90,np.minimum(R,Gc))*ss(-15,-5,Gc-R); mez=be*zona*(1-cam_); pz=ss(.04,.16,mez)
        # color de piel limpia de alrededor, extendido hasta el borde movido (en vez del morado de la mezcla)
        c0=(cv2.erode(piel,EL(5))>0)&(be<.03); c0=c0.astype(np.float32); des=np.zeros_like(f); pe=np.full((H,W),1e-4,np.float32)
        for sg,wg in((7,1.),(18,.05),(40,.002)): pe+=G(c0,sg)*wg; des+=G(f*c0[...,None],sg)*wg
        des/=pe[...,None]; des*=np.clip((G(f.max(2),3)/(G(des.max(2),3)+1))[...,None],.75,1.05)
    if cam=="W":
        z=micz(n); pd=cv2.dilate(cv2.imread(f"render/r/{c}/p/{k:04d}.png",0),EL(13)).astype(np.float32)/255; s=s*(1-z*(1-ss(.10,.40,pd))); dw=np.sqrt(((I.astype(np.float32)-pw(n))**2).sum(2)); s=s*(1-z*(1-ss(11,26,G(dw,1.2)))); s=np.maximum(s,vz(n)*ss(95,130,I.max(2).astype(np.float32)))
    if cam=="W": s=np.maximum(s,ss(.45,.92,cv2.imread(f"render/r/{c}/p/{k:04d}.png",0).astype(np.float32)/255))
    g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY).astype(np.float32)/255; q=np.clip(guiado(g,s,4,2e-4),0,1); a_=np.clip(ss(.16,.88,q),0,1); a_=a_ if mez is None else np.minimum(a_,1-ss(.03,.97,mez)); return I,a_,g,des,pz
_P={}
def pw(n):
    if n not in _P: _P[n]=cv2.imread(f"render/capas/{n}/pared.jpg").astype(np.float32)
    return _P[n]
def micz(n):
    q=("z",n)
    if q not in _P: _P[q]=G(cv2.dilate((micros.mascara(n)>.02).astype(np.uint8),EL(75)),4)
    return _P[q]
def vz(n):
    q=("v",n)
    if q not in _P: _P[q]=G(vasos(n),.8)
    return _P[q]
def bz(cam):
    q=("b",cam)
    if q not in _P:
        z=np.zeros((H,W),bool)
        for p in BRAZO[cam]: z|=poly(*p)
        pie=np.zeros((H,W),np.uint8); cam=="M" and cv2.fillPoly(pie,[np.array(PIE,np.int32)],1); _P[q]=G(z,2)*(1-G(pie,.8))
    return _P[q]
def trozo(t):
    n,k0,k1=t; c,a,b,cam=P[n]; fijo=np.load(f"render/m/{n}_fijo.npy").astype(np.float32); C={}
    def q(k): k=min(max(k,a),b-1); C.setdefault(k,None); C[k]=C[k] or bruta(c,k,cam,n); return C[k]
    for k in range(k0,k1):
        (_,am,gm,_,_),(I,ao,g,des,pz),(_,ap,gp,_,_)=q(k-1),q(k),q(k+1); m1=ss(.012,.045,G(np.abs(g-gm),1.6)); m2=ss(.012,.045,G(np.abs(g-gp),1.6)); al=(ao*2+am*(1-m1)+ap*(1-m2))/(4-m1-m2); al=np.maximum(al,fijo)
        # agujeros pequeños dentro del cuerpo (junto a los micros nunca se rellenan: parpadearía)
        h=(al<.5).astype(np.uint8); m,l,st,_=cv2.connectedComponentsWithStats(h,connectivity=4)
        lim=40 if c=="c04_0" else 25 if cam=="W" else 500; azu=azul(I)
        for i in range(1,m):
            if st[i,4]<lim and azu[l==i].mean()<.35 and not(cam=="W" and micz(n)[l==i].mean()>.5): x,y,w_,h_=st[i,:4]; s=(slice(max(0,y-3),y+h_+3),slice(max(0,x-3),x+w_+3)); al[s]=np.maximum(al[s],G(cv2.dilate((l[s]==i).astype(np.uint8),EL(5)),1.2))
        if cam in"CM": al=al*(1-G(azu,.5)*bz(cam))
        else:
            m,l,st,_=cv2.connectedComponentsWithStats((al>.15).astype(np.uint8)); mal=[i for i in range(1,m) if st[i,4]<400]; al[np.isin(l,mal)]=0
        al=np.clip(al,0,1); J=I.astype(np.float32); A=al[...,None]
        F=J
        for r in (61,11):
            bA=cv2.blur(al,(r,r))[...,None]+1e-4; Fh=cv2.blur(F*A,(r,r))/bA; Bh=cv2.blur(J*(1-A),(r,r))/(1-bA+1.1e-4+1e-3); F=np.clip(Fh+A*(J-A*Fh-(1-A)*Bh),0,255)
        F=np.where(A>.985,J,F); F=F if des is None else F*(1-pz[...,None])+des*pz[...,None]; cv2.imwrite(f"render/capas/{n}/f_{k-a:04d}.jpg",F.astype(np.uint8),[1,93]); cv2.imwrite(f"render/capas/{n}/a_{k-a:04d}.jpg",(al*255).astype(np.uint8),[1,92])
        for z in [z for z in C if z<k-1]: del C[z]
    return n
if __name__=="__main__":
    cv2.setNumThreads(1); L=[n for n in P if len(sys.argv)<3 or n in sys.argv[2:]]
    with ProcessPoolExecutor(8) as ex:
        print(*ex.map(pared,L),flush=True)
        if sys.argv[1]=="todo": T=[(n,z,min(z+14,P[n][2])) for n in L for z in range(P[n][1],P[n][2],14)]; print(len(list(ex.map(trozo,T))),"trozos")
