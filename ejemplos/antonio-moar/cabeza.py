"""Centro y ancho de la cabeza de Antonio en cada plano C y M (px de 2560): media, mínimo y máximo."""
import cv2,numpy as np
from planos import *
for n,(c,a,b,cam) in P.items():
    if cam=="W": continue
    R=[]
    for k in range(0,b-a,max(1,(b-a)//12)):
        m=cv2.imread(f"render/capas/{n}/a_{k:04d}.jpg",0)>128; m[:, :int(W*(.36 if cam=="M" else .42))]=False; m[int(H*.6):]=False; ys=np.where(m.sum(1)>40)[0]
        if len(ys)==0: continue
        y0=ys[0]; z=m[y0:y0+int(H*(.20 if cam=="M" else .32))]; x=np.where(z.sum(0)>12)[0]; R.append(((x[0]+x[-1])/2,x[0],x[-1],y0))
    R=np.array(R)*2560/1920; print(n,cam,"centro",int(R[:,0].mean()),"de",int(R[:,1].min()),"a",int(R[:,2].max()),"arriba",int(R[:,3].min()))
