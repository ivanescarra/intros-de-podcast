"""H2 era pantalla partida: borra la raya blanca del primer término e iguala la pared a los dos lados de la costura."""
import cv2,sys,os,glob,numpy as np
D=os.path.dirname(os.path.abspath(__file__));f=D+"/render/capas/H2/pared.jpg";I=cv2.imread(f).astype(np.float32);G=lambda x,s:cv2.GaussianBlur(x,(1,0) if 0 else (0,0),s)
l=cv2.GaussianBlur(I[:,925:950].mean(1),(1,0) if 0 else (1,201),0);q=I[:,968:985];w=(q.mean(-1)>95)[...,None];r=(q*w).sum(1)/np.maximum(w.sum(1),1);r=np.where(w.sum(1)>4,r,np.nan)
for c in range(3):v=r[:,c];ok=~np.isnan(v);r[:,c]=np.interp(np.arange(len(v)),np.where(ok)[0],v[ok]) if ok.any() else l[:,c]
r=cv2.GaussianBlur(r.astype(np.float32),(1,201),0);ra=np.clip(r/np.maximum(l,1),.5,1.6);x=np.arange(1920,dtype=np.float32);u=np.clip((x-620)/336,0,1);u=(u*u*(3-2*u))*(x<961);z=np.clip((1230-x)/268,0,1);z=(z*z*(3-2*z))*(x>=961)
g=1+(np.sqrt(ra)[:,None]-1)*u[None,:,None]+(1/np.sqrt(ra)[:,None]-1)*z[None,:,None];O=I*g;m=np.zeros((1080,1920),np.uint8);m[:,953:969]=1;O=cv2.inpaint(np.clip(O,0,255).astype(np.uint8),m,5,cv2.INPAINT_TELEA);O=(O.astype(np.float32)*(1-.50*np.exp(-((x-966)/38)**2))[None,:,None]).clip(0,255).astype(np.uint8);cv2.imwrite(f,O,[1,97])   # sombra del poste sobre la costura;print("razón de luz",np.round(ra[::180].mean(1),2))
for a in glob.glob(D+"/render/capas/H2/a_*.jpg"):
    b=a.replace("/a_","/f_");A=cv2.imread(a,0);F=cv2.imread(b)
    if A[:,953:968].max()<4:continue
    A[:,953:968]=0;F[:,953:968]=0;cv2.imwrite(a,A,[1,97]);cv2.imwrite(b,F,[cv2.IMWRITE_JPEG_QUALITY,95,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,0x111111])
