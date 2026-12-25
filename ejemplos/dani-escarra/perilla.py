"""La perilla blanca sobre pared blanca despista a Vision en fotogramas sueltos. Se recupera de los vecinos siguiendo el movimiento, solo en la cara de Miguel Ángel y solo donde la imagen no es igual que la pared. Sale render/r/<id>/s2."""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from mate import MA,ZOOM,ss,G,norma
R=D+"/render/r/"
def uno(n):
    cv2.setNumThreads(1);m=MA[n];z=ZOOM[n];N=P[n][1]-P[n][0];B=cv2.imread(f"{D}/render/m/{n}_pared.png").astype(np.float32);os.makedirs(R+n+"/s2",exist_ok=True)
    S=[];g=[];T=[];Z=[]
    for k in range(N):
        s=cv2.imread(f"{R}{n}/s/{k:04d}.png",0);s=np.zeros((H,W),np.uint8) if s is None else s;I=cv2.imread(f"{R}{n}/i/{k:04d}.jpg");q=(s[:,m:]>127).sum(1);y=np.where(q>30*z)[0];t=int(y[0]) if len(y) else 0;T.append(t)
        p=cv2.imread(f"{R}{n}/p/{k:04d}.png",0);y0,y1=int(t+270*z),min(H,int(t+660*z));S.append(s);g.append((cv2.resize(cv2.cvtColor(I,cv2.COLOR_BGR2GRAY),(W//2,H//2),interpolation=cv2.INTER_AREA)));d=G(norma(G(I,1.2)-G(B,1.2)),1.5);v=(ss(7,16,d)*255).astype(np.uint8);w=np.zeros((H,W),np.uint8);w[y0:y1,m:]=v[y0:y1,m:]
        if p is not None:s=s.copy();s[y0:y1,m:]=np.maximum(s[y0:y1,m:],(ss(.45,.85,p[y0:y1,m:]/255.)*255).astype(np.uint8));S[-1]=s
        Z.append(w)
    t=np.median(T);dis=cv2.DISOpticalFlow_create(1);gx,gy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32));base=[s.copy() for s in S];cam=0
    def pasa(orden):
        A=[s.copy() for s in base];prev=None
        for k in orden:
            if prev is not None:
                f=cv2.resize(dis.calc(g[k],g[prev],None),(W,H))*2;wp=cv2.remap(A[prev],gx+f[...,0],gy+f[...,1],cv2.INTER_LINEAR);gp=cv2.remap(g[prev],(gx[::2,::2]+f[::2,::2,0])/2,(gy[::2,::2]+f[::2,::2,1])/2,cv2.INTER_LINEAR);ok=cv2.resize((cv2.absdiff(gp,g[k])<14).astype(np.uint8)*255,(W,H));A[k]=np.maximum(A[k],np.minimum(np.minimum((wp*.985).astype(np.uint8),Z[k]),ok))
            prev=k
        return A
    F,Bk=pasa(range(N)),pasa(range(N-1,-1,-1))
    for k in range(N):
        r=np.minimum(F[k],Bk[k]) if 2<k<N-3 else np.maximum(F[k],Bk[k]);r=np.maximum(base[k],r);r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(int(9*z)|1,)*2));y0,y1=int(T[k]+270*z),min(H,int(T[k]+660*z));o=base[k].copy();o[y0:y1,m:]=r[y0:y1,m:];cam+=int((o[y0:y1,m:]>127).sum())-int((base[k][y0:y1,m:]>127).sum());cv2.imwrite(f"{R}{n}/s2/{k:04d}.png",o)
    return n,round(cam/N)
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex:
        for r in ex.map(uno,[n for n in P if n[0]!="C" and MA[n] is not None and(len(sys.argv)<2 or n in sys.argv[1:])]):print(*r,flush=True)
