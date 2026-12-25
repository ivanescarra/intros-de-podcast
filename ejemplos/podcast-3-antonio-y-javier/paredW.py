"""Pared limpia de la cámara general: mediana de todo el episodio + los planos usados, quitando lo que Vision marca como «delante» y los brazos de micro. → render/m/W_{med,vis,pared}.npy"""
import cv2,os,subprocess,shutil,warnings,numpy as np
from concurrent.futures import ThreadPoolExecutor
from placa import rellena
from objetos import BRAZOS,pol
A=[np.array(f) for f in np.load("render/m/W.npy",mmap_mode="r")]; d="render/r/_W"; shutil.rmtree(d,ignore_errors=True); os.makedirs(d+"/i"); os.makedirs(d+"/s")
for i,f in enumerate(A): cv2.imwrite(f"{d}/i/{i:03d}.jpg",f,[1,97])
subprocess.run(["herr/recorta","sujeto",d+"/i",d+"/s"],check=True); M=[cv2.imread(f"{d}/s/{i:03d}.png",0) for i in range(len(A))]
for n in ("B","C","F1"):
    r=np.load(f"render/p/{n}/raw.npy",mmap_mode="r")
    for k in range(0,len(r),12): A.append(np.array(r[k])); M.append(cv2.imread(f"render/r/{n}/s/{k:04d}.png",0))
E=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n)); br=cv2.dilate(pol(BRAZOS["W"]),E(23))>0
M=[(cv2.dilate((m>20).astype(np.uint8),E(27))>0)|br for m in M]; H,W=1440,2560; out=np.zeros((H,W,3),np.float32); vis=np.zeros((H,W),np.float32); print(len(A))
def banda(y):
    s=slice(y,y+48); X=np.stack([a[s] for a in A]).astype(np.float32); m=np.stack([q[s] for q in M]); X[m]=np.nan
    with warnings.catch_warnings(): warnings.simplefilter("ignore"); out[s]=np.nan_to_num(np.nanmedian(X,axis=0)); vis[s]=(~m).sum(0)
with ThreadPoolExecutor(4) as ex: list(ex.map(banda,range(0,H,48)))
ok=cv2.erode((vis>=3).astype(np.uint8),E(5))>0; n,l,st,_=cv2.connectedComponentsWithStats(ok.astype(np.uint8)); ok=np.isin(l,[i for i in range(1,n) if st[i,4]>3000]); ok[790:,250:2250]=False; ok[1000:]=False
base=rellena(out,ok); s=np.clip(cv2.GaussianBlur(cv2.erode(ok.astype(np.uint8),E(7)).astype(np.float32),(0,0),4)[...,None]*2-1,0,1); p=out*s+base*(1-s)
np.save("render/m/W_med.npy",out); np.save("render/m/W_vis.npy",vis); np.save("render/m/W_pared.npy",p.astype(np.float32)); np.save("render/m/W_ok.npy",ok)
cv2.imwrite("/private/tmp/claude-501/s/103245903487/scratchpad/pw.jpg",cv2.resize(np.vstack([np.clip(p*1.5,0,255).astype(np.uint8),np.repeat((ok*255).astype(np.uint8)[...,None],3,2)]),(1200,1350),interpolation=cv2.INTER_AREA))
