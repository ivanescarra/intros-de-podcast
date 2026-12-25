"""Energía cada 20 ms de los bordes candidatos: para poner cada corte en silencio real."""
import wave,numpy as np,sys,json
w=wave.open(sys.path[0]+'/fuente/audio48.wav');SR=48000
def db(a,b,h=.02):
    w.setpos(int(a*SR));x=np.frombuffer(w.readframes(int((b-a)*SR)),np.int16).astype(np.float32)/32768;n=int(h*SR);x=x[:len(x)//n*n].reshape(-1,n);return 20*np.log10(np.sqrt((x**2).mean(1))+1e-6)
def sil(a,b,umb=-42):   # tramos por debajo del umbral, de más de 60 ms
    e=db(a,b,.01);o=[];i=0
    while i<len(e):
        if e[i]<umb:
            j=i
            while j<len(e) and e[j]<umb:j+=1
            if j-i>=6:o.append((round(a+i*.01,2),round(a+j*.01,2),int(e[i:j].min())))
            i=j
        else:i+=1
    return o
if __name__=='__main__':
    T={'trailer':(0,16),'carnet':(1423.5,1436),'corazon':(1515.5,1523.2),'publico':(1262.5,1271.2),'45':(823,829),'45b':(829.8,841.6),'dia':(909.6,917),'risa':(2817.8,2836),'nuri':(674.8,692.6),'barro':(1001.4,1012.2),'pendiente':(3373.4,3378),'hago':(3083.8,3097),'fracaso':(2615.2,2620.8),'entrada':(1776.4,1782)}
    for k,(a,b) in T.items():
        e=db(a,b,.05);print(k,'med',int(np.median(e)),'p5',int(np.percentile(e,5)),'p95',int(np.percentile(e,95)));print('  ',sil(a,b))
