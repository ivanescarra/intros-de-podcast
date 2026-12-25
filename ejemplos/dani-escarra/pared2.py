"""Quita de la pared del plano lo que ya va en primer término (portátil, micro, tazas): si no, se ve doble cuando se mueve la cámara. pared2.py [ids]"""
import cv2,sys,os,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from mate import grado
def u(n):
    cv2.setNumThreads(1);F=sorted(glob.glob(f"{D}/render/capas/{n}/a_*.jpg"));N=P[n][1]-P[n][0]
    if len(F)<N:return n,"faltan",len(F)
    A=np.mean([cv2.imread(f,0).astype(np.float32)/255 for f in F[::max(1,len(F)//12)]],0);m=cv2.dilate((A>.55).astype(np.uint8),np.ones((15,15),np.uint8));I=(grado(cv2.imread(f"{D}/render/m/{n}_pared.png").astype(np.float32)/255)*255).astype(np.uint8)
    # manchas oscuras sueltas pegadas a la cabeza (restos de pelo en la pared)
    os_=((I.mean(-1)<132)&(m==0)).astype(np.uint8);nl,lb,st,_=cv2.connectedComponentsWithStats(os_,connectivity=8);toca=np.unique(lb[(cv2.dilate(m,np.ones((61,61),np.uint8))>0)&(os_>0)]);q=[i for i in toca if i and st[i,4]<9000 and st[i,1]+st[i,3]<H*.55];m=np.maximum(m,cv2.dilate(np.isin(lb,q).astype(np.uint8),np.ones((17,17),np.uint8)))
    s=cv2.resize(I,(W//3,H//3),interpolation=cv2.INTER_AREA);ms=(cv2.resize(m.astype(np.float32),(W//3,H//3))>.02).astype(np.uint8);r=cv2.resize(cv2.inpaint(s,ms,5,cv2.INPAINT_TELEA),(W,H),interpolation=cv2.INTER_CUBIC);k=cv2.GaussianBlur(m.astype(np.float32),(0,0),3)[...,None]
    cv2.imwrite(f"{D}/render/capas/{n}/pared.jpg",(I*(1-k)+r*k).astype(np.uint8),[1,97]);return n,"ok",round(float(m.mean()*100))
if __name__=="__main__":
    with ProcessPoolExecutor(4) as ex:print(*ex.map(u,[n for n in P if n[0]!="C" and(len(sys.argv)<2 or n in sys.argv[1:])]))
