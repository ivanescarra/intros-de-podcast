"""Pared vacía de cada plano: mediana de decenas de fotogramas clave del episodio alineados al plano, quitando a las personas. Sale render/m/<id>_pared.png y <id>_visto.png (cuántas veces se vio cada punto)."""
import cv2,sys,os,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
R=D+"/render/r/";A=json.load(open(D+"/t/alin.json"));SI=lambda:cv2.SIFT_create(1800,contrastThreshold=.02)
def feat(g,m):return SI().detectAndCompute(g,m)
def T(a,b):
    if a[1] is None or b[1] is None or len(a[0])<8:return None,0
    q=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=40)).knnMatch(a[1],b[1],k=2);q=[x for x,y in q if x.distance<.72*y.distance]
    if len(q)<10:return None,0
    p=np.float32([a[0][x.queryIdx].pt for x in q]);r=np.float32([b[0][x.trainIdx].pt for x in q]);M,i=cv2.estimateAffinePartial2D(p,r,method=cv2.RANSAC,ransacReprojThreshold=1.6,maxIters=4000);return (M,int(i.sum())) if M is not None else (None,0)
def masc(p,s,d=33):
    m=np.zeros((H,W),np.uint8)
    for x in (p,s):
        if x is not None:m=np.maximum(m,cv2.resize(x,(W,H)))
    return cv2.dilate((m>40).astype(np.uint8),cv2.getStructuringElement(2,(d,d)))
def lado(n,z0,z1,cam):
    s0=None
    a,b,_=P[n];N=b-a;ref=cv2.imread(f"{R}{n}/i/{N//2:04d}.jpg");pr=masc(cv2.imread(f"{R}{n}/p/{N//2:04d}.png",0),cv2.imread(f"{R}{n}/s/{N//2:04d}.png",0),41);zona=np.zeros((H,W),np.uint8);zona[:,z0:z1]=1
    fr=feat(cv2.cvtColor(ref,cv2.COLOR_BGR2GRAY),(zona*(1-pr)*255).astype(np.uint8));pts=a/30
    # tb: marcas de tiempo de los fotogramas clave → segundos
    L=[]
    for k,v in A.items():
        if not v:continue
        t=int(k)/TB
        for z,c,ni,M in v:
            if c!=cam or M is None or ni<(14 if z=='t' else 12):continue
            s=np.hypot(M[0][0],M[1][0]);g=abs(np.degrees(np.arctan2(M[1][0],M[0][0])))
            if not .3<s<1.4 or g>.6 or (cam=='A' and t>3420 and pts<3420):continue
            L.append((abs(t-pts),k,z,s))
    L.sort();nmax=48;s0=None;fallos=0;Xs=[];Ms=[];wall=None;usa=0
    own=[(f"{R}{n}/i/{k:04d}.jpg",np.maximum(cv2.imread(f"{R}{n}/p/{k:04d}.png",0),cv2.imread(f"{R}{n}/s/{k:04d}.png",0))) for k in range(0,N,max(1,N//8))]
    for f,p in own:
        I=cv2.imread(f);Xs.append(I);Ms.append((masc(p,None,45)==0)&(zona>0))
    g0=np.stack(Xs)[len(Xs)//2].astype(np.float32)
    for _,k,z,s in L:
        if len(Xs)>=nmax or fallos>90:break
        if s0 is not None and not(.45<s/s0<1.45):continue
        I=cv2.imread(f"{D}/t/full/{k}.jpg");p=cv2.imread(f"{D}/t/pers/{k}.png",0);m=masc(p,cv2.imread(f"{D}/t/suj/{k}.png",0),45)
        zz=np.zeros((H,W),np.uint8);zz[:,(0 if z!='d' else 972):(W if z!='i' else 950)]=1;ok=zz*(1-m)
        M,i=T(feat(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),ok*255),fr)
        if M is None or i<18:fallos+=1;continue
        sc=np.hypot(M[0,0],M[1,0]);s0=s/sc if s0 is None else s0
        if sc>1.45:continue   # viene de un plano con menos detalle
        J=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_CUBIC if sc>=.9 else cv2.INTER_AREA);v=cv2.warpAffine(ok,M,(W,H),flags=cv2.INTER_NEAREST);v=(cv2.erode(v,np.ones((5,5),np.uint8))>0)&(zona>0)
        c=v&Ms[len(own)//2]
        if v.sum()<20000 or c.sum()<8000:continue
        ga=np.array([np.median((g0[...,q][c]+1)/(J[...,q][c].astype(np.float32)+1)) for q in range(3)])
        if (np.abs(ga-1)>.12).any():continue
        J=np.clip(J.astype(np.float32)*ga,0,255).astype(np.uint8);Xs.append(J);Ms.append(v);usa+=1
    X=np.stack(Xs);V=np.stack(Ms);out=np.zeros((H,W,3),np.uint8);cnt=V.sum(0)
    for y in range(0,H,60):
        x=X[:,y:y+60,z0:z1].copy();v=V[:,y:y+60,z0:z1];x[~v]=255;x.sort(axis=0);i=np.maximum(0,(v.sum(0)-1)//2);out[y:y+60,z0:z1]=np.take_along_axis(x,i[None,...,None].repeat(3,-1),0)[0]
    return out,cnt*zona,usa
def uno(n):
    cv2.setNumThreads(1);c=P[n][2]
    if c=="S":
        o1,c1,u1=lado(n,0,956,"A");o2,c2,u2=lado(n,966,W,"B");o=np.where((np.arange(W)<961)[None,:,None],o1,o2);cn=np.where((np.arange(W)<961)[None],c1,c2);u=(u1,u2)
    else:o,cn,u=lado(n,0,W,c)
    m=(cn<3).astype(np.uint8);o=cv2.inpaint(o,cv2.dilate(m,np.ones((3,3),np.uint8)),7,cv2.INPAINT_TELEA);cv2.imwrite(f"{D}/render/m/{n}_pared.png",o);cv2.imwrite(f"{D}/render/m/{n}_visto.png",np.clip(cn*3,0,255).astype(np.uint8));return n,u,round(float(m.mean()*100),1)
TB=30.
if __name__=="__main__":
    os.makedirs(D+"/render/m",exist_ok=True);L=[n for n in P if len(sys.argv)<2 or n in sys.argv[1:]]
    with ProcessPoolExecutor(3) as ex:
        for r in ex.map(uno,L):print(*r,flush=True)
