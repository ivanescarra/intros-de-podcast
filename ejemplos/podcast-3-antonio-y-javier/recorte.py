"""Recorte fino de cada fotograma con Apple Vision (herr/recorta): «sujeto» = todo lo que está delante; «persona» = cada persona por separado. → render/r/<id>/{i,s,p}/"""
import cv2,os,sys,subprocess,numpy as np
from concurrent.futures import ThreadPoolExecutor
from planos import *
L=[p for p in P if len(sys.argv)<2 or p[0] in sys.argv[1:]]
def jpg(a): n,k=a; cv2.imwrite(f"render/r/{n}/i/{k:04d}.jpg",np.load(f"render/p/{n}/raw.npy",mmap_mode="r")[k],[1,97])
for p in L:
    for q in "isp": os.makedirs(f"render/r/{p[0]}/{q}",exist_ok=True)
with ThreadPoolExecutor(6) as ex: list(ex.map(jpg,[(p[0],k) for p in L for k in range(p[2])]))
print("jpg",flush=True)
def v(a): n,m=a; r=subprocess.run(["herr/recorta",m,f"render/r/{n}/i",f"render/r/{n}/{'s' if m=='sujeto' else 'p'}","todas"],capture_output=True,text=True); return n,m,len(os.listdir(f"render/r/{n}/{'s' if m=='sujeto' else 'p'}")),r.stdout[:200]
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(v,[(p[0],"sujeto") for p in L]+[(p[0],"persona") for p in L]): print(*r,flush=True)
