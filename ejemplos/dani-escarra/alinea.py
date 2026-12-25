"""Alinea cada fotograma clave con la referencia de su cámara (A = general 831 s, B = primer plano de Miguel Ángel 690 s). Sale t/alin.json: {pts:{'c':cam,'M':2x3 en 1920x1080}}"""
import cv2,sys,os,json,glob,numpy as np
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
RA=cv2.imread(D+'/t/f_831.png',0);RB=cv2.imread(D+'/t/f_690.png',0)
def feat(g,m=None):
    s=cv2.SIFT_create(2500,contrastThreshold=.02);return s.detectAndCompute(cv2.resize(g,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA),m)
_r=None
def refs():
    global _r
    if _r is None:
        ma=np.zeros((540,960),np.uint8);ma[10:480,340:650]=255;ma[0:120,:]=255;ma[120:300,560:720]=255
        mb=np.full((540,960),255,np.uint8);mb[0:540,280:880]=0;mb[0:200,:350]=255
        _r=[feat(RA,ma),feat(RB,mb)]
    return _r
def caso(g,m,ref):
    k,d=feat(g,m);kr,dr=ref
    if d is None or len(k)<12:return None,0
    q=cv2.FlannBasedMatcher(dict(algorithm=1,trees=4),dict(checks=40)).knnMatch(d,dr,k=2);q=[a for a,b in q if a.distance<.75*b.distance]
    if len(q)<10:return None,0
    p=np.float32([k[a.queryIdx].pt for a in q])*2;r=np.float32([kr[a.trainIdx].pt for a in q])*2
    M,i=cv2.estimateAffinePartial2D(p,r,method=cv2.RANSAC,ransacReprojThreshold=2.5,maxIters=3000);return M,int(i.sum()) if M is not None else 0
def uno(f):
    cv2.setNumThreads(1);n=os.path.basename(f)[:-4];I=cv2.imread(f);
    if I is None:return n,None
    g=cv2.cvtColor(I,cv2.COLOR_BGR2GRAY);p=cv2.imread(D+f'/t/pers/{n}.png',0);m=np.full((540,960),255,np.uint8)
    if p is not None:m[cv2.dilate(p,np.ones((15,15),np.uint8))>60]=0
    li=I[:,955:968].astype(int).min(2);partido=bool(((li.max(1)>225)&(li.min(1)<g[:,955:968].max(1)-5)).mean()>.5 and (np.median(I[200:900,958:965].min(2),0).max()>235))
    out=[]
    zonas=[('i',slice(0,470)),('d',slice(485,960))] if partido else [('t',slice(0,960))]
    for z,s in zonas:
        mm=np.zeros_like(m);mm[:,s]=m[:,s]
        A=caso(g,mm,refs()[0]);B=caso(g,mm,refs()[1]);c=max((A,'A'),(B,'B'),key=lambda x:x[0][1])
        out.append((z,c[1],c[0][1],None if c[0][0] is None else c[0][0].round(4).tolist()))
    return n,out
if __name__=='__main__':
    F=sorted(glob.glob(D+'/t/full/*.jpg'),key=lambda x:int(os.path.basename(x)[:-4]))
    with ProcessPoolExecutor(8) as ex:R=dict(ex.map(uno,F,chunksize=12))
    json.dump(R,open(D+'/t/alin.json','w'))
    from collections import Counter
    print(Counter((z,c,'ok' if n>=14 else 'mal') for v in R.values() if v for z,c,n,M in v))
