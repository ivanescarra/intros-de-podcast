"""Labios y voz: para cada tramo, compara la voz de la mezcla final con el audio del episodio en el segundo exacto del que sale la imagen."""
import subprocess,json,sys,os,numpy as np
from scipy.signal import resample_poly
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from planos import *
SR=8000;f=lambda p,a=0,d=99:np.frombuffer(subprocess.run([FF,"-v","error","-ss",str(a),"-t",str(d),"-i",p,"-vn","-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32)
m=f(sys.argv[1]);o=[]
for t in json.load(open(D+"/render/tiempos.json")):
    for p,k,n,r in t["tramos"]:
        if r<18:continue
        s=(P[p][0]+k)/FPS;x=f(SRC,s,min(r/FPS,3.));j=int((t["f0"]+n)/FPS*SR);b=int(.12*SR);y=m[max(0,j-b):j+len(x)+b];x=np.diff(x);y=np.diff(y);c=np.correlate(y,x,"valid");c=np.abs(c);o.append((p,round((int(c.argmax())-min(b,j))/SR*1000),round(float(c.max()/(np.sqrt((x**2).sum()*(y**2).sum())+1e-9)),2)))
print("desfase imagen-voz en ms (parecido):",o)
