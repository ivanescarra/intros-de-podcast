import subprocess,os,cv2,shutil,numpy as np
from concurrent.futures import ThreadPoolExecutor
from planos import *
shutil.rmtree("render/p"); 
def uno(p):
    n,t,k,cam,_=p; d=f"render/p/{n}"; os.makedirs(d,exist_ok=True)
    r=subprocess.run([FF,"-v","error","-ss",f"{t:.4f}","-i",SRC,"-frames:v",str(k),"-f","rawvideo","-pix_fmt","bgr24","-"],capture_output=True).stdout
    a=np.frombuffer(r,np.uint8).reshape(-1,1440,2560,3); assert len(a)==k,(n,len(a)); np.save(f"{d}/raw.npy",a)
    if cam[0]=="W": cv2.imwrite(f"{d}/med.png",np.median(a[::max(1,k//20)],axis=0).astype(np.uint8))
    df=[float(np.abs(a[i+1,::16,::16].astype(int)-a[i,::16,::16]).mean()) for i in range(k-1)]; return n,k,"corte dentro!" if max(df)>9 else "ok",round(max(df),1)
with ThreadPoolExecutor(2) as ex:
    for r in ex.map(uno,P): print(*r,flush=True)
