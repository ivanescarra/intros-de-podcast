"""Ataques de la pista entre 90 y 125 s para casar su subida con «SOMOS»."""
import subprocess,os,numpy as np
p=os.path.expanduser("~/ediciones-con-ia/musica/pedidas-13-11/1e9B31FLT-s - Ludovico Einaudi - Experience (Official Visualizer).mp3"); SR=22050
x=np.frombuffer(subprocess.run([os.path.expanduser("~/.local/bin/ffmpeg"),"-v","error","-ss","88","-t","70","-i",p,"-f","f32le","-ac","1","-ar",str(SR),"-"],capture_output=True).stdout,np.float32); h=512
F=np.abs(np.stack([np.fft.rfft(x[i:i+2048]*np.hanning(2048)) for i in range(0,len(x)-2048,h)])); fl=np.maximum(np.diff(np.log1p(F*20),axis=0),0).sum(1); lo=np.maximum(np.diff(np.log1p(F[:,2:14]*20),axis=0),0).sum(1)
t=88+(np.arange(len(fl))+1)*h/SR; e=np.array([20*np.log10(np.sqrt((x[i:i+SR//2]**2).mean())+1e-6) for i in range(0,len(x)-SR//2,SR//2)])
print("energía cada 0,5 s desde 100:"," ".join(f"{v:.0f}" for v in e[24:64]))
k=[i for i in range(3,len(lo)-3) if lo[i]==lo[i-3:i+4].max() and lo[i]>np.percentile(lo,96)]; print("golpes graves:"," ".join(f"{t[i]:.2f}({lo[i]:.0f})" for i in k if t[i]<130))
k=[i for i in range(3,len(fl)-3) if fl[i]==fl[i-3:i+4].max() and fl[i]>np.percentile(fl,97)]; print("ataques:"," ".join(f"{t[i]:.2f}" for i in k if t[i]<130))
print("final:"," ".join(f"{v:.0f}" for v in e[110:]))
