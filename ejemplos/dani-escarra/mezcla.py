"""Voz de Adobe (compresor y limitador solo en ella) + Freedom instrumental a ganancia fija + golpes sin tono → −14 LUFS con una sola ganancia. Uso: mezcla.py mudo.mp4 salida.mp4"""
import subprocess,sys,os,json,numpy as np
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);from planos import FPS,FF
SR=48000;mudo,sal=sys.argv[1:3];TI=json.load(open(D+"/render/tiempos.json"));FN=TI[-1]["f0"]+TI[-1]["n"];GOLPE=8;NF=FN+GOLPE+158;N=int(round(NF/FPS*SR));FIN=FN/FPS;G=(FN+GOLPE)/FPS
T={x["id"]:x["f0"]/FPS for x in TI}
# el estribillo rompe en 91,86 s de la pista, después de un bajón: cae con el nombre
PISTA=os.path.expanduser("~/ediciones-con-ia/musica/pedidas-10-11/freedom-instrumental-original.mp3");T0=91.86-G;MUS=float(os.environ.get("MUS","-17"))
A=os.path.expanduser("~/ediciones-con-ia/videos/reels-ivan-guiones/comun/audio/");BOOM=os.path.expanduser("~/ediciones-con-ia/videos/intro-podcast-calvo/audio/sfx_propios/boom.wav");HIT=A+"hit_88_tambor_duro.wav";WH=A+"whoosh_61_corto.wav"
def ff(a,inp=None):return np.frombuffer(subprocess.run([FF,"-v","error",*a,"-f","f32le","-ac","2","-ar",str(SR),"-"],input=inp,capture_output=True).stdout,np.float32).reshape(-1,2).copy()
def rms(x,fl=-45):
    m=x.mean(1);n=2400;r=20*np.log10(np.sqrt((m[:len(m)//n*n].reshape(-1,n)**2).mean(1))+1e-9);a=r[r>fl];return float(10*np.log10(np.mean(10**(a/10)))) if len(a) else -99.
v=np.fromfile(D+"/render/voz.f32",np.float32).reshape(-1,2).copy();K=sorted(T.values())+[FIN]
for a,b in zip(K,K[1:]):s=slice(int(a*SR),int(b*SR));v[s]*=10**(np.clip(-20-rms(v[s]),-8,8)/20)
v=ff(["-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","highpass=f=70,acompressor=threshold=-22dB:ratio=2.5:attack=6:release=120:knee=4,alimiter=limit=0.6:attack=5:release=80:level=0"],v.tobytes())
voz=np.zeros((N,2),np.float32);k=min(len(v),N);voz[:k]=v[:k];V=rms(voz)
P=ff(["-i",PISTA]);m=P[int(T0*SR):int(T0*SR)+N];mus=np.zeros_like(voz);mus[:len(m)]=m*10**((MUS-rms(m[:int(FIN*SR)])+V)/20)
i=np.arange(N)/SR;pt=[(0,-6),(.25,0),(FIN-.62,0),(FIN-.05,-11),(G-.012,-14),(G,6.5),(G+3.6,6.5),(N/SR-.05,-60)];mus*=10**(np.interp(i,[a for a,_ in pt],[b for _,b in pt])/20)[:,None].astype(np.float32)
sfx=np.zeros_like(voz);C={}
def pon(p,t,db,pico=True):
    if p not in C:x=ff(["-i",p]);C[p]=(x,rms(x),int(np.argmax(np.convolve(np.abs(x.mean(1)),np.ones(480)/480,"same"))))
    x,r,k=C[p];j=int(t*SR)-(k if pico else 0);g=10**((db-r+V)/20)
    if j<0:x=x[-j:];j=0
    e=min(N,j+len(x));sfx[j:e]+=x[:e-j]*g
t=T
lat=[t["B"]+(n+.46)/1.35 for n in range(1,6)]+[t["B"]+4.1+(n+.925)/2.6 for n in range(0,5)]
for x in lat:
    if t["B"]+1.0<x<t["H"]-.1:pon(HIT,x,-21)
for x,d in ((t["A"]+1.00,-17),(t["A"]+1.50,-13),(t["A"]+4.98,-15),(t["A"]+5.26,-18),(t["B"]+4.18,-14),(t["H"]+.98,-13),(t["H"]+4.60,-13),(t["H"]+6.16,-12),(t["H"]+6.38,-12),(t["H"]+6.60,-10),(t["D"]+1.72,-17),(t["D"]+4.32,-14),(t["F"]+3.06,-17),(t["F"]+7.02,-16),(t["F"]+8.26,-13),(t["E"]+.66,-17),(t["E"]+3.90,-16),(t["E"]+5.92,-16),(t["I"]+1.06,-17),(t["I"]+2.70,-16),(t["J"]+2.18,-17),(t["J"]+3.40,-14),(G,-5)):pon(HIT,x,d)
for x,d in ((t["A"]+1.24,-13),(t["H"]+.95,-11),(t["H"]+4.60,-10),(t["D"]+2.36,-11),(t["J"]+6.23,-12),(G,-3)):pon(BOOM,x,d,False)
for x,d in ((t["A"]+.92,-20),(t["B"]+.02,-19),(t["H"],-19),(t["D"]+.02,-16),(t["D"]+4.98,-21),(t["E"],-19),(t["E"]+1.55,-20),(t["I"],-19),(t["J"],-17)):pon(WH,x,d)
mix=voz+mus+sfx;med=lambda y:float(subprocess.run([FF,"-v","info","-f","f32le","-ar",str(SR),"-ac","2","-i","-","-af","ebur128=peak=true","-f","null","-"],input=y.astype(np.float32).tobytes(),capture_output=True).stderr.decode().rsplit("I:",1)[1].split()[0]);mix*=10**((-14-med(mix))/20)
subprocess.run([FF,"-y","-v","error","-i",mudo,"-f","f32le","-ar",str(SR),"-ac","2","-i","-","-map","0:v","-map","1:a","-af","alimiter=limit=0.84:attack=3:release=60:level=0","-c:v","copy","-c:a","aac","-b:a","256k","-movflags","+faststart",sal],input=mix.astype(np.float32).tobytes(),check=True)
print("música desde",round(T0,2),"s · golpe del nombre en",round(G,2),"s")
print("voz sobre música cada 3 s:"," ".join(f"{rms(voz[j:j+3*SR])-rms(mus[j:j+3*SR],-70):.0f}" for j in range(0,int(FIN*SR)-SR,3*SR)))
print("voz sobre música por frase:"," ".join(f"{q}:{rms(voz[int(a*SR):int(b*SR)])-rms(mus[int(a*SR):int(b*SR)],-70):.0f}" for q,a,b in zip(sorted(T,key=T.get),K,K[1:])))
print(subprocess.run(f'"{FF}" -i "{sal}" -af ebur128=peak=true -f null - 2>&1 | grep -E " I:|Peak:|Duration" | tail -3',shell=True,capture_output=True,text=True).stdout)
