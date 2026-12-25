"""Motas oscuras sueltas en la pared vacía (restos de pelo o manga pegados a lo que nunca se vio): se rellenan con la pared de alrededor."""
import cv2,os,sys,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
for n in P:
    if n[0]=="C" or(len(sys.argv)>1 and n not in sys.argv[1:]):continue
    f=f"{D}/render/m/{n}_pared.png";I=cv2.imread(f);v=cv2.imread(f"{D}/render/m/{n}_visto.png",0);nv=cv2.dilate((v<9).astype(np.uint8),np.ones((41,41),np.uint8))>0;os_=((I.min(-1)<118)).astype(np.uint8);nl,lb,st,_=cv2.connectedComponentsWithStats(os_,connectivity=8);t=np.unique(lb[nv&(os_>0)]);q=[i for i in t if i and st[i,4]<7000]
    q=[i for i in q if (cv2.dilate((lb==i).astype(np.uint8),np.ones((31,31),np.uint8))>0).sum() and np.median(I[(cv2.dilate((lb==i).astype(np.uint8),np.ones((41,41),np.uint8))>0)&(lb!=i)].min(-1))>140 and np.median(cv2.cvtColor(I,cv2.COLOR_BGR2HSV)[...,1][(cv2.dilate((lb==i).astype(np.uint8),np.ones((41,41),np.uint8))>0)&(lb!=i)])<38]   # solo si alrededor hay pared, nunca en el escudo
    if not q:continue
    m=cv2.dilate(np.isin(lb,q).astype(np.uint8),np.ones((13,13),np.uint8));cv2.imwrite(f,cv2.inpaint(I,m,7,cv2.INPAINT_TELEA));print(n,len(q),int(m.sum()))
