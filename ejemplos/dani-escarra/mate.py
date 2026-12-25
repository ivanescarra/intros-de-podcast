"""Máscara de cada fotograma contra la pared BLANCA (croma por diferencia con la pared vacía del plano).
- Vision (sujeto) dice dónde está la gente, el portátil y el micro. El borde lo decide la diferencia con la pared.
- Huecos entre rizos: si un trozo liso dentro de la silueta es igual que la pared, es pared.
- Filo claro del iPhone (más claro que la pared, pegado a la ropa negra): alfa 0 y color limitado al de la prenda.
- Lo que no se mueve en todo el plano usa una sola máscara (la mediana): no puede temblar. Lo demás se promedia siguiendo el movimiento.
Uso: mate.py todo [ids] | mate.py prueba id:k …"""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
R=D+"/render/r/";CAP=D+"/render/capas/"
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)).astype(np.float32)
G=lambda x,s:cv2.GaussianBlur(x.astype(np.float32),(0,0),s)
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n|1,n|1))
norma=lambda e:np.sqrt((e*e).sum(-1))
def grado(c):   # etalonaje de cine, igual para pared y personas (0-1, BGR): contraste suave, piel cálida, blancos sin azul
    c=np.clip(c,0,1)*np.array([.985,.995,1.0],np.float32);c=c+(c*c*(3-2*c)-c)*.30;l=(c*np.array([.11,.59,.3],np.float32)).sum(-1,keepdims=True);return np.clip(l+(c-l)*.95,0,1)
# rótulos quemados en el vídeo publicado: ahí solo vale la silueta (y0,y1,x0,x1)
VETO={'J1':(60,178,70,840)}
# zona del pelo de Dani (rizos oscuros): ahí todo lo claro y neutro es pared vista entre el pelo
DANI={"B1":(1000,520),"H2":(956,560),"C1":(640,560),"A2":(640,540),"B3":(560,540),"E3":(600,540),"J1":(1000,640),"J2":(640,520),"J3":(560,560),"J4":(1100,620)}
# Miguel Ángel: a partir de qué x está en cada plano; None si no sale
MA={'A1':0,'A2':1000,'A3':760,'B1':None,'B2':700,'B3':1000,'H1':800,'H2':1000,'D':800,'C1':1000,'C2':700,'F1':700,'F2':0,'E1':700,'E2':700,'E3':1000,'I1':700,'I2':760,'J1':None,'J2':1000,'J3':1000,'J4':None}
# grosor de la banda de pelo según lo grande que sale la cabeza
ZOOM={"A1":1.6,"A2":.62,"A3":1.0,"B1":1.0,"B2":1.0,"B3":.62,"H1":1.0,"H2":1.0,"D":1.0,"C1":.62,"C2":1.0,"F1":1.1,"F2":1.6,"E1":1.0,"E2":1.1,"E3":.62,"I1":1.1,"I2":1.0,"J1":1.0,"J2":.62,"J3":.62,"J4":1.3}
def guiado(I,p,r,eps):
    b=lambda x:cv2.boxFilter(x,-1,(2*r+1,2*r+1));mI,mp=b(I),b(p);a=(b(I*p)-mI*mp)/(b(I*I)-mI*mI+eps);return b(a)*I+b(mp-a*mI)
