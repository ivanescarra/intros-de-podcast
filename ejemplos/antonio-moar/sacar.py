"""Fotogramas de cada tramo → render/r/<c>/i. Los tramos de octubre llevan un etalonaje pegado; aquí se deshace con una LUT inversa para que el motor aplique el suyo."""
import subprocess,os,numpy as np
from scipy.spatial import cKDTree
from concurrent.futures import ThreadPoolExecutor
from planos import *
GRADE="eq=contrast=1.10:saturation=0.86:gamma=0.97,colorbalance=rs=-0.04:bs=0.05:rh=0.04:gh=0.01:bh=-0.03,curves=all='0/0.02 0.25/0.21 0.75/0.79 1/0.98'"
if not os.path.exists("render/inv.cube"):
    n=104; g=np.linspace(0,255,n).round().astype(np.uint8); R,G,B=np.meshgrid(g,g,g,indexing="ij"); x=np.stack([R,G,B],-1).reshape(-1,3); w=1040; x=x[:len(x)//w*w]; h=len(x)//w; h-=h%2; x=x[:h*w]
    y=np.frombuffer(subprocess.run([FF,"-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{w}x{h}","-i","-","-vf","format=yuv444p,"+GRADE+",format=rgb24","-f","rawvideo","-"],input=x.tobytes(),capture_output=True).stdout,np.uint8).reshape(-1,3)
    t=cKDTree(y.astype(np.float32)); m=33; q=np.linspace(0,255,m); b,gg,r=np.meshgrid(q,q,q,indexing="ij"); Q=np.stack([r,gg,b],-1).reshape(-1,3); d,i=t.query(Q,k=24); p=1/(d+1.5)**2; o=(x[i].astype(np.float32)*p[...,None]).sum(1)/p.sum(1)[:,None]
    open("render/inv.cube","w").write(f"LUT_3D_SIZE {m}\n"+"\n".join("%.5f %.5f %.5f"%tuple(v/255) for v in o)+"\n")
def u(c):
    os.makedirs(f"render/r/{c}/i",exist_ok=True); subprocess.run([FF,"-y","-v","error","-i",SRC(c),"-vf","lut3d=render/inv.cube","-q:v","1","-start_number","0",f"render/r/{c}/i/%04d.jpg"],check=True); return c
with ThreadPoolExecutor(4) as ex: print(*ex.map(u,CL))
