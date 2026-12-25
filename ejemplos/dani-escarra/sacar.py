"""Fotogramas de cada plano a color completo (4:4:4) en render/r/<id>/i y recorte de Apple Vision en s (sujeto) y p (persona)."""
import subprocess,os,sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
def u(n):
    a,b,c=P[n];d=f"{D}/render/r/{n}";[os.makedirs(d+"/"+x,exist_ok=True) for x in "isp"]
    subprocess.run([FF,"-y","-v","error","-ss",f"{a/FPS-.002:.4f}","-i",SRC,"-frames:v",str(b-a),"-vf","scale=flags=lanczos+accurate_rnd+full_chroma_int+full_chroma_inp:in_color_matrix=bt709:out_color_matrix=bt601:in_range=tv:out_range=pc,format=yuvj444p","-q:v","1","-qmin","1","-start_number","0",d+"/i/%04d.jpg"],check=True);return n
def v(q):
    n,m,o=q;subprocess.run([D+"/herr/recorta",m,f"{D}/render/r/{n}/i",f"{D}/render/r/{n}/{o}"],stdout=subprocess.DEVNULL);return n
L=[n for n in P if len(sys.argv)<2 or n in sys.argv[1:]]
with ThreadPoolExecutor(4) as ex:print("fotogramas",len(list(ex.map(u,L))),flush=True)
with ThreadPoolExecutor(2) as ex:print("vision",len(list(ex.map(v,[(n,m,o) for n in L for m,o in(("sujeto","s"),("persona","p"))]))),flush=True)
