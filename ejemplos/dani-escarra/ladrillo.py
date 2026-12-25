"""Pared de ladrillo entera y sin muebles para el rótulo final: se cose con trozos de su pared real (quilting con corte de mínimo error)."""
import cv2,sys,os,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *;from mate import grado
rng=np.random.default_rng(7);S=[]
for n,x0,x1,y0,y1 in (("E2",660,1240,0,560),("I1",660,1240,0,560),("D",860,1270,0,640),("B1",800,1150,0,700),("J4",900,1440,0,620),("H1",850,1240,0,600)):
    q=cv2.imread(f"{D}/render/m/{n}_pared.png")[y0:y1,x0:x1].astype(np.float32);l=cv2.GaussianBlur(q,(0,0),70);S.append(q/l*205)   # sin degradado de luz: la luz la pone el foco
S=[s for s in S];B,O=330,96;st=B-O;hh,ww=1160,2040;out=np.zeros((hh+B,ww+B,3),np.float32)
def corte(e):   # camino de menor error de arriba abajo
    E=e.copy()
    for i in range(1,len(E)):
        a=np.pad(E[i-1],1,constant_values=1e18);E[i]+=np.minimum(np.minimum(a[:-2],a[1:-1]),a[2:])
    m=np.zeros_like(e);j=int(E[-1].argmin())
    for i in range(len(E)-1,-1,-1):
        m[i,j:]=1
        if i:c=[q for q in(j-1,j,j+1) if 0<=q<e.shape[1]];j=c[int(np.argmin(E[i-1][c]))]
    return m
for y in range(0,hh,st):
    for x in range(0,ww,st):
        best=(1e18,None)
        for s in S:
            T=np.zeros((B,B,3),np.float32);M=np.zeros((B,B),np.uint8)
            if x:M[:,:O]=1
            if y:M[:O]=1
            T=out[y:y+B,x:x+B]*M[...,None]
            if M.any():r=cv2.matchTemplate(s,T,cv2.TM_SQDIFF,mask=np.dstack([M.astype(np.float32)]*3))
            else:r=rng.random((s.shape[0]-B,s.shape[1]-B)).astype(np.float32)
            r=np.where(np.isfinite(r),r,1e18);mn=r.min();c=np.argwhere(r<=mn*1.18+1e-6);j=c[rng.integers(len(c))]
            if mn*rng.uniform(.8,1.25)<best[0]:best=(mn,s[j[0]:j[0]+B,j[1]:j[1]+B])
        p=best[1];w=np.ones((B,B),np.float32);e=((p-out[y:y+B,x:x+B])**2).sum(-1)
        if x:w[:,:O]=np.minimum(w[:,:O],corte(e[:,:O]))
        if y:w[:O]=np.minimum(w[:O],corte(e[:O].T).T)
        w=cv2.GaussianBlur(w,(0,0),1.6)[...,None] if (x or y) else w[...,None];out[y:y+B,x:x+B]=out[y:y+B,x:x+B]*(1-w)+p*w
o=np.clip(out[30:1110,40:1960],0,255);os.makedirs(D+"/render/capas/Z",exist_ok=True);cv2.imwrite(D+"/render/capas/Z/pared.jpg",(grado(o/255)*255).astype(np.uint8),[1,96]);cv2.imwrite(D+"/t/ladrillo.jpg",cv2.resize(o.astype(np.uint8),(1200,675)));z=np.zeros((1080,1920,3),np.uint8);[cv2.imwrite(D+f"/render/capas/Z/{q}_0000.jpg",z) for q in "fa"]
