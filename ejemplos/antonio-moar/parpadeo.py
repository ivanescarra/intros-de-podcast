"""Parpadeo de bordes de dos versiones del mismo montaje: |fotograma − media de sus vecinos| solo donde el recorte cambió y casi no hay movimiento. parpadeo.py a.mp4 b.mp4"""
import cv2,sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
T=json.load(open("render/tiempos.json"))
def uno(t):
    cv2.setNumThreads(1); f0,n=t["f0"]+14,min(t["n"]-20,34); V=[]
    for p in sys.argv[1:3]:
        v=cv2.VideoCapture(p); v.set(1,f0); V.append([cv2.cvtColor(v.read()[1],cv2.COLOR_BGR2GRAY).astype(np.float32) for _ in range(n)])
    b=np.mean([np.abs(x-y) for x,y in zip(*V)],axis=0); band=cv2.dilate((cv2.GaussianBlur(b,(0,0),1.5)>5).astype(np.uint8),np.ones((5,5),np.uint8))>0; r=[[],[]]
    for k in range(1,n-1):
        q=np.maximum.reduce([cv2.GaussianBlur(np.abs(V[i][k+1]-V[i][k-1]),(0,0),4) for i in (0,1)])<3.2; m=band&q
        for i in (0,1): e=np.abs(V[i][k]-.5*(V[i][k-1]+V[i][k+1]))[m]; r[i].append((e.mean(),(e>9).mean()*100) if len(e)>500 else (np.nan,np.nan))
    return t["id"],*[np.nanmean(np.array(x),0).round(2).tolist() for x in r],int(band.sum()/1000)
if __name__=="__main__":
    with ProcessPoolExecutor(5) as ex:
        R=list(ex.map(uno,T))
    print("escena  v1[medio, % píxeles que saltan]  v2[…]  banda(k px)"); [print(*x) for x in R]; print("media",np.nanmean([x[1] for x in R],0).round(2),np.nanmean([x[2] for x in R],0).round(2))
