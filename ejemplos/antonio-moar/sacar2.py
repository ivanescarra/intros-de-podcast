"""Fotogramas otra vez, con el color a resolución completa (4:4:4): el color a media resolución era parte de los dientes de sierra."""
import subprocess
from concurrent.futures import ThreadPoolExecutor
from planos import *
def u(c): subprocess.run([FF,"-y","-v","error","-i",SRC(c),"-vf","scale=flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp,format=gbrp,lut3d=render/inv.cube:interp=tetrahedral,format=yuvj444p","-q:v","1","-qmin","1","-start_number","0",f"render/r/{c}/i/%04d.jpg"],check=True); return c
if __name__=="__main__":
    with ThreadPoolExecutor(5) as ex: print(len(list(ex.map(u,[c for c in CL if c!="c12_0"]))))
