"""C1, J2 y J3 llevan un zoom lento del montaje original: se deshace para que la pared quede quieta (ajuste lineal, sin temblor)."""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from registro import F,T,R
def uno(n):
    cv2.setNumThreads(1);a,b,_=P[n];N=b-a;m=F(n,N//2);K=list(range(0,N,max(1,N//14)));Q=[]
    for k in K:
        M,i=T(F(n,k),m);Q.append((np.log(np.hypot(M[0,0],M[1,0])),*(M@np.array([W/2,H/2,1])-[W/2,H/2])))
    Q=np.array(Q);c=[np.polyfit(K,Q[:,j],2 if j==0 else 2) for j in range(3)];res=[float(np.abs(np.polyval(c[j],K)-Q[:,j]).max()) for j in range(3)]
    for x in "sp":os.makedirs(f"{R}{n}/{x}0",exist_ok=True)
    os.makedirs(f"{R}{n}/i0",exist_ok=True)
    for k in range(N):
        s=float(np.exp(np.polyval(c[0],k)));dx,dy=(float(np.polyval(c[j],k)) for j in(1,2));M=np.float32([[s,0,W/2*(1-s)+dx],[0,s,H/2*(1-s)+dy]])
        for x,e in(("i","jpg"),("s","png"),("p","png")):
            f=f"{R}{n}/{x}/{k:04d}.{e}";o=f"{R}{n}/{x}0/{k:04d}.{e}"
            if not os.path.exists(o):
                if not os.path.exists(f):continue
                os.rename(f,o)
            I=cv2.imread(o,1 if x=="i" else 0);J=cv2.warpAffine(I,M,(W,H),flags=cv2.INTER_LANCZOS4 if x=="i" else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
            cv2.imwrite(f,J,[1,98,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111] if x=="i" else [])
    return n,res
if __name__=="__main__":
    with ProcessPoolExecutor(3) as ex:print(list(ex.map(uno,["C1","J2","J3"])))
