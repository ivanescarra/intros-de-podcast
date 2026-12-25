"""Pared limpia de cada plano → render/m/<id>_pared.png. Donde se ve pared, la mediana del propio plano; donde siempre hay algo delante, la pared vista en otros momentos del episodio (112 capturas) más una corrección suave de color."""
import cv2,glob,sys,os,numpy as np,warnings
from concurrent.futures import ProcessPoolExecutor
from planos import *
cv2.setNumThreads(2); os.makedirs("render/m",exist_ok=True)
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def poly(*p): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[(np.array(p,np.float32)*[W,H]).astype(np.int32)],255); return m>0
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
def mediana(F,Q):
    out=np.zeros((H,W,3),np.float32); vis=np.zeros((H,W),np.float32); F=np.stack(F); Q=np.stack(Q)
    for y in range(0,H,60):
        X=F[:,y:y+60].astype(np.float32); X[Q[:,y:y+60]]=np.nan
        with warnings.catch_warnings(): warnings.simplefilter("ignore"); out[y:y+60]=np.nan_to_num(np.nanmedian(X,axis=0)); vis[y:y+60]=(~Q[:,y:y+60]).mean(0)
    return out,vis
def gente(c,k):
    s=cv2.imread(f"render/r/{c}/s/{k:04d}.png",0); f=f"render/r/{c}/p/{k:04d}.png"
    if os.path.exists(f): s=np.maximum(cv2.imread(f,0),0)
    return s
def propia(n):
    c,a,b,cam=P[n]; K=range(a,b,max(1,(b-a)//24)); F=[cv2.imread(f"render/r/{c}/i/{k:04d}.jpg") for k in K]; Q=[cv2.dilate((gente(c,k)>14).astype(np.uint8),EL(17))>0 for k in K]; m,v=mediana(F,Q); cv2.imwrite(f"render/m/{n}_med.png",np.clip(m,0,255).astype(np.uint8)); np.save(f"render/m/{n}_vis.npy",v); return n,round(float((v>.2).mean()),2)
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(propia,P): print(*r,end=" · ",flush=True)
