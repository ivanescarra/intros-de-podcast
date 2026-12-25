"""Voz (compresor y limitador solo en ella) + música a ganancia fija + golpes y barridos sin tono → −14 LUFS con una sola ganancia. Uso: mezcla.py mudo.mp4 salida.mp4"""
import subprocess,sys,os,json,numpy as np
from scipy.signal import butter,sosfiltfilt
from planos import FPS,FF
SR=48000; mudo,sal=sys.argv[1:3]; NF=1682; D=NF/FPS; N=int(D*SR); FIN=1530/FPS
T={x["id"]:x["f0"]/FPS for x in json.load(open("render/tiempos.json"))}; T["Z"]=FIN
PISTA=os.path.expanduser("~/ediciones-con-ia/musica/pedidas-08-11/Succession - (extended intro slowed to perfection) - Main Title Theme.mp3"); T0=float(os.environ.get('T0','4.81'));   # así el pulso fuerte de la pista cae justo en el nombre
MUS=float(os.environ.get("MUS","-15"))
A=os.path.expanduser("~/ediciones-con-ia/videos/reels-ivan-guiones/comun/audio/"); BOOM=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-calvo/audio/sfx_propios/boom.wav"); HIT=A+"hit_88_tambor_duro.wav"; WH=A+"whoosh_61_corto.wav"; WC=A+"whoosh_66_cine_corto.wav"
def ff(a,inp=None): return np.frombuffer(subprocess.run([FF,"-v","error",*a,"-f","f32le","-ac","2","-ar",str(SR),"-"],input=inp,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def rms(x,fl=-45):
    m=x.mean(1);n=2400;r=20*np.log10(np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1))+1e-9);a=r[r>fl];return float(10*np.log10(np.mean(10**(a/10)))) if len(a) else -99.
v=np.fromfile("render/voz.f32",np.float32).reshape(-1,2).copy(); K=sorted(T.values())
for a,b in zip(K,K[1:]): s=slice(int(a*SR),int(b*SR)); v[s]*=10**(np.clip(-20-rms(v[s]),-8,8)/20)
v=ff(["-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:knee=4,alimiter=limit=0.6:attack=5:release=80:level=0"],v.tobytes())
voz=np.zeros((N,2),np.float32); k=min(len(v),N); voz[:k]=v[:k]; V=rms(voz)
P=ff(["-i",PISTA]); m=P[int(T0*SR):int(T0*SR)+N]; mus=np.zeros_like(voz); mus[:len(m)]=m*10**((MUS-rms(m[:int(FIN*SR)])+V)/20); i=np.arange(N)/SR
# final: con el fundido la música se va detrás de la pared, y con el nombre vuelve entera y 4 dB más alta (ya no hay voz)
lp=sosfiltfilt(butter(4,380,"low",fs=SR,output="sos"),mus,axis=0).astype(np.float32); a=T["N"]+2.80
w=np.clip(np.minimum((i-a)/.55,(FIN-i)/.012),0,1)[:,None].astype(np.float32); w=w*w*(3-2*w); mus=mus*(1-w)+lp*.95*w; mus*=(1+.585*np.clip((i-FIN+.012)/.02,0,1))[:,None].astype(np.float32)
f0=FIN+3.5; mus*=np.clip((D-.05-i)/(D-.05-f0),0,1)[:,None].astype(np.float32)**1.6
sfx=np.zeros_like(voz); C={}
def pon(p,t,db,pico=True):
    if p not in C: x=ff(["-i",p]); C[p]=(x,rms(x),int(np.argmax(np.convolve(np.abs(x.mean(1)),np.ones(480)/480,"same"))))
    x,r,k=C[p]; j=int(t*SR)-(k if pico else 0); g=10**((db-r+V)/20)
    if j<0: x=x[-j:]; j=0
    e=min(N,j+len(x)); sfx[j:e]+=x[:e-j]*g
t=T
for x,d in ((t["A"]+3.14,-17),(t["A"]+4.40,-18),(t["A"]+4.62,-19),(t["C"]+.40,-14),(t["D"]+5.97,-12),(t["F"]+1.98,-17),(t["H"]+2.66,-14),(t["I"]+4.04,-14),(t["I"]+4.24,-15),(t["I"]+2.16,-22),(t["I"]+2.66,-22),(t["I"]+3.16,-21),(t["J"]+1.72,-15),(t["L"]+1.92,-15),(t["N"]+2.24,-17),(FIN+.02,-9)): pon(HIT,x,d)
for x,d in ((0,-13),(t["C"]+.34,-13),(t["D"]+5.95,-9),(t["H"]+2.58,-13),(t["I"]+4.0,-12),(t["K"]+2.52,-14),(t["M"]+.66,-14),(FIN,-5)): pon(BOOM,x,d,False)
for x,d in ((t["A"]+3.42,-18),(t["B"]+3.14,-17),(t["C"]+2.20,-18),(646/FPS,-18),(893/FPS,-18),(t["M"]+3.36,-18),(t["M"]+7.45,-18),(t["A"]+5.02,-18),(t["G"]+.88,-19),(t["H"]+.50,-18),(t["I"]+1.40,-19)): pon(WH,x,d)   # v2: persiana, letras que caen, lista y acreditación
pon(WC,t["D"]+2.80,-18)   # v2: arranca la velocidad
for n,b in(("voz",voz),("musica",mus),("sfx",sfx)): b.astype(np.float32).tofile(f"render/bus_{n}.f32")
mix=voz+mus+sfx; med=lambda y:float(subprocess.run([FF,"-v","info","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode().rsplit("I:",1)[1].split()[0]); mix*=10**((-14-med(mix))/20)
subprocess.run([FF,"-y","-v","error","-i",mudo,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-af","alimiter=limit=0.84:attack=3:release=60:level=0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",sal],input=mix.astype(np.float32).tobytes(),check=True)
print("voz sobre música cada 3 s:"," ".join(f"{rms(voz[j:j+3*SR])-rms(mus[j:j+3*SR],-70):.0f}" for j in range(0,int(FIN*SR)-SR,3*SR)))
print(subprocess.run(f'"{FF}" -i "{sal}" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:|Duration" | tail -3',shell=True,capture_output=True,text=True).stdout)
Ks=sorted(T.items(),key=lambda x:x[1]); print("voz sobre efectos por frase:"," ".join(f"{k}{rms(voz[int(a*SR):int(b*SR)])-rms(sfx[int(a*SR):int(b*SR)],-60):.0f}" for (k,a),(_,b) in zip(Ks,Ks[1:])))
