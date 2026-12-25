"""Voz (compresor y limitador solo en ella) + música a ganancia fija + golpes y barridos sin tono → −14 LUFS con una sola ganancia. Uso: mezcla.py mudo.mp4 salida.mp4"""
import subprocess,sys,os,json,numpy as np
from planos import FPS,FF
SR=48000; mudo,sal=sys.argv[1:3]; TI=json.load(open("render/tiempos.json")); FN=TI[-1]["f0"]+TI[-1]["n"]; NF=FN+92; D=NF/FPS; N=int(D*SR); FIN=FN/FPS
T={x["id"]:x["f0"]/FPS for x in TI}; T["Z"]=FIN
# Experience (Einaudi) desde 98,68 s: el golpe grave de 100,65 cae en «3.600» y la subida de 111,03 en «SOMOS»
PISTA=os.path.expanduser("~/ediciones-con-ia/musica/pedidas-13-11/1e9B31FLT-s - Ludovico Einaudi - Experience (Official Visualizer).mp3"); T0=99.14; MUS=float(os.environ.get("MUS","-14"))
A=os.path.expanduser("~/ediciones-con-ia/videos/reels-ivan-guiones/comun/audio/"); BOOM=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-calvo/audio/sfx_propios/boom.wav"); HIT=A+"hit_88_tambor_duro.wav"; WH=A+"whoosh_61_corto.wav"
def ff(a,inp=None): return np.frombuffer(subprocess.run([FF,"-v","error",*a,"-f","f32le","-ac","2","-ar",str(SR),"-"],input=inp,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def rms(x,fl=-45):
    m=x.mean(1);n=2400;r=20*np.log10(np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1))+1e-9);a=r[r>fl];return float(10*np.log10(np.mean(10**(a/10)))) if len(a) else -99.
v=np.fromfile("render/voz.f32",np.float32).reshape(-1,2).copy(); K=sorted(T.values())
for a,b in zip(K,K[1:]): s=slice(int(a*SR),int(b*SR)); v[s]*=10**(np.clip(-20-rms(v[s]),-8,8)/20)
v=ff(["-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:knee=4,alimiter=limit=0.6:attack=5:release=80:level=0"],v.tobytes())
voz=np.zeros((N,2),np.float32); k=min(len(v),N); voz[:k]=v[:k]; V=rms(voz)
P=ff(["-i",PISTA]); m=P[int(T0*SR):int(T0*SR)+N]; mus=np.zeros_like(voz); mus[:len(m)]=m*10**((MUS-rms(m[:int(FIN*SR)])+V)/20); i=np.arange(N)/SR; f0=FIN+1.7; mus*=np.clip((D-.05-i)/(D-.05-f0),0,1)[:,None].astype(np.float32)**1.6
sfx=np.zeros_like(voz); C={}
def pon(p,t,db,pico=True):
    if p not in C: x=ff(["-i",p]); C[p]=(x,rms(x),int(np.argmax(np.convolve(np.abs(x.mean(1)),np.ones(480)/480,"same"))))
    x,r,k=C[p]; j=int(t*SR)-(k if pico else 0); g=10**((db-r+V)/20)
    if j<0: x=x[-j:]; j=0
    e=min(N,j+len(x)); sfx[j:e]+=x[:e-j]*g
t={**T,"A":T["A"]-11/24,"G":T["G"]-4/24,"K":T["K"]-8/24,"L":T["L"]-.75}   # los tiempos de cada escena se cuentan desde el tramo original
for x,d in ((t["A"]+1.93,-14),(t["B"]+1.14,-20),(t["B"]+1.30,-20),(t["B"]+1.46,-19),(t["B"]+2.06,-16),(t["C"]+2.0,-15),(t["D"]+2.62,-13),(t["E"]+2.70,-14),(t["F"]+1.76,-13),(t["F"]+3.16,-17),(t["G"]+1.52,-16),(t["H"]+.66,-17),(t["H"]+2.22,-15),(t["I"]+.64,-14),(t["I"]+2.58,-14),
 (t["J"]+3.12,-11),(t["J"]+3.30,-12),(t["J"]+3.48,-11),(t["K"]+1.50,-17),(t["K"]+2.84,-16),(t["L"]+1.02,-14),(t["L"]+3.0,-18),(t["M"]+2.28,-16),(t["M"]+2.93,-10),(t["N"]+1.02,-12),(t["O"]+1.82,-17),(t["O"]+2.28,-14),(FIN+.50,-12)): pon(HIT,x,d)
for x,d in ((0,-13),(t["D"]+2.60,-12),(t["F"]+1.74,-10),(t["F"]+4.32,-13),(t["I"]+2.54,-12),(t["J"]+1.58,-14),(t["M"]+2.90,-9),(t["N"]+1.0,-11),(FIN+.12,-9)): pon(BOOM,x,d,False)
for x,d in ((t["B"],-18),(t["C"],-19),(t["D"],-17),(t["E"],-18),(t["G"]+1.16,-18),(t["H"],-19),(t["I"],-18),(t["J"],-17),(T["L"],-17),(t["M"]+.04,-17),(t["O"]-.10,-18)): pon(WH,x,d)
mix=voz+mus+sfx; med=lambda y:float(subprocess.run([FF,"-v","info","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode().rsplit("I:",1)[1].split()[0]); mix*=10**((-14-med(mix))/20)
subprocess.run([FF,"-y","-v","error","-i",mudo,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-af","alimiter=limit=0.84:attack=3:release=60:level=0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",sal],input=mix.astype(np.float32).tobytes(),check=True)
print("voz sobre música cada 3 s:"," ".join(f"{rms(voz[j:j+3*SR])-rms(mus[j:j+3*SR],-70):.0f}" for j in range(0,int(FIN*SR)-SR,3*SR)))
print(subprocess.run(f'"{FF}" -i "{sal}" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:|Duration" | tail -3',shell=True,capture_output=True,text=True).stdout)