def interior(C,m,s):   # color medio de lo que seguro es persona, llevado hacia fuera
    h,w=m.shape;X=np.dstack([C*m[...,None],m]).astype(np.float32);X=cv2.resize(X,(w//4,h//4),interpolation=cv2.INTER_AREA);Y=cv2.GaussianBlur(X,(0,0),s/4)+cv2.GaussianBlur(X,(0,0),s)*.02;Y[...,-1]+=1e-5;Y=cv2.resize(Y,(w,h),interpolation=cv2.INTER_LINEAR);return Y[...,:-1]/Y[...,-1:]
TOP={}
def arregla(n,k,s):   # Vision pierde a veces la perilla en un fotograma suelto: en la cara de Miguel Ángel se suman los dos recortes y los de los fotogramas vecinos
    m=MA[n];z=ZOOM[n]
    if m is None:return s
    q=(s[:,m:]>127).sum(1);y=np.where(q>30*z)[0];t=int(y[0]) if len(y) else 0;TOP[(n,k)]=t
    p=cv2.imread(f"{R}{n}/p/{k:04d}.png",0);L=[s]+[x for x in (cv2.imread(f"{R}{n}/s/{j:04d}.png",0) for j in (k-1,k+1) if 0<=j<P[n][1]-P[n][0]) if x is not None]
    y0,y1=int(t+250*z),min(H,int(t+660*z));v=np.median(np.stack(L),0).astype(np.uint8) if len(L)==3 else s;r=np.maximum(s,v)
    if p is not None:r=np.maximum(r,(ss(.45,.85,p/255.)*255).astype(np.uint8))
    o=s.copy();o[y0:y1,m:]=r[y0:y1,m:];return o
_L={}
def lee(n,k):
    if (n,k) not in _L:
        I=cv2.imread(f"{R}{n}/i/{k:04d}.jpg");f2=f"{R}{n}/s2/{k:04d}.png";s=cv2.imread(f2 if os.path.exists(f2) else f"{R}{n}/s/{k:04d}.png",0);s=np.zeros((H,W),np.uint8) if s is None else s;s=arregla(n,k,s);_L[(n,k)]=(I,s,G(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),1.2),G(I[...,2].astype(np.float32)-I[...,0],1.6))
        for q in [q for q in _L if q[0]!=n or abs(q[1]-k)>8]:del _L[q]
    return _L[(n,k)]
def crudo(n,k,h):
    I,s,_,_q=lee(n,k);y0,y1,x0,x1=h["R"];C=I[y0:y1,x0:x1].astype(np.float32);B=h["B"];s=s[y0:y1,x0:x1].astype(np.float32)/255;z=ZOOM[n]
    # exposición: la pared del plano se iguala a la del fotograma
    w=(cv2.dilate((s>.1).astype(np.uint8),EL(int(41*z)))==0)&h["ok"];ga=np.array([np.median((C[...,q][w]+1)/(B[...,q][w]+1)) if w.sum()>4000 else 1. for q in range(3)],np.float32);B=B*np.clip(ga,.93,1.07)
    rl=G(C,2).sum(-1)/np.maximum(G(B,2).sum(-1),1);lej=((cv2.dilate((s>.1).astype(np.uint8),EL(int(15*z)))==0)&(h['wa']>.9)&(np.abs(rl-1)<.16)).astype(np.float32);rr=interior(rl[...,None].repeat(3,-1),lej,22*z);B=B*np.where(h['wa'][...,None]>.5,np.clip(rr,.84,1.12),1).astype(np.float32)
    Cs=cv2.bilateralFilter(C,5,11,2);d=Cs-B;nd=norma(d);v=(s>.5).astype(np.uint8)
    din=cv2.distanceTransform(v,cv2.DIST_L2,5);dou=cv2.distanceTransform(1-v,cv2.DIST_L2,5)
    Lc,Lb=Cs.mean(-1)+1,B.mean(-1)+1;cr=norma(Cs/Lc[...,None]-B/Lb[...,None]);rL=Lc/Lb
    den=(din>7*z)&~((nd<16)&(din<46*z))
    if h['dz'] is not None:den&=~((h['dz']>.5)&(rL>.48)&(cr<.16))
    F=interior(C,den.astype(np.float32),9*z);e=F-B;ne=norma(e);pr=np.clip((d*e).sum(-1)/np.maximum(ne*ne,400),0,1.2);con=ss(34,62,ne)
    g=cv2.cvtColor(I[y0:y1,x0:x1],cv2.COLOR_BGR2GRAY).astype(np.float32)/255
    vis=ss(.15,.88,np.clip(guiado(g,s,int(4*z)+1,3e-4),0,1))
    key=np.clip((pr-.085)/.84,0,1)
    a=np.where(din>0,np.maximum(key,ss(5*z,13*z,din)),key*ss(26*z,14*z,dou)*(dou<26*z))
    a=a*con+vis*(1-con)
    if h["dz"] is not None:   # rizos: lo claro y del color de la pared es pared, aunque Vision lo meta dentro
        cl=ss(.50,.80,Lc/Lb)*(1-ss(.10,.20,cr))*h["dz"]*(din<52*z);fo=np.clip((1-Lc/Lb-.06)/.62,0,1);a=mix(a,np.minimum(a,fo),cl)
    cla=((rL>.885)&(cr<.115)&(h["wa"]>.3)&(din<np.where(F.mean(-1)<75,13*z,4.5*z)));nl,lb=cv2.connectedComponents((cla|(din==0)).astype(np.uint8),connectivity=8);fu=np.bincount(lb[din==0],minlength=nl)>400;fu[0]=False
    uni=G((fu[lb]&(din>0)).astype(np.float32),.7);a=mix(a,np.minimum(a,key),np.clip(uni*1.5,0,1))
    # trozo liso igual que la pared dentro de la silueta (flequillo, hueco de una mano): es pared. Nunca en la cara ni en la perilla
    zc=np.ones_like(a);m=MA[n]
    if m is not None:
        t=TOP.get((n,k),0);yy=np.arange(y0,y1,dtype=np.float32)[:,None];xx=np.arange(x0,x1,dtype=np.float32)[None];zc=1-ss(t+215*z,t+262*z,yy)*(1-ss(t+640*z,t+680*z,yy))*ss(m-20,m+20,xx)
        # flequillo: entre las puntas y la frente se ve pared. Lo claro y neutro de esa esquina es pared
        f0,f1=int(t+60*z)-y0,int(t+245*z)-y0;f0=max(0,f0);sub=(s[f0:max(f1,f0+1),max(0,m-x0):]>.5).any(0);bo_=np.flatnonzero(np.diff(np.concatenate([[0],sub.astype(np.int8),[0]])));tr_=bo_.reshape(-1,2);xi=np.arange(*tr_[np.argmax(tr_[:,1]-tr_[:,0])]) if len(tr_) else np.zeros(0,int)
        if len(xi):
            xf=xi[0]+max(0,m-x0)+x0;fz=ss(t+45*z,t+70*z,yy)*(1-ss(t+225*z,t+250*z,yy))*(1-ss(xf+120*z,xf+170*z,xx));bl=ss(.70,.86,rL)*(1-ss(.08,.15,cr))*fz*(din<44*z)*h["wa"];a=mix(a,np.minimum(a,np.clip((1-rL-.05)/.6,0,1)),bl)
    lis=cv2.morphologyEx(((nd<19)&(rL>.86)&(rL<1.12)).astype(np.uint8),cv2.MORPH_OPEN,EL(max(3,int(4*z))));lis=G(cv2.dilate(lis,EL(3)),.7)*h["wa"]*zc*(din<70*z);a=mix(a,np.minimum(a,np.minimum(key,.25)),np.clip(lis*1.4,0,1))
    # piel borrosa por el movimiento, fuera de la silueta de Vision
    a=np.maximum(a,key*ss(.075,.14,cr)*ss(70*z,40*z,dou)*h['wa']*(rL>.35))
    # piel: su color no se confunde nunca con la pared blanca; dentro de la silueta es persona entera
    a=np.maximum(a,ss(.13,.21,cr)*ss(1.5,5*z,din)*(rL>.30)*h['wa'])
    # delante de muebles, escudo o micro no hay pared con la que comparar: manda la silueta
    a=mix(vis,a,ss(.15,.75,h["wa"]))
    if n in VETO:vy0,vy1,vx0,vx1=VETO[n];ve=((np.arange(y0,y1)[:,None]>=vy0)&(np.arange(y0,y1)[:,None]<vy1)&(np.arange(x0,x1)[None]>=vx0)&(np.arange(x0,x1)[None]<vx1));a=np.where(ve&(dou>3),0,a)
    # fuera de la silueta solo cuenta lo que está pegado a ella
    a=np.where(dou>2.5*z,a*ss(.13,.30,a),a).astype(np.float32)
    return a,B,F
mix=lambda a,b,u:a+(b-a)*u
def cache(n):
    a,b,cam=P[n];N=b-a;m=np.zeros((H,W),np.uint8);K=list(range(0,N,max(1,N//14)))
    for k in K:m|=(lee(n,k)[1]>60).astype(np.uint8)
    ys,xs=np.where(m>0);p=70;y0,y1=max(0,ys.min()-p)//4*4,min(H,ys.max()+p+4)//4*4;x0,x1=max(0,xs.min()-p)//4*4,min(W,xs.max()+p+4)//4*4;RR=(y0,y1,x0,x1)
    B=cv2.imread(f"{D}/render/m/{n}_pared.png").astype(np.float32);vi=cv2.imread(f"{D}/render/m/{n}_visto.png",0);c=lambda q:q[y0:y1,x0:x1]
    hsv=cv2.cvtColor(B.astype(np.uint8),cv2.COLOR_BGR2HSV);wa=((hsv[...,2]>140)&(hsv[...,1]<60)).astype(np.uint8);wa=G(cv2.morphologyEx(wa,cv2.MORPH_OPEN,EL(9)),2)   # dónde el fondo es pared y no mueble
    dz=None
    if n in DANI:dz=np.zeros((H,W),np.float32);dz[:DANI[n][1],:DANI[n][0]]=1;dz=c(G(dz,8))
    h=dict(dz=dz,R=RR,B=c(B),ok=(c(vi)>8)&(c(wa)>.9),wa=c(wa),N={},gx=np.arange(x1-x0,dtype=np.float32)[None].repeat(y1-y0,0),gy=np.arange(y1-y0,dtype=np.float32)[:,None].repeat(x1-x0,1))
    X=np.stack([G(c(lee(n,k)[0]),1.2).round().astype(np.uint8) for k in K]);h["med"]=np.sort(X,axis=0)[len(K)//2].astype(np.float32);AA=np.stack([crudo(n,k,h)[0].astype(np.float16) for k in K]);qu=np.stack([G(norma(x.astype(np.float32)-h["med"]),2.5)<7 for x in X]);h["amed"]=np.where(qu.sum(0)>=max(3,len(K)//3),(AA*qu).sum(0,dtype=np.float32)/np.maximum(qu.sum(0),1),AA[len(K)//2]).astype(np.float32);h['fir']=ss(.62,.85,qu.mean(0));_L.clear();return h   # solo lo que está quieto de verdad casi todo el plano
_dis=None
def trae(g0,g1):
    global _dis
    if _dis is None:_dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_ULTRAFAST)
    h,w=g0.shape;q=lambda g:cv2.resize(g,(w//2,h//2),interpolation=cv2.INTER_AREA).astype(np.uint8);return cv2.resize(_dis.calc(q(g0),q(g1),None),(w,h))*2
def fotograma(n,k,h):
    N=P[n][1]-P[n][0];M=h["N"];y0,y1,x0,x1=h["R"];c=lambda q:q[y0:y1,x0:x1]
    def al(j):
        if j not in M:a_,b_,f_=crudo(n,j,h);M[j]=(a_,np.clip(b_,0,255).round().astype(np.uint8),np.clip(f_,0,255).round().astype(np.uint8))
        return M[j]
    q0=c(lee(n,k)[3]);A0,B,F=al(k);B=B.astype(np.float32);F=F.astype(np.float32);g0=c(lee(n,k)[2]);s0=1.2 if ZOOM[n]<.7 else 2.0;S=A0*s0;T=np.full_like(A0,s0)
    for d in (-3,-2,-1,1,2,3):
        j=k+d
        if j<0 or j>=N:continue
        A1=al(j)[0];g1=c(lee(n,j)[2]);f=trae(g0,g1);mx,my=h["gx"]+f[...,0],h["gy"]+f[...,1];A1=cv2.remap(A1,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);g1=cv2.remap(g1,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);q1=cv2.remap(c(lee(n,j)[3]),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        vv=np.hypot(f[...,0],f[...,1]);w=(1-ss(3,11,np.abs(g1-g0)))*(1-ss(4,13,np.abs(q1-q0)))*(1-ss(4,12,vv))*(1.,1.,.8,.55)[abs(d)];S+=A1*w;T+=w
    for q in [q for q in M if q<k-3]:del M[q]
    a=S/T;qt=(1-ss(3.5,7.5,G(norma(G(c(lee(n,k)[0]),1.2)-h["med"]),2.5)))*h["fir"];a=mix(a,h["amed"],qt);a=np.where(a<.025,0,np.where(a>.985,1,a)).astype(np.float32)
    m_,l_,st,_=cv2.connectedComponentsWithStats((a>.10).astype(np.uint8),connectivity=8);sue=st[:,4]<260;sue[0]=False
    if sue.any():a=a*(1-cv2.dilate(sue[l_].astype(np.uint8),EL(5)))
    C=c(lee(n,k)[0]).astype(np.float32);C=C+(C-G(C,1.0))*.35*ss(.8,1,a)[...,None]
    A=np.maximum(a,.02)[...,None];K=np.clip((C-(1-A)*B)/A,0,255);hi=F*1.04+9;u=ss(1.0,.86,a)[...,None];K=K*(1-u)+np.minimum(K,hi)*u;K=np.where(a[...,None]<.25,mix(np.minimum(F,hi),K,ss(.05,.25,a)[...,None]),K)
    Q=np.zeros((H,W,3),np.float32);al_=np.zeros((H,W),np.float32);c(Q)[:]=grado(K/255)*a[...,None];c(al_)[:]=a;return Q,al_
J4=[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]
def prep(n):
    import pickle;cv2.setNumThreads(1);pickle.dump(cache(n),open(f"{D}/render/m/{n}.pkl","wb"),4);return n
def trozo(t):
    import pickle;n,k0,k1=t;cv2.setNumThreads(1);h=pickle.load(open(f"{D}/render/m/{n}.pkl","rb"))
    for k in range(k0,k1):
        Q,al=fotograma(n,k,h);cv2.imwrite(f"{CAP}{n}/f_{k:04d}.jpg",(Q*255+.5).astype(np.uint8),J4);cv2.imwrite(f"{CAP}{n}/a_{k:04d}.jpg",(al*255+.5).astype(np.uint8),[1,97])
    return n
def pru(q):
    cv2.setNumThreads(1);n,k=q.split(":");Q,al=fotograma(n,int(k),cache(n));np.save(f"{D}/render/m/t_{n}_{k}.npy",np.concatenate([Q,al[...,None]],-1).astype(np.float16));return q
if __name__=="__main__":
    if sys.argv[1]=="prueba":
        with ProcessPoolExecutor(5) as ex:print(*ex.map(pru,sys.argv[2:]))
    else:
        L=[n for n in P if len(sys.argv)<3 or n in sys.argv[2:]]
        for n in L:os.makedirs(CAP+n,exist_ok=True);x=cv2.imread(f"{D}/render/m/{n}_pared.png").astype(np.float32)/255;cv2.imwrite(CAP+n+"/pared.jpg",(grado(x)*255+.5).astype(np.uint8),[1,97])
        T=[(n,z,min(z+24,P[n][1]-P[n][0])) for n in L for z in range(0,P[n][1]-P[n][0],24)]
        with ProcessPoolExecutor(7) as ex:
            print("bases",len(list(ex.map(prep,L))),flush=True)
            for i,_ in enumerate(ex.map(trozo,T)):print(i+1,"/",len(T),_,flush=True)
