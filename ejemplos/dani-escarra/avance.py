"""Dónde está en el cuerpo del episodio cada trozo de voz del avance (0-15 s): correlación por ventanas de 0,4 s."""
import wave,numpy as np,sys
from scipy.signal import resample_poly,correlate
D=sys.argv[1];w=wave.open(D+'/fuente/audio48.wav');SR=48000
def L(a,b):
    w.setpos(int(a*SR));x=np.frombuffer(w.readframes(int((b-a)*SR)),np.int16).astype(np.float32)/32768;x=resample_poly(x,1,3);return np.diff(x,prepend=0)
Q=[('carnet',L(1420,1440),1420),('corazon',L(1512,1526),1512)]
for t in np.arange(0,15.4,.2):
    y=L(t,t+.4);y=y-y.mean();r=[]
    for n,x,a in Q:
        c=correlate(x,y,'valid',method='fft');e=np.sqrt(np.convolve(x**2,np.ones(len(y)),'valid')*(y**2).sum())+1e-6;k=int(np.argmax(c/e));r.append((float((c/e)[k]),n,round(a+k/16000,4)))
    m=max(r);print(f"{t:.1f}→{m[2]:.3f} ({m[0]:.2f}) d={m[2]-t:.3f}",end=' | ' if int(round(t*5))%4 else '\n')
