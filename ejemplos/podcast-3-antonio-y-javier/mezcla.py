"""Voz (compresor y limitador solo en ella) + música a ganancia fija + golpes y barridos sin tono → −14 LUFS con una sola ganancia. Uso: mezcla.py mudo.mp4 salida.mp4"""
import subprocess,sys,os,json,numpy as np
from scipy.signal import butter,sosfiltfilt
SR=48000; FF=os.path.expanduser("~/.local/bin/ffmpeg"); mudo,sal=sys.argv[1:3]; NF=1086; D=NF/24; N=int(D*SR); FIN=996/24
T={x["id"]:x["f0"]/24 for x in json.load(open("render/tiempos.json"))}; T["Z"]=FIN
PISTA=os.path.expanduser("~/ediciones-con-ia/musica/pedidas-29-10/netflix-documentary-2.mp3"); T0=56.21; MUS=float(os.environ.get("MUS","-14"))
A=os.path.expanduser("~/ediciones-con-ia/videos/reels-ivan-guiones/comun/audio/"); BOOM=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-calvo/audio/sfx_propios/boom.wav"); HIT=A+"hit_88_tambor_duro.wav"; WH=A+"whoosh_61_corto.wav"
def ff(a,inp=None): return np.frombuffer(subprocess.run([FF,"-v","error",*a,"-f","f32le","-ac","2","-ar",str(SR),"-"],input=inp,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def rms(x,fl=-45):
    m=x.mean(1);n=2400;r=20*np.log10(np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1))+1e-9);a=r[r>fl];return float(10*np.log10(np.mean(10**(a/10)))) if len(a) else -99.
v=np.fromfile("render/voz.f32",np.float32).reshape(-1,2).copy(); K=sorted(T.values())
for a,b in zip(K,K[1:]): s=slice(int(a*SR),int(b*SR)); v[s]*=10**(np.clip(-20-rms(v[s]),-8,8)/20)
v=ff(["-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:knee=4,alimiter=limit=0.6:attack=5:release=80:level=0"],v.tobytes())
voz=np.zeros((N,2),np.float32); k=min(len(v),N); voz[:k]=v[:k]; V=rms(voz)
P=ff(["-i",PISTA]); m=P[int(T0*SR):int(T0*SR)+N]; mus=np.zeros_like(voz); mus[:len(m)]=m*10**((MUS-rms(m[:int(FIN*SR)])+V)/20)
i=np.arange(N)/SR; lp=sosfiltfilt(butter(4,420,"low",fs=SR,output="sos"),mus,axis=0).astype(np.float32)
for a,b in ((T["F"]+1.24,T["F"]+2.70),(T["J"]+6.56,FIN+.12)):      # a oscuras, la música se va detrás de la pared y vuelve con la luz
    w=np.clip(np.minimum((i-a)/.14,(b-i)/.03),0,1)[:,None].astype(np.float32); mus=mus*(1-w)+lp*1.5*w
f0=FIN+2.3; mus*=np.clip((D-.05-i)/(D-.05-f0),0,1)[:,None].astype(np.float32)**1.6
sfx=np.zeros_like(voz); C={}; EV=[]
def pon(p,t,db,pico=True):
    if p not in C: x=ff(["-i",p]); C[p]=(x,rms(x),int(np.argmax(np.convolve(np.abs(x.mean(1)),np.ones(480)/480,"same"))))
    x,r,k=C[p]; j=int(t*SR)-(k if pico else 0); g=10**((db-r+V)/20); EV.append(round(t,2))
    if j<0: x=x[-j:]; j=0
    e=min(N,j+len(x)); sfx[j:e]+=x[:e-j]*g
t=T
for x,db in ((t["A"]+3.25,-13),(t["B"]+3.10,-14),(t["C"]+2.20,-19),(t["C"]+2.50,-18),(t["C"]+2.88,-13),(t["D"]+1.02,-18),(t["D"]+2.02,-16),(t["E"]+1.80,-20),(t["E"]+2.82,-17),(t["E"]+3.06,-17),(t["G"]+3.74,-13),(t["H"]+.46,-15),(t["J"]+.96,-13),(t["Z"]+.36,-12)): pon(HIT,x,db)
for x,db in ((0,-12),(t["A"]+3.25,-10),(t["B"]+1.05,-13),(t["B"]+1.34,-15),(t["B"]+1.84,-14),(t["B"]+2.10,-16),(t["C"]+2.86,-10),(t["F"]+1.24,-12),(t["G"]+3.72,-11),(t["H"]+1.50,-14),(t["Z"]+.18,-8)): pon(BOOM,x,db,False)
for x,db in ((t["A"]+1.78,-19),(224/24,-16),(t["C"]+4.42,-17),(t["D"]+2.40,-17),(t["G"]+5.10,-17),(832/24,-16)): pon(WH,x,db)
for n,b in(("voz",voz),("musica",mus),("sfx",sfx)): b.astype(np.float32).tofile(f"render/bus_{n}.f32")
mix=voz+mus+sfx; med=lambda y:float(subprocess.run([FF,"-v","info","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode().rsplit("I:",1)[1].split()[0])
mix*=10**((-14-med(mix))/20); over=np.mean(np.abs(mix).max(1)[:len(mix)//2400*2400].reshape(-1,2400).max(1)>.84)
subprocess.run([FF,"-y","-v","error","-i",mudo,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-af","alimiter=limit=0.84:attack=3:release=60:level=0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",sal],input=mix.astype(np.float32).tobytes(),check=True)
print("voz sobre música cada 3 s:"," ".join(f"{rms(voz[j:j+3*SR])-rms(mus[j:j+3*SR],-70):.0f}" for j in range(0,int(FIN*SR)-SR,3*SR))); print("voz sobre efectos por frase:"," ".join(f"{a}{rms(voz[int(T[a]*SR):int(b*SR)])-rms(sfx[int(T[a]*SR):int(b*SR)],-60):.0f}" for a,b in zip(sorted(T,key=T.get),K[1:]))); print(f"limitador toca {over*100:.1f} %")
print(subprocess.run(f'"{FF}" -i "{sal}" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:|Duration" | tail -3',shell=True,capture_output=True,text=True).stdout)
