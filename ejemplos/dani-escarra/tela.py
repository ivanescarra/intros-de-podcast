"""La tela verde del jersey de Miguel Ángel se confunde con el fondo en la parte de abajo: lo oscuro que hay delante de él ahí es jersey. tela.py [ids]"""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from mate import ss,G,grado
Z={"A3":(880,1800,700),"I1":(860,1760,760),"I2":(960,1760,760),"D":(960,1760,760),"H1":(960,1700,760),"F1":(900,1760,700),"E1":(900,1760,700),"E2":(900,1760,700),"B2":(900,1760,700)}
J4=[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]
def uno(n):
    cv2.setNumThreads(1);x0,x1,y0=Z[n];N=P[n][1]-P[n][0];t=0
    for k in range(N):
        fa,ff=f"{D}/render/capas/{n}/a_{k:04d}.jpg",f"{D}/render/capas/{n}/f_{k:04d}.jpg";a=cv2.imread(fa,0);C=cv2.imread(f"{D}/render/r/{n}/i/{k:04d}.jpg")[y0:,x0:x1].astype(np.float32);s=a[y0:,x0:x1].astype(np.float32)/255;L=G(C.mean(-1),1.2);o=cv2.morphologyEx((L<88).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8));nl,lb,st,_=cv2.connectedComponentsWithStats(o,connectivity=8);b=[i for i in range(1,nl) if (s[lb==i]>.8).mean()>.35];o=np.isin(lb,b).astype(np.uint8);o=cv2.erode(o,np.ones((3,3),np.uint8));o=G(o,.9);yy=np.arange(y0,H,dtype=np.float32)[:,None];o=o*ss(y0,y0+30,yy);r=np.maximum(s,o)
        d=float((r-s).sum());t+=d
        if d<40:continue
        F=cv2.imread(ff);q=(grado(C/255)*255);w=np.clip((r-s)/np.maximum(r,1e-3),0,1)[...,None];F[y0:,x0:x1]=(F[y0:,x0:x1]*(1-(w>0.02)*1.)+(q*r[...,None])*((w>0.02)*1.)).clip(0,255).astype(np.uint8);a[y0:,x0:x1]=(r*255+.5).astype(np.uint8);cv2.imwrite(fa,a,[1,97]);cv2.imwrite(ff,F,J4)
    return n,round(t/N)
if __name__=="__main__":
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(uno,[n for n in Z if len(sys.argv)<2 or n in sys.argv[1:]]):print(*r,flush=True)
