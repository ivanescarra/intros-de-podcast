"""Repaso final: el escudo, el martillo y el portátil del fondo entran a ratos en el recorte de Vision y parpadearían al apagar la sala. En la zona de los muebles, lo que es igual que el fondo es fondo. mueble.py [ids]"""
import cv2,sys,os,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from mate import ss,G,norma
Z={"A3":(0,900),"H1":(0,900),"D":(0,900),"I1":(0,760),"I2":(0,860),"F1":(0,760),"E1":(0,760),"E2":(0,760),"B2":(0,700),"B1":(1000,1920),"J1":(1080,1920),"J4":(1300,1920)}   # columnas donde hay mueble
J4=[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111]
def uno(n):
    cv2.setNumThreads(1);x0,x1=Z[n];B=G(cv2.imread(f"{D}/render/m/{n}_pared.png")[:,x0:x1],1.4);N=P[n][1]-P[n][0];tot=0;yy=np.arange(H,dtype=np.float32)[:,None];lap=n in("B1","J1","J4")
    for k in range(N):
        fa,ff=f"{D}/render/capas/{n}/a_{k:04d}.jpg",f"{D}/render/capas/{n}/f_{k:04d}.jpg";a=cv2.imread(fa,0);s=a[:,x0:x1].astype(np.float32)/255
        if s.max()<.02:continue
        C=G(cv2.imread(f"{D}/render/r/{n}/i/{k:04d}.jpg")[:,x0:x1],1.4);d=norma(C-B);m=ss(14,28,d);m=G(cv2.morphologyEx(cv2.morphologyEx((m>.5).astype(np.uint8),cv2.MORPH_CLOSE,np.ones((11,11),np.uint8)),cv2.MORPH_OPEN,np.ones((7,7),np.uint8)),1.0)
        if lap:   # Dani: su portátil sí va delante; solo se limpia por encima de él
            m=np.maximum(m,ss(820,850,yy))
        r=s*m;T_=a.astype(np.float32)/255;T_[:,x0:x1]=r;nl,lb,st,_=cv2.connectedComponentsWithStats((T_>.25).astype(np.uint8),connectivity=8);mal=[i for i in range(1,nl) if st[i,4]<4200]
        if mal:q=cv2.dilate(np.isin(lb,mal).astype(np.uint8),np.ones((9,9),np.uint8));gr=np.isin(lb,[i for i in range(1,nl) if st[i,4]>=4200]);q[gr]=0;r=r*(1-q[:,x0:x1])
        r=np.where(r<.06,0,r);tot+=float((s-r).sum());F=cv2.imread(ff);F[:,x0:x1]=(F[:,x0:x1]*(r/np.maximum(s,1e-3))[...,None]).clip(0,255).astype(np.uint8);a[:,x0:x1]=(r*255+.5).astype(np.uint8);cv2.imwrite(fa,a,[1,97]);cv2.imwrite(ff,F,J4)
    return n,round(tot/N)
if __name__=="__main__":
    with ProcessPoolExecutor(5) as ex:
        for r in ex.map(uno,[n for n in Z if len(sys.argv)<2 or n in sys.argv[1:]]):print(*r,flush=True)
