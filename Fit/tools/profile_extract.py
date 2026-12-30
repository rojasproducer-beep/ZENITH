# Trace side silhouette (top/bottom edge per column) from each stage crop -> JSON for Blender loft. Free, deterministic.
import json,glob,os
from PIL import Image
import numpy as np
L={'urban_interceptor':(4.40,2.00),'european_coupe':(4.55,1.95),'offroad_suv':(4.85,2.05),'sports_car':(4.60,2.00)}
out={}
for f in sorted(glob.glob('Fit/stages/*/*.png')):
    v=f.replace('\\','/').split('/')[-2];s=os.path.basename(f)[:-4]
    a=np.asarray(Image.open(f).convert('RGB')).astype(int);H,W=a.shape[:2]
    bg=np.median(np.concatenate([a[:3].reshape(-1,3),a[:,:3].reshape(-1,3),a[:,-3:].reshape(-1,3)]),axis=0)
    m=np.abs(a-bg).sum(2)>55
    cols=[x for x in range(W) if m[:,x].sum()>3];x0,x1=cols[0],cols[-1]
    bottom=max(np.where(m[:,x])[0][-1] for x in cols)
    N=80;prof=[]
    for i in range(N):
        x=int(x0+(x1-x0)*i/(N-1));ys=np.where(m[:,x])[0]
        top=ys[0] if len(ys) else bottom;bot=ys[-1] if len(ys) else bottom
        prof.append([i/(N-1),(bottom-top),(bottom-bot)])
    length,width=L[v];k=length/(x1-x0)
    out[f'{v}/{s}']=dict(length=length,width=width,height=round(max(p[1] for p in prof)*k,3),
       prof=[[round(t*length-length/2,4),round(tp*k,4),round(bt*k,4)] for t,tp,bt in prof])
json.dump(out,open('Fit/stages/profiles.json','w'),indent=0)
for kk,d in out.items():print(kk,d['length'],d['width'],d['height'])
