"""¿Se mueve o hace zoom la cámara dentro de cada plano? Compara el primer, medio y último fotograma con SIFT fuera de las personas. Sale render/m/mov.json con la transformación de cada fotograma al del medio."""
import cv2,sys,os,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
R=D+"/render/r/"
def F(n,k,x0=0,x1=W):
    g=cv2.imread(f"{R}{n}/i/{k:04d}.jpg",0);p=cv2.imread(f"{R}{n}/p/{k:04d}.png",0);m=np.full(g.shape,255,np.uint8)
    if p is not None:m[cv2.dilate(p,np.ones((25,25),np.uint8))>60]=0
    m[int(H*.86):]=0;m[:,:x0]=0;m[:,x1:]=0;return cv2.SIFT_create(1500,contrastThreshold=.02).detectAndCompute(g,m)
def T(a,b):
    q=cv2.BFMatcher().knnMatch(a[1],b[1],k=2);q=[x for x,y in q if x.distance<.7*y.distance];p=np.float32([a[0][x.queryIdx].pt for x in q]);r=np.float32([b[0][x.trainIdx].pt for x in q]);M,i=cv2.estimateAffinePartial2D(p,r,method=cv2.RANSAC,ransacReprojThreshold=1.2);return M,int(i.sum())
def uno(n):
    cv2.setNumThreads(1);a,b,c=P[n];N=b-a;o=[]
    for z in ((0,W),) if c!="S" else ((0,955),(968,W)):
        m=F(n,N//2,*z)
        for k in (0,N//4,3*N//4,N-1):
            M,i=T(F(n,k,*z),m);s=np.hypot(M[0,0],M[1,0]);e=M@np.array([W/2,H/2,1]);o.append((k,round(float(s),4),round(float(e[0]-W/2),2),round(float(e[1]-H/2),2),i))
    return n,o
if __name__=="__main__":
    with ProcessPoolExecutor(6) as ex:
        for n,o in ex.map(uno,P):print(n,o)
